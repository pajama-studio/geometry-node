"""Site fabric. The water, pathways, locks and verge belong to each example only."""
from field import *
from glen import slab

def stones(sc,pts,size=.147,h=.08,scale=.72,colors=('Rock','Ledge','Ash','Clay')):
 b=sc.b
 with b.at(layer='Banks'):
  for i,(x,y,z)in enumerate(pts):
   a=1.+.267*sin(i*3.574)
   slab(b,(x,y,z-.022-.0013*(i%11)),size*a,size*(1.136-.274*cos(i*7.743))*scale,h*a,colors[i%len(colors)],i*1.638+.046)
def rushes(sc,x,y,z=0,n=9,dry=False):
 b=sc.b;g=b.rng
 palette=('Ochre','Grain','Olive','Seed')if dry else('Moss','Leaf','Bay','Olive')
 with b.at((x,y,z),layer='Reeds'):
  for j in range(n):
   u=ray(g.uniform(0,TAU))
   p=scale(u,g.uniform(.02,.162))
   high=g.uniform(.199,.493)
   if j%5:
    blade(b,p,moved(scale(C,high),u,high*g.uniform(.207,.7)),high*.085,palette[j%4],bow=.17)
   else:
    top=moved(scale(C,high*1.104),u,.065)
    b.bar(p,top,.009,palette[j%4],5)
    b.bar(moved(top,C,-.093),moved(top,u,.013),.023,'Sanded'if dry else 'Bole',6,.017)
def banks(sc,positions):
 for index,(x,y,z) in enumerate(positions):
  stones(sc,[(x-.093,y+.104,z),(x+.133,y-.086,z+.011),(x+.162,y+.098,z-.036)],.307,.191)
  rushes(sc,x,y,z+.042,n=9,dry=index%3==0)
def verge(sc):
 b=sc.b;j=sc.j
 if j==0:
  banks(sc,[(-5.926,-3.226,-.066),(-4.599,-4.376,-.092),(-2.303,-3.293,-.093),(-.884,-4.378,-.074),(1.723,-3.226,-.061),(4.433,-4.273,-.118),(6.054,-3.311,-.067)])
  stones(sc,[(x,-4.301+.057*cos(x),-.09)for x in[-5.188,-4.882,-3.971,-2.829,-1.753,-1.359,1.248,2.491,3.137,3.996,4.971,5.827]],.266,.149)
  for x,y in[(-5.846,1.467),(-4.383,2.864),(4.851,1.627),(5.837,2.869),(3.651,2.923),(-3.026,2.832)]:sc.bed(x,y,.267,mat='Lawn')
  for i in range(5):
   with b.at((-.042+.044*sin(i),-.117-.383*i,.007),rot=.047*cos(i*4.665),layer='Step stones'):
    b.box(Z,(.773+.096*sin(i),.218,.041),'Paving' if i%2 else'Stone',.021)
 elif j==1:
  banks(sc,[(-5.571,-2.233,-.086),(-3.558,-2.146,-.084),(2.807,-2.189,-.074),(6.243,-2.282,-.081)])
  stones(sc,[(x,-2.159+.037*cos(x*2.665),-.06)for x in[-6.164,-5.189,-4.929,-4.275,-.477,.497,1.454,2.162,3.167,3.916,5.627]],.261,.152,colors=('Cream','Bleach','Stone','Quartz'))
  for x,y in[(-5.496,2.974),(-6.312,3.874),(2.435,3.129),(5.763,3.512),(6.359,.531)]:rushes(sc,x,y,-.002,n=7,dry=True)
  # A short stream from the mouth of the pump into the inlet.
  b.rope([(4.207,1.002,.424),(4.207,.98,.393),(4.207,.91,.331),(4.207,.824,.314)],.056,'Shallow',7,taper=.036)
  b.box((-.419,-.161,.022),(.254,.208,.044),'Stone',.012)
  for s in SIDES:
   for j in range(4):
    h=.145 if j%2 else .107
    x=2.341+j*.654
    b.box((x,-3.926+.418*s+.073*sin(j+4*s),-.073),(h,.026,.016),'Foam',.006)
 elif j==2:
  banks(sc,[(-1.307,-4.726,-.126),(1.139,-5.033,-.104),(1.103,-1.114,-.119),(-1.316,1.191,-.104)])
  stones(sc,[(-1.289,-5.194,-.119),(-1.223,-4.133,-.117),(1.102,-4.28,-.121),(1.216,-4.627,-.189)],.361,.212)
  with b.at(layer='Landing'):
   # End the shale stair on a real landing with a low trail railing.
   slab(b,(-6.776,3.043,.021),1.474,1.629,1.131,'Shale',.018)
   slab(b,(-6.83,3.071,1.09),1.51,1.664,.223,'Sandstone',.016)
   for s in SIDES:
    for t in SIDES:footed(b,-6.81+t*.576,3.174+s*.582,1.271,.066,.074,.692,'Teak',.006)
    b.box((-6.81+.582*s,3.169,1.916),(.081,1.292,.089),'Wood',.009)
   b.box((-6.803,3.768,1.914),(1.215,.102,.071),'Bark',.007)
   for t in SIDES:
    for k in range(2):
     footed(b,t*(2.365+.325*k),-3.287,.003,.31,1.037,.298-.163*k,'Bark' if k==0 else'Wood',.009)
  with b.at(layer='Tail race'):
   for i in range(4):
    x=(i-1.5)*.102
    b.rope([(x,.439,2.384),(x,.319,2.371),(x,.276,2.286),(x+.012,.289,2.051)],.048,'Shallow' if i%2 else'Water',7,taper=.033)
   b.box((0,5.132,2.332),(.659,.281,.314),'Bole',.015)
   for t in SIDES:footed(b,t*.418,5.155,-.252,.191,.189,2.681,'Wood')
   b.box((0,5.133,2.29),(.961,.218,.099),'Brass',.009)
   b.box((0,4.936,2.371),(.489,.117,.149),'Teak',.009)
  for x,y in[(-6.892,-1.616),(-4.66,-3.931),(5.987,.247),(4.816,1.554),(6.743,1.339)]:rushes(sc,x,y,-.008,n=7)
 elif j==3:
  for x,y in [(-7.33,3.71),(-6.895,4.743),(-5.377,4.571),(-4.113,-5.06),(-3.646,-4.142),(.971,-4.297),(1.786,-5.079),(6.728,-2.793),(7.264,-.913),(6.958,1.16),(6.879,1.857),(6.696,2.384),(6.911,3.104),(6.838,3.788),(6.251,4.424)]:
   rushes(sc,x,y,-.007,n=13,dry=True)
  stones(sc,[(.012,-1.667,.003),(.348,-1.815,.002),(1.054,-1.418,.002),(-.291,-1.329,.0),(.068,-1.428,.0)],.306,.057,.925,('Ashlar','Clay','Ledge'))
  sc.add(63,-2.054,3.568,21,.147)
  sc.add(64,-.529,3.602,90,.147)
  # A low stand for seed packets on the working side of the gate.
  with b.at((.143,-2.978,0),rot=radians(-15),layer='Potting bench'):
   table(b,Z,.993,.565,.64,'Plank','Bark')
 elif j==4:
  # Loose ballast follows the same centreline as the quarter curve. Its
  # narrow bed stops outside the circular module and never replaces a rail.
  g=b.rng
  with b.at(layer='Ballast'):
   for s in SIDES:
    for step in range(36):
     a=(step+g.uniform(.02,.946))*pi/72
     r=6+s*g.uniform(.558,.812)
     with b.at((1.5+r*sin(a),2.588-r*cos(a),-.002),rot=1.99*step):
      d=g.uniform(.056,.122)
      b.cyl(Z,d,g.uniform(.059,.142),('Ash','Stone','Pebble','Weather','Stonebed')[step%5],7,r2=d*.652,b=.008)
   # A fitted timber crossing on each side of the head clearance.
   b.stave((.361,-3.412,.119),(1.049,.641,.051),1,4,gap=.012,b=.004)
   for s in SIDES:
    b.stave((.361,-3.412+.652*s,.113),(1.04,.383,.057),1,3,gap=.013,b=.004)
    b.box((.361,-3.412+.901*s,.058),(1.071,.136,.095),'Plank',.006)
    for x in(.004,.757):
     footed(b,x,-3.412+.716*s,0,.071,.252,.123,'Bark')
     footed(b,x,-3.412+.297*s,0,.072,.126,.121,'Bole')
   b.box((-3.577,-1.268,.414),(5.984,.139,.179),'Teak',.009)
  with b.at(layer='Salt marsh'):
   for x in(-3.918,-2.314):
    b.box((x,-4.661,-1.401),(.514,.069,.015),'Shallow',.007)
   stones(sc,[(-4.397,-5.58,-1.42),(-4.378,-4.768,-1.451),(-1.512,-5.114,-1.42),(-1.456,-5.478,-1.418)],.423,.318)
  for x,y in [(-6.317,-4.491),(-5.166,-4.774),(-5.616,-5.277),(-.876,-5.493),(-.552,-4.968),(2.905,-4.588),(4.133,-4.192),(4.6,-3.939),(5.948,-3.618),(5.387,-4.782),(6.675,-4.339),(7.114,-3.929),(7.271,-3.785),(6.867,-2.036),(7.324,-2.294),(3.806,-.318),(5.638,1.062),(6.229,1.718),(6.518,3.513),(6.514,4.558),(6.437,5.455),(1.147,3.423),(1.916,4.043)]:
   rushes(sc,x,y,-.006,n=10,dry=x<4)
  for x,y in[(6.073,-4.319),(3.249,-5.373),(7.168,-4.862),(5.934,2.221),(1.134,4.185)]:sc.bed(x,y,.37,mat='Lawn',blooms=3)
  # One familiar silhouette at the end of the route. It remains asset 003.
  sc.add(3,4.41,4.764,145)
