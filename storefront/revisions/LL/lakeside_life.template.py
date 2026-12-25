# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright 2026 Pajama Miniatures
# This software may be used independently of the separately licensed art assets.
# It is provided without warranty. See GPL-3.0-or-later.txt.
"""Lakeside Life / A local prop, room and street builder for Blender."""
bl_info = {
    'name': 'Lakeside Life',
    'author': 'Pajama Miniatures',
    'version': (1,0,2),
    'blender': (5,0,0),
    'location': '3D Viewport > Sidebar > Lakeside',
    'description': 'Place props and furnished rooms or build a whole town from your local library',
    'category': 'Add Mesh',
}
import bpy
from pathlib import Path
from hashlib import sha256
from bpy.props import EnumProperty, BoolProperty, StringProperty

# RECIPE ENGINE

# The last item in each pose is the collection name. Lengths are metres.
# Pose order: module, X, Y, angle in degrees, elevation, collection.
DATA = {}

TURNS=tuple((str(q),str(q*90)+' degrees',label+' front') for q,label in enumerate(BEARINGS))
MODULES=tuple((k,k.replace('-',' ')+'  /  '+DATA['labels'][item[0]],item[2]) for k,item in sorted(DATA['parts'].items()))
ROOMS=tuple((k,DATA['annex'].get(k,k.replace('-',' ')),str(len(rows))+' assembled pieces') for k,rows in DATA['rooms'].items())
SMALL=tuple((k,title,'Furnished scene at its authored origin') for k,title in DATA['scene_labels'].items())
def library(context):
    raw=context.window_manager.ll_library.strip()
    if raw:return Path(bpy.path.abspath(raw)).expanduser().resolve()
    for candidate in (bpy.data.filepath,__file__):
        if not candidate:continue
        p=Path(candidate).resolve()
        for root in list(p.parents)[:3]:
            path=root/'Library'/'Catalogue.blend'
            if path.is_file():return path
    raise ValueError('Choose Lakeside-Life / Library / Catalogue.blend in the Lakeside panel')

def prototypes(path,codes):
    if not path.is_file() or path.name!='Catalogue.blend':
        raise ValueError('Choose Catalogue.blend inside Lakeside-Life / Library')
    digest=sha256((str(path)+str(path.stat().st_mtime_ns)).encode()).hexdigest()
    groups={}
    if bpy.data.filepath and Path(bpy.data.filepath).resolve()==path:
        groups={k:bpy.data.collections.get('LL | '+k) for k in codes}
    else:
        for col in bpy.data.collections:
            if col.get('ll_library_id')==digest and col.get('ll_source') in codes:
                groups[col['ll_source']]=col
        missing=sorted(codes-set(groups))
        if missing:
            with bpy.data.libraries.load(str(path),link=False,assets_only=True) as (src,dst):
                needed=['LL | '+k for k in missing]
                absent=set(needed)-set(src.collections)
                if absent:raise ValueError('The selected catalogue is missing '+sorted(absent)[0])
                dst.collections=needed
            for code,col in zip(missing,dst.collections):
                if col is None:raise ValueError('Could not read '+code)
                col.asset_clear()
                col.use_fake_user=False
                col['ll_library_id']=digest
                col['ll_source']=code
                col.name='Template | '+code
                groups[code]=col
    cache={}
    for code,col in groups.items():
        if col is None:raise ValueError('Missing local asset '+code)
        roots=[o for o in col.objects if o.type=='EMPTY' and o.get('ll_code')==code]
        if len(roots)!=1:raise ValueError('Invalid module '+code)
        layers=[o for o in col.objects if o.type=='MESH' and o.parent==roots[0]]
        if not layers or len(layers)+1!=len(col.objects):raise ValueError('Unexpected objects in '+code)
        cache[code]=(roots[0],layers)
    return cache

def part_steps(name):
    if name not in DATA['parts']:raise ValueError('Unknown module')
    return [TownStep(name,0,0,0,0,'',name)]

def location_steps(kind,name,people=True,traffic=True,omit_west=False):
    if kind=='town':
        if omit_west and (len(parse_layout(name))!=1 or len(parse_layout(name)[0])!=1):
            raise ValueError('Joining to the west requires a single district such as LL1-R0')
        steps=compose(name,DATA['blocks'],DATA['people'],not people,traffic)
        if omit_west:
            def outside(row):
                if row.code not in STREET_SIZES:return False
                w,h=STREET_SIZES[row.code]
                a=radians(row.yaw)
                return row.x+.5*(w*cos(a)-h*sin(a))<-3.001
            trimmed=[r for r in steps if not outside(r)]
            if len(steps)-len(trimmed)!=13:raise ValueError('Could not identify the common road')
            return trimmed
        return steps
    if kind not in ('sets','rooms') or name not in DATA[kind]:raise ValueError('Unknown preset')
    return [TownStep(*r[:5],'',r[5]) for r in DATA[kind][name] if people or r[0] not in DATA['people']]

def section(row,child,light_z=0):
    layer=child.get('ll_layer')
    if (row.code in DATA['buildings'] and layer in DATA['roof_layers']) or (row.code=='Darkroom-Booth' and layer=='Roof'):
        return 'Roofs'
    if layer=='Upper floor' or (row.zone=='Lakeside-Inn' and max(row.z,light_z)>=DATA['upper']-.0001):
        return 'Upper level'
    if row.code in DATA['people']:return 'Figures'
    if row.zone in DATA['buildings'] and row.code!=row.zone:return 'Interiors'
    if row.code in DATA['buildings']:return 'Buildings'
    if row.zone in ('Ground','Traffic'):return row.zone
    return 'Details'

def insert(context,steps,title,turns=0,snap=False,copy_data=False,solo=False,lights=False):
    if context.mode!='OBJECT':raise ValueError('Switch to Object Mode')
    stock=prototypes(library(context),{r.code for r in steps})
    origin=tuple(context.scene.cursor.location)
    if snap:origin=(round(origin[0]/3)*3,round(origin[1]/3)*3,origin[2])
    group=bpy.data.collections.new('LL | '+title)
    folders={}
    anchor=None
    def folder(keys):
        if not keys or solo:return group
        if keys not in folders:
            branch=bpy.data.collections.new(' / '.join(keys))
            folder(keys[:-1]).children.link(branch)
            folders[keys]=branch
        return folders[keys]
    if not solo:
        anchor=bpy.data.objects.new('Move | '+title,None)
        anchor.empty_display_type='CIRCLE'
        anchor.empty_display_size=.62
        anchor['ll_layout']=title
        anchor['ll_placements']=len(steps)
        group.objects.link(anchor)
    for i,r in enumerate(steps):
        source,layers=stock[r.code]
        ob=source.copy()
        ob.name=r.code
        ob.parent=anchor
        ob.location=(r.x,r.y,r.z)
        ob.rotation_euler=(0.,0.,radians(r.yaw))
        ob['ll_id']=i+1
        ob['ll_zone']=r.zone
        ob['ll_plot']=r.plot
        key=(r.plot,) if r.plot else ()
        folder(key+(section(r,ob),)).objects.link(ob)
        for layer in layers:
            child=layer.copy()
            if copy_data:child.data=layer.data.copy()
            child.parent=ob
            folder(key+(section(r,child),)).objects.link(child)
        if lights:
            for x,y,z,energy in DATA['lights'].get(r.code,()):
                bulb=bpy.data.lights.new('Lakeside bulb','POINT')
                bulb.energy=energy
                bulb.color=(1,.768,.527)
                bulb.shadow_soft_size=.54
                obj=bpy.data.objects.new('Practical | '+r.code,bulb)
                obj.parent=ob
                obj.location=(x,y,z)
                obj.hide_select=True
                folder(key+(section(r,obj,z),)).objects.link(obj)
        if solo:anchor=ob
    anchor.location=origin
    anchor.rotation_euler.z=radians(turns*90)
    context.scene.collection.children.link(group)
    for ob in context.selected_objects:ob.select_set(False)
    context.view_layer.update()
    anchor.select_set(True)
    context.view_layer.objects.active=anchor
    return anchor

class LakesideObjectMode:
    @classmethod
    def poll(cls,context):return context.mode=='OBJECT'
    def place(self,context,kind,name):
        wm=context.window_manager
        try:
            if kind=='part':
                steps=part_steps(name)
                title=name
            else:
                steps=location_steps(kind,name,wm.ll_people,wm.ll_cars,wm.ll_west if kind=='town' else False)
                title=DATA['annex'].get(name,DATA['scene_labels'].get(name,name))
            turn=0 if kind=='town' else int(wm.ll_turn)
            insert(context,steps,title,turn,wm.ll_snap,kind=='part' and wm.ll_own,kind=='part',wm.ll_lights)
        except (OSError,RuntimeError,ValueError) as exc:
            self.report({'ERROR'},str(exc))
            return {'CANCELLED'}
        return {'FINISHED'}

class LL_OT_part(LakesideObjectMode,bpy.types.Operator):
    bl_idname='mesh.ll_part'
    bl_label='Find a Lakeside Life asset'
    bl_options={'REGISTER','UNDO'}
    bl_property='part'
    part:EnumProperty(name='Module',items=MODULES)
    def invoke(self,context,event):
        context.window_manager.invoke_search_popup(self)
        return {'RUNNING_MODAL'}
    def execute(self,context):return self.place(context,'part',self.part)

class LL_OT_room(LakesideObjectMode,bpy.types.Operator):
    bl_idname='mesh.ll_room'
    bl_label='Place furnished assembly'
    bl_options={'REGISTER','UNDO'}
    def execute(self,context):return self.place(context,'rooms',context.window_manager.ll_room)

class LL_OT_set(LakesideObjectMode,bpy.types.Operator):
    bl_idname='mesh.ll_scene'
    bl_label='Place scene'
    bl_options={'REGISTER','UNDO'}
    def execute(self,context):return self.place(context,'sets',context.window_manager.ll_scene)

class LL_OT_town(LakesideObjectMode,bpy.types.Operator):
    bl_idname='mesh.ll_town'
    bl_label='Build at cursor'
    bl_options={'REGISTER','UNDO'}
    def execute(self,context):return self.place(context,'town',context.window_manager.ll_code.strip().upper())

class LL_OT_code(bpy.types.Operator):
    bl_idname='wm.ll_preset'
    bl_label='Load layout code'
    code:StringProperty(name='Plan')
    def execute(self,context):
        context.window_manager.ll_code=self.code
        context.window_manager.ll_west=False
        return {'FINISHED'}

class LL_PT_base(bpy.types.Panel):
    bl_label='Lakeside Life'
    bl_idname='LL_PT_base'
    bl_space_type='VIEW_3D'
    bl_region_type='UI'
    bl_category='Lakeside'
    def draw(self,context):
        ui=self.layout
        wm=context.window_manager
        ui.prop(wm,'ll_library',text='')
        try:lib=library(context)
        except ValueError:lib=None
        ui.label(text='Catalogue ready' if lib and lib.is_file() else 'Pick Library / Catalogue.blend',icon='FILE_BLEND')
        ui.prop(wm,'ll_snap')
        ui.prop(wm,'ll_lights')
        ui.prop(wm,'ll_people')
        ui.prop(wm,'ll_turn',text='Turn')
        if context.mode!='OBJECT':ui.label(text='Switch to Object Mode',icon='INFO')
        shelf=ui.box()
        shelf.prop(wm,'ll_own')
        shelf.operator('mesh.ll_part',text='Search 400 modules',icon='VIEWZOOM')
        rooms=ui.box()
        rooms.prop(wm,'ll_room',text='')
        rooms.operator('mesh.ll_room')
        sets=ui.box()
        sets.prop(wm,'ll_scene',text='')
        sets.operator('mesh.ll_scene')

class LL_PT_town(bpy.types.Panel):
    bl_label='Town planner'
    bl_idname='LL_PT_town'
    bl_space_type='VIEW_3D'
    bl_region_type='UI'
    bl_category='Lakeside'
    def draw(self,context):
        box=self.layout
        wm=context.window_manager
        box.label(text='Paste a plan from START.html')
        box.prop(wm,'ll_code',text='')
        row=box.row(align=True)
        for name,code in (('One','LL1-R0'),('Four',SECOND),('Nine',PRIMARY)):
            row.operator('wm.ll_preset',text=name).code=code
        box.prop(wm,'ll_cars')
        box.prop(wm,'ll_west')
        try:
            grid=parse_layout(wm.ll_code)
            if wm.ll_west and len(grid)*len(grid[0])!=1:raise ValueError('Join one district at a time')
            span=str(39*len(grid[0])+6)+' x '+str(39*len(grid)+6)+' m'
            box.label(text='Open west edge' if wm.ll_west else span)
        except ValueError as e:
            box.label(text=str(e),icon='ERROR')
            return
        box.operator('mesh.ll_town',icon='ADD')
        box.label(text='Each pair sets its own turn.')
        box.label(text='Rows run south to north.')

CLASSES=(LL_OT_part,LL_OT_room,LL_OT_set,LL_OT_town,LL_OT_code,LL_PT_base,LL_PT_town)
FIELDS={
    'll_library': lambda: StringProperty(name='Lakeside Life library',description='Locate Library / Catalogue.blend',subtype='FILE_PATH'),
    'll_code': lambda: StringProperty(name='Town code',maxlen=28,default='LL1-R0'),
    'll_snap': lambda: BoolProperty(name='Snap X and Y to 3 m',default=False,description='Keep the original cursor height'),
    'll_people': lambda: BoolProperty(name='Include figures',default=True,description='Applies to assemblies, scenes and districts'),
    'll_lights': lambda: BoolProperty(name='Add interior lights',default=False),
    'll_cars': lambda: BoolProperty(name='Road traffic',default=True,description='Parked vehicles on the lots stay in place'),
    'll_west': lambda: BoolProperty(name='Share road to west',default=False,description='Single district only. Place 39 m east of a neighbour'),
    'll_own': lambda: BoolProperty(name='Independent mesh copy',default=False,description='Applies to a single searched part, not its materials'),
    'll_turn': lambda: EnumProperty(name='Quarter turn',items=TURNS,default='0'),
    'll_room': lambda: EnumProperty(name='Furnished building or pavilion',items=ROOMS,default='Lakeside-Inn'),
    'll_scene': lambda: EnumProperty(name='Scene',items=SMALL,default='R'),
}
def register():
    for key,create_field in FIELDS.items():setattr(bpy.types.WindowManager,key,create_field())
    for cls in CLASSES:bpy.utils.register_class(cls)
def unregister():
    for cls in reversed(CLASSES):bpy.utils.unregister_class(cls)
    for key in FIELDS:delattr(bpy.types.WindowManager,key)
if __name__=='__main__':register()
