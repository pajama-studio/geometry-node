"""Test closed oriented shells, nonadjacent contacts, joins and animated part travel."""
from verify import *
from controls import *
from catalog import *
import itertools
def poses(key,full=False):
 controls,bindings=defs(key)
 lo=[v['min']for v in controls.values()];hi=[v['max']for v in controls.values()]
 allposes=[{k:v['rest']for k,v in controls.items()}]
 allposes += [dict(zip(controls,p))for p in itertools.product(*zip(lo,hi))]
 count=52 if full else 5
 if full:
  for i in range(1,count):
   allposes.append(dict(zip(controls,np.asarray(lo)+(np.asarray(hi)-np.asarray(lo))*i/count)))
  if key=='ScratchTree':allposes += [dict(Lift=i*.01,Pull=.08*(i%2),Release=int(i>0))for i in range(79)]
  if key=='FishLatch':allposes += [dict(Open=v)for v in (.2499,.2501,.25)]
 allposes += [example(key,i/count)for i in range(count+1)]
 return allposes
def cross(row):
 atoms=row['solids']
 pairs=Counter()
 for i,j in row['contacts']:
  if atoms[i]['layer']==atoms[j]['layer']:continue
  def lab(k):
   a=atoms[k];return a['layer']+'/'+a['code'].split(':')[-1]+'·'+a['palette']
  pairs[(lab(i),lab(j))]+=1
 return pairs
def check_case(key,lite,full=False,verbose=False):
 b=KITS[key](bool(lite)).center()
 seen=set();pairs=Counter();groups=Counter();starts=poses(key,full);extremes=[]
 problems=[]
 for i,p in enumerate(starts):
  row=run(b,evaluate(b,p),key='test-'+key)
  bad=(row['closedErrors'],row['self'],row['collapsed'])
  if any(bad):problems.append([i,bad])
  if any(bad) and verbose:print('fail',key,lite,i,bad[0][:4],bad[1][:3],bad[2])
  atoms=row['solids']
  if verbose and any(bad):print([atoms[v[0]] for v in bad[1][:2]])
  lo=np.min([v['lo']for v in atoms],axis=0);hi=np.max([v['hi']for v in atoms],axis=0)
  extremes.extend([lo,hi]);pairs.update(cross(row))
  signature=[]
  for g in row['components']:
   signature.append(' '.join(sorted(set(atoms[j]['layer']for j in g)))+' ('+str(len(g))+')')
  groups[' | '.join(signature)]+=1
  if verbose:
   for g in row['components']:
    if len(g)<=3:
     a=atoms[g[0]];k=(a['layer'],a['id'],a['code'],a['palette'])
     if k not in seen:seen.add(k);print('loose?',k)
  if any(bad):break
 ext=bounds([gl(v)for v in extremes])
 out=dict(name=key,lite=bool(lite),poses=i+1,solids=len(atoms),triangles=b.ntri(),groups=groups,issues=problems,contacts={' vs '.join(k):v for k,v in pairs.items()},envelope=ext)
 print(key,'L' if lite else'H',len(atoms),i+1,len(problems),'issues',lo[2], 'lowest',len(groups),'sets',flush=True)
 if verbose:
  print(groups)
  for k,v in pairs.items():print(v,*k)
 return out
if __name__=='__main__':
 args=sys.argv[1:]
 for key in (list(KITS) if 'all' in args else [k for k in args if k in KITS]):
  for lite in (False,True):
   r=check_case(key,lite,'--full'in args,'-v'in args)
   (W/(key+('-Lite' if lite else '')+'-structure.json')).write_text(json.dumps(r,indent=2))
