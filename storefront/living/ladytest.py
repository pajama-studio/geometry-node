from anatomy import *
from insects import *
def test(l):
 b=build(1,INDEX[0][2],l)
 items={'cover junction':[],'wing against leg':[],'wing against raised cover':[],'loose':[]}
 for f in range(49):
  r=run(b,transform(b,f/48),key='Lady'+str(l));layers=[s['layer'] for s in r['solids']]
  pairs=[(layers[j],layers[k])for j,k in r['contacts']]
  if len(r['components'])>1:items['loose'].append(f)
  if any(set([a,d])=={'Cover.L','Cover.R'}for a,d in pairs):items['cover junction'].append(f)
  if any(d.startswith('Flight') and a.startswith(('Tibia','Femur','Tarsus'))for a,d in pairs):items['wing against leg'].append(f)
  if f in range(17,32)and any(d.startswith('Flight')and a.startswith('Cover')for a,d in pairs):items['wing against raised cover'].append(f)
 print(l,items,flush=True);return items
if __name__=='__main__':
 report=[test(l)for l in (0,1)];dump(paths(6)[0]/'Verification'/'Ladybird.json',dict(framesPerLevel=49,activeWing=list(range(17,32)),problems=report))
 assert not any(v for r in report for v in r.values())
