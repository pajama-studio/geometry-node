"""Use the extracted buyer ZIP, not the build-time paths. Read assets, never resave."""
from samples import *
from roundtrip import compare
from shelf import ordered
from mathutils import Vector
def props(src):
 results=[]
 rows=json.loads((W/'props.json').read_text())
 if src.name=='Shop-Cats':
    fresh();bpy.ops.wm.open_mainfile(filepath=str(src/'Props/Shop-Fittings.blend'),load_ui=False,use_scripts=False)
    objs=[q for q in ctx.scene.objects if q.type=='MESH']
    assert len(objs)==32 and all(q.asset_data and q.preview and q.preview.image_size[0]>0 for q in objs)
 else:rows=rows[:1]
 for row in rows:
    file=src/row['file'];fresh()
    assert 'COLOR_0'in glb_header(file)['meshes'][0]['primitives'][0]['attributes']
    bpy.ops.import_scene.gltf(filepath=str(file),merge_vertices=False)
    objs=[q for q in ctx.scene.objects if q.type=='MESH']
    assert len(objs)==1
    ob=objs[0];vs=deformed(ob)*1000
    assert ob.location.length<1e-5 and len(ob.data.color_attributes)
    assert len(ob.data.loop_triangles)==row['triangles']
    assert np.allclose(vs.min(0),row['minMM'],atol=.01)and np.allclose(vs.max(0),row['maxMM'],atol=.01)
    assert abs(vs[:,2].min())<.01
    results.append(dict(name=row['name'],triangles=row['triangles'],originLengthMM=round(float(ob.location.length)*1000,7),minZMM=round(float(vs[:,2].min()),6),colour=True))
 put(W/'check'/(src.name+'-shelf.json'),results)
 print('SHELF',src.name,len(results),flush=True)
def character(source,i):
 result=compare(profile(i),source,extras=False)
 assert result['glb']['maxDriftMM']<.03 and result['fbx']['maxDriftMM']<.03
 if source.name=='Free-Pip':put(W/'check'/'Free-Pip-roundtrip.json',result)
 else:put(W/'check'/('unpack-'+str(i).zfill(3)+'.json'),result)
if __name__=='__main__':
 args=sys.argv[sys.argv.index('--')+1:]
 if args[0]=='extras':
    fs=W/'unpacked/Free-Pip';assert K==W/'unpacked/Shop-Cats'
    character(fs,1);props(fs);props(K)
    for scene_key in STAGES:take(scene_key)
    print('VERIFIED 5 takes, 32 props and free edition',flush=True)
 else:
    assert K==W/'unpacked/Shop-Cats'
    for arg in args:character(K,int(arg))

