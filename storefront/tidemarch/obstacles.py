from city import *
from mathutils.bvhtree import BVHTree
from mathutils import Vector
from collections import defaultdict,Counter
def expand(nodes,lib):
 w=world(nodes)
 box={}
 for o in nodes:
  if not o['mesh']:continue
  p,q=w[o['name']]
  v=[];f=[];names=[]
  for key,m in lib[o['mesh']].layers.items():
   d=len(v);v.extend(plus(p,qvec(q,u)) for u in m.v);f.extend(tuple(d+j for j in face) for face in m.f);names.extend(m.codes)
  a,b=bounds(v)
  box[o['name']]=(a,b,BVHTree.FromPolygons(v,f,epsilon=.000032),v,f,names,o['mesh'])
 return box
def overlap(box):
 out={}
 keys=list(box)
 for i,u in enumerate(keys):
  a,b,c,v,f,n,k=box[u]
  for w in keys[i+1:]:
   d,e,g,y,h,m,l=box[w]
   if any(t<r-.000061 for t,r in zip(b,e[:0]+d)) or any(t<r-.000061 for t,r in zip(e,a)):continue
   hits=c.overlap(g)
   if not hits:continue
   out[u,w]=[k,l,len(hits),Counter((n[q],m[s]) for q,s in hits).most_common(2)]
 return out
if __name__=='__main__':
 lib=models();nodes=rig()+layout()
 box=expand(nodes,lib);o=overlap(box)
 joins=Counter(n for pair in o for n in pair)
 for nm,data in box.items():
  if not joins[nm]:print('LOOSE',nm,tuple(round(v,2) for v in data[0]))
 for (n,m),(u,v,k,coll) in o.items():
  if u in [11,12] or v in [11,12] or (n.startswith('Footway') and m.startswith('Footway')):continue
  print(n,m,k,coll[0][0])
 (W/'interfaces.json').write_text(json.dumps({a+' '+b:d for (a,b),d in o.items()},indent=1))
 print('Missing',set(lib)-set(n['mesh'] for n in nodes))
