from form import *
from mathutils.bvhtree import BVHTree
from mathutils import Vector
from collections import Counter,defaultdict
def surface(b):
 vs=[];fs=[];labels=[];refs=[];slices=[];ids=[]
 for key,m in b.layers.items():
  o=len(vs);f=len(fs)
  vs.extend(m.v);fs.extend(tuple(i+o for i in j) for j in m.f)
  for k,(off,n,j,c) in enumerate(m.atom):
   ids.extend([len(slices)]*c)
   slices.append((off+o,n,j+f,c))
   lo,hi=bounds(m.v[off:off+n]);mid=scale(plus(lo,hi),.5)
   labels.append((key+str(k)+' '+m.codes[j],tuple(round(z,4) for z in mid),tuple(round(z,4) for z in sub(hi,lo))))
   refs.append((lo,hi))
 return vs,fs,labels,refs,slices,ids
def audit(b,repair=False):
 vs,fs,labels,refs,slices,ids=surface(b)
 bv=BVHTree.FromPolygons(vs,fs,epsilon=.000061)
 pairs=bv.overlap(bv)
 graph=[i for i in range(len(slices))]
 def find(i):
  while graph[i]!=i:
   graph[i]=graph[graph[i]];i=graph[i]
  return i
 def join(i,j):
  u,v=find(i),find(j)
  if u!=v:graph[max(u,v)]=min(u,v)
 bad=[];count=0;hits=0
 for i,j in pairs:
  if i>=j:continue
  a=ids[i];c=ids[j]
  if a!=c:join(a,c);hits+=1
  elif not set(fs[i]).intersection(fs[j]):
   bad.append(['fold',labels[a],i,j])
 for s,(off,n,start,l) in enumerate(slices):
  edges=Counter();vol=0;u=vs[off]
  for j in range(start,start+l):
   face=fs[j];edges.update(zip(face,face[1:]+face[:1]))
   for z in range(1,len(face)-1):
    a,c,d=[sub(vs[face[p]],u) for p in (0,z,z+1)]
    vol+=dot(a,cross(c,d))
    if norm(cross(sub(c,a),sub(d,a)))<1e-10:bad.append(['tiny',labels[s]])
  if vol<1e-10:bad.append(['negative',labels[s],round(vol/6,7)])
  if any(c!=1 or edges[v,u]!=1 for (u,v),c in edges.items()):bad.append(['open',labels[s]])
  if refs[s][0][2]<-.0001 and b.info.get('grounded'):bad.append(['low',labels[s],round(refs[s][0][2],7)])
 groups=defaultdict(list)
 for i in range(len(slices)):groups[find(i)].append(i)
 # Link solids contained in other solid layers where no two surfaces cross.
 solids={}
 for g in sorted(groups.values(),key=len)[:-1]:
  for i in g:
   v=Vector(vs[slices[i][0]])
   changed=False
   for j,(lo,hi) in enumerate(refs):
    if i==j or find(i)==find(j):continue
    if not all(lo[k]-.00005<=v[k]<=hi[k]+.00005 for k in range(3)):continue
    if j not in solids:
     o,n,f,k=slices[j];solids[j]=BVHTree.FromPolygons(vs[o:o+n],[tuple(z-o for z in face) for face in fs[f:f+k]])
    pt,normal,face,dist=solids[j].find_nearest(v)
    if pt is not None and (v-pt).dot(normal)<.00003:
     join(i,j);changed=True;break
   if changed:break
 groups=defaultdict(list)
 for i in range(len(slices)):groups[find(i)].append(i)
 clusters=sorted(groups.values(),key=len,reverse=True)
 def desc(c):
  low,high=bounds(u for i in c for u in refs[i])
  return dict(n=len(c),head=labels[c[0]],low=[round(t,4) for t in low],high=[round(t,4) for t in high])
 return dict(name=b.name,solids=len(slices),issues=bad,clusters=list(map(desc,clusters)),pairs=hits)
if __name__=='__main__':
 from city import models
 from beacons import DECK
 import bpy
 a=[]
 for i,b in sorted(models().items()):
  q=audit(b);a.append(q)
  if q['issues'] or len(q['clusters'])>1:
   print('ISSUE',b.name,str(q['issues'][:1])[:124],len(q['clusters']),[(m['n'],m['head'][0],m['head'][1]) for m in q['clusters'][1:4]],flush=True)
 (W/'supports.json').write_text(json.dumps(a,indent=1))
 bb=Maker('missing side');bb.box((0,0,1),(1,1,1),'Jet')
 m=bb.layers['Body'];m.f[1]=m.f[1][::-1]
 assert audit(bb)['issues']
 bb=Maker('unsupported sphere');bb.box((0,0,0),(1,1,1),'Iron');bb.cyl((0,0,4),.4,1,'Tarnish',6);assert len(audit(bb)['clusters'])==2
 print('Audited:',len(a),sum(s['solids'] for s in a),'faults:',sum(len(s['issues']) for s in a))
