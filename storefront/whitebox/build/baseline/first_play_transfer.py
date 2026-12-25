# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright 2026 Pajama Miniatures
"""Transfer a Mixamo-style FBX action to one of the First Play T-pose rigs."""
bl_info = {
    "name": "First Play | Transfer",
    "author": "Pajama Miniatures",
    "version": (1, 0, 0),
    "blender": (5, 0, 0),
    "location": "3D View > Sidebar > First Play",
    "description": "Bake the selected source action to a First Play runner",
    "category": "Animation",
}
import bpy, re, math
from mathutils import Vector, Quaternion

CORE = ['Hips', 'Spine', 'Spine1', 'Spine2', 'Neck', 'Head']
for side in ('Left', 'Right'):
    CORE.extend(side + k for k in ('Shoulder', 'Arm', 'ForeArm', 'Hand', 'UpLeg', 'Leg', 'Foot', 'ToeBase'))

def canonical(name):
    word = re.sub(r'\.\d{3}$', '', name.rsplit('|', 1)[-1].rsplit(':', 1)[-1])
    return re.sub(r'^mixamorig\d*[_ -]?', '', word, flags=re.I).lower()

def joints(obj):
    table = {}
    for b in obj.data.bones:
        key = canonical(b.name)
        if key in table:
            raise ValueError('Two bones share the same joint name in ' + obj.name)
        table[key] = b.name
    return table

def invq(q):
    return q.inverted()

def projected(p):
    return p.to_quaternion().normalized()

def transfer(context, source, target, keep_travel=False, correct_arms=True, lift_soles=True, label='Transferred', sample_limit=None):
    """Sources stay intact. The target receives a new Action. Input and output face -Y."""
    if not target or target.type != 'ARMATURE' or not source or source.type != 'ARMATURE' or target == source:
        raise ValueError('Choose two different armatures.')
    if not source.animation_data or not source.animation_data.action:
        raise ValueError('The source needs an active action. Select one in the Action Editor.')
    sd, td = joints(source), joints(target)
    missing = [k for k in CORE if k.lower() not in sd or k.lower() not in td]
    if missing:
        raise ValueError('Missing joints: ' + ', '.join(missing))
    if any(abs(a - b) > 0.0001 for a in target.scale for b in target.scale) or min(target.scale) <= 0:
        raise ValueError('Keep the target at a uniform positive scale.')
    if any(b.constraints for b in target.pose.bones):
        raise ValueError('Use the supplied FK target without active constraints.')
    if target.animation_data and any(not t.mute for t in target.animation_data.nla_tracks):
        raise ValueError('Mute target NLA tracks before baking.')
    scene = context.scene
    action_in = source.animation_data.action
    first, last = int(math.floor(action_in.frame_range[0])), int(math.ceil(action_in.frame_range[1]))
    if sample_limit is not None:
        last = min(first + sample_limit - 1, last)
    if last - first > 10000:
        raise ValueError('Trim the source action to at most 10,001 frames.')
    original_frame = scene.frame_current
    old_action = target.animation_data.action if target.animation_data else None
    pose_cache = {b.name: b.matrix_basis.copy() for b in target.pose.bones}
    action = None
    try:
        scene.frame_set(first)
        context.view_layer.update()
        rw, tw = source.matrix_world.copy(), target.matrix_world.copy()
        src_rest = {k: rw @ source.data.bones[n].matrix_local for k, n in sd.items()}
        dst_rest = {k: tw @ target.data.bones[n].matrix_local for k, n in td.items()}
        # Skeleton reference distance works with either metre or centimetre files.
        def measure(rest):
            return ((rest['hips'].translation - rest['leftfoot'].translation).length +
                    (rest['hips'].translation - rest['rightfoot'].translation).length) * 0.5
        scale = measure(dst_rest) / max(1e-6, measure(src_rest))
        if scale < 0.0001 or scale > 10000:
            raise ValueError('Unexpected hip-to-ankle ratio. Check the two armatures.')
        corrections = {}
        for bone in target.data.bones:
            k = canonical(bone.name)
            if k not in sd or not bone.use_deform or k.endswith(('end', '4')):
                continue
            fix = Quaternion()
            if correct_arms:
                for side in ('left', 'right'):
                    if k.startswith(side + 'hand') or k in (side + 'arm', side + 'forearm'):
                        joint = side + ('arm' if k == side + 'arm' else 'forearm')
                        child = side + ('forearm' if joint == side + 'arm' else 'hand')
                        def vector(rest):
                            return rest[child].translation - rest[joint].translation
                        fix = vector(dst_rest).rotation_difference(vector(src_rest))
            corrections[k] = fix
        # A source without fingers leaves them in the open shape of the target.
        meshes = [c for c in target.children if c.type == 'MESH' and any(m.type == 'ARMATURE' and m.object == target for m in c.modifiers)]
        first_pos = (source.matrix_world @ source.pose.bones[sd['hips']].matrix).translation
        if old_action:
            old_action.use_fake_user = True
        target.animation_data_create().action = None
        for pb in target.pose.bones:
            pb.matrix_basis.identity()
            pb.location = (0, 0, 0)
            pb.rotation_mode = 'QUATERNION'
            pb.rotation_quaternion = (1, 0, 0, 0)
            pb.scale = (1, 1, 1)
        prior = {}
        keys = []
        minimum = float("inf")
        for frame in range(first, last + 1):
            scene.frame_set(frame)
            sw = source.matrix_world
            delta = {}
            values = {}
            for k, correction in corrections.items():
                pose = sw @ source.pose.bones[sd[k]].matrix
                value = projected(pose) @ invq(projected(src_rest[k])) @ correction
                delta[k] = value.normalized()
            for k, value in delta.items():
                pb = target.pose.bones[td[k]]
                parent = canonical(pb.parent.name) if pb.parent else ''
                pr = delta.get(parent, Quaternion())
                rest = projected(dst_rest[k])
                q = (invq(rest) @ invq(pr) @ value @ rest).normalized()
                if k in prior and prior[k].dot(q) < 0:
                    q.negate()
                pb.rotation_quaternion = q
                values[k] = q
            prior = values
            pos = (sw @ source.pose.bones[sd['hips']].matrix).translation
            move = pos - first_pos
            if not keep_travel:
                move.x = move.y = 0.0
            move.z = pos.z - src_rest['hips'].translation.z
            root = target.pose.bones[td['hips']]
            def translation():
                return invq(projected(dst_rest['hips'])) @ (move * scale) / target.scale.z
            root.location = translation()
            if meshes and lift_soles:
                context.view_layer.update()
                deps = context.evaluated_depsgraph_get()
                lowest = min((obj.matrix_world @ v.co).z for obj in (c.evaluated_get(deps) for c in meshes) for v in obj.data.vertices)
                minimum = min(minimum, lowest - tw.translation.z)
                if lowest < tw.translation.z:
                    move.z += (tw.translation.z - lowest) / scale
                    root.location = translation()
            keys.append((frame - first + 1, values, root.location.copy()))
        if lift_soles and 0.0 < minimum < float("inf"):
            sink = invq(projected(dst_rest['hips'])) @ Vector((0, 0, minimum)) / target.scale.z
            keys = [(frame, poses, loc - sink) for frame, poses, loc in keys]
        action = bpy.data.actions.new(label.strip() or 'Transferred')
        target.animation_data.action = action
        for f, values, loc in keys:
            for k, q in values.items():
                pb = target.pose.bones[td[k]]
                pb.rotation_quaternion = q
                pb.keyframe_insert('rotation_quaternion',frame=f,group=pb.name)
            root.location = loc
            root.keyframe_insert('location',frame=f,group=root.name)
        for layer in action.layers:
            for strip in layer.strips:
                for bag in strip.channelbags:
                    for fc in bag.fcurves:
                        for key in fc.keyframe_points:
                            key.interpolation = 'LINEAR'
        action.use_fake_user = True
        scene.frame_start, scene.frame_end = 1, max(2,len(keys))
        scene.frame_set(1)
        context.view_layer.update()
        return dict(action=action.name, joints=len(corrections), frames=len(keys), scale=scale)
    except Exception:
        target.animation_data_create().action = old_action
        if action:
            bpy.data.actions.remove(action, do_unlink=True)
        for pb in target.pose.bones:
            pb.matrix_basis = pose_cache[pb.name]
        scene.frame_set(original_frame)
        raise

def arm_only(self, obj):
    return obj.type == 'ARMATURE'

class FPTransferSettings(bpy.types.PropertyGroup):
    src: bpy.props.PointerProperty(type=bpy.types.Object, poll=arm_only, name="Source")
    dst: bpy.props.PointerProperty(type=bpy.types.Object, poll=arm_only, name="Runner")
    label: bpy.props.StringProperty(default="Test take", name="New action")
    travel: bpy.props.BoolProperty(default=False, name="Keep horizontal travel")
    arms: bpy.props.BoolProperty(default=True, name="Match source arm spread")
    lift: bpy.props.BoolProperty(default=True, name="Set clip floor at the soles")

class FP_OT_Transfer(bpy.types.Operator):
    bl_idname = 'firstplay.transfer'
    bl_label = 'Bake new action'
    bl_options = {'REGISTER', 'UNDO'}
    def execute(self, context):
        settings = context.scene.first_play
        try:
            result = transfer(context, settings.src, settings.dst, settings.travel, settings.arms, settings.lift, settings.label)
        except Exception as exc:
            self.report({'ERROR'}, str(exc))
            return {'CANCELLED'}
        self.report({'INFO'}, "{action} | {joints} joints | {frames} frames".format(**result))
        return {'FINISHED'}

class FP_PT_Transfer(bpy.types.Panel):
    bl_idname = 'FP_PT_transfer'
    bl_label = 'Transfer motion'
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = 'First Play'
    def draw(self, context):
        panel = self.layout
        cfg = context.scene.first_play
        panel.label(text="Use a Mixamo-style source action.")
        for key in ('src','dst','label','travel','arms','lift'):
            panel.prop(cfg, key)
        panel.operator("firstplay.transfer", icon='ACTION')
        panel.label(text="Inspect feet and grips after baking.")

classes = (FPTransferSettings, FP_OT_Transfer, FP_PT_Transfer)
def register():
    for cls in classes:
        bpy.utils.register_class(cls)
    bpy.types.Scene.first_play = bpy.props.PointerProperty(type=FPTransferSettings)
def unregister():
    del bpy.types.Scene.first_play
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)
if __name__ == "__main__":
    register()
