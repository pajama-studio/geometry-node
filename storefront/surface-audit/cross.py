from report import *
from itertools import product
def main(mode='structures'):
 world=json.load(open(W/'complete.json'))
 index=collections.defaultdict(list)
 for v in ['game',mode if mode in ('grove','field') else 'live-trees']:
  for a in data(v):
   if a['level'].startswith('Motion'):continue
   for name in (a['aliases']+[a['source']] if v=='live-trees' else a['aliases']):
    index[name].append([a['id'],a['level']])
 work=[]
 for i,p in enumerate(world['pairs']):
  a,s,t=p['a'];b,r,v=p['b'];x,y,z=p['rel']
  live=b.startswith('tree/')
  if live==(mode=='structures'):continue
  sy=1.
  if live and mode=='grove':
   _,k,variant=b.split('/')
   b='%03d'%(int(k)+1);sy=1.027 if int(variant) else .973
  assert index[a] and index[b],(i,a,b)
  for (first,la),(second,lb) in product(index[a],index[b]):
   key=first+'-'+str(s)+'-'+str(t)
   work.append([key,first,s,t,second,r,v,sy,x,y,z,i,la,lb])
 work.sort()
 out=W/('cross-'+mode)
 with out.with_suffix('.txt').open('w') as tests,out.with_suffix('.jobs').open('w') as meta:
  for j,e in enumerate(work):
   print(j,*e[:11],file=tests)
   print(*e[11:],file=meta)
 print(mode,len(work),'placements',flush=True)
if __name__=='__main__':main(sys.argv[1])
