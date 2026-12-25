"""Every passenger pose seen in the clip, checked against the route of the carrier."""
from clearance import *
def run_film_probe():
 d=json.loads((W/'Pip.json').read_text())
 spec=json.loads((W/'pip-motion.json').read_text())
 frames=np.memmap(W/'pip-motion.bin',mode='r',dtype='<f4').reshape(spec['n'],-1,3)
 names=spec['names']
 f=[];ids=[];offset=0
 for j,k in enumerate(names):
  part=d['parts'][k]
  ix=np.asarray(part['ix']).reshape(-1,3)
  f.extend((ix+offset).tolist());ids.extend([j]*len(ix))
  offset+=len(part['v'])//3
 assert offset==frames.shape[1]
 face=np.asarray(f)
 c=cos(.091);s=sin(.091)
 a,q=create()
 samples=[];closest=99.;foot=0.;lo=1e9;ceiling=-1e9
 for i in range(133):
  shift,pull=sample(min(108,i))
  atoms,err,assembly=flatten(a,q,shift,pull,i>=114)
  floor=next(j for j,item in enumerate(atoms)if item['layer']=='Wicker'and item['id']==4)
  p=frames[i%len(frames)].copy()
  p=p@np.asarray([[c,s,0],[-s,c,0],[0,0,1]])+np.asarray([0.,.008,FLOOR+shift])
  foot=max(foot,abs(p[:,2].min()-shift-FLOOR))
  height=p[:,2].max()-shift
  lo=min(lo,height);ceiling=max(ceiling,height)
  g=np.empty(len(face),dtype=FMT);g['v']=p[face];g['object']=ids
  send('travel',assembly[assembly['object']!=floor]);send('rider',g)
  answer=gaps([('travel','rider',Z)])[0]
  need(not answer[1],(i,atoms[int(answer[8])],names[int(answer[9])]))
  if answer[0]<closest:
   closest=answer[0];witness=[i,atoms[int(answer[8])]['layer'],names[int(answer[9])]]
  samples.append(answer[0])
  if i%30==0:print('Rider',i,'min gap',closest,flush=True)
 need(closest>.02 and foot<.00002,witness)
 out=dict(checked=len(samples),rider='Pip',sampledClip=spec['clip'],riderLoopKeys=len(frames),clearanceExcludingFloor=closest,
   closestFrame=witness[0],closestPair=witness[1:],groundingError=foot,maximumHeightFromBasketBase=ceiling,throughLift=108,ladderSwap=114)
 write('rider',out)
 print(out)
if __name__=='__main__':run_film_probe()
