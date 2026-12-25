"""Compare each rigged Blender vertex and joint to its independent bind-frame source."""
import bpy
import numpy as np
from native import *
from anatomy import transform
from prep import coords,dump
def inspect(quick=False):
 job,dest,m=route(6)
 if os.environ.get('READER'):job=Path(os.environ['READER'])
 doc=json.loads((dest/'Native.json'if not quick else Path('build/temp/Quick.json')).read_text())
 path=Path('build/temp/Library-quick.blend')if quick else job/doc['file']
 bpy.ops.wm.open_mainfile(filepath=str(path),load_ui=False,use_scripts=False)
 _,index,fun=coords(6);results=[]
 for scene in bpy.data.scenes:
  bpy.context.window.scene=scene
  for item in doc['assets']:
   if item['root']not in scene.objects:continue
   i=item['id'];art=fun(i,index[i-1][2],0)
   rig=scene.objects[item['root']];o,=[o for o in rig.children if o.type=='MESH']
   assert rig.type=='ARMATURE'and rig.animation_data and o.find_armature()==rig
   assert set(rig.pose.bones.keys())==set(art.nodes)-{art.root}
   assert len(o.vertex_groups)==len(art.layers)
   assert all(len(v.groups)==1 and abs(v.groups[0].weight-1)<1.e-6 for v in o.data.vertices)
   assert all(not m for m in [o.modifiers[0].use_deform_preserve_volume is True])
   checks=[]
   for f in (0,15,36,57,72,93,108,129,144):
    scene.frame_set(f)
    dg=bpy.context.evaluated_depsgraph_get()
    b=o.evaluated_get(dg)
    raw=np.empty((len(o.data.vertices),3),dtype='float32');b.data.vertices.foreach_get('co',raw.ravel())
    vertices=raw@np.asarray(b.matrix_world)[:3,:3].T+np.asarray(b.matrix_world)[:3,3]-np.asarray(item['at'])
    sc=transform(art,f/144);orig=np.concatenate([sc[k]for k in art.layers])
    assert orig.shape==vertices.shape
    error=float(np.max(np.abs(orig-vertices)))
    if error>.00003:
     bad=np.unravel_index(np.argmax(np.abs(orig-vertices)),vertices.shape)[0]
     print('MISMATCH',i,f,error,o.vertex_groups[o.data.vertices[bad].groups[0].group].name,orig[bad],vertices[bad],flush=True)
    checks.append(dict(frame=f,maxAxisDeltaM=error))
   results.append(dict(id=i,bones=len(rig.pose.bones),groups=len(o.vertex_groups),vertices=len(o.data.vertices),frames=checks))
 print('Compared',len(results),'rigs',sum(r['vertices']for r in results)*9,'vertex observations. Max component difference',max(z['maxAxisDeltaM']for r in results for z in r['frames']),flush=True)
 dump(Path('build/temp/QuickPosture.json')if quick else dest/'Weights.json',results)
 assert len(results)==len(doc['assets']) and not any(z['maxAxisDeltaM']>.00003 for r in results for z in r['frames'])
if __name__=='__main__':inspect(sys.argv[-1]=='quick')
