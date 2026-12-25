"""Measure inter-part contacts at normal playback phases. Include actual unsupported pieces."""
from anatomy import *
import re
def trace(n,i,level,steps):
 d,items,builder=coords(n);b=builder(i,items[i-1][2],level)
 freqs=Counter();separate=Counter();faults=Counter()
 for t in np.arange(steps)/steps:
  r=run(b,transform(b,t),key='move'+str(os.getpid()))
  def name(j):
   item=r['solids'][j]
   return re.sub(r'-?[0-9]+$','',item['layer'])+' '+item['palette']+' '+item['code'].split(':')[-1]
  found={name(u)+' / '+name(v)for u,v in r['contacts'] if r['solids'][u]['layer']!=r['solids'][v]['layer']}
  freqs.update(found)
  separate.update(set(name(v[0])for v in r['components'][1:]))
  if r['self']or r['closedErrors']or r['collapsed']:faults[str(t)]+=1
 print(i,level,'issues',dict(faults),dict(separate),flush=True)
 return dict(id=i,lod=level,samples=steps,errors=faults,separated=separate,contacts=freqs)
if __name__=='__main__':
 n=int(sys.argv[1]);ids=parse(sys.argv[2]);steps=int(sys.argv[3]);levels=parse(sys.argv[4])if len(sys.argv)>4 else None
 target=paths(n)[0]/'Verification'/'Action-interfaces';target.mkdir(parents=True,exist_ok=True)
 for i,g,s in coords(n)[1]:
  if ids and i not in ids:continue
  for l in range(coords(n)[0]['levels']):
   if levels and l not in levels:continue
   dump(target/f'{i:03}-{l}.json',trace(n,i,l,steps))

