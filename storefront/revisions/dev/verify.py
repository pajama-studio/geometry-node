"""Check the saved examples and each portable glTF independently."""
import bpy, sys, json, struct, pathlib, hashlib, math, os
base=pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/'dev'))
from parts import dimensions,open_scene,parts
from studio import studio,gpu
dst=base/'build'
ctx=bpy.context
info=json.loads((dst/'exports.json').read_text())
report={"Blender":bpy.app.version_string,"GLB":{}}
root=open_scene()
assert len([o for o in ctx.scene.objects if o.type=='CAMERA'])==9
assert dimensions(root.children_recursive)==info['Quayside']
assert not any(im.source=='FILE' and im.filepath for im in bpy.data.images)
report['example_no_addon']=True
report['cameras']=9
# Exercise the generator on the reopened example. Never save back.
import quayside as q
q.register()
assert q.editable_collection(root)
ctx.view_layer.objects.active=next(o for o in root.children_recursive if 'Nell' in o.name and o.type=='MESH')
assert 'FINISHED' in bpy.ops.quay.preset(key="READ")
assert abs(ctx.scene.quay_settings.width-4.2)<.0001
bpy.ops.quay.preset(key='TIDAL')
assert 'FINISHED' in bpy.ops.quay.build(replace=True)
assert dimensions(ctx.active_object.children_recursive)['size_m'][0]<11.61
assert len([o for o in ctx.scene.objects if o.type=='CAMERA'])==9
report['reopen_read_replace']=True
q.unregister()
bpy.ops.wm.open_mainfile(filepath=str(dst/'Parts.blend'))
assert not hasattr(bpy.types.Scene,'quay_settings')
report['parts_no_addon']=[]
for name,ids,*_ in parts:
    assert len(bpy.data.collections[name].objects)==len(ids)+1
    report['parts_no_addon'].append(name)
# Simulate File > Append > Collection for each individual part.
bpy.ops.wm.read_factory_settings(use_empty=True)
with bpy.data.libraries.load(str(dst/'Parts.blend'),link=False) as (src,target):
    target.collections=[name for name,*_ in parts]
for col in target.collections:
    assert col and len(col.objects)>1
    ctx.scene.collection.children.link(col)
ctx.view_layer.update()
assert all(o.data.materials for o in ctx.scene.objects if o.type=='MESH')
report['collections_appended']=len(target.collections)
for key in sorted(info,key=lambda k:k=='Quayside'):
    path=dst/'GLB'/(key+'.glb')
    raw=path.read_bytes()
    magic,ver,size,jlen,kind=struct.unpack('<4s4I',raw[:20])
    assert magic==b'glTF' and ver==2 and size==len(raw) and kind==0x4e4f534a
    data=json.loads(raw[20:20+jlen])
    assert not data.get("images") and not data.get("animations")
    assert not any('uri' in b for b in data['buffers'])
    assert all("material" in prim for mesh in data['meshes'] for prim in mesh['primitives'])
    assert not any('KHR_draco_mesh_compression' in str(a) for a in data.get('extensionsRequired',[]))
    if key=='Quayside':
        panes=[m for m in data["materials"] if "Pane" in m.get("name","")]
        assert panes and panes[0]['alphaMode']=='BLEND'
    bpy.ops.wm.read_factory_settings(use_empty=True)
    assert 'FINISHED' in bpy.ops.import_scene.gltf(filepath=str(path))
    loaded=dimensions(ctx.scene.objects)
    print('LOAD',key,loaded,info[key],flush=True)
    assert loaded['meshes']==info[key]['meshes']
    assert all(abs(a-b)<.0001 for a,b in zip(loaded['size_m'],info[key]['size_m'])),key
    assert loaded['triangles']==info[key]['triangles']
    report['GLB'][key]=dict(loaded,sha256=hashlib.sha256(raw).hexdigest(),bytes=size,materials=len(data['materials']))
(dst/'Reimport.json').write_text(json.dumps(report,indent=2))
print("VERIFIED ALL",len(info),flush=True)
if os.getenv('GLBVIEW'):
    scene=ctx.scene
    studio(scene)
    gpu(scene)
    scene.render.resolution_x=1440
    scene.render.resolution_y=810
    scene.cycles.samples=18
    scene.render.filepath=str(dst/'Portable.png')
    bpy.ops.render.render(write_still=True)

