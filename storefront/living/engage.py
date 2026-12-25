
"""Label connected supports and contact changes through the action. Production audit, not a physics engine."""
from anatomy import *
def watch(n,i,l=0,s=6,extra=False):
 d,sts,fun=coords(n); b=fun(i,sts[i-1][2],l)
 print('\n',i,sts[i-1][2][0],flush=True)
 seen={};pre=None
 for t in graded(0,1,s)[:-1]:
  rec=run(b,transform(b,t),key=str(os.getpid()))
  a=rec['solids']
  links=set(tuple(sorted((x,y))) for x,y in rec['contacts'] if a[x]['layer']!=a[y]['layer'])
  def label(j):
   return a[j]['layer']+'/'+str(a[j]['id'])+'-'+str(a[j]['code'])+'-'+a[j]['palette']
  if pre is None:
   pre=links
   print('Groups',len(rec['components']),', zero',rec['collapsed'],'self',len(rec['self']))
   for g in rec['components'][:64]:
    print('part',len(g),label(g[0]), [min(a[j]['lo'][k] for j in g)for k in range(3)],[max(a[j]['hi'][k] for j in g)for k in range(3)])
  for k in links:
   seen.setdefault(k,[]).append(t)
 if extra:print('Touching at rest',Counter(tuple(sorted([a[j]['layer']for j in p]))for p in pre))
 for p,times in sorted(seen.items()):
  if len(times)<s:
   print('Changed',*(label(j)for j in p),*[round(t,2) for t in times[:8]])
if __name__=='__main__':
 for i in parse(sys.argv[2]):watch(int(sys.argv[1]),i,int(sys.argv[3]),int(sys.argv[4]),len(sys.argv)>5)

