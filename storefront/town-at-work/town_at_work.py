# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright 2026 Pajama Miniatures
"""Local library browser, costume changes and native rig tools for Town at Work."""
bl_info = {
    'name': 'Town at Work | Cast and pose',
    'author': 'Pajama Miniatures',
    'version': (1,0,0),
    'blender': (5,0,0),
    'location': '3D Viewport > Sidebar > Town',
    'description': 'Place a local character, change parts and pose the working rig',
    'category': 'Animation',
}
import json
from pathlib import Path
from collections import defaultdict
import bpy
from mathutils import Vector,Matrix,Quaternion
from math import atan2
from bpy.props import (BoolProperty,EnumProperty,StringProperty,PointerProperty)
from bpy_extras.io_utils import ImportHelper

_cache={}
_default_items=[('0','Keep original','Use the supplied layer',0)]
_zero=[('0','Choose a character','Select the base actor',0)]
def library(directory):
    folder=Path(bpy.path.abspath(str(directory))).expanduser().resolve()
    path=folder/'Catalogue.json'
    if not path.is_file():raise ValueError('Choose Catalogue.json at the top of the unzipped Town-at-Work folder.')
    fingerprint=(str(path),path.stat().st_mtime_ns)
    if fingerprint not in _cache:
        raw=json.loads(path.read_text(encoding='utf-8'))
        items=raw['roles']
        if len(items)!=100 or raw['title']!='Town at Work':raise ValueError('Please use the Town at Work catalogue.')
        for i,k in enumerate(items,1):
            f=(folder/k['filename']).resolve()
            if f.parent!=folder/'Teams' or f.suffix!='.blend' or not f.is_file():
                raise ValueError('Cannot find a team file. Keep the unzipped folder together.')
            if i!=k['number'] or k['fit'] not in 'ABCD' or 'parts' not in k:raise ValueError('Catalogue does not match this edition.')
        enums={}
        for kind in ('base','face','hair','coat','legwear','A','B','C','D'):
            opts=[]
            if kind!='base':opts+=_default_items
            for v in items:
                if len(kind)==1 and v['fit']!=kind:continue
                val={'face':v['person'],'hair':v['hair'],'coat':v['uniform'],'legwear':v['swatch'],'base':v['job']}.get(kind,v['kit'])
                name='%03d   %s'%(v['number'],val)
                if kind!='base':name+='   /   '+v['job']
                opts.append((str(v['number']),name,v['person']+' · '+v['job']+' · '+v['kit'],v['number']))
            enums[kind]=opts
        _cache[fingerprint]=(folder,items,enums)
    return _cache[fingerprint]

def matrix(seq):return Matrix([seq[i:i+4]for i in range(0,16,4)])
def actor(obj):
    while obj:
        if obj.type=='ARMATURE' and 'tw_rig' in obj and 'tw_number' in obj and 'Carry' in obj.pose.bones and 'Arm IK.L' in obj:return obj
        obj=obj.parent
    return None
def key(m):
    return m.get('tw_key',m.name.partition(' | ')[-1].partition('.')[0])
def colors(o,source,targets,swatches):
    # Preserve seams and all the existing weights. Remap each distinct yarn once.
    lookup={}
    for k,m in zip(source,targets):lookup.setdefault(k,m)
    for j,m in enumerate(o.data.materials):
        target=lookup.get(key(m))
        if target and target in swatches:o.data.materials[j]=swatches[target]
def placement(src,donor,frame):
    # Put the cloth side of a flag outside the silhouette when the carrier
    # uses the opposite hand. The cylindrical shaft and the grip stay put.
    swap=frame=='socket' and donor['number'] in (54,72) and src['hand']!=donor['hand']
    facing=Matrix.Rotation(3.141592653589793,4,'Z') if swap else Matrix.Identity(4)
    return matrix(src[frame])@facing@matrix(donor[frame]).inverted()
def cast(context,directory,number,face=0,hair=0,coat=0,legwear=0,tool=0,keep_tool=True):
    """Append one independent actor. All changes affect the new collection only."""
    folder,items,_=library(directory)
    if not 1<=number<=100 or any(not 0<=q<=100 for q in [face,hair,coat,legwear,tool]):raise ValueError('Choose a character first.')
    src=items[number-1]
    suit=items[(coat or number)-1]
    trousers=items[(legwear or number)-1]
    head=items[(face or number)-1]
    style=items[(hair or number)-1]
    item=items[(tool or number)-1]
    if keep_tool and item['fit']!=src['fit']:raise ValueError('Choose equipment for the same grip.')
    donors={k:v for k,v in [('Face',head),('Hair and hat',style),('Coat',suit),('Equipment',item)] if v!=src and (k!='Equipment' or keep_tool)}
    jobs=defaultdict(lambda:{'layers':{},'yarn':set()})
    for k,v in donors.items():jobs[v['filename']]['layers'][k]=v['parts'][k]
    if head!=src:jobs[head['filename']]['yarn'].update(['Tone'+str(head['tone']),'Nail'+str(head['tone'])])
    for v in [suit,trousers]:
        if v!=src:jobs[v['filename']]['yarn'].update(v['sleeve']+v['dyes'])
    library_data={}
    swatches={}
    for file,job in jobs.items():
        with bpy.data.libraries.load(str(folder/file),link=False) as (origin,loaded):
            layers=job['layers']
            if not set(layers.values()).issubset(origin.meshes):raise ValueError('A donor mesh is missing. Restore the original team file.')
            loaded.meshes=list(layers.values())
            loaded.materials=['TW | '+k for k in sorted(job['yarn']) if 'TW | '+k in origin.materials]
        for k,me in zip(layers,loaded.meshes):library_data[k]=me
        for m in loaded.materials:
            if m:swatches[key(m)]=m
    with bpy.data.libraries.load(str(folder/src['filename']),link=False) as (origin,loaded):
        if src['collection'] not in origin.collections:raise ValueError('Restore the missing character collection.')
        loaded.collections=[src['collection']]
    c=loaded.collections[0]
    context.scene.collection.children.link(c)
    try:
        r=next(o for o in c.objects if o.type=='ARMATURE')
        if c.asset_data:c.asset_clear()
        layers={o['tw_layer']:o for o in c.objects if o.type=='MESH'}
        if len(layers)!=10:raise ValueError('The base character has missing layers.')
        for k,mesh in library_data.items():
            q=donors[k]
            if k in ('Face','Hair and hat','Equipment'):
                frame='socket' if k=='Equipment' else 'head'
                mesh.transform(placement(src,q,frame))
                mesh.update()
            o=layers[k]
            old=o.data
            o.data=mesh
            wanted=json.loads(mesh['tw_groups'])
            if not o.vertex_groups:
                for name in wanted:o.vertex_groups.new(name=name)
            if list(o.vertex_groups.keys())!=wanted:raise ValueError('Vertex groups do not match for '+k+'.')
            if old.users==0:bpy.data.meshes.remove(old)
            for m in mesh.materials:swatches[key(m)]=m
        if head!=src:
            ids=lambda n:['Tone'+str(n),'Nail'+str(n)]
            if not set(ids(head['tone'])).issubset(swatches):raise ValueError('Missing complexion colours.')
            for label in ('Neck','Left hand','Right hand'):colors(layers[label],ids(src['tone']),ids(head['tone']),swatches)
        if suit!=src:
            colors(layers['Sleeves'],src['sleeve']+src['dyes'][:2],suit['sleeve']+suit['dyes'][:2],swatches)
        if trousers!=src:
            for label in ('Trousers','Shoes'):colors(layers[label],src['dyes'][3:]+src['dyes'][1:2],trousers['dyes'][3:]+trousers['dyes'][1:2],swatches)
        if not keep_tool:
            ob=layers['Equipment'];me=ob.data
            bpy.data.objects.remove(ob,do_unlink=True)
            if not me.users:bpy.data.meshes.remove(me)
        r['tw_face']=head['number'];r['tw_tone']=head['tone'];r['tw_hair']=style['number']
        r['tw_person']=head['person'];r['tw_wardrobe']=suit['number'];r['tw_trousers']=trousers['number']
        r['tw_tool_id']=item['number'] if keep_tool else 0
        r['tw_equipment']=item['kit'] if keep_tool else 'Empty hands'
        r['tw_colours']='|'.join(suit['sleeve'])
        r['tw_recipe']='/'.join(str(i)for i in [number,head['number'],style['number'],suit['number'],trousers['number'],r['tw_tool_id']])
        r.location=context.scene.cursor.location
        r.rotation_euler=(0,0,0)
        if any([face,hair,coat,legwear,tool]) or not keep_tool:c.name=src['code']+' | Mix'
        context.view_layer.update()
        for obj in list(context.selected_objects):obj.select_set(False)
        r.select_set(True);context.view_layer.objects.active=r
        return r
    except Exception:
        for o in list(c.objects):bpy.data.objects.remove(o,do_unlink=True)
        bpy.data.collections.remove(c)
        raise


def update(context,root):
    root.update_tag()
    context.view_layer.update()
def pose_reset(context,root):
    for bone in root.pose.bones:bone.matrix_basis=Matrix.Identity(4)
    for part in ('Arm','Leg'):
        for s in ('.L','.R'):root[part+' IK'+s]=0.
    update(context,root)
def switch_pose(context,root,part,side,target):
    """Match a posed two-bone chain without changing its end effector."""
    arm=part=='Arm'
    bones=root.pose.bones
    names=('UpperArm','Forearm','Hand')if arm else ('Thigh','Shin','Foot')
    a,b,tip=[bones[k+side] for k in names]
    prop=part+' IK'+side
    if abs(float(root[prop])-target)<1e-6:return 0.
    goal=bones[names[2]+'.IK'+side]
    pole=bones[('Elbow'if arm else 'Knee')+'.pole'+side]
    context.view_layer.update()
    ref=[o.matrix.copy() for o in (a,b,tip)]
    starts=[o.head.copy() for o in (a,b,tip)]
    if target>0:
        start,mid,end=starts
        axis=(end-start).normalized()
        out=(mid-start)-axis*(mid-start).dot(axis)
        if out.length<1e-5:out=pole.head-mid
        if out.length<1e-6:raise ValueError('Bend the limb slightly before matching.')
        goal.matrix=ref[2]
        m=pole.matrix.copy()
        m.translation=mid+out.normalized()*(.399 if arm else .48)
        pole.matrix=m
        update(context,root)
        root[prop]=1.
        update(context,root)
        # Transport the old bend plane to the solved reach axis. The wrist
        # can be correct while the elbow is still several degrees out of plane.
        desired=(mid-start)-axis*(mid-start).dot(axis)
        if desired.length>.00002:
            for _ in range(3):
                actual=b.head-start
                actual=actual-axis*actual.dot(axis)
                if actual.length<.00001:break
                radians=atan2(axis.dot(actual.cross(desired)),actual.dot(desired))
                if abs(radians)<.000002:break
                m=pole.matrix.copy()
                m.translation=start+Quaternion(axis,radians)@(pole.head-start)
                pole.matrix=m
                update(context,root)
    else:
        root[prop]=0.
        update(context,root)
        for bone,m in zip((a,b,tip),ref):
            bone.matrix=m
            update(context,root)
    return max((o.head-v).length for o,v in zip((a,b,tip),starts))
def pose_mode(context,root):
    if context.mode=='OBJECT':
        for o in list(context.selected_objects):o.select_set(False)
        root.select_set(True)
        context.view_layer.objects.active=root
        bpy.ops.object.mode_set(mode='POSE')
    root.show_in_front=True
    if context.screen:
        for area in context.screen.areas:
            if area.type=='VIEW_3D':
                v=area.spaces.active
                v.overlay.show_overlays=True
                v.overlay.show_bones=True
                v.overlay.show_relationship_lines=False


# Local animation library. Every new cast member gets an independent action.
def load_performance(context,root,directory,clip,adjust_range=False):
    folder,items,_=library(directory)
    src=items[int(root['tw_number'])-1]
    if clip=='WORK':return
    if root.animation_data.action is not None:
        raise ValueError('Freeze the current pose, or place a fresh copy before applying a clip.')
    path=(folder/('Walk-Cycles.blend' if clip=='WALK' else 'Motions/'+Path(src['filename']).name)).resolve()
    if not path.is_file():raise ValueError('Restore the missing motion file in the unzipped folder.')
    target='%03d | '%src['number']
    with bpy.data.libraries.load(str(path),link=False) as (source,dest):
        names=[n for n in source.actions if n.startswith(target)]
        if len(names)!=1:raise ValueError('Could not locate the matching action in '+path.name)
        dest.actions=names
    action=dest.actions[0]
    if not action or action.get('tw_number')!=src['number'] or len(action.slots)!=1:
        raise ValueError('The action does not match this character.')
    if action.asset_data:action.asset_clear()
    action.use_fake_user=False
    pose_reset(context,root)
    for b in root.pose.bones:b.rotation_mode='QUATERNION'
    for s,v in [('.L',1),('.R',-1)]:
        root['Leg IK'+s]=1.
        root['Arm IK'+s]=1. if root['tw_main_hand'] in (0,v) else 0.
    root.animation_data.action=action
    root.animation_data.action_slot=action.slots[0]
    root['tw_motion']=action.name
    if clip=='WALK':root['tw_stride_m']=action['tw_stride_m']
    if adjust_range:
        s=context.scene
        s.frame_start=1;s.frame_end=32 if clip=='WALK' else 96
        s.render.fps=24;s.render.fps_base=1
        s.frame_set(1)
    update(context,root)

def freeze_pose(context,root):
    data=root.animation_data
    if not data or not data.action or not data.action.get('tw_number'):
        raise ValueError('Use a supplied clip.')
    if len(data.nla_tracks):raise ValueError('Detach custom NLA strips manually first.')
    context.view_layer.update()
    pose={b.name:b.matrix_basis.copy() for b in root.pose.bones}
    action=data.action
    action.use_fake_user=True
    data.action=None
    update(context,root)
    for name,m in pose.items():root.pose.bones[name].matrix_basis=m
    root['tw_motion']='Frozen from '+action.name
    update(context,root)
def pose_flag(root):
    return bool(root and root.animation_data and (root.animation_data.action or len(root.animation_data.nla_tracks)))
def options(context):
    return context.window_manager.tw_choices
def owner(context):
    a=context.preferences.addons.get(__name__)
    return a.preferences if a and a.preferences else None
def location(context):
    pref=owner(context)
    return pref.location if pref and pref.location else options(context).folder
def collection_ready(context):
    if not location(context):raise ValueError('Open Catalogue.json to choose the local Town-at-Work folder.')
    return library(location(context))
def list_items(kind):
    def f(self,context):
        try:return collection_ready(context)[2][kind]
        except Exception:return _zero if kind=='base' else _default_items
    return f
def select_number(v):
    return int(v) if v and v.isdigit() else 0
def add_or_warn(self,message):
    self.report({'ERROR'},str(message))
    return {'CANCELLED'}
class TW_Preferences(bpy.types.AddonPreferences):
    bl_idname=__name__
    location:StringProperty(name='Town-at-Work folder',description='Folder with Catalogue.json, directly after extraction',subtype='DIR_PATH')
    def draw(self,context):
        self.layout.prop(self,'location')
        self.layout.operator('tw.catalogue',icon='FILE_FOLDER')

class TW_Choices(bpy.types.PropertyGroup):
    folder:StringProperty(subtype='DIR_PATH',options={'SKIP_SAVE'})
    base:EnumProperty(name='Base',items=list_items('base'),default=1)
    face:EnumProperty(name='Face and skin',items=list_items('face'),default=0)
    hair:EnumProperty(name='Hair and hat',items=list_items('hair'),default=0)
    coat:EnumProperty(name='Coat',items=list_items('coat'),default=0,description='Upper garment with matching sleeve colours')
    legwear:EnumProperty(name='Lower colours',items=list_items('legwear'),default=0,description='Recolour the base trousers and shoes')
    item_a:EnumProperty(name='One palm',items=list_items('A'),default=0)
    item_b:EnumProperty(name='Both palms',items=list_items('B'),default=0)
    item_c:EnumProperty(name='Upright grip',items=list_items('C'),default=0)
    item_d:EnumProperty(name='Carry handle',items=list_items('D'),default=0)
    prop:BoolProperty(name='Include equipment',default=True)
    mix:BoolProperty(name='Change parts',default=False)
    clip:EnumProperty(name='Motion',items=[
        ('WORK','Work pose','Original pose with no animation data on the joints'),
        ('MOMENT','Working moment','Four seconds of motion for this base character'),
        ('WALK','Walk in place','32 frames per cycle. Apply your own forward travel')],default='WORK')
    frame_range:BoolProperty(name='Set scene range and 24 fps',description='Change scene frame range to the selected loop and go to frame 1',default=False)

class TW_OT_catalogue(bpy.types.Operator,ImportHelper):
    bl_idname='tw.catalogue'
    bl_label='Choose Catalogue.json'
    bl_description='Choose the local Catalogue.json at the top of the unzipped Town-at-Work folder'
    filename_ext='.json'
    filter_glob:StringProperty(default='*.json',options={'HIDDEN'})
    def execute(self,context):
        path=Path(bpy.path.abspath(self.filepath)).expanduser().resolve()
        if path.name!='Catalogue.json':return add_or_warn(self,'Choose Catalogue.json from the Town-at-Work folder.')
        try:
            folder,items,_=library(path.parent)
            pref=owner(context)
            if pref:pref.location=str(folder)
            options(context).folder=str(folder)
            options(context).base='1'
            self.report({'INFO'},'100 characters available')
            return {'FINISHED'}
        except Exception as e:return add_or_warn(self,e)

class TW_OT_clear(bpy.types.Operator):
    bl_idname='tw.clear_mix'
    bl_label='Clear changes'
    bl_description='Restore the base layers in this panel. Existing characters stay in the scene'
    def execute(self,context):
        pg=options(context)
        for key in ('face','hair','coat','legwear','item_a','item_b','item_c','item_d'):setattr(pg,key,'0')
        pg.prop=True
        return {'FINISHED'}

class TW_OT_cast(bpy.types.Operator):
    bl_idname='tw.cast'
    bl_label='Place at cursor'
    bl_description='Append a new, independently editable character from your local files'
    bl_options={'REGISTER','UNDO'}
    @classmethod
    def poll(cls,context):return context.mode=='OBJECT'
    def execute(self,context):
        try:
            folder,items,_=collection_ready(context)
            pg=options(context);number=select_number(pg.base)
            if not number:raise ValueError('Choose a base character.')
            card=items[number-1]
            choice=lambda key:select_number(getattr(pg,key)) if pg.mix else 0
            kwargs={k:choice(k) for k in ['face','hair','coat','legwear']}
            root=cast(context,folder,number,tool=choice('item_'+card['fit'].lower()),keep_tool=pg.prop if pg.mix else True,**kwargs)
        except Exception as e:return add_or_warn(self,e)
        try:
            load_performance(context,root,folder,pg.clip,pg.frame_range)
            self.report({'INFO'},'Placed '+root.name)
        except Exception as e:
            self.report({'WARNING'},'Placed in the work pose. '+str(e))
        return {'FINISHED'}
class TW_OT_pose(bpy.types.Operator):
    bl_idname='tw.pose'
    bl_label='Show controls'
    bl_description='Select the native armature and enable bones in front in Pose Mode'
    bl_options={'UNDO'}
    @classmethod
    def poll(cls,context):return context.mode in ('OBJECT','POSE') and actor(context.active_object) is not None
    def execute(self,context):
        pose_mode(context,actor(context.active_object))
        return {'FINISHED'}
class TW_OT_match(bpy.types.Operator):
    bl_idname='tw.match'
    bl_label='Match current pose'
    bl_description='Match IK targets or FK rotations on an unkeyed character'
    bl_options={'REGISTER','UNDO'}
    part:EnumProperty(name='Chain',items=[(k,k,k)for k in ('Arm','Leg','All')],default='All')
    side:EnumProperty(name='Side',items=[('.L','Left','Left'),('.R','Right','Right')],default='.L')
    ik:BoolProperty(name='To IK',default=True)
    @classmethod
    def poll(cls,context):return context.mode in ('OBJECT','POSE') and actor(context.active_object) is not None and not pose_flag(actor(context.active_object))
    def execute(self,context):
        r=actor(context.active_object)
        chains=[(self.part,self.side)] if self.part!='All' else [(leg,side)for leg in ('Leg','Arm')for side in ('.L','.R')]
        before={b.name:b.matrix_basis.copy()for b in r.pose.bones}
        settings={p+' IK'+s:r[p+' IK'+s]for p,s in chains}
        try:
            error=max(switch_pose(context,r,part,tail,1 if self.ik else 0)for part,tail in chains)
            if error>.001:raise ValueError('Cannot match this pose accurately. Bend the affected limb slightly first.')
        except Exception as ex:
            for key,value in settings.items():r[key]=value
            for key,matrix in before.items():r.pose.bones[key].matrix_basis=matrix
            update(context,r)
            return add_or_warn(self,ex)
        return {'FINISHED'}
class TW_OT_reset(bpy.types.Operator):
    bl_idname='tw.reset'
    bl_label='Reset to work pose'
    bl_description='Reset all joint transforms and all four IK switches on this unkeyed rig'
    bl_options={'UNDO'}
    @classmethod
    def poll(cls,context):return TW_OT_match.poll(context)
    def execute(self,context):
        pose_reset(context,actor(context.active_object))
        return {'FINISHED'}
class TW_OT_freeze(bpy.types.Operator):
    bl_idname='tw.freeze'
    bl_label='Freeze current pose'
    bl_description='Detach this supplied action from the selected character. Preserve its current pose and keep the action in this file'
    bl_options={'UNDO'}
    @classmethod
    def poll(cls,context):
        r=actor(context.active_object)
        return r is not None and pose_flag(r) and r.animation_data.action is not None and 'tw_number' in r.animation_data.action
    def execute(self,context):
        try:freeze_pose(context,actor(context.active_object))
        except Exception as e:return add_or_warn(self,e)
        return {'FINISHED'}


class TW_PT_Town(bpy.types.Panel):
    bl_idname='TW_PT_town'
    bl_label='Town at Work'
    bl_space_type='VIEW_3D'
    bl_region_type='UI'
    bl_category='Town'
    def draw(self,context):
        pg=options(context)
        l=self.layout
        try:
            folder,items,_=collection_ready(context)
            card=items[max(0,select_number(pg.base)-1)]
        except Exception:
            l.label(text='Choose the unzipped library.')
            l.operator('tw.catalogue',icon='FILE_FOLDER')
            return
        row=l.row(align=True)
        row.prop(pg,'base',text='')
        row.operator('tw.catalogue',text='',icon='FILE_FOLDER')
        l.label(text=card['person']+'  /  '+card['team'])
        l.label(text=card['kit'],icon='OBJECT_DATA')
        l.prop(pg,'mix',icon='MODIFIER')
        if pg.mix:
            box=l.box();column=box.column(align=True)
            column.use_property_split=True
            for k in ['face','hair','coat','legwear']:column.prop(pg,k)
            box.prop(pg,'prop')
            if pg.prop:
                box.prop(pg,'item_'+card['fit'].lower(),text='')
                box.label(text=card['grip']+'  /  Check the new fit')
            box.operator('tw.clear_mix',icon='LOOP_BACK')
        l.prop(pg,'clip',text='')
        if pg.clip!='WORK':
            l.prop(pg,'frame_range')
            if pg.clip=='WALK' and card.get('stride_m'):l.label(text='Travel %.3f m per loop'%card['stride_m'])
            if pg.clip=='MOMENT' and card.get('moment'):l.label(text=card['moment'])
        row=l.row()
        row.scale_y=1.3
        row.operator('tw.cast',icon='ADD')
        if context.mode!='OBJECT':l.label(text='Place in Object Mode.')
        r=actor(context.active_object)
        if not r:return
        l.separator()
        box=l.box()
        box.label(text=r['tw_code'],icon='ARMATURE_DATA')
        box.operator('tw.pose',icon='POSE_HLT')
        if pose_flag(r):
            if r.animation_data.action:
                box.label(text=r.animation_data.action.name,icon='ACTION')
                if r.animation_data.action.get('tw_stride_m'):
                    box.label(text='Stride %.3f m'%r.animation_data.action['tw_stride_m'])
                if TW_OT_freeze.poll(context):box.operator('tw.freeze',icon='PAUSE')
            return
        row=box.row(align=True)
        for k in [False,True]:
            op=row.operator('tw.match',text='All to '+('IK'if k else 'FK'))
            op.ik=k;op.part='All'
        for part in ('Arm','Leg'):
            for s in ('.L','.R'):
                row=box.row(align=True)
                row.label(text=part+s)
                for k in [False,True]:
                    op=row.operator('tw.match',text='IK'if k else 'FK',depress=abs(r[part+' IK'+s]-float(k))<.00001)
                    op.part=part;op.side=s;op.ik=k
        if r.get('tw_fit')=='B':box.label(text='Both arm IK on  /  Move Carry')
        box.operator('tw.reset',icon='LOOP_BACK')
classes=(TW_Preferences,TW_Choices,TW_OT_catalogue,TW_OT_clear,TW_OT_cast,TW_OT_pose,TW_OT_match,TW_OT_reset,TW_OT_freeze,TW_PT_Town)
def register():
    for c in classes:bpy.utils.register_class(c)
    bpy.types.WindowManager.tw_choices=PointerProperty(type=TW_Choices)
def unregister():
    if hasattr(bpy.types.WindowManager,'tw_choices'):del bpy.types.WindowManager.tw_choices
    for c in reversed(classes):bpy.utils.unregister_class(c)
    _cache.clear()
if __name__=='__main__':register()

