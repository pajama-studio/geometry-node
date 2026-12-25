"""Compare evaluated vertex positions against the authored curves in metres.
Blender 5.0.1. The GLB import may split one control point into many material or
normal copies. Map the bind points back once and check each copy at all 49 keys.
"""
from photo import load_file
from native import route,children
from anatomy import transform
from prep import coords,dump
import bpy,numpy as np,sys,os,json,math,hashlib
from pathlib import Path
from mathutils.kdtree import KDTree
from collections import Counter,defaultdict
def positions(obj):
 rows=np.empty((len(obj.data.vertices),3),np.float32)
 obj.data.vertices.foreach_get('co',rows.ravel())
 return rows
def stitch(obj,src,layer,prefix,native):
 if layer is None:
  xyz=np.concatenate([np.asarray(v.v)+np.asarray(src.origins[k]) for k,v in src.layers.items()])
  vlists=[]
  for k,d in src.layers.items():
   w=src.weights.get(k,{})
   vlists.extend(tuple(sorted(w.get(i,((k,65535),)))) for i in range(len(d.v)))
  rig=obj.find_armature()
  assert rig and {j.name.removeprefix(prefix)for j in rig.pose.bones}==set(src.nodes)-{src.root}
  groups={g.index:g.name.removeprefix(prefix)for g in obj.vertex_groups}
  seen=[tuple(sorted((groups[g.group],round(65535*g.weight))for g in p.groups if g.weight>0)) for p in obj.data.vertices]
  assert all(1<=len(t)<=4 and sum(v for k,v in t)==65535 for t in seen)
 else:xyz=np.array(src.layers[layer].v)
 pts=positions(obj)
 if native:
  assert np.allclose(pts,xyz,atol=.000001)
  if layer is None:assert seen==vlists
  return slice(None),len(pts)
 # Use the exported 32-bit bind position plus exact weights for disambiguating coincident trim.
 ref=defaultdict(dict)
 for i,p in enumerate(xyz.astype('float32')):
  ref[tuple(p)][vlists[i]if layer is None else 0]=i
 ids=[];tree=None
 for i,p in enumerate(pts):
  weights=seen[i]if layer is None else 0
  q=ref[tuple(p)].get(weights)
  if q is None:
   if not tree:
    tree=KDTree(len(xyz))
    for j,u in enumerate(xyz):tree.insert(u,j)
    tree.balance()
   match=[(d,k)for x,k,d in tree.find_range(p,.000003)if layer is not None or vlists[k]==weights]
   assert match,(src.root,layer,i,p,weights)
   q=min(match)[1]
  ids.append(q)
 assert len(set(ids))==len({(tuple(p),vlists[k] if layer is None else 0) for k,p in enumerate(xyz.astype('float32'))}),(len(set(ids)),len(xyz))
 return np.array(ids),len(pts)
def one(s,obs,name,slot,stories,fun,prefix='',native=False,reduced=False):
 i=slot['id'];level=int(slot.get('level',0))
 src=fun(i,stories[i-1][2],level);src.center()
 meshes=[o for o in obs if o.type=='MESH']
 body={}
 if src.weights:
  assert len(meshes)==1,(name,len(meshes))
  body[None]=meshes[0]
 else:
  body={o.get('Part')if native else o.name.removeprefix(prefix):o for o in meshes}
  assert set(body)==set(src.layers),(i,set(body),set(src.layers))
 maps={k:stitch(obj,src,k,prefix,native)for k,obj in body.items()}
 yaw=slot.get('rotate',0);sn,cs=math.sin(yaw),math.cos(yaw)
 rot=np.array([[cs,-sn,0],[sn,cs,0],[0,0,1.]])*slot.get('size',1.)
 x,h,z=slot.get('offset',[0,0,0]);T=np.array([x,-z,h])
 visits=0;peak=0;worst=None
 keys=[0,8,21,37,48]if reduced else list(range(49))
 for key in keys:
  s.frame_set(key*3);dg=bpy.context.evaluated_depsgraph_get()
  gold=transform(src,((key+slot.get('phase',0))%48)/48)
  if src.weights:gold={None:np.concatenate(list(gold.values()))}
  for k,obj in body.items():
   ids,count=maps[k]
   eval_obj=obj.evaluated_get(dg);mw=np.asarray(eval_obj.matrix_world)
   actual=positions(eval_obj)@mw[:3,:3].T+mw[:3,3]
   expected=gold[k][ids]@rot.T+T
   diff=np.linalg.norm(actual-expected,axis=1)
   err=float(diff.max())
   assert np.isfinite(err)and err<.000035,(i,k,name,key,err,np.argmax(diff),actual[np.argmax(diff)],expected[np.argmax(diff)])
   if err>peak:peak=err;worst=key
   visits+=count
 return dict(file=name,id=i,level=level,rigged=bool(src.weights),bones=len(src.nodes)-1 if src.weights else 0,keys=len(keys),vertexVisits=visits,maxEuclideanDeltaM=peak,key=worst)
def audit(quick=False):
 job,v,m=route(10);_,st,make=coords(10)
 if os.environ.get('READER'):job=Path(os.environ['READER'])
 assembly=json.loads((v/'Examples.json').read_text())
 native=json.loads((v/'Native.json').read_text())
 checks=[]
 def test(s,obs,label,slot,prefix='',editable=False):
  r=one(s,obs,label,slot,st,make,prefix,editable,quick)
  checks.append(r)
  print('OK',r['id'],r['file'],r['keys'],r['vertexVisits'],r['maxEuclideanDeltaM'],flush=True)
 for e in assembly:
  s,obs=load_file(job/e['file'])
  for k,slot in enumerate(e['slots']):
   prefix='%02d_%03d_'%(k+1,slot['id'])
   test(s,[o for o in obs if o.name.startswith(prefix)],e['file'],slot,prefix)
 for item in m['items']:
  for level,f in item['files'].items():
   if quick and item['id']not in [1,5,7,17,24]:continue
   assert hashlib.sha256((job/f['path']).read_bytes()).hexdigest()==f['sha256']
   s,obs=load_file(job/f['path'])
   test(s,obs,f['file'],dict(id=item['id'],level=level))
 target=job/native['file']
 assert hashlib.sha256(target.read_bytes()).hexdigest()==native['sha256']
 bpy.ops.wm.open_mainfile(filepath=str(target),load_ui=False,use_scripts=False)
 for s in bpy.data.scenes:
  bpy.context.window.scene=s
  for note in native['assets']:
   if note['root']not in s.objects:continue
   x,y,z=note['at']
   test(s,list(children(s.objects[note['root']])),target.name,dict(id=note['id'],offset=[x,z,-y]),'',True)
 vdata=dict(host=bpy.app.version_string,checks=len(checks),visits=sum(r['vertexVisits']for r in checks),maxErrorM=max(r['maxEuclideanDeltaM']for r in checks),records=checks)
 print('COMPARISON',vdata['checks'],vdata['visits'],vdata['maxErrorM'])
 if not quick:
  assert len(checks)==100 and all(x['keys']==49 for x in checks)
  dump(v/'Surface-reimport.json',vdata)
if __name__=='__main__':audit('quick'in sys.argv)

