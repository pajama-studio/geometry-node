from obstacles import *
from travel import small
import itertools
from mathutils import Matrix,Quaternion
def close(a,b):
 return all(u<=v+.00002 for u,v in zip(a[0],b[1])) and all(u<=v+.00002 for u,v in zip(b[0],a[1]))
def templates(lib):
 from mathutils import Vector
 out={}
 for i,b in lib.items():
  v=[];f=[]
  for m in b.layers.values():
   k=len(v);v += [Vector(x) for x in m.v]
   f+= [tuple(j+k for j in face) for face in m.f]
  lo,hi=b.bounds()
  out[i]=(v,f,[Vector(x) for x in itertools.product(*zip(lo,hi))])
 return out
def move(o,t,lib):
 p,q=t[o['name']];mat=Quaternion(q).to_matrix().to_4x4();mat.translation=p
 v,f,box=lib[o['mesh']];a,b=bounds(mat@x for x in box)
 return [a,b,None,mat,o['mesh']]
def tree(e,m):
 if e[2] is None:
  v,f,_=m[e[4]]
  e[2]=BVHTree.FromPolygons([e[3]@x for x in v],f)
 return e[2]
def check(reduced=False,step=1):
 lib=models()
 if reduced:lib={i:small(b) for i,b in lib.items()}
 m=templates(lib)
 base=layout();basew=world([node('Hull')]+base)
 fixed={o['name']:move(o,basew,m) for o in base if o['mesh'] in (1,2,3,5,11,12,18,19,38,40,77)}
 summary={};res={}
 for frm in range(0,97,step):
  nodes=rig(frm/96)
  nodes[1]['at']=Z
  w=world(nodes)
  dyn={o['name']:move(o,w,m) for o in nodes if o['mesh']}
  pairs=list(itertools.combinations(dyn.keys(),2))+list(itertools.product(dyn.keys(),fixed.keys()))
  for na,nb in pairs:
   a=dyn[na];b=dyn.get(nb) or fixed[nb]
   if not close(a,b):continue
   nn=(a[4],b[4]);k='%02d_%02d'%nn
   if nn in [(21,11),(4,3),(21,22),(22,23),(23,24),(24,25),(25,28),(28,29),(29,30),(26,27),(23,26),(25,27)]:
    continue
   hits=tree(a,m).overlap(tree(b,m))
   if hits:
    value=summary.setdefault(k,[0,100,-1,0,na,nb])
    value[0]+=1;value[1]=min(value[1],frm);value[2]=max(value[2],frm);value[3]=max(value[3],len(hits))
 print('tests',reduced,step,summary,flush=True)
 return summary
if __name__=='__main__':
 step=int(sys.argv[-1])
 records={key:check(key=='Travel',step) for key in ('Full','Travel')}
 (W/'mechanism-hits.json').write_text(json.dumps(records,indent=1))
