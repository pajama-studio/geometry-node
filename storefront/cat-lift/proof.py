"""Read-only mechanical acceptance. Check pose contacts and reject stray faces or fragments."""
from fit import *
from math import degrees
def need(x,u): 
 if not x:raise RuntimeError(str(u))
def write(key,x):
 (W/(key+'.json')).write_text(json.dumps(x,indent=2)+'\n')
def layers(row):
 a=row['solids']
 return Counter((a[i]['layer'],a[j]['layer'])for i,j in row['contacts']if a[i]['layer']!=a[j]['layer'])
def pose_tests(supplied=None,label='motion'):
 b,q=supplied if supplied else create()
 allowed=set(tuple(x.split('/')) for x in ['Gantry/Runners','Gantry/WallBracket','Gantry/Bearings','Gantry/Brake',
 'Wicker/Sling','Sling/LoadLine','PulleyLoad/CrownRope','PulleyReturn/CrownRope','CrownRope/LoadLine','CrownRope/BalanceLine',
 'BalanceLine/Counterweight','Brake/TripCord','PullKnot/TripCord'])
 brake=('PulleyReturn','Brake')
 hist=Counter();contact=Counter();counts=Counter();envelope=np.array([[10.,10.,10.],[-10.,-10.,-10.]])
 bottoms=[1e6,1e6];frames=0;stroke=0
 for open_ladder in (False,True):
  expected=allowed|{('WallBracket','LadderDown'if open_ladder else 'LadderRolled')}
  states=[sample(i)for i in range(109)]
  states+=[(d,s) for d in [0.,.02,.98,1.80,2.20,2.46,MAX_LIFT] for s in (0.,.013,.034,STROKE)]
  for d,s in states:
   row=run(b,q,d,s,open_ladder,'motion')
   symptoms=(row['closedErrors'],row['self'],row['collapsed'])
   need(not any(symptoms),(d,s,symptoms))
   pairs=layers(row)
   need(set(pairs)-{brake}==expected,(d,s,pairs,expected-set(pairs)))
   need(brake not in pairs if s>.004 else True,(d,s,'dragging shoe'))
   if s==0. and d in (0.,RISE):need(brake in pairs,(d,s,'unseated pad'))
   groups=row['components']
   need(len(groups)==(1 if brake in pairs else 2),(d,s,len(groups)))
   a=row['solids']
   if len(groups)==2:
    need(set(a[j]['layer']for j in groups[1])==set(['Wicker','Sling','PulleyLoad','PulleyReturn','LoadLine','CrownRope','BalanceLine','Counterweight']),[d,s])
   for u,v in row['contacts']:
    left,right=a[u],a[v]
    if (left['layer'],right['layer'])==('Brake','TripCord'):
     need(left['id']==8 and right['id']==1,(d,s,'trapped line'))
    if (left['layer'],right['layer'])==brake:need(left['id']==0 and right['palette']=='Leather','rigid contact')
   hist[len(groups)]+=1
   for k in pairs:contact[' / '.join(k)]+=1
   counts[open_ladder]=len(a)
   lo=np.min([t['lo']for t in a],0);hi=np.max([t['hi']for t in a],0)
   envelope[0]=np.minimum(lo,envelope[0]);envelope[1]=np.maximum(hi,envelope[1])
   need(lo[2]>-1e-6 and abs(lo[2])<1e-5,(d,s,lo))
   for ii,k in enumerate(['PullKnot','Counterweight']):
    bottoms[ii]=min(bottoms[ii],min(t['lo'][2]for t in a if t['layer']==k))
   frames+=1
   if s==STROKE:stroke+=1
   if frames%50==0:print('poses',frames,flush=True)
 bounds=[gl(envelope[0]),gl(envelope[1])]
 out=dict(poseCount=frames,animationKeysPerState=109,additionalPosesPerState=len(states)-109,ladderStates=2,
   solids=dict(rolled=counts[False],deployed=counts[True]),test='20 micrometre contact tolerance. Closed oriented solids, non-adjacent self contacts and expected support pairs. Fitted joints, stops and sheave contact are intended.',
   errors=dict(openOrInverted=0,zeroArea=0,internalSelfContacts=0,unexpectedPartPairs=0,detachedHardware=0),
   completeReleaseChecks=stroke,contactsByPose=dict(contact),mechanicalGroups={'shoe on rim':hist[1],'shoe clear':hist[2]},
   sampledEnvelope=dict(min=np.min(bounds,0).tolist(),max=np.max(bounds,0).tolist()),
   minimumGroundHeight=dict(loop=bottoms[0],weight=bottoms[1]),weightStopClearance=round(bottoms[1]-.2405,6))
 write(label,out)
 print('Passed',frames,'poses.',out['sampledEnvelope'],flush=True)
if __name__=='__main__':pose_tests()
