from obstacles import *
import math
def connects(box,links):
 out=defaultdict(list)
 for a,b in links:out[a].append(b);out[b].append(a)
 return out
if __name__=='__main__':
 lib=models();nodes=quay_layout()
 box=expand(nodes,lib);o=overlap(box)
 joins=connects(box,o)
 for nm,d in box.items():
  if not joins[nm]:print('LOOSE',nm,tuple(round(v,2) for v in d[0]))
 for (n,m),(u,v,k,coll) in o.items():
  if u in [51,52] and v not in (51,52):continue
  print(n,m,k,coll[0][0])
 print('Unused',set(lib)-set(n['mesh'] for n in nodes+layout()+rig()))
