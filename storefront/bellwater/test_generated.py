"""Cross-check real downloaded files against the shipped generator, layer by layer."""
from pathlib import Path
import os,sys,json,bpy,hashlib
import numpy as np
from mathutils import Vector
from mathutils.kdtree import KDTree
from collections import Counter
kit=Path(os.environ.get('BW_TEST_KIT',os.environ.get('K',str(Path(os.environ['O'])/'Bellwater'))))
sys.dont_write_bytecode=True
sys.path.insert(0,str(kit/'Add-on'))
import bellwater as wh
files=Path(os.environ['W'])/'downloads'
report=Path(os.environ['O'])/'Verification'/'Downloaded-builds.json'
ctx=bpy.context
def inspect(o):
    m=o.data
    indexes=np.empty(len(m.loop_triangles),np.int32)
    m.loop_triangles.foreach_get('material_index',indexes)
    swatches=Counter()
    for idx,count in Counter(indexes.tolist()).items():
        mat=m.materials[idx]
        colour=mat.get('bw_pigment')
        assert colour
        rgba=mat.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value
        assert np.max(np.abs(np.asarray(rgba[:3])-np.asarray(wh.tint(colour))))<.00001,(mat.name,colour,rgba[:3])
        swatches[colour]+=count
    return dict(cloud=[o.matrix_world@v.co for v in m.vertices],triangles=len(m.loop_triangles),swatches=swatches)
def maxdistance(left,right):
    tree=KDTree(len(right))
    for k,v in enumerate(right):tree.insert(v,k)
    tree.balance()
    return max(tree.find(v)[2] for v in left)
def compare(imported,recreated):
    assert set(imported)==set(recreated)
    largest=0
    for k,a in imported.items():
        b=recreated[k]
        assert a['swatches']==b['swatches'],(k,a['swatches']-b['swatches'],b['swatches']-a['swatches'])
        assert a['triangles']==b['triangles']
        d=max(maxdistance(a['cloud'],b['cloud']),maxdistance(b['cloud'],a['cloud']))
        assert d<.000005,(k,d)
        largest=max(d,largest)
    return float(largest)
def review(file):
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=True)
    bpy.ops.outliner.orphans_purge(do_recursive=True)
    assert bpy.ops.import_scene.gltf(filepath=str(file),merge_vertices=False,import_shading='NORMALS')=={'FINISHED'}
    ctx.view_layer.update()
    roots=[o for o in ctx.scene.objects if o.get('bw_spec')]
    assert len(roots)==1
    o=roots[0]
    assert wh.can_edit(o) and o.get('bw_studio')=='1'
    parked=bool(o.get('bw_park'))
    if parked:
        assert (o.location-Vector((3.,.01*o['bw_depth'],.06))).length<1.e-5
        assert (o.matrix_world.to_3x3()@Vector((1,0,0))-Vector((0,-1,0))).length<1e-5
        station=[r for r in ctx.scene.objects if r.get('bw_code')=='Lake-Bay']
        assert len(station)==1 and station[0].location.length<.00001
        assert sum(c['bw_layer'].startswith('Roof') for c in station[0].children)==2
        assert sum(len(c.data.loop_triangles) for c in station[0].children)==sum(x['triangles'] for x in [json.loads((report.parent/'Build.json').read_text())['library']['Lake-Bay']])
    else:assert o.location.length<1e-5
    s=wh.Spec.decode(o['bw_spec'])
    imported={c['bw_layer']:inspect(c) for c in o.children}
    wh.focus(ctx,o.children[0])
    ops=bpy.ops.bellwater
    assert ops.load()=={'FINISHED'}
    assert wh.settings(ctx.window_manager.bellwater)==s
    assert ops.refit()=={'FINISHED'}
    ctx.view_layer.update()
    recreated={c['bw_layer']:inspect(c) for c in o.children}
    distance=compare(imported,recreated)
    print('RECREATED',file.name,len(imported),distance,flush=True)
    return dict(name=file.name,bay=parked,front_axle_depth_m=round(o.location.y,4),layers=len(imported),spec=json.loads(s.serialized()),triangles=sum(d['triangles'] for d in imported.values()),
         vertex_distance_m=distance,colour_triangle_counts_match=True,sha256=hashlib.sha256(file.read_bytes()).hexdigest())
bpy.ops.wm.read_factory_settings(use_empty=True)
ctx.preferences.use_preferences_save=False
wh.register()
names=[r['id'] for r in json.loads((report.parent/'Fleet-Studio.json').read_text())['save']]+['Fallback']
rows=[review(files/(n+'.glb')) for n in names]
report.write_text(json.dumps(dict(blender=bpy.app.version_string,records=rows,total=len(rows),max_distance_m=max(x['vertex_distance_m'] for x in rows)),indent=2))
wh.unregister()
print('Downloaded builds and native refits agree',len(rows),flush=True)

