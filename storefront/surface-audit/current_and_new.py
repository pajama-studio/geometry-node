from report import *
from itertools import product
from pathlib import Path
import os,subprocess
def run(mode):
 dst=W/('cross-'+mode)
 src='candidate' if mode in ['assembled','proposed-ground','proposed-field'] else 'game'
 q=json.load(open(W/'complete.json'))
 db=collections.defaultdict(list)
 for tag in [src,'field','extras' if src=='candidate'else'ancillary']:
  for r in data(tag):
   if r['level'].startswith('Motion'):continue
   for a in r['aliases']:db[a].append((r['id'],r['level']))
 if 'ground' in mode:
  # Ground vs buildings, trees and every other static placement in the harbour.
  jobs=[dict(a=['Quay blocks',1,0],b=[p['key'],p['scale'],p['turn']],rel=[p['x'],p['y'],p['z']],city='0,0')for p in json.load(open(W/'harbour.json')) if p['key']in db]
 else:jobs=q['pairs']
 work=[]
 for i,e in enumerate(jobs):
  a,k,u=e['a'];b,l,v=e['b'];x,y,z=e['rel']
  if mode=='assembled'and b.startswith('tree/'):continue
  if mode=='proposed-field'and not b.startswith('tree/'):continue
  if src=='candidate' and b=='garden/Arch-Trellis' and e['city']=='0,0':
   if 'ground' in mode:x,y,z=-25.45,0.,-3.
   else:assert a=='rail/Tea-House';x,y,z=6.25,0.,-3.
   l=.84;v=np.pi/2
  assert db[a] and db[b],(a,b)
  for (ma,la),(mb,lb)in product(db[a],db[b]):
   key=ma+'-'+str(k)+'-'+str(u)
   work.append([key,ma,k,u,mb,l,v,1,x,y,z,i,la,lb])
 work.sort()
 with dst.with_suffix('.txt').open('w') as tests,dst.with_suffix('.jobs').open('w') as meta:
  for j,e in enumerate(work):
   print(j,*e[:11],file=tests);print(*e[11:],file=meta)
 print(mode,len(work),'tests',flush=True)
 with dst.with_suffix('.txt').open() as input:
  subprocess.run([str(W/'contact'),str(W/'meshes'),str(dst)],stdin=input,check=True)
 c=np.loadtxt(dst.with_suffix('.stats'),delimiter=',')
 assert len(c)==len(work)
 print(mode,c[:,5::4].sum(0).astype(int).tolist(),flush=True)
 if 'ground'in mode:dst.with_suffix('.json').write_text(json.dumps(jobs))
if __name__=='__main__':
 for m in sys.argv[1:]:run(m)
