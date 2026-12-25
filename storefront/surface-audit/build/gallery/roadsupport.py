"""Check each native infrastructure solid for open edges, orientation and folds."""
from support import *
from shore import *
from plan import conflicts
from collections import Counter
def inspect(b):
 # Profile solids are audited one at a time. Large connected ribbons have
 # no loose fittings, while ripples and detached piers intentionally do.
 vs,fs,labels,refs,slices,ids=surface(b)
 bad=[];issues=0
 for s,(o,n,j,c) in enumerate(slices):
  faces=[tuple(t-o for t in f) for f in fs[j:j+c]];ps=vs[o:o+n];u=ps[0]
  edges=Counter((x,y) for f in faces for x,y in zip(f,f[1:]+f[:1]))
  if any(k!=1 or edges[y,x]!=1 for (x,y),k in edges.items()):bad.append(['open',s])
  vol=0
  for row in faces:
   a=ps[row[0]]
   for z in range(1,len(row)-1):
    v,w=ps[row[z]],ps[row[z+1]]
    d=cross(sub(v,a),sub(w,a))
    if norm(d)<1e-11:bad.append(['tiny',s,row])
    vol+=dot(sub(a,u),d)
  if vol<1e-11:bad.append(['volume',s,vol/6])
  if n>24 or b.name=='01 • Basalt and turf' or b.layer=='Ripples':
   tree=BVHTree.FromPolygons(ps,faces)
   for i,k in tree.overlap(tree):
    if i<k and not set(faces[i]).intersection(faces[k]):
     bad.append(['fold',s,i,k])
 return dict(name=b.name,solids=len(slices),issues=bad)
def run():
 from life import ripples
 a=json.loads((W/'map.json').read_text());out=[]
 for kind,b,_,_ in [*scenery(a),('Water',ripples(a),0,0)]:
  q=inspect(b);out.append(q)
  if q['issues']:print(kind,b.name,len(q['issues']),q['issues'][:3],flush=True)
 print('Checked infrastructure',len(out),'assemblies with',sum(q['solids'] for q in out),'solids.')
 (W/'road-supports.json').write_text(json.dumps(out,indent=1))
 # Negative controls show that the tests detect open edges and hovering items
 b=Maker('Detached cap');b.box((0,0,1),(1,2,2),'Iron');b.box((0,0,2.3),(.5,.5,.3),'Iron')
 assert len(audit(b)['clusters'])==2
 b=Maker('Broken cube');b.box((0,0,1),(1,1,1),'Milk');b.layers['Body'].f[0]=b.layers['Body'].f[1]
 assert 'open' in str(inspect(b)['issues'])
 aa=dict(a,lots=[a['lots'][0],a['lots'][0]])
 assert conflicts(aa)
 print('Detected detached cap, missing face and overlapping duplicate')
if __name__=='__main__':run()
