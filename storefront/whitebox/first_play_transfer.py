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
from mathutils import Vector, Quaternion, Matrix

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

def limited(q, degrees):
    # Use the short arc even when an FBX track flips its quaternion sign.
    q = q.normalized()
    if q.w < 0:
        q.negate()
    angle = q.angle
    return Quaternion(q.axis, min(angle, math.radians(degrees))) if angle > .00001 else q

def hand_frame(points, prefix):
    # A palm reference is stable under different FBX rolls and finger spreads.
    fwd = (points[prefix+'middle1'] - points[prefix]).normalized()
    across = (points[prefix+'pinky1'] - points[prefix+'index1']).normalized()
    normal = fwd.cross(across).normalized()
    if normal.length < .1:
        return None
    across = normal.cross(fwd).normalized()
    return Matrix([fwd, across, normal]).transposed().to_quaternion()

def fit_motion(delta, source, sw, sd, dst_rest, tw):
    # Human assets differ in toe length, calf width and the orientation of the palm.
    # Fit common bend limits and map individual digit curls into the runner's hand.
    previous = 'hips'
    raw = delta.copy()
    for label, max_bend in (('spine',25), ('spine1',22), ('spine2',22)):
        delta[label]=delta[previous] @ limited(invq(raw[previous]) @ raw[label],max_bend)
        previous=label
    upper_rotation = delta['spine2'] @ invq(raw['spine2'])
    for key in raw:
        if key in ('neck','head') or any(part in key for part in ('arm','shoulder','hand')):
            delta[key] = upper_rotation @ raw[key]
    original = delta.copy()
    loc = {k:(sw @ source.pose.bones[name].matrix).translation for k,name in sd.items() if 'hand' in k}
    target_loc = {k:v.translation for k,v in dst_rest.items() if 'hand' in k}
    for side, sign in (('left',1), ('right',-1)):
        parent = 'hips'
        for part, limit in [('upleg',88), ('leg',121), ('foot',55), ('toebase',17)]:
            key = side + part
            relative = invq(original[parent]) @ original[key]
            delta[key] = delta[parent] @ limited(relative,limit)
            parent = key
        prefix = side + 'hand'
        palm = delta[prefix]
        if all(prefix+k in loc and prefix+k in target_loc for k in ('index1','middle1','pinky1')):
            a, b = hand_frame(loc, prefix), hand_frame(target_loc,prefix)
            if a is not None and b is not None:
                palm = upper_rotation @ a @ invq(b)
        fore = delta[side+'forearm']
        palm = fore @ limited(invq(fore) @ palm,72)
        delta[prefix] = palm
        axes = tw.to_quaternion()
        for digit in ('index','middle','ring','pinky','thumb'):
            bone = prefix + digit
            prior = palm
            last = prefix
            bends = (17,22,20) if digit=='thumb' else (45,65,40)
            for i in (1,2,3):
                key,next_key=bone+str(i),bone+str(i+1)
                if key not in delta or last not in loc:
                    break
                if next_key in loc:
                    bend=(loc[key]-loc[last]).angle(loc[next_key]-loc[key],0.0)
                else:
                    bend=(invq(original[last]) @ original[key]).angle
                    bend=min(bend,2*math.pi-bend)
                angle=min(math.radians(bends[i-1]),max(0.,bend))
                local = Quaternion(axes @ Vector((0,sign,0)), angle)
                if digit=='thumb':
                    local = local @ Quaternion(axes @ Vector((0,0,sign)),angle*.67)
                prior = prior @ local
                delta[key] = prior
                last = key
    # Keep a natural passing width for feet on a narrow walking cycle.
    def rest(k):
        return dst_rest[k].translation
    def predicted(side):
        thigh,knee,ankle,toe=[side+k for k in ('upleg','leg','foot','toebase')]
        origin=delta['hips'] @ (rest(thigh)-rest('hips'))
        leg=delta[thigh] @ (rest(knee)-rest(thigh)) + delta[knee] @ (rest(ankle)-rest(knee))
        mid=origin + leg + .36*(delta[ankle] @ (rest(toe)-rest(ankle)))
        return leg,mid
    width=delta['hips'] @ (rest('leftupleg')-rest('rightupleg'))
    left,lmid=predicted('left')
    right,rmid=predicted('right')
    span=width.length
    across=width.normalized()
    difference=lmid-rmid
    separation=across.dot(difference)
    along=(difference-separation*across).length
    strength=max(0.,min(1.,(span*2.1-along)/max(.0001,span)))
    strength=strength*strength*(3.-2.*strength)
    space=.5*strength*max(0.,span*.765-separation)
    if space>1e-6:
        for side,sign,vector in (('left',1,left),('right',-1,right)):
            correction=limited(vector.rotation_difference(vector+across*sign*space),4.)
            for part in ('upleg','leg'):
                delta[side+part]=correction @ delta[side+part]

def transfer(context, source, target, keep_travel=False, correct_arms=True, lift_soles=True, label='Transferred', sample_limit=None, fit=True):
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
            if fit:
                fit_motion(delta, source, sw, sd, dst_rest, tw)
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
    fit: bpy.props.BoolProperty(default=True, name="Fit bends and finger curl", description="Reconstruct the wrist and curl of each finger. Limit deep hip, knee, ankle and toe bends")

class FP_OT_Transfer(bpy.types.Operator):
    bl_idname = 'firstplay.transfer'
    bl_label = 'Bake new action'
    bl_options = {'REGISTER', 'UNDO'}
    def execute(self, context):
        settings = context.scene.first_play
        try:
            result = transfer(context, settings.src, settings.dst, settings.travel, settings.arms, settings.lift, settings.label, fit=settings.fit)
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
        for key in ('src','dst','label','travel','arms','fit','lift'):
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
