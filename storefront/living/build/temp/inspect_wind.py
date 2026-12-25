from photo import load_file
from native import *
from anatomy import transform
from prep import coords
job,v,m=route(10);_,st,make=coords(10)
for i,path in [(6,job/m['items'][5]['files']['0']['path']),(2,job/m['items'][1]['files']['0']['path']),(8,job/'Examples'/'Last-ferry.glb')]:
 s,obs=load_file(path);s.frame_set(0)
 for o in sorted(obs,key=lambda z:z.name):
  if o.type=='ARMATURE':print('TEST RIG',o.name, [a.name for a in o.pose.bones][:3])
  if o.type!='MESH':continue
  vs=np.empty((len(o.data.vertices),3),np.float32);o.data.vertices.foreach_get('co',vs.ravel())
  print('TEST',o.type,o.name,o.parent and o.parent.name,o.find_armature()and o.find_armature().name,len(o.data.vertices),vs[0], np.round(vs.min(axis=0),3),np.round(np.array(o.matrix_world)[:3,3],3))
 src=make(i,st[i-1][2],0)
 print('TEST SRC',[(name,len(z.v),np.round(np.asarray(z.v).min(axis=0),3))for name,z in src.layers.items()][:6])

