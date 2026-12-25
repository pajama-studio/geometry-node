"""Studio gauge only. Posed courier meshes used for scale and reach never ship in the prop."""
from proof import *
def rays(v,p,eye):
 # Moller-Trumbore, only the assembly lies between the target and the observer.
 e=np.asarray(unit(eye))
 u=v[:,1]-v[:,0];w=v[:,2]-v[:,0]
 h=np.cross(e,w);a=(u*h).sum(1)
 keep=np.abs(a)>1.e-9
 delta=p-v[:,0]
 x=(delta*h).sum(1)/np.where(keep,a,1)
 q=np.cross(delta,u)
 y=(e*q).sum(1)/np.where(keep,a,1)
 t=(w*q).sum(1)/np.where(keep,a,1)
 ok=keep&(x>=0.)&(x<=1.)&(y>=0.)&(x+y<=1.)&(t>1e-6)
 return np.where(ok)[0]
def kit(b,q,k,d,s,deploy):
 a,err,geo=flatten(b,q,d,s,deploy)
 assert not err
 floor=next(i for i,x in enumerate(a)if x['layer']=='Wicker' and x['id']==4)
 send(k,geo);send(k+'Clear',geo[geo['object']!=floor])
 return a,geo
def occupant(b,q):
 views=[
 ('left',(-3.32,-11.2,4.62)),('right',(4.92,-10.8,5.812)),
 ('yard',(0.,-1.,.7)),('above-left',(-.5,-1.,.96)),('above-right',(.5,-1.,.96))]
 contexts=[(0,0,False),(sample(54)[0],STROKE,False),(RISE,0,True),(MAX_LIFT,STROKE,True)]
 obs=[];free=[];pairs=[];feet={};dims={};elements=[]
 for i,(d,s,open_ladder)in enumerate(contexts):
  key=f'L{i}'
  a,geo=kit(b,q,key,d,s,open_ladder)
  for cat in ['Pip','PipSeat']:
   mesh,mask,layers=readcat(cat,degrees(.091),(0.,.008,FLOOR+d))
   send(key+cat,mesh);pairs.append((key+'Clear',key+cat,Z));elements.append((cat,d))
   points=mesh['v'].reshape(-1,3)
   assert abs(points[:,2].min()-d-FLOOR)<.000001
   dims[cat]=(points.max(0)-points.min(0)).round(5).tolist()
   if not i:
    cr=json.loads((W/(cat+'.json')).read_text())
    t=np.asarray(cr['parts']['Torso']['v']).reshape(-1,3)
    feet[cat]={}
    for paw,pivot in cr['pivots'].items():
     if 'Paw'not in paw:continue
     chosen=t[np.linalg.norm(t[:,[0,2]]-np.array(pivot)[[0,2]],axis=1)<.062]
     feet[cat][paw]=float(round(chosen[:,1].min()-cr['lo'][1],6))
   for part in ('Eye.L','Eye.R','Ear.L','Ear.R'):
    v=mesh['v'][mesh['object']==layers.index(part)].reshape(-1,3)
    p=v.mean(0)if 'Eye'in part else v[np.argmax(v[:,2])]
    for vk,eye in views:
     block=rays(geo['v'],p,eye)
     labels=sorted(set(a[t]['layer']for t in geo['object'][block]))
     obs.append((cat,i,part,vk,labels))
 stats=gaps(pairs);bad=[(a,z[:2])for a,z in zip(elements,stats)if z[1]]
 need(not bad,bad)
 for k in ['Pip','PipSeat']:
  free.append(dict(cat=k,clearanceExcludingFloor=min(z[0]for a,z in zip(elements,stats)if a[0]==k)))
 blocked=[r for r in obs if r[4]]
 print('Views',len(obs),'blocked',len(blocked),blocked[:4],'feet',feet,'free',free,flush=True)
 checks=dict(eyesAndEarTips=dict(count=len(obs),blocked=blocked,observers=[dict(key=k,fromPoint=gl(eye))for k,eye in views]),bodyClearance=free,feetAboveFloor=feet)
 return checks
def swing(b,q):
 # The legible contact still uses one fixed real paw pose, not a game controller.
 key='Boots';deg=-52;pos=(1.2190441157702272,-.5313843105980882,0.)
 d,s=sample(8)
 cat,touch,layers=readcat(key,deg,pos)
 send('Paw',cat[touch]);send('Fur',cat[~touch]);send('Both',cat)
 a=aimed(b,q,s)
 other,loop,paw=gaps([('restLift','Both',Z),('loop','Fur',Z),('loop','Paw',Z)])
 center=b.table(d,s)['PawTarget']['at']
 dist=norm(sub(center,paw[2:5]))
 need(not (other[1]or loop[1]or paw[1]),[other,loop,paw])
 need(paw[0]<.0004 and min(other[0],loop[0])>.012 and dist<.125,(paw,dist))
 print('Reach',other[:2],loop[:2],paw[:2],dist,flush=True)
 watch,_,_=readcat('BootsStay',degrees(-1.5),(1.46,-.925,0.));send('Watch',watch)
 keep=gaps([('L'+str(i),'Watch',Z)for i in range(4)])
 need(not any(x[1]for x in keep),keep)
 return dict(gesture='Boots, Paper chase. One sampled right forepaw, posed at 20/24 s.',propSeconds=8/24,cordStrokeAtPose=s,
  catFeetOrigin=gl(pos),yawY=radians(deg),gap=paw[0],contactOnLoop=gl(paw[2:5]),contactOnPaw=gl(paw[5:8]),distanceToPawTarget=dist,
  nearestOtherSurface=min(other[0],loop[0]),otherPart=layers[int(other[9])],observerClearance=min(x[0]for x in keep),penetrations=0)
def passage(b,q):
 # Rigid fit templates only. Follow a short arc over the dipped lip, then test an in-place turn.
 mesh,_,layers=readcat('Pip',180)
 send('In',mesh)
 turns=[]
 for deg in range(-180,180,10):
  cg,_,_=readcat('Pip',deg)
  key='yaw'+str(deg)
  send(key,cg)
  turns.append(('L0Clear',key,(0.,.008,FLOOR)))
 tg=gaps(turns)
 print('Turn',sum(1 for x in tg if x[1]),min(x[0]for x in tg),flush=True)
 details={}
 for name,start,end,rise,ref in [('Yard',-1.14,.008,0,'L0'),('Loft',.008,1.14,RISE,'L2')]:
  rows=[];steps=100
  for i in range(steps+1):
   t=i/steps
   startHeight=FLOOR if rise else 0.
   z=rise+(lerp(startHeight,.252,smooth(t/.273)) if t<.5 else lerp(FLOOR,.252,smooth((1.-t)/.277)))
   rows.append((ref+'Clear','In',(0.,lerp(start,end,t),z)))
  result=gaps(rows)
  bad=[(i,round(x[0],7),int(x[1]),int(x[8]),layers[int(x[9])])for i,x in enumerate(result)if x[1]]
  print(name,'samples',len(result),'blocked',len(bad),bad[:8],min(x[0]for x in result),flush=True)
  details[name]=dict(samples=len(result),obstructed=len(bad),clearanceExcludingFloor=min(x[0]for x in result),maxFeetHeightRelativeToStop=max(p[2][2]-rise for p in rows))
 details['yawAtCentre']=dict(samples=len(tg),stepDegrees=10,obstructed=sum(1 for x in tg if x[1]),clearanceExcludingFloor=min(x[0]for x in tg))
 return details
if __name__=='__main__':
 b,q=create()
 out=dict(scale=1.2663,probe='Pip and Boots, original skinned game pose samples. All results in metres. Occupant measurements exclude the floor which supports the paws. Fit gauges only, no gameplay physics.',fit=occupant(b,q),paw=swing(b,q),openings=passage(b,q))
 need(not out['fit']['eyesAndEarTips']['blocked'],'occluded')
 need(all(x['obstructed']==0 for x in out['openings'].values()),'passage')
 write('clearance',out)
