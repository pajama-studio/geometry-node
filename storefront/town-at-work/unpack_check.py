"""Open all Blender files and import every GLB from a fresh extraction. No scripts from .blend are needed."""
from pathlib import Path
import os,sys,json,hashlib
sys.path.insert(0,str(Path(__file__).resolve().parent))
from exchange import *
from rig_check import checkroot
from catalogue import digest
unpacked=WORK/'Readback/Town-at-Work'
data=json.loads((unpacked/'Catalogue.json').read_text())
blends={};models={}
def local():
    assert not bpy.data.libraries
    assert not list(bpy.utils.blend_paths(absolute=False,packed=False,local=True))
    assert all(not x.use_nodes or x.node_tree for x in bpy.data.materials)
    assert all(not x.library for x in bpy.data.objects)
    assert not [x for x in bpy.data.texts if x.use_module]
def finite():
    graph=ctx.evaluated_depsgraph_get()
    for o in ctx.scene.objects:
        if o.type!='MESH':continue
        src=o.evaluated_get(graph)
        arr=np.empty(len(src.data.vertices)*3,dtype=np.float32)
        src.data.vertices.foreach_get('co',arr)
        assert np.isfinite(arr).all(),o.name
def read_files():
    for f in sorted(unpacked.rglob('*.blend')):
        assert 'FINISHED' in bpy.ops.wm.open_mainfile(filepath=str(f),use_scripts=False)
        ctx.view_layer.update();local()
        fn=f.relative_to(unpacked).as_posix()
        roots=[o for o in ctx.scene.objects if o.type=='ARMATURE']
        n=10 if '/'in fn else 4
        assert len(roots)==n and all(len(r.pose.bones)==68 for r in roots),fn
        assert sum(1 for r in roots if r.animation_data and r.animation_data.action)==(n if fn.startswith(('Motions/','Walk','Duck'))else 0)
        for r in roots:
            assert sum(b.use_deform for b in r.data.bones)==57 and len(r.children)==10
            assert all(o.parent==r and o.type=='MESH'for o in r.children)
        if fn.startswith('Teams/'):assert len([c for c in bpy.data.collections if c.asset_data])==10
        if fn.startswith('Walk'):assert len([x for x in bpy.data.actions if x.get('tw_stride_m')])==100
        if fn.startswith('Motions/'):assert ctx.scene.frame_end==96
        if fn.startswith('Duck'):assert len(ctx.scene.timeline_markers)==6 and ctx.scene.frame_end==192
        if fn.startswith(('Motions/','Walk','Duck')):
            ctx.scene.frame_set(9 if fn.startswith('Walk')else 47)
        finite()
        for t in bpy.data.texts:
            assert '/Users/' not in t.as_string()
        blends[fn]=dict(sha256=digest(f),characters=len(roots),actions=len(bpy.data.actions),mesh_objects=sum(x.type=='MESH'for x in ctx.scene.objects),self_contained=True)
        print('NATIVE',fn,n,flush=True)
    assert len(blends)==23
    (CHECK/'Unpacked-scenes.json').write_text(json.dumps(dict(blender=bpy.app.version_string,scenes=blends),indent=1))
def read_models():
    for o in data['roles']:
        model=unpacked/o['model'];item=unpacked/o['prop']
        r=import_model(model)
        assert len(r.data.bones)==57 and len(r.children)==10 and len(bpy.data.actions)==2
        assert {b.name for b in bpy.data.actions}=={o['clip'],o['walk']}
        actual=sum(len(k.data.loop_triangles)for k in r.children)
        assert actual==o['triangles']
        local();finite()
        models[o['model']]=dict(sha256=digest(model),bones=len(r.pose.bones),actions=2,triangles=actual,meshes=len(r.children))
        clean()
        assert 'FINISHED'in bpy.ops.import_scene.gltf(filepath=str(item))
        meshes=[ob for ob in ctx.scene.objects if ob.type=='MESH']
        assert len(meshes)==1 and not any(ob.type=='ARMATURE'for ob in ctx.scene.objects)
        assert meshes[0].location.length<1e-5 and len(meshes[0].data.loop_triangles)==o['prop_triangles']
        local();finite()
        models[o['prop']]=dict(sha256=digest(item),actions=0,triangles=o['prop_triangles'],meshes=1)
        print('RELOADED',o['number'],o['job'],flush=True)
    assert len(models)==200
    (CHECK/'Unpacked-GLB.json').write_text(json.dumps(dict(blender=bpy.app.version_string,models=models),indent=1))
if __name__=='__main__':
    args=sys.argv[sys.argv.index('--')+1:]
    for task in args or ['scenes','models']:{'scenes':read_files,'models':read_models}[task]()

