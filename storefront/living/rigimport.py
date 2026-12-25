"""Read shipped glTF skin files back into the native editor. Test the joint transforms and per-weight bounds."""
from photo import load_file
from native import route
from anatomy import transform
from prep import coords,dump
import bpy,numpy as np,sys,os,json,math
from pathlib import Path
def check(path,slots,label,st,make,quick=False):
 s,obs=load_file(path)
 rigs=sorted([o for o in obs if o.type=='ARMATURE'],key=lambda o:o.name)
 assert len(rigs)==len(slots),(len(rigs),slots)
 result=[]
 for j,(rig,p)in enumerate(zip(rigs,slots)):
  i=p['id'];l=p['level']
  assert f'Underleaf{i:03}'in rig.name,(i,rig.name)
  obj,=[o for o in obs if o.type=='MESH' and o.find_armature()==rig]
  src=make(i,st[i-1][2],l)
  names=set(src.nodes)-{src.root}
  mapping={k:next(g for g in obj.vertex_groups if g.name.endswith(k))for k in src.layers}
  assert len(rig.pose.bones)==len(names) and len({g.index for g in mapping.values()})==len(src.layers)
  assert all(any(p.name.endswith(k)for p in rig.pose.bones) for k in names)
  controls=names-set(src.layers)
  # Blender creates empty vertex groups for some parent bones with no direct geometry.
  for k in controls:assert any(n['par']==k for n in src.nodes.values()),k
  ids=np.array([v.groups[0].group for v in obj.data.vertices]);ix={k:np.flatnonzero(ids==g.index)for k,g in mapping.items()}
  assert set(ids)==set(g.index for g in mapping.values())
  assert all(len(v.groups)==1 and abs(1-v.groups[0].weight)<1.e-6 for v in obj.data.vertices)
  a=p.get('rotate',0.);ca,sa=math.cos(a),math.sin(a)
  R=np.array([[ca,-sa,0.],[sa,ca,0.],[0.,0.,1.]])*p.get('size',1)
  x,h,y=p.get('offset',[0,0,0]);offset=np.array([x,-y,h])
  maxerror=0;bad=[];nvert=0
  frames=[0,3,11,21,32,39,48] if not quick else [0,12]
  for key in frames:
   s.frame_set(key*3)
   time=((key+p.get('phase',0))%48)/48
   native=transform(src,time)
   dg=bpy.context.evaluated_depsgraph_get();obj2=obj.evaluated_get(dg)
   vs=np.empty((len(obj2.data.vertices),3),np.float32)
   obj2.data.vertices.foreach_get('co',vs.ravel());M=np.asarray(obj2.matrix_world)
   verts=vs@M[:3,:3].T+M[:3,3];nvert+=len(verts)
   for k,indices in ix.items():
    sub=verts[indices]
    original=native[k]@R.T+offset
    er=float(max(np.abs(sub.min(axis=0)-original.min(axis=0)).max(),np.abs(sub.max(axis=0)-original.max(axis=0)).max()))
    if er>.00001:bad.append([key,k,round(er,8)])
    maxerror=max(maxerror,er)
  assert not bad,(path.name,i,bad[:8])
  result.append(dict(file=path.name,level=l,id=i,bones=len(rig.pose.bones),weightedGroups=len(mapping),controls=sorted(controls),keys=frames,vertexVisits=nvert,maxBoundsDeltaM=maxerror))
 return result
def pipeline():
 job,v,m=route(6);_,st,make=coords(6)
 if os.environ.get('READER'):job=Path(os.environ['READER'])
 examples=json.loads((v/'Examples.json').read_text())
 records=[]
 for e in examples:
  records+=check(job/e['file'],e['slots'],'assembly',st,make)
  print('Tested',e['name'],len(records),flush=True)
 if sys.argv[-1]=='all':
  for r in m['items']:
   for l,entry in r['files'].items():
    records+=check(job/entry['path'],[dict(id=r['id'],level=int(l))],'single',st,make)
   if r['id']%10==0:print('Singles',r['id'],flush=True)
 print('Tested',len(records),'armatures •',sum(x['vertexVisits']for x in records),'vertex visits. Max axis deviation',max(x['maxBoundsDeltaM']for x in records))
 dump(v/'SkinReimport.json',records)
if __name__=='__main__':pipeline()
