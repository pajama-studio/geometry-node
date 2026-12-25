# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright 2026 Pajama Miniatures
"""Town at Work • create a local, editable pair from two existing motion collections."""
bl_info={
    'name':'Town at Work | Duet director',
    'author':'Pajama Miniatures',
    'version':(1,0,0),
    'blender':(5,0,0),
    'location':'3D Viewport > Sidebar > Town > Duet director',
    'description':'Stage two independently editable control rigs with a cue from the offline rehearsal room',
    'category':'Animation'
}
from pathlib import Path
from math import radians
from hashlib import sha256
import re
import bpy
from bpy.props import BoolProperty,EnumProperty,IntProperty,StringProperty,PointerProperty
from bpy_extras.io_utils import ImportHelper
from mathutils import Matrix

# Identifiers, numerical spacing data and SHA-256 file checks for the 1.0.0 source library.
# The two characters and animation data come from the artist's local files.
CATALOGUE=__DIGEST__
MOTION=__MOTIONS__
ROLES=__ROLES__
PRESETS=__PRESETS__
MENU=[(str(n),'%03d  %s   ·   %s'%(n,r[1],r[2]),r[3],n) for n,r in enumerate(ROLES,1)]
IDEAS=[(str(i),'%02d  %s'%(i,p[0]),p[2],i)for i,p in enumerate(PRESETS,1)]
DIRECTIONS=[('0','Forward','Both face the same way'),('24','24 degrees','Each turns 24 degrees toward the centre'),('48','48 degrees','Each turns 48 degrees toward the centre')]

def cue(a,b,delay,angle,extra):
    if type(a)is not int or type(b)is not int or not 1<=a<=100 or not 1<=b<=100 or a==b:
        raise ValueError('Choose two different performers from 1 to 100.')
    if type(delay)is not int or abs(delay)>36:raise ValueError('Choose an offset from -36 to +36 frames.')
    if angle not in (0,24,48) or type(angle)is not int:raise ValueError('Choose a turn of 0, 24 or 48 degrees.')
    if type(extra)is not int or not 0<=extra<=80:raise ValueError('Add between 0 and 80 cm.')
    return '%03d/%03d/%s/%d/%d'%(a,b,('+'if delay>0 else '')+str(delay),angle,extra)

def parse(text):
    tokens=re.fullmatch(r'\s*(\d{1,3})/(\d{1,3})/([+-]?\d{1,2})/(\d{1,2})/(\d{1,2})\s*',text,flags=re.ASCII)
    if not tokens:raise ValueError('Use a cue code such as 013/045/+32/24/0.')
    result=tuple(map(int,tokens.groups()))
    cue(*result)
    return result

def spacing(values):
    cue(*values)
    a,b,delay,angle,extra=values
    k=angle//24
    gap=ROLES[a-1][5][k]-ROLES[b-1][6][k]
    return ((max(960,gap+120)+9)//10+extra)*10

def checkfile(path,digest,kind):
    if not path.is_file()or sha256(path.read_bytes()).hexdigest()!=digest:
        raise ValueError('Missing or modified '+kind+'. Choose an extracted Town at Work 1.0.0 library.')

def sources(folder,a,b):
    checkfile(folder/'Catalogue.json',CATALOGUE,'Catalogue.json')
    output=[]
    for n in (a,b):
        rel,digest=MOTION[(n-1)//10]
        target=(folder/rel).resolve()
        if target.parent!=folder/'Motions':raise ValueError('Restore the original Motions directory.')
        checkfile(target,digest,rel)
        output.append(target)
    return output

def automatic():
    if bpy.data.filepath:
        for parent in list(Path(bpy.data.filepath).resolve().parents)[:4]:
            for directory in (parent,parent/'Town-at-Work'):
                f=directory/'Catalogue.json'
                if f.is_file()and f.stat().st_size<2000000 and sha256(f.read_bytes()).hexdigest()==CATALOGUE:return str(f)
    return ''

def settings(context):return context.window_manager.pj_duet
def read_choices(pg):return int(pg.actor_a),int(pg.actor_b),pg.delay,int(pg.facing),pg.space
def set_choices(pg,values):
    code=cue(*values)
    a,b,d,h,x=values
    pg.actor_a=str(a);pg.actor_b=str(b);pg.delay=d;pg.facing=str(h);pg.space=x
    pg.code=code

def retime(arm,offset):
    """Translate sparse control keys and both Bezier handles. Repeat a single cycle."""
    act=arm.animation_data.action
    if not act or len(act.slots)!=1:raise ValueError('The selected motion has no editable track.')
    curves=act.layers[0].strips[0].channelbags[0].fcurves
    for fc in curves:
        if tuple(fc.range())!=(1.,97.)or len(fc.modifiers):raise ValueError('Unexpected source action range.')
        keys=fc.keyframe_points
        saved=[(k.co.copy(),k.handle_left.copy(),k.handle_right.copy())for k in keys]
        for k,(p,l,r)in zip(keys,saved):
            k.handle_left_type='FREE';k.handle_right_type='FREE'
            k.co=(p.x+offset,p.y);k.handle_left=(l.x+offset,l.y);k.handle_right=(r.x+offset,r.y)
        mod=fc.modifiers.new(type='CYCLES')
        mod.mode_before='REPEAT';mod.mode_after='REPEAT'
        fc.update()

def idblocks():
    for group in (bpy.data.collections,bpy.data.objects,bpy.data.actions,bpy.data.armatures,bpy.data.meshes,bpy.data.materials):
        yield from group

def localize(existing):
    # Make independent copies of imported data blocks with append-history paths.
    # Do not touch earlier objects, even when a performer already occurs in this scene.
    removed=[]
    for group in (bpy.data.materials,bpy.data.meshes,bpy.data.armatures,bpy.data.collections):
        for block in list(group):
            if block.session_uid in existing or not block.library_weak_reference:continue
            label=block.name
            duplicate=block.copy();block.name='Imported source';duplicate.name=label
            block.user_remap(duplicate);removed.append(block)
    if removed:bpy.data.batch_remove(ids=removed)

def build(context,directory,values,first=1,set_range=False,markers=False):
    """Append into one new collection at the cursor. Retain the original controls and scale."""
    if context.mode!='OBJECT':raise ValueError('Switch to Object Mode to stage a pair.')
    if not isinstance(first,int)or not 0<=first<=10000:raise ValueError('Choose a start frame from 0 to 10000.')
    text=cue(*values)
    a,b,delay,angle,_=values
    paths=sources(Path(directory).resolve(),a,b)
    mm=spacing(values)
    scene=context.scene;layer=context.view_layer
    old_ids={i.session_uid for i in idblocks()}
    previous=tuple(context.selected_objects);active=layer.objects.active
    timing=(scene.frame_start,scene.frame_end,scene.frame_current,scene.frame_subframe,scene.render.fps,scene.render.fps_base)
    made=[]
    try:
        label='Duet %03d + %03d'%(a,b)
        parent=bpy.data.collections.new(label)
        root=bpy.data.objects.new(label+' | Move both',None);parent.objects.link(root)
        root.empty_display_type='CIRCLE';root.empty_display_size=.215
        root.location=scene.cursor.location.copy()
        root['Cue code']=text;root['Distance in mm']=mm
        root['Loop start']=first;root['Loop frames']=96
        root['Direction']='Move this object to place both actors. The two armatures retain separate control actions.'
        arms=[]
        for side,n in enumerate((a,b)):
            code=ROLES[n-1][0]
            with bpy.data.libraries.load(str(paths[side]),link=False)as (source,result):
                if code not in source.collections:raise ValueError('The source is missing '+code+'.')
                result.collections=[code]
            group=result.collections[0]
            if group is None or group.session_uid in old_ids:raise ValueError('No independent collection was created.')
            parent.children.link(group)
            arm,=[o for o in group.objects if o.type=='ARMATURE']
            if arm.session_uid in old_ids or arm.get('tw_number')!=n or len(arm.pose.bones)!=68 or len(arm.children)!=10:
                raise ValueError('An imported rig did not match the source.')
            if arm.animation_data.action.session_uid in old_ids:raise ValueError('The new pair needs independent actions.')
            if group.asset_data:group.asset_clear()
            arm.parent=root;arm.matrix_parent_inverse=Matrix.Identity(4)
            arm.location=((1 if side else -1)*mm/2000,0,0)
            arm.rotation_euler.z=radians(-angle if side else angle)
            retime(arm,first-1+(delay if side else 0))
            arm['Duet partner']='B' if side else 'A'
            arm['Cue delay frames']=delay if side else 0
            arm['Cue code']=text
            arms.append(arm)
        localize(old_ids)
        scene.collection.children.link(parent)
        layer.update()
        for r in arms:
            if not all(d.driver.is_valid for d in r.animation_data.drivers):raise ValueError('A control driver is inactive.')
        if set_range:
            last=first+95
            if first>scene.frame_end:scene.frame_end=last
            scene.frame_start=first;scene.frame_end=last
            scene.render.fps=24;scene.render.fps_base=1
            scene.frame_set(first)
        if markers:
            for side,n in enumerate((a,b)):
                info=ROLES[n-1]
                frame=first+(info[4]-1+(delay if side else 0))%96
                marker=scene.timeline_markers.new(('B 'if side else 'A ')+'%03d | '%n+info[3],frame=frame)
                made.append(marker)
        for obj in previous:obj.select_set(False,view_layer=layer)
        root.select_set(True,view_layer=layer);layer.objects.active=root
        layer.update()
        return root,arms,parent
    except Exception:
        for mark in made:scene.timeline_markers.remove(mark)
        fresh=[i for i in idblocks()if i.session_uid not in old_ids]
        if fresh:bpy.data.batch_remove(ids=fresh)
        if set_range:
            start,end,frame,sub,fps,fps_base=timing
            if start>scene.frame_end:scene.frame_end=end
            scene.frame_start=start;scene.frame_end=end;scene.render.fps=fps;scene.render.fps_base=fps_base
            scene.frame_set(frame,subframe=sub)
        layer.update()
        for obj in previous:obj.select_set(True,view_layer=layer)
        layer.objects.active=active
        raise

class PJDUET_PG_Settings(bpy.types.PropertyGroup):
    source:StringProperty(name='Catalogue.json',subtype='FILE_PATH',options={'SKIP_SAVE'})
    code:StringProperty(name='Cue code',default='013/045/+32/24/0',description='Paste a cue from the Duets page, then use Apply')
    preset:EnumProperty(name='Scene idea',items=IDEAS,default='1')
    actor_a:EnumProperty(name='Performer A',items=MENU,default='13')
    actor_b:EnumProperty(name='Performer B',items=MENU,default='45')
    delay:IntProperty(name='B offset',min=-36,max=36,default=32,description='A positive offset starts B later')
    facing:EnumProperty(name='Inward turn',items=DIRECTIONS,default='24')
    space:IntProperty(name='Extra cm',min=0,max=80,default=0)
    first:IntProperty(name='Start frame',min=0,max=10000,default=1)
    timing:BoolProperty(name='Set range and 24 fps',default=False,description='Set the scene to the selected 96 frames at 24 fps')
    markers:BoolProperty(name='Add cue markers',default=False,description='Add the A and B marks to the timeline')

class PJDUET_OT_Source(bpy.types.Operator,ImportHelper):
    bl_idname='pjduet.choose';bl_label='Choose Catalogue.json'
    bl_description='Choose the original Catalogue.json inside Town-at-Work'
    filename_ext='.json'
    filter_glob:StringProperty(default='*.json',options={'HIDDEN'})
    def execute(self,context):
        try:
            p=Path(bpy.path.abspath(self.filepath)).expanduser().resolve()
            if p.name!='Catalogue.json':raise ValueError('Choose Catalogue.json.')
            checkfile(p,CATALOGUE,'catalogue')
            settings(context).source=str(p)
            return {'FINISHED'}
        except (ValueError,OSError)as exc:
            self.report({'ERROR'},str(exc));return {'CANCELLED'}

class PJDUET_OT_Set(bpy.types.Operator):
    bl_idname='pjduet.set';bl_label='Set duet'
    task:EnumProperty(items=[('READ','Apply code','Use the pasted timing and actors'),('IDEA','Use scene','Apply this preset'),('SWAP','Swap places','Exchange performers and reverse the offset'),('WRITE','Get code','Put the current settings in the cue box')])
    def execute(self,context):
        pg=settings(context)
        try:
            if self.task=='READ':values=parse(pg.code)
            elif self.task=='IDEA':values=parse(PRESETS[int(pg.preset)-1][1])
            elif self.task=='SWAP':
                a,b,d,h,g=read_choices(pg);values=(b,a,-d,h,g)
            else:values=read_choices(pg)
            set_choices(pg,values)
            return {'FINISHED'}
        except ValueError as exc:self.report({'ERROR'},str(exc));return {'CANCELLED'}

class PJDUET_OT_Stage(bpy.types.Operator):
    bl_idname='pjduet.stage';bl_label='Stage at 3D cursor'
    bl_description='Create a new, independent pair with the selected control actions'
    bl_options={'UNDO'}
    @classmethod
    def poll(cls,context):return context.mode=='OBJECT'
    def execute(self,context):
        pg=settings(context)
        try:
            file=pg.source or automatic()
            if not file:raise ValueError('Choose the original Catalogue.json in Town-at-Work first.')
            selected=Path(bpy.path.abspath(file)).expanduser().resolve()
            if selected.name!='Catalogue.json':raise ValueError('Choose the original Catalogue.json.')
            values=read_choices(pg)
            root,arms,parent=build(context,selected.parent,values,pg.first,pg.timing,pg.markers)
            pg.source=str(selected);pg.code=cue(*values)
            self.report({'INFO'},'Placed '+parent.name)
            return {'FINISHED'}
        except Exception as exc:self.report({'ERROR'},str(exc));return {'CANCELLED'}

class PJDUET_PT_Director(bpy.types.Panel):
    bl_idname='PJDUET_PT_director'
    bl_label='Duet director'
    bl_space_type='VIEW_3D'
    bl_region_type='UI'
    bl_category='Town'
    def draw(self,context):
        ui=self.layout;pg=settings(context)
        line=ui.row(align=True);line.operator('pjduet.choose',text='Choose Catalogue.json',icon='FILE_FOLDER')
        if pg.source:ui.label(text=Path(pg.source).parent.name,icon='CHECKMARK')
        row=ui.row(align=True);row.prop(pg,'preset',text='');row.operator('pjduet.set',text='Use scene').task='IDEA'
        box=ui.box()
        row=box.row(align=True);row.prop(pg,'code',text='');row.operator('pjduet.set',text='Apply').task='READ'
        row=box.row(align=True);row.operator('pjduet.set',text='Get code').task='WRITE';row.operator('pjduet.set',text='Swap').task='SWAP'
        ui.prop(pg,'actor_a',text='A');ui.prop(pg,'actor_b',text='B')
        ui.prop(pg,'delay');ui.prop(pg,'facing');ui.prop(pg,'space')
        row=ui.row()
        try:row.label(text='Root spacing  %.2f m'%(spacing(read_choices(pg))/1000))
        except ValueError:row.label(text='Choose two different people',icon='ERROR')
        ui.prop(pg,'first');ui.prop(pg,'timing');ui.prop(pg,'markers')
        if not pg.timing and abs(context.scene.render.fps/context.scene.render.fps_base-24)>.001:
            ui.label(text='Use 24 fps for four seconds.',icon='INFO')
        row=ui.row();row.scale_y=1.32;row.enabled=pg.actor_a!=pg.actor_b
        row.operator('pjduet.stage',icon='ADD')
        ui.label(text='Select the new circle to move both.')
        if context.mode!='OBJECT':ui.label(text='Place in Object Mode.')

classes=(PJDUET_PG_Settings,PJDUET_OT_Source,PJDUET_OT_Set,PJDUET_OT_Stage,PJDUET_PT_Director)
def register():
    for cls in classes:bpy.utils.register_class(cls)
    bpy.types.WindowManager.pj_duet=PointerProperty(type=PJDUET_PG_Settings)
def unregister():
    del bpy.types.WindowManager.pj_duet
    for cls in reversed(classes):bpy.utils.unregister_class(cls)
if __name__=='__main__':register()

