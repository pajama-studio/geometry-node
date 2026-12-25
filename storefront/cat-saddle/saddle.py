"""Bellwater skiff pad. Build in Blender metres, with +X port, -Y to the bow and Z up."""
import os,sys,math,json,hashlib,struct
from pathlib import Path
sys.path.append(os.environ['LIFT'])
import build as shop
from rig import *
import numpy as np
TOP=.122
SHOE=.034
CENTER=.283
NAME='Bellwater-Cat-Saddle'
MAIN='BellwaterCatSaddle'
P.update(
 Keel='673621',Oiled='A95A31',Teak='B5683C',Tear='C77D49',Honeywood='CD8752',
 Sap='D9955F',Heartwood='945033',Long='B16A3E',Bronzed='AC5F39',Barkwood='834026',
 Cloth='104E47',GreenTop='18594E',GreenMid='18554F',GreenFold='144D46',GreenBottom='0C3937',GreenSeam='155147',
 Flax='F5E5BF',Shade='D6BE94',Pale='FFF1D2',
 BrassRed='B65F38',Copper='DE8D52',RimLight='F3B776',Cut='81442D',Aged='9C4E2F',
 Vermilion='CF4024',RedSide='932F20',Orange='ED6337',RedFibre='E85730',Hem='F17D51')
HARD={'BrassRed','Copper','RimLight','Cut','Aged'}
METAL.update(HARD)
FIBRE.update(['Flax','Shade','Pale','Cloth','GreenTop','GreenMid','GreenFold','GreenBottom','Vermilion','RedSide','Orange','RedFibre','Hem'])
# Vertices are local to the named anchor. True zero pivots are retained in the GLB.
class Saddle(Studio):
 def __init__(self):
  super().__init__(MAIN)
  self.nodes[MAIN]['note']='Bottom centre on the thwart. Y is up in the GLB. Positive Z is the bow.'
  self.origins={MAIN:Z}
 def mount(self,name,world,parent,caption):
  self.add(name,sub(world,self.origins[parent]),parent,caption)
  self.origins[name]=world
 @contextmanager
 def build_at(self,key,world,parent,caption):
  self.mount(key,world,parent,caption)
  with self.at(scale(world,-1),layer=key):yield
 def shell(self,rings,mats,close=True,soft=True):
  # Sew each solid explicitly. Fan caps keep the scooped stern open in projection.
  n=len(rings[0]);h=len(rings)
  assert all(len(r)==n for r in rings)
  vs=[v for row in rings for v in row]
  faces=[];mat=[];s=[]
  for i in range(h-int(close)):
   a=i*n;b=((i+1)%h)*n
   for j in range(n):
    k=(j+1)%n
    faces.append((a+j,a+k,b+k,b+j))
    mat.append(mats(i,j)if callable(mats)else mats[i])
    s.append(soft(i,j)if callable(soft)else soft)
  if close:
   for first,label in [(0,mat[0]),(n*(h-1),mat[-1])]:
    index=len(vs)
    vs.append(tuple(np.mean(vs[first:first+n],axis=0)))
    for i in range(n):
     x,y=first+i,first+(i+1)%n
     faces.append((index,y,x)if first==0 else(index,x,y))
     mat.append(label);s.append(False)
  # Consistent outward winding even for the mirrored cheek.
  p=np.asarray(vs);q=p[np.array([f[:3]for f in faces])]
  def signed(q):return np.sum(np.cross(q[:,0],q[:,1])*q[:,2])
  volume=signed(q)
  quad=[(f[0],f[2],f[3])for f in faces if len(f)==4]
  if quad:volume+=signed(p[np.array(quad)])
  assert abs(volume)>1.e-11
  if volume<0:faces=[(f[0],*reversed(f[1:]))for f in faces]
  self.raw(vs,faces,mat,s)
def plan(w,front,back,r,cut,depth,offset=0.,phase=0.):
 # A shallow, broad U on the stern side, blended into two round shoulders.
 d=offset
 def arc(x,y,start):
  return [(x+(r-d)*cos(k),y+(r-d)*sin(k)) for k in graded(start,start+pi/2,6)]
 x=w-r
 shape=[]
 shape+=arc(x,-front+r,-pi/2)
 shape+=[(w-d,y)for y in [-.142,0.,.125]]
 shape+=arc(x,back-r,0)
 for t in graded(1,-1,16)[1:-1]:
  u=x*t
  notch=(.5+.5*cos(pi*min(1.,abs(u)/cut)))**1.35
  shape.append((u,back-d-depth*notch))
 shape+=arc(-x,back-r,pi/2)
 shape+=[(-w+d,y)for y in [.125,0.,-.142]]
 shape+=arc(-x,-front+r,pi)
 shape+=[(-.132,-front+d),(0.,-front+d),(.132,-front+d)]
 return shape
def pan_plan(offset):return plan(.315,.355,.355,.094,.213,.070,offset)
def textile_plan(offset):return plan(.251,.331,.330,.087,.162,.057,offset)
def deck(b):
 with b.build_at('TeakPan',Z,MAIN,'Low laminated teak sole. Flat underside at the origin.'):
  rings=[]
  for d,z in [(.009,0.),(.0045,.0012),(.0011,.0043),(0.,.009),(0.,.0128),(.0007,.0138),
              (.0004,.0162),(0.,.0173),(0.,.026),(.0009,.03),(.0036,.033),(.0085,SHOE),(.012,SHOE)]:
   rings.append([(x,y,z)for x,y in pan_plan(d)])
  b.shell(rings,['Heartwood','Oiled','Teak','Tear','Long','Barkwood','Long','Teak','Tear','Honeywood','Tear','Teak'])
def upholstery(b):
 anchor=(0.,0.,SHOE)
 with b.build_at('Cushion',anchor,MAIN,'Removable deep lake green marine canvas pad.'):
  rings=[]
  specs=[(.021,.0326),(.013,.0343),(.006,.0395),(.0018,.05),(0.,.070),(.0005,.091),(.0029,.102),
         (.0064,.110),(.0123,.1166),(.0176,.1198),(.0194,.1204),(.0216,.1188),(.0233,.1208),(.0276,TOP),(.0332,TOP)]
  for d,z in specs:
   rings.append([(x,y,z) for x,y in textile_plan(d)])
  b.shell(rings,['GreenBottom','GreenFold','Cloth','Cloth','Cloth','Cloth','GreenMid','GreenMid','GreenTop','GreenTop','GreenSeam','GreenSeam','GreenTop','GreenTop'])
 with b.build_at('Piping',anchor,'Cushion','Narrow ivory welt follows the shoulder and the tail scoop.'):
  # The welt bites into the upper seam all the way around.
  rings=[]
  for j in range(8):
   a=j*pi/4
   rings.append([(x,y,.104+.0044*sin(a)) for x,y in textile_plan(.0021-.0044*cos(a))])
  b.shell(rings,['Flax','Pale','Flax','Flax','Shade','Shade','Shade','Flax'],False)
 b.mount('PawPlane',(0.,0.,TOP),'Cushion','Foot origin. Flat rectangle X ±0.14 m, GLB Z -0.23 to +0.29 m.')
 b.mount('TailExit',(0.,.273,TOP),'Cushion','Centre of the low opening at the stern. The tail can curl to either side.')
def shape(u):
 t=min(1.,abs(u)/.293)
 crest=.048+.113*(max(0.,1-t*t)**1.72)+.004*sin((u+.019)*11)
 outer=.315-.012*smooth((-u-.036)/.115)-.027*smooth((abs(u)-.184)/.119)
 inner=.2586-.011*smooth((abs(u)-.233)/.066)
 return inner,outer,crest
def rail(b,side):
 label='PortCheek'if side>0 else'StarboardCheek'
 with b.build_at(label,(side*CENTER,0.,SHOE),MAIN,'Low curved teak rim. Both ends taper down into the pan.'):
  rings=[]
  for y in [-.302,-.298,-.289,-.276,-.255,-.23,-.20,-.169,-.154,-.137,-.12,-.103,-.079,-.05,-.022,0.,.021,.047,.076,.106,.139,.17,.198,.224,.248,.268,.285,.294,.297]:
   inside,out,h=shape(y)
   if y<-.297 or y>.293:
    k=clamp((abs(y)-.292)/.010)
    inside+=.003*k;out-=.002*k;h-=.006*k
   corner=min(.012,(out-inside)*.244,(h-.032)*.47)
   u,v=inside+corner,out-corner
   lower=.032
   # Section starts at the lower inside rebate and goes over the broad varnished round.
   marks=[(inside+.002,lower),(inside,lower+.002),(inside,h-corner),
          (inside+.087*corner,h-.526*corner),(inside+.36*corner,h-.207*corner),(u,h),
          (v,h),(out-.36*corner,h-.207*corner),(out-.087*corner,h-.526*corner),
          (out,h-corner),(out-.00052,lerp(lower,h-corner,.64)),(out-.00065,lerp(lower,h-corner,.49)),
          (out-.00015,lerp(lower,h-corner,.28)),(out-.0001,lower+min(.0028,(h-corner-lower)*.12)),(out-.0029,lower)]
   rings.append([(x*side,y,z)for x,z in marks])
  colors=['Heartwood','Oiled','Teak','Tear','Honeywood','Tear','Honeywood','Tear','Teak','Teak','Long','Teak','Oiled','Bronzed','Heartwood']
  b.shell(rings,lambda i,j:colors[j])
def build_model():
 b=Saddle()
 deck(b)
 for side in SIDES:rail(b,side)
 upholstery(b)
 fittings(b)
 return b

LASH=-.148
def fitting_path(y):
 inside,out,h=shape(y)
 corner=min(.012,(out-inside)*.244)
 xL=inside+corner
 xR=out-corner
 curve=[(.235,.033,0.,1.),(.245,.033,0.,1.),(.252,.034,-.5,.866),(.256,.037,-.8,.6)]
 for z in [.043,lerp(.043,h-corner,.55),h-corner]:
  curve.append((inside,z,-1.,0.))
 for u in graded(pi,pi/2,5)[1:]:
  curve.append((xL+corner*cos(u),h-corner+corner*sin(u),cos(u),sin(u)))
 curve.append((xR,h,0.,1.))
 for u in graded(pi/2,0,5)[1:]:
  curve.append((xR+corner*cos(u),h-corner+corner*sin(u),cos(u),sin(u)))
 for z in [.087,.071,.057,.0528,.051,.047]:curve.append((out-.0004,z,1.,0.))
 return curve
def fitting(b):
 # Short turned-under webbing tab, tucked under the cushion and fastened to the outside face.
 with b.build_at('Tie',(CENTER,LASH,.073),'PortCheek','Short vermilion webbing keeper. Copper snap faces outboard.'):
  profile=[(-.0178,.0029),(-.0163,.0043),(-.0148,.0044),(0.,.0046),(.0148,.0044),(.0163,.0043),
           (.0178,.0029),(.0178,.00015),(.0163,-.0008),(-.0163,-.0008),(-.0178,.00015)]
  edges=[]
  for dy,th in profile:
   y=LASH+dy;line=fitting_path(y)
   seq=[]
   for j,(x,z,dx,dz)in enumerate(line):
    if j==len(line)-1:z+=.0021*abs(dy)/.0178
    seq.append((x+th*dx,y,z+th*dz))
   edges.append(seq)
  ring=list(zip(*edges))
  def tint(i,j):
   if j>=6:return 'RedSide'
   if i==len(ring)-3:return 'Hem'
   return 'Orange'if j in (0,5)else'RedFibre'if j in (1,4)else'Vermilion'
  b.shell(ring,tint)
def button(b,at,axis,r):
 u,v,k=side_frame(axis,(0.,1.,0.))
 with b.at(at,axes=(u,v,k)):
  sec=[(-.00295,.70),(-.00145,1.0),(.00048,1.0),(.00153,.92),(.00185,.78),
       (.00186,.69),(.00297,.655),(.00427,.545),(.0052,.370),(.00548,.194)]
  b.shell([[(r*fx*x,r*fx*y,z)for x,y in circ(12)] for z,fx in sec],
      ['Cut','Aged','BrassRed','Copper','Aged','BrassRed','Copper','RimLight','Copper'])
def fittings(b):
 fitting(b)
 with b.build_at('CopperPins',(0.,0.,SHOE),MAIN,'Four peened copper heads and the fastening on the webbing.'):
  for side in SIDES:
   for y in [-.063,.117]:
    inside,out,h=shape(y)
    slope=(shape(y+.0005)[2]-shape(y-.0005)[2])/.001
    button(b,((inside+out)*.5*side,y,h-.00051),unit((0.,-slope,1.)),.0116)
  slope=(shape(LASH+.001)[1]-shape(LASH-.001)[1])/.002
  button(b,(shape(LASH)[1]+.00383,LASH,.070),unit((1.,-slope,0.)),.0124)
 b.mount('Bow',(0.,-.355,.021),MAIN,'GLB positive Z points along the boat toward the bow.')
if __name__=='__main__':
 b=build_model()
 print('Triangles',b.ntri())
 for k,e in b.layers.items():
  pts=np.array(e.v)+np.array(b.origins[k])
  print(k,len(e.atom),e.triangles(),pts.min(0).round(5),pts.max(0).round(5))

