# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright 2026 Pajama Miniatures
# This software may be used independently of the separately licensed art assets.
# It is provided without warranty. See GPL-3.0-or-later.txt.
"""Room to Talk / A local prop, room and practice builder for Blender."""
bl_info = {
    'name': 'Room to Talk',
    'author': 'Pajama Miniatures',
    'version': (1,0,1),
    'blender': (5,0,0),
    'location': '3D Viewport > Sidebar > Room to Talk',
    'description': 'Place props and furnished rooms or assemble a practice from your local catalogue',
    'category': 'Add Mesh',
}
import bpy
from pathlib import Path
from hashlib import sha256
from bpy.props import EnumProperty, BoolProperty, StringProperty

import csv
from collections import namedtuple
from math import radians,isfinite
# A step uses local X, Y, yaw in degrees and height above the finished floor.
DATA={}
Step=namedtuple('Step','code x y yaw z plot zone details',defaults=(True,))
TURNS=tuple((str(i),str(i*90)+' degrees','Around the 3D cursor') for i in range(4))
MODULES=tuple((k,k.replace('-',' ')+' / '+DATA['labels'][item[0]],item[1]) for k,item in sorted(DATA['parts'].items()))
PRESETS=tuple((k,DATA['labels'][k] if k!='Kit' else 'Open day courtyard','Insert at cursor') for k in DATA['programmes'])
ENVELOPES=(('as_is','As supplied','Keep the complete geometry of each file'),
           ('cut','Cutaway','Leave two walls and the room interior'),
           ('off','Roof off','Remove the roof'),
           ('whole','Whole','Use complete exteriors'),
           ('lift','Lift roof','Raise the roof by 1.60 metres'))
DETAILS={'Call graphic','Board sketch','Shelf contents','Cart supplies','Painting','Tiny rooms'}

def library(context):
    raw=context.window_manager.rt_library.strip()
    if raw:return Path(bpy.path.abspath(raw)).expanduser().resolve()
    for candidate in (bpy.data.filepath,__file__):
        if not candidate:continue
        p=Path(candidate).resolve()
        for root in list(p.parents)[:3]:
            path=root/'Library'/'Catalogue.blend'
            if path.is_file():return path
    raise ValueError('Choose Room-to-Talk / Library / Catalogue.blend in the Room to Talk panel')

def prototypes(path,codes):
    if not path.is_file() or path.name!='Catalogue.blend':
        raise ValueError('Choose Catalogue.blend inside Room-to-Talk / Library')
    digest=sha256((str(path)+str(path.stat().st_mtime_ns)).encode()).hexdigest()
    groups={}
    if bpy.data.filepath and Path(bpy.data.filepath).resolve()==path:
        groups={k:bpy.data.collections.get('RT | '+k) for k in codes}
    else:
        for col in bpy.data.collections:
            if col.get('rt_library_id')==digest and col.get('rt_source') in codes:
                groups[col['rt_source']]=col
        missing=sorted(codes-set(groups))
        if missing:
            with bpy.data.libraries.load(str(path),link=False,assets_only=True) as (src,dst):
                needed=['RT | '+k for k in missing]
                absent=set(needed)-set(src.collections)
                if absent:raise ValueError('The selected catalogue is missing '+sorted(absent)[0])
                dst.collections=needed
            for code,col in zip(missing,dst.collections):
                if col is None:raise ValueError('Could not read '+code)
                col.asset_clear()
                col.use_fake_user=False
                col['rt_library_id']=digest
                col['rt_source']=code
                col.name='Template | '+code
                groups[code]=col
    cache={}
    for code,col in groups.items():
        if col is None:raise ValueError('Missing local asset '+code)
        roots=[o for o in col.objects if o.type=='EMPTY' and o.get('rt_code')==code]
        if len(roots)!=1:raise ValueError('Invalid module '+code)
        layers=[o for o in col.objects if o.type=='MESH' and o.parent==roots[0]]
        if not layers or len(layers)+1!=len(col.objects):raise ValueError('Unexpected objects in '+code)
        cache[code]=(roots[0],layers)
    return cache

def presets(name,settings):
    if name not in DATA['programmes']:raise ValueError('Choose a room or a practice')
    p=DATA['programmes'][name]
    cut=settings.rt_cover
    if cut=='as_is':cut=p['default']
    steps=[]
    for s in p['rows']:
        r=Step(*s)
        k=DATA['parts'][r.code][1]
        if not settings.rt_people and k=='People':continue
        if not settings.rt_furniture and r.plot and k not in ('Shell','Wing','Door','Front','Roof') and r.code not in ('Window-Box','Sun-Louvres'):continue
        if k=='Door' and not settings.rt_doors:continue
        if cut=='cut' and (k in ('Roof','Front','Door','Wing','Portal','Cladding') or r.code in ('Window-Box','Sun-Louvres')):continue
        if k=='Roof' and cut=='off':continue
        if k=='Roof' and cut=='lift':r=r._replace(z=r.z+1.60)
        steps.append(r)
    if not steps:raise ValueError('Empty selection')
    return steps

def read_layout(filename):
    if not filename:raise ValueError('Select a CSV from Studio or a placement table')
    file=Path(bpy.path.abspath(filename)).expanduser()
    if not file.is_file() or file.suffix.lower()!='.csv' or file.stat().st_size>2_000_000:
        raise ValueError('Use a local placement CSV under 2 MB')
    required=['ID','Module','Blender X (m)','Blender Y (m)','Blender Z (m)','Yaw (deg)']
    with file.open('r',newline='',encoding='utf-8-sig') as fp:
        rows=csv.DictReader(fp)
        if not set(required).issubset(set(rows.fieldnames or [])):raise ValueError('Use a placement CSV, not Index.csv')
        steps=[]
        for i,r in enumerate(rows,1):
            k=r.get('Module')
            if i>2500:raise ValueError('Too many rows in this CSV')
            if k not in DATA['parts']:raise ValueError('Unknown part on row '+str(i+1))
            if any(not r.get(x) for x in required):raise ValueError('Missing entry on row '+str(i+1))
            x,y,z,a=[float(r[t]) for t in required[2:]]
            if not all(isfinite(v) and abs(v)<100000 for v in (x,y,z,a)):raise ValueError('Invalid coordinate')
            if r.get('Extra details','yes') not in ('yes','no'):raise ValueError('Invalid detail column')
            plot=int(r.get('Room index','0'))
            if not 0<=plot<=999:raise ValueError('Invalid room number')
            label='Room %02d'%plot if plot else ''
            steps.append(Step(k,x,y,a,z,label,DATA['parts'][k][1],r.get('Extra details','yes')=='yes'))
    if not steps:raise ValueError('The placement table is empty')
    return steps

def section(row,child):
    category=DATA['parts'][row.code][1]
    if category=='Roof':return '90 | Roofs'
    if category in ('Front','Door','Wing'):return '80 | Enclosures'
    if category=='People':return '20 | People'
    if category=='Shell':return '01 | Room box'
    return '10 | '+category

def insert(context,steps,title,turns=0,snap=False,copy_data=False,solo=False,lights=False):
    if context.mode!='OBJECT':raise ValueError('Switch to Object Mode')
    stock=prototypes(library(context),{r.code for r in steps})
    origin=tuple(context.scene.cursor.location)
    if snap:origin=(round(origin[0]/3)*3,round(origin[1]/3)*3,origin[2])
    group=bpy.data.collections.new('RT | '+title)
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
        anchor['rt_layout']=title
        anchor['rt_placements']=len(steps)
        group.objects.link(anchor)
    for i,r in enumerate(steps):
        source,layers=stock[r.code]
        ob=source.copy()
        ob.name=r.code
        ob.parent=anchor
        ob.location=(r.x,r.y,r.z)
        ob.rotation_euler=(0.,0.,radians(r.yaw))
        ob['rt_id']=i+1
        ob['rt_zone']=r.zone
        ob['rt_plot']=r.plot
        key=(r.plot,) if r.plot else ()
        folder(key+(section(r,ob),)).objects.link(ob)
        for layer in layers:
            if not r.details and layer.get('rt_layer') in DETAILS:continue
            child=layer.copy()
            if copy_data:child.data=layer.data.copy()
            child.parent=ob
            folder(key+(section(r,child),)).objects.link(child)
        if lights:
            for x,y,z,energy in DATA['lights'].get(r.code,()):
                bulb=bpy.data.lights.new('Room to Talk bulb','POINT')
                bulb.energy=energy
                bulb.color=(1,.768,.527)
                bulb.shadow_soft_size=.54
                obj=bpy.data.objects.new('Practical | '+r.code,bulb)
                obj.parent=ob
                obj.location=(x,y,z)
                obj.hide_select=True
                folder(key+(section(r,obj),)).objects.link(obj)
        if solo:anchor=ob
    anchor.location=origin
    anchor.rotation_euler.z=radians(turns*90)
    context.scene.collection.children.link(group)
    for ob in context.selected_objects:ob.select_set(False)
    context.view_layer.update()
    anchor.select_set(True)
    context.view_layer.objects.active=anchor
    return anchor

class RTObjectMode:
    @classmethod
    def poll(cls,context):return context.mode=='OBJECT'
    def place(self,context,kind,name):
        wm=context.window_manager
        try:
            if kind=='part':
                if name not in DATA['parts']:raise ValueError('Choose a part')
                steps=[Step(name,0,0,0,0,'',DATA['parts'][name][1])]
                title=name
            elif kind=='csv':
                steps=read_layout(name)
                title='Studio layout'
            else:
                steps=presets(name,wm)
                title=DATA['labels'][name]
            insert(context,steps,title,int(wm.rt_turn),wm.rt_snap,wm.rt_own,kind=='part',wm.rt_lights)
        except (OSError,RuntimeError,ValueError,TypeError,csv.Error) as exc:
            self.report({'ERROR'},str(exc))
            return {'CANCELLED'}
        return {'FINISHED'}

class RT_OT_part(RTObjectMode,bpy.types.Operator):
    bl_idname='mesh.rt_part'
    bl_label='Find a Room to Talk part'
    bl_options={'REGISTER','UNDO'}
    bl_property='part'
    part:EnumProperty(name='Module',items=MODULES)
    def invoke(self,context,event):
        context.window_manager.invoke_search_popup(self)
        return {'RUNNING_MODAL'}
    def execute(self,context):return self.place(context,'part',self.part)
class RT_OT_build(RTObjectMode,bpy.types.Operator):
    bl_idname='mesh.rt_build'
    bl_label='Insert preset at cursor'
    bl_options={'REGISTER','UNDO'}
    def execute(self,context):return self.place(context,'build',context.window_manager.rt_preset)
class RT_OT_csv(RTObjectMode,bpy.types.Operator):
    bl_idname='mesh.rt_csv'
    bl_label='Insert CSV at cursor'
    bl_options={'REGISTER','UNDO'}
    def execute(self,context):return self.place(context,'csv',context.window_manager.rt_csv)
class RT_PT_place(bpy.types.Panel):
    bl_label='Room to Talk'
    bl_idname='RT_PT_place'
    bl_space_type='VIEW_3D'
    bl_region_type='UI'
    bl_category='Room to Talk'
    def draw(self,context):
        ui=self.layout;wm=context.window_manager
        ui.prop(wm,'rt_library',text='')
        try:lib=library(context)
        except (ValueError,OSError):lib=None
        ui.label(text='Catalogue ready' if lib and lib.is_file() else 'Pick Library / Catalogue.blend',icon='FILE_BLEND')
        if context.mode!='OBJECT':ui.label(text='Switch to Object Mode',icon='INFO')
        for key in ('rt_snap','rt_lights','rt_own'):ui.prop(wm,key)
        ui.prop(wm,'rt_turn',text='Turn')
        ui.operator('mesh.rt_part',text='Search 400 parts',icon='VIEWZOOM')
        a=ui.box()
        a.prop(wm,'rt_preset',text='')
        if wm.rt_preset!='Kit':
            a.prop(wm,'rt_cover',text='')
            a.prop(wm,'rt_furniture')
            a.prop(wm,'rt_doors')
        a.prop(wm,'rt_people')
        a.operator('mesh.rt_build',icon='ADD')
        csv_panel=ui.box()
        csv_panel.label(text='Placement table',icon='FILE_TEXT')
        csv_panel.prop(wm,'rt_csv',text='')
        csv_panel.operator('mesh.rt_csv')
        csv_panel.label(text='Uses the rows as saved.')

CLASSES=(RT_OT_part,RT_OT_build,RT_OT_csv,RT_PT_place)
FIELDS={
    'rt_library':lambda:StringProperty(name='Catalogue',description='Locate Room-to-Talk / Library / Catalogue.blend',subtype='FILE_PATH'),
    'rt_csv':lambda:StringProperty(name='Studio or scene CSV',description='Optional placement table from Studio or a ready-made scene',subtype='FILE_PATH'),
    'rt_snap':lambda:BoolProperty(name='Snap X and Y to 3 m',default=False,description='Preserve the current cursor height'),
    'rt_own':lambda:BoolProperty(name='Independent meshes',default=False,description='Give each placement its own mesh. Materials are still shared'),
    'rt_people':lambda:BoolProperty(name='People',default=True),
    'rt_furniture':lambda:BoolProperty(name='Room furniture',default=True,description='Removing room furniture also removes room occupants'),
    'rt_doors':lambda:BoolProperty(name='Close room doors',default=False,description='Used only when front walls are in place'),
    'rt_lights':lambda:BoolProperty(name='Local lamp lights',default=False),
    'rt_preset':lambda:EnumProperty(name='Preset',items=PRESETS,default='Individual'),
    'rt_cover':lambda:EnumProperty(name='Enclosure',items=ENVELOPES,default='as_is'),
    'rt_turn':lambda:EnumProperty(name='Turn',items=TURNS,default='0'),
}
def register():
    for key,create_field in FIELDS.items():setattr(bpy.types.WindowManager,key,create_field())
    for cls in CLASSES:bpy.utils.register_class(cls)
def unregister():
    for cls in reversed(CLASSES):bpy.utils.unregister_class(cls)
    for key in FIELDS:delattr(bpy.types.WindowManager,key)
if __name__=='__main__':register()

