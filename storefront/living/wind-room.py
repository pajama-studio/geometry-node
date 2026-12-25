"""Verify display bases against the union of all ten sway settings. Stress-test changed motions."""
from gustcheck import *
from itertools import combinations
import stage10
def supports():
 v=paths(10)[0]/'Verification'
 union,movie=map(lambda f:json.loads((v/f).read_text()),('Wind-limits.json','Examples.json'))
 bases={}
 def capture(n,k,b):
  vertices=transform(b,0)
  record=run(b,vertices,key='pad'+str(os.getpid()),verbose=False)
  bases[k]=record['solids']
 stage10.emit=capture;stage10.build()
 result=[]
 for ex in movie:
  boxes=[]
  for r in ex['slots']:
   a=r['rotate'];c,s=cos(a),sin(a);M=np.array(((c,0,s),(0,1,0),(-s,0,c)))
   lo,hi=np.array(union[f"{r['id']:03}-{r['level']}"]['bounds'])*r['size']
   p=M@((lo+hi)/2)+np.asarray(r['offset']);d=abs(M)@((hi-lo)/2)
   boxes.append((r['id'],p-d,p+d))
  gaps=[];touch=[]
  for i,l,h in boxes:
   for o in bases[ex['base']]:
    x,y,z=o['lo'];u,w,t=o['hi']
    d=np.minimum(h,[u,t,-y])-np.maximum(l,[x,z,-w])
    if d.min()>.00003:touch.append((i,o['code'],o['palette']))
  for ((i,l,h),(j,r,t))in combinations(boxes,2):gaps.append(float(np.linalg.norm(np.maximum(0,np.maximum(l,r)-np.minimum(h,t)))))
  assert min(gaps)>0 and not touch,(ex['name'],min(gaps),touch)
  result.append(dict(name=ex['name'],minimumBoxGapM=min(gaps),pairs=len(gaps),decorationHits=touch))
  print('Clearances',result[-1],flush=True)
 return result
if __name__=='__main__':
 v=paths(10)[0]/'Verification';m=json.loads((v/'Index.json').read_text())
 bases=supports();sets=[]
 for gain in (100,10,30,70):
  run_check(range(1,26),[0,1],gain)
  recs=[json.loads(f.read_text()) for f in sorted((v/('Wind'if gain==100 else 'Wind-'+str(gain))).glob('*.json'))]
  assert len(recs)==(50 if gain==100 else 42)
  assert all(r['sha256']==m['items'][r['subject']-1]['files'][str(r['lod'])]['sha256']and len(r['keys'])==49 for r in recs)
  issues=[(r['subject'],r['lod'],r['issues'][:2]) for r in recs if r['issues']]
  print('Result',gain,'issues',issues,flush=True)
  sets.append(dict(gain=gain,subjects=len(recs),poses=sum(len(r['keys'])for r in recs),issues=issues))
 dump(v/'Wind-room.json',dict(sets=sets,bases=bases))
 assert not any(k['issues']for k in sets)
