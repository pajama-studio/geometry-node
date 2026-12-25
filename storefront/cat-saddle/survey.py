"""Read the actual in-game assets after the model's yaw and uniform scale have been applied."""
from pathlib import Path
from collections import defaultdict
import os,numpy as np,json
W=Path(os.environ['W'])
def local(key):return json.loads((W/(key+'.json')).read_text())
def pieces(blob):
 for j,m in enumerate(blob['geometry']):
  vs,idx=np.unique(np.array(m['v']).reshape(-1,3),axis=0,return_inverse=True)
  f=idx.reshape(-1)[np.array(m['ix']).reshape(-1,3)]
  group=list(range(len(vs)))
  def find(k):
   while k!=group[k]:k=group[k]
   return k
  for a,b,c in f:
   i=find(a)
   for k in (b,c):
    r=find(k)
    if r!=i:group[r]=i
  sets=defaultdict(list)
  for i,t in enumerate(f):sets[find(t[0])].append(i)
  for s,subset in enumerate(sets.values()):
   pts=vs[f[subset]]
   yield dict(mat=m['mat'],mesh=j,sub=s,tri=pts,lo=pts.min(axis=(0,1)),hi=pts.max(axis=(0,1)))
if __name__=='__main__':
 def num(x):return ','.join('%g'%k for k in np.round(x,6))
 for p in pieces(local('skiff')):
  a,b=p['lo'],p['hi']
  if np.all(b>[-.335,.335,-.38])and np.all(a<[.335,.705,.38]):print(p['mesh'],p['sub'],p['mat'],num(a),num(b))
 for key in ('seat','watch'):
  r=local(key)
  print(key)
  for name,v in r['parts'].items():
   pv=np.array(v['v']).reshape(-1,3)
   pv[:,1]-=r['lo'][1]
   if name in ['Tail','Torso','Bib','Head']:
    print(name,num(pv.min(0)),num(pv.max(0)))
    if name=='Tail':
     for z in np.arange(-.44,-.15,.04):
      inside=pv[np.abs(pv[:,2]-z)<.021]
      if len(inside):print(round(z,3),num(inside.min(0)),num(inside.max(0)))
    else:
     feet=pv[pv[:,1]<.006]
     if len(feet):print('level',num(feet.min(0)),num(feet.max(0)))

