"""Try the grip instructions on the files extracted from the buyer ZIP."""
import sys,os,json
from pathlib import Path
import bpy,bmesh
base=Path(os.environ['MD_OUT'])
work=Path(os.environ['MD_WORK'])
kit=work/'extracted'/'Market-Day'
ctx=bpy.context
groups=('Forearm','Palm','Thumb','Index','Middle','Ring','Little','Nails')
records={}
for scene in ('First-Sale','Modules'):
    filename=kit/'Scenes'/(scene+'.blend')
    bpy.ops.wm.open_mainfile(filepath=str(filename),load_ui=False,use_scripts=False)
    objects=[o for o in ctx.scene.objects if o.get('md_layer') in ('Left hand','Right hand')]
    assert len(objects)==(4 if scene=='First-Sale' else 16)
    for o in objects:
        bpy.ops.object.select_all(action='DESELECT')
        ctx.view_layer.objects.active=o
        o.select_set(True)
        expected={key:set() for key in groups}
        for v in o.data.vertices:
            for g in v.groups:
                expected[o.vertex_groups[g.group].name].add(v.index)
        assert set(o.vertex_groups.keys())==set(groups)
        bpy.ops.object.mode_set(mode='EDIT')
        bpy.ops.mesh.select_mode(type='VERT')
        measured={}
        for key in groups:
            bpy.ops.mesh.select_all(action='DESELECT')
            assert bpy.ops.object.vertex_group_set_active(group=key)=={'FINISHED'}
            assert bpy.ops.object.vertex_group_select()=={'FINISHED'}
            bm=bmesh.from_edit_mesh(o.data)
            selected={v.index for v in bm.verts if v.select}
            assert selected==expected[key] and len(selected)>25,(scene,o.name,key,len(selected),len(expected[key]))
            measured[key]=len(selected)
        bpy.ops.object.mode_set(mode='OBJECT')
        records[scene+' / '+o.name]=measured
    print(scene,len(objects),'hands selected in Edit Mode',flush=True)
assert len(records)==20
report=dict(files=['First-Sale.blend','Modules.blend'],input='Extracted buyer ZIP',
            selections=sum(len(r) for r in records.values()),vertex_counts=records,failed_selections=0,
            note='The eight figures are present in Modules. The two trading figures were tested again in First Sale. No edit was saved.')
(base/'Verification'/'Grip-selection.json').write_text(json.dumps(report,indent=2))
print('Verified',report['selections'],'group selections')

from mathutils.kdtree import KDTree
def coords(model):
    return [model.matrix_world@v.co for v in model.data.vertices]
def maximum_distance(a,b):
    index=KDTree(len(b))
    for i,point in enumerate(b):index.insert(point,i)
    index.balance()
    return max(index.find(point)[2] for point in a)
bpy.ops.wm.read_factory_settings(use_empty=True)
codes=['Ada-Greengrocer','Theo-Cook','Viola-Florist','Tom-Porter','Rosa-Apiarist','Eli-Fishmonger','Mara-Barista','Noor-Potter']
with bpy.data.libraries.load(str(kit/'Scenes'/'Modules.blend'),link=False,assets_only=True) as (s,d):
    d.collections=['MD | '+code for code in codes]
for group in d.collections:ctx.scene.collection.children.link(group)
ctx.view_layer.update()
layers={'Right hand','Left hand','Carried goods','Sleeves'}
def snapshots():
    return {o.parent['md_code']+' / '+o['md_layer']:coords(o)
            for o in ctx.scene.objects if o.get('md_layer') in layers}
native=snapshots()
assert len(native)==32
bpy.ops.wm.read_factory_settings(use_empty=True)
for code in codes:
    p=kit/'GLB'/'Parts'/'People'/(code+'.glb')
    assert bpy.ops.import_scene.gltf(filepath=str(p),merge_vertices=False,import_shading='NORMALS')=={'FINISHED'}
ctx.view_layer.update()
binary=snapshots()
assert binary.keys()==native.keys()
distances={}
for key,a in native.items():
    b=binary[key]
    error=max(maximum_distance(a,b),maximum_distance(b,a))
    assert error<.00002,(key,error)
    distances[key]=dict(native_vertices=len(a),imported_vertices=len(b),bidirectional_maximum_error_m=round(error,9))
report['glb_positions']=distances
report['comparison']='Maximum bidirectional nearest-vertex distance in metres. Interchange can split vertices along normals and materials. Rigging and vertex groups are outside the GLB delivery.'
(base/'Verification'/'Grip-selection.json').write_text(json.dumps(report,indent=2))
print('Checked every vertex of both hands, sleeves and carried props on the eight reimported figures.')
