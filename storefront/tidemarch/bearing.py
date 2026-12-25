from motioncheck import *
def bearings(lite=False):
 lib=models()
 if lite:lib={i:small(b) for i,b in lib.items()}
 m=templates(lib)
 records=defaultdict(list)
 for i in range(97):
  allnodes=rig(i/96)
  t=world(allnodes)
  for leg in range(1,7):
   k=[o for o in allnodes if o['name'].startswith('Footway_%02d_'%leg)]
   d=defaultdict(list)
   for o in k:d[o['mesh']].append(move(o,t,m))
   for k,l in [(21,22),(22,23),(23,24),(24,25),(25,28),(28,29),(29,30),(23,26),(25,27)]:
    for u,v in itertools.product(d[k],d[l]):
     hit=tree(u,m).overlap(tree(v,m));records[(k,l)].append(len(hit))
 print('bearing contact minimum',lite,{str(k):min(v) for k,v in records.items()})
 return {str(k):[min(v),max(v)] for k,v in records.items()}
if __name__=='__main__':
 (W/'bearings.json').write_text(json.dumps({'Full':bearings(),'Travel':bearings(True)},indent=1))
