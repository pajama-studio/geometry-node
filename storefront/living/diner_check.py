from anatomy import *
def guard(i,m,samples=13):
 d,rec,fn=coords(4);b=fn(i,rec[i-1][2],m)
 observed=Counter();problem=Counter()
 for t in np.linspace(0,1,samples,endpoint=False):
  r=run(b,transform(b,t),key='service'+str(os.getpid()))
  for u,v in r['contacts']:
   a,c=[r['solids'][j]for j in (u,v)]
   if a['layer']==c['layer']:continue
   key=' - '.join(q['layer']+'.'+q['palette']+'@'+q['code'].split(':')[-1]for q in (a,c))
   observed[key]+=1
  if r['self']:problem['self']+=1
  if len(r['components'])>1:problem['apart']+=1
 print(i,m,'problems',dict(problem),'\n'+'\n'.join(k+' '+str(v)for k,v in observed.items()),flush=True)
 return dict(id=i,lod=m,steps=samples,observed=observed,problems=problem)
if __name__=='__main__':
 ids=parse(sys.argv[1])if len(sys.argv)>1 else None
 tests=[guard(i,l,int(sys.argv[3])if len(sys.argv)>3 else 13) for i in range(1,26)if not ids or i in ids for l in range(int(sys.argv[2])if len(sys.argv)>2 else 2)]
 if not ids and len(tests)==50:dump(paths(4)[0]/'Verification'/'Moving-interfaces.json',tests)
