from village import *
from quay import boat
from signs import signals
from engine import machinery
from waterfront import shore,stalls
from townlife import street,garden
def models():
 m={**beacons(),**dock(),**pieces(),**shops(),**groves(),**machinery(),**shore(),**stalls(),**signals(),**boat(),**street(),**garden()}
 assert sorted(m)==list(range(1,101))
 return dict(sorted(m.items()))
SHOPS=[(-10.65,-8.364,-.263),(9.965,-8.371,.07),(-14.82,1.664,-1.42),(12.757,7.248,2.59),(-7.86,9.65,-2.97),(17.293,-3.581,.879)]
TREES=[(91,-15.89,-7.904),(91,5.268,-11.081),(91,12.025,1.449),(91,-2.997,13.821),(92,-9.9,-2.426),(92,8.134,5.958),(92,-16.545,6.579),(92,5.761,9.59),(92,15.208,-8.47),(92,-5.651,-9.883),(92,16.218,3.452)]
def layout():
 items=[]
 def use(n,co=Z,a=0,q=None):
  items.append(node('Unit_%03d_%03d'%(n,len(items)),co,q or yaw(a),n,'Hull',GROUPS[(n-1)//10]))
 def at(n,x,y,a=0,z=0):use(n,(x,y,DECK+z),a)
 def local(n,spot,c,a=0,q=None):
  x,y,ang=spot
  use(n,plus((x,y,DECK),qvec(yaw(ang),c)),q=qmul(yaw(ang),q or yaw(a)))
 for i in (11,12,13):at(i,0,0)
 at(18,0,0,z=-8.71)
 at(14,0,-4.937)
 for i,z in [(1,0),(2,HEIGHT),(3,HEIGHT+.83),(5,HEIGHT+.83+5.1),(6,HEIGHT+.83+5.1+3.37)]:use(i,(0,0,MAIN+z))
 for i,p,a in [(7,WEST,-.714),(8,NORTH,pi),(9,EAST,.692)]:
  use(i,p,a);at(i+8,*p[:2],a)
 for s in [-1,1]:
  a=s*pi/2
  at(19,s*(RX-.073),0,a)
  if s==-1:at(10,s*(RX+5.57),0,a)
  else:
   at(57,RX+5.315,.651,a)
   at(57,RX+5.315,-.651,a)
   at(96,RX+5.315,-.651,-.238,.582)
  at(73,s*(RX+2.876),-1.09,0,.646)
  at(90,s*23.072,-2.031)
  at(90,s*23.072,2.031)
 for a in [.534,-.534,pi+.534,pi-.534]:
  v,q=mount(a);use(40,v,q=q)
 for i,(x,y,a) in enumerate(SHOPS):
  at(41+i,x,y,a)
  if i in [0,2,4]:local(48,SHOPS[i],(.932 if i==0 else .73,-[1.895,0,1.94,0,2.1][i]-.143,2.91))
  if i in [1,2,3,5]:local(50,SHOPS[i],(.739,-[1.895,2.05,1.94,2.2,2.1,1.815][i]-.247,.357))
 local(81,SHOPS[1],(0,-2.046,6.676))
 local(82,SHOPS[0],(-1.754,-2.248,2.967))
 local(49,SHOPS[2],(-1.294,0,4.778))
 local(67,SHOPS[2],(-1.294,0,6.63))
 local(97,SHOPS[5],(0,-2.364,4.695),q=tilt(pi/2))
 local(93,SHOPS[0],(-2.777,-2.858,0))
 local(93,SHOPS[1],(-2.251,-2.983,0))
 local(93,SHOPS[3],(-2.149,-2.918,0))
 local(96,SHOPS[1],(.0,-.896,7.906),.239)
 local(96,SHOPS[0],(.095,-2.595,2.7225),q=qmul(tilt(.396),yaw(.771)))
 for i,x,y in TREES:
  if i==91:at(94,x,y,atan2(y,x)+1.53 if x!=5.268 else 1.247)
  at(i,x,y,0,.14 if i==91 else 0)
 # Going ashore. The wide centre route leads to the stair.
 at(64,0,-15.704,.0)
 at(70,-2.628,-13.558,.117)
 at(83,2.755,-13.818,.313)
 for s in [-1,1]:
  at(90,s*2.16,-7.573)
  at(90,s*2.273,-16.576)
  at(89,s*2.122,-9.111,pi/2)
  at(86,s*5.778,-14.711,pi+s*.293)
 at(100,7.361,-15.412,-.934)
 at(61,-14.016,-11.691,.84)
 at(62,14.882,10.986,.019)
 at(63,13.569,-11.218,.563)
 at(65,-18.936,-3.824,-.332)
 at(66,19.76,3.752,1.086)
 at(68,.94,15.583,.328)
 at(64,-10.954,3.561,pi/2-.012)
 at(64,6.998,-2.293,pi/2)
 at(47,-5.522,-12.129,-.116)
 at(54,-7.751,-13.668,-.194)
 at(84,-5.36,-12.545,0,1.205)
 # Repair lane, steam equipment and mail deliveries.
 at(36,-12.513,9.051)
 at(39,-12.513,9.051,0,3.275)
 at(80,-12.663,-4.433,-.852)
 at(79,-12.663,-4.433,-.852,.662)
 at(78,-14.843,-4.567)
 at(78,-14.229,-3.437)
 at(76,-18.841,-6.002,.222)
 at(74,-19.941,-4.685)
 at(59,-20.467,3.812,2.847)
 at(58,-20.162,1.751)
 at(79,-18.855,4.564,.133)
 at(75,-19.875,5.629,z=-.0004)
 at(89,-9.311,.982,pi/2)
 at(98,-7.856,2.641,pi*.462)
 at(95,-7.829,-.914,.145)
 # Tea terrace and winter garden.
 at(99,7.849,11.983,-.518)
 at(85,16.741,6.098)
 at(84,16.987,6.13,0,.79)
 at(86,16.751,4.907,pi)
 at(87,18.326,6.342)
 at(93,18.301,4.698)
 at(95,6.193,6.733,-1.421)
 at(89,-3.674,8.571,pi/2)
 at(90,4.249,14.699)
 at(90,-11.857,11.164)
 # Tender on blocks. A spare oar lies across the aft seats.
 cradle=(21.077,-.526,1.381)
 at(88,*cradle);local(71,cradle,(0,0,.3))
 local(72,cradle,(-.482,-.176,1.017),a=.054)
 at(74,18.21,2.177)
 at(76,20.47,-4.849,.42)
 for s in [-1,1]:
  # Anchor on a short shackle, displayed against the outer board.
  theta=.299*s
  phi=atan2(RY*sin(theta),RX*cos(theta))
  p=boundary(theta,.277,DECK-.337)
  use(77,p,phi)
  use(38,plus(p,qvec(yaw(phi),(0,-.067,0))),q=qmul(yaw(phi),tilt(pi/2)))
 return items

def quay_layout():
 a=[]
 def place(n,x,y,h=1.2,rot=0,q=None):
  a.append(node('Pier_%03d_%02d'%(n,len(a)),(x,y,h),q or yaw(rot),n,None,GROUPS[(n-1)//10]))
 for y in [0,3,6]:
  for x in [-4.5,-1.5,1.5,4.5]:
   place(52,x,y)
   if y==6:
    if abs(x)>4:place(54,x,7.356)
    else:place(53,x,7.356)
   if abs(x)>4:place(53,x+math.copysign(1.36,x),y,rot=pi/2)
 for x in [-4.5,-1.5,1.5,4.5]:
  place(51,x,-2.25)
  for y in [-2.875,-1.625]:place(60,x,y,0)
  if abs(x)>4:place(53,x,-2.876)
 place(55,0,-2.997,0)
 place(56,-2.462,-2.769,rot=pi*.377)
 place(57,-.986,-2.629)
 place(57,1.149,-2.637)
 place(69,1.149,-2.637,1.78249)
 place(10,-4.682,-1.376)
 place(47,-3.883,4.82)
 place(86,-3.684,2.787)
 place(89,-1.267,5.724,rot=pi/2)
 place(54,.02,.084,rot=pi/2)
 place(70,-1.723,-.907)
 place(93,-4.906,3.474)
 place(96,-4.671,-1.39,3.918,rot=-.723)
 place(45,2.668,4.691)
 place(20,-.497,4.693,rot=-pi/2)
 place(37,2.641,6.776,4.833,q=qmul(yaw(pi),tilt(pi/2)))
 place(36,4.584,.899)
 place(39,4.584,.899,4.475)
 place(35,3.811,-.58)
 place(34,3.811,-.58,4.2)
 place(35,4.811,-.58,5.2,q=tilt(-pi/2))
 place(33,1.913,1.643,4.362,q=tilt(pi/2))
 place(80,2.123,-.958,rot=-.145)
 place(79,2.123,-.958,1.862,rot=-.145)
 place(78,4.685,-1.131)
 place(74,-2.947,.328)
 place(75,-4.236,.55,1.1996)
 place(61,-5.513,6.63,rot=-.331)
 place(90,-5.311,-2.481)
 place(90,5.326,-2.484)
 place(64,-.416,-2.375)
 return a
