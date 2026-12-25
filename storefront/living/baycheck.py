from anatomy import *
import itertools, importlib
def recompute(n):
 out,job=paths(n);v=out/'Verification';F=json.loads((v/'Footprints.json').read_text());exs=json.loads((v/'Examples.json').read_text())
 for ex in exs:
  boxes=[]
  for r in ex['slots']:
   a=r['rotate'];c,s=cos(a),sin(a);M=np.array(((c,0,s),(0,1,0),(-s,0,c)))
   l,h=np.array(F['models'][f"{r['id']:03}-{r['level']}"]['swept'])*r['size']
   p=M@((l+h)/2)+np.asarray(r['offset']);d=abs(M)@((h-l)/2)
   boxes.append((r['id'],p-d,p+d))
  yield boxes
def test(n=3):
 out,job=paths(n);v=out/'Verification'
 stage3=importlib.import_module('stage'+str(n))
 groups=[];fail=0;summary=[]
 def capture(n,k,b):
  vertices=transform(b,0);record=run(b,vertices,key='bay'+str(os.getpid()),verbose=False)
  groups.append(record['solids'][3:] if n==3 else record['solids'])
  print(k,'joins',len(record['components']),'open',len(record['closedErrors']),'self',len(record['self']),'unsupported',','.join(record['solids'][c[0]]['code']+'-'+record['solids'][c[0]]['palette']for c in record['components'][1:])[:180])
  summary.append(dict(name=k,components=len(record['components']),open=len(record['closedErrors']),selfHits=len(record['self'])))
 stage3.emit=capture;stage3.build()
 for a,(s,boxes)in enumerate(zip(groups,recompute(n))):
  bad=Counter();pairs=[]
  for id,l,h in boxes:
   for obj in s:
    x,y,z=obj['lo'];u,w,t=obj['hi']
    d=np.minimum(h,[u,t,-y])-np.maximum(l,[x,z,-w])
    if d.min()>.00003:bad[f"{id} {obj['palette']}"]+=1
  for ((i,l,h),(j,r,t)) in itertools.combinations(boxes,2):
   d=np.minimum(t,h)-np.maximum(r,l)
   if d.min()>.00003:pairs.append((i,j,d.min()))
  print(a,'boxes',pairs,dict(bad));summary[a].update(pairs=pairs,decoration=dict(bad))
 if n in [9,10]:
  dump(v/'Plinths.json',dict(bases=summary))
  return summary
 room=[]
 for j in ([-.374,.374] if n==6 else [-.511,.511] if n==3 else [-2.17,2.17] if n==5 else [-.391,.391]):
  for i in ([-.748,0,.748] if n==6 else [-1.027,0,1.027] if n==3 else [-4.351,0,4.351] if n==5 else [-.797,0,.797]):
   dist=[] if n==3 else [(.3865,'Top edge')if j<0 else (.3955,'Top edge')]
   if n==6:dist=[(.316,'Sawn edge')]
   if n==5:dist=[(min(6.92-abs(i),4.705-abs(j)),'Plank end')]
   for obj in groups[3]:
    x,y,z=obj['lo'];u,w,t=obj['hi']
    if n==6 and t<=([.341,.417,.329,.206,.186,.229][len(room)]+.00001):continue
    if n==5 and t<=.66001:continue
    if n==4 and t<=(1.36001 if j<0 else .94001):continue
    d=math.hypot(max(x-i,i-u,0),max(-w-j,j+y,0))
    dist.append((d,obj['palette']))
   room.append(min(dist))
 print('minimum decorative clearance from slots',room)
 dump(v/'Plinths.json',dict(bases=summary,slotDistance=room))
if __name__=='__main__':test(int(sys.argv[1])if len(sys.argv)>1 else 3)

