"""Derive an auditable pruning list. Remove a whole hanging fruit and its
stalk together if it meets unrelated timber. Remove blades crossing the
chosen fruit across any of its three indexed representations."""
from make import *
from support import verify
def select(k):
 s=seedling(k);st,cuts,parts,adj=s.m.finalize(s.h,s.r*2)
 tris,labels=levels(st,parts,sum(s.m.draw,[]))
 labels.append([(name,t,o,q,c) for name,t,v,n,o,q,c in parts])
 claims=sum(s.m.owners,[]);drop=set();blades=set()
 trials=[verify(st['POSITION'],q.astype('i4'),pts) for q,pts in zip(tris,labels)]
 for report in trials:
  assert not report['self'],(k,report['self'])
  drop.update([claims[i] for i,j in report['fruitWood']])
 for report in trials:
  for i,j in report['fruitFruit']:
   if not {claims[i],claims[j]}&drop:drop.add(claims[j])
 assert 0 not in drop
 for report in trials:
  for i,j in report['fruitLeaf']:
   if claims[i] not in drop:blades.add(j)
 # A midrib belongs to a ribbon of colour from its original point.
 ribs={tuple(v[1][0]):i for i,v in enumerate(sum(s.m.layers,[])) if v[0]=='Leaf'}
 skip={i for i,v in enumerate(claims) if v in drop}|blades
 for i,v in enumerate(sum(s.m.layers,[])):
  if v[0]=='Midrib' and ribs.get(tuple(v[4])) in skip:skip.add(i)
 print(k,'fruit removed',len(drop),'leaves pruned',len(blades),'pieces',len(skip))
 return dict(original_count=len(parts),remove=sorted(skip),fruitRemoved=len(drop),leavesRemoved=len(blades))
if __name__=='__main__':write(S/'data'/'pruning.json',{k:select(k) for k in range(11,21)})
