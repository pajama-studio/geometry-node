"""Isolated preferences, install the actual file, operator and rebuild checks."""
import bpy, os, sys, json, time, math, pathlib
from mathutils import Vector
P=pathlib.Path(__file__).resolve().parents[1]
ctx=bpy.context
assert str(P/'build') in bpy.utils.user_resource("SCRIPTS")
assert 'FINISHED' in bpy.ops.preferences.addon_install(filepath=str(P/'quayside.py'),overwrite=True)
if "quayside" not in ctx.preferences.addons:
    assert 'FINISHED' in bpy.ops.preferences.addon_enable(module="quayside")
import quayside as q
assert pathlib.Path(q.__file__).read_bytes()==(P/'quayside.py').read_bytes()
assert 'build' in str(q.__file__)
report=dict(blender=bpy.app.version_string,installation='isolated preferences / addon_install + enable',cases=[])
ctx.scene.cursor.location=(3.25,4,1.5)
preserved=set(bpy.data.objects)
p=ctx.scene.quay_settings
transform=None
for i,key in enumerate(('MARINA','TIDAL','FEN','MIN','MAX','SHORT','LIGHT','EMPTY','DEFAULT')):
    bpy.ops.quay.preset(key=key if key in q.PRESETS else 'MARINA')
    if key=='MIN':
        p.width,p.panes,p.left,p.right,p.door=2,0,-1,-1,-7
        assert abs(p.width-3.2)<1e-5 and p.panes==2 and p.left==p.right==p.door==0
    if key=='MAX':
        p.width,p.panes,p.left,p.right,p.door=9.3,16,2,2,78
        assert abs(p.width-5.4)<1e-5 and p.panes==9 and p.left==p.right==1 and p.door==65
    if key=='SHORT':
        p.width,p.left,p.right,p.door=3.2,.034,.036,64.99
        p.artisan=False
    if key=='LIGHT':
        p.width,p.left,p.right,p.door=5.4,.5,.01,.01
        p.paving=p.lamps=p.glazing=p.visitor=False
    if key=='EMPTY':
        p.paving=p.lamps=p.glazing=p.visitor=p.artisan=p.models=False
    want=q.settings(p)
    t=time.perf_counter()
    assert 'FINISHED' in bpy.ops.quay.build(replace=bool(i))
    elapsed=time.perf_counter()-t
    root=ctx.active_object
    col=q.editable_collection(root)
    assert col and len([ob for ob in bpy.data.objects if ob.get('quay_settings')])==1
    assert not any(m.get("quay_part") and m.get("quay_part")!=root['quay_id'] for m in bpy.data.materials)
    assert preserved.issubset(set(bpy.data.objects))
    if not i:
        assert (root.location-ctx.scene.cursor.location).length<1e-5
        root.location.x+=1.7
        root.rotation_euler.z=.65
        root.scale=(.92,)*3
        ctx.view_layer.update()
        transform=root.matrix_world.copy()
    assert sum(abs(x-y) for a,b in zip(transform,root.matrix_world) for x,y in zip(a,b))<1e-4
    p.width=4.87
    assert 'FINISHED' in bpy.ops.quay.preset(key='READ') and q.settings(p)==want
    meshes=[o for o in col.objects if o.type=='MESH']
    assert any('Jules' in o.name for o in meshes)==p.artisan
    assert any('Nell' in o.name for o in meshes)==p.visitor
    assert any('Cutter' in o.name for o in meshes)==p.models
    assert any('Window glass' in o.name for o in meshes)==p.glazing
    assert any('kerb' in o.name for o in meshes)==p.paving
    assert any(o.type=='LIGHT' for o in col.objects)==p.lamps
    dg=ctx.evaluated_depsgraph_get()
    count=verts=0
    for ob in meshes:
        data=ob.evaluated_get(dg).data
        assert len(data.polygons) and all(math.isfinite(c) for v in data.vertices for c in v.co)
        count+=sum(len(f.vertices)-2 for f in data.polygons)
        verts+=len(data.vertices)
        test=ob.data.copy()
        assert not test.validate(verbose=True),ob.name
        bpy.data.meshes.remove(test)
    report['cases'].append(dict(test=key,inputs=want,meshes=len(meshes),seconds=round(elapsed,3),
                                 evaluated_vertices=verts,triangles=count))
    print('PASS',key,len(meshes),verts,count,round(elapsed,2),flush=True)
# User additions must never be discarded by Replace.
extra=bpy.data.objects.new("User overlay",None)
col.objects.link(extra)
assert not q.editable_collection(root)
assert 'CANCELLED' in bpy.ops.quay.build(replace=True)
assert extra.name in bpy.data.objects
bpy.data.objects.remove(extra,do_unlink=True)
assert q.editable_collection(root)
assert 'FINISHED' in bpy.ops.preferences.addon_disable(module='quayside')
assert not hasattr(bpy.types.Scene,'quay_settings')
report['preserved']='default objects, root transform, foreign additions and out-of-range clamping verified'
(P/'build'/('Tests-'+bpy.app.version_string+'.json')).write_text(json.dumps(report,indent=2))
print('ALL PASSED',bpy.app.version_string)

