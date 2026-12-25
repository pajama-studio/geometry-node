"""The first wharf. Props 006–010 join the original scratch lift and small mechanisms."""
from parts import *
P.update(Rowan='C04C37',Yarn1='B33F2C',Yarn2='D65134',Yarn3='E57248',Yarn4='DA623C',Yarn5='EB815A')
FIBRE.update('Rowan Yarn1 Yarn2 Yarn3 Yarn4 Yarn5'.split())
def portal(b,x,s):
 # True side porthole with four clean corners and a paper-cut edge.
 with b.at((x,0,.455),axes=side_frame((s,0,0))):
  n=12 if b.lite else 24
  ang=[pi*.25+TAU*i/n for i in range(n)]
  def outer(h):return [(.514*cos(a)/max(abs(cos(a)),abs(sin(a))),.443*sin(a)/max(abs(cos(a)),abs(sin(a))),h)for a in ang]
  def inner(h):return [(.167*cos(a),.167*sin(a),h)for a in ang]
  b.loft([outer(-.011),outer(.011),inner(.011),inner(-.011)],['KraftLight','Kraft','Corrugation','KraftLight'],seal=False)
  b.mount((0,0,.013),.166,.183,.012,'Corrugation',n=n)
  b.mount((0,0,.019),.17,.178,.005,'Tape',n=n)
  for u in SIDES:plate(b,(.427*u,0,.012),.056,.862,.008,'Tape',.009,UP)
  for k in range(2):
   a= -.31+k*.074
   b.box((a,-.291,.011),(.025,.091,.005),'Rim',.002)
   convex(b,(a,-.226,.011),[(-.030,-.021),(.030,-.021),(0,.026)],.006,'Rim',UP)
def tunnel(lite=False):
 b=Kit('BoxTunnel',lite)
 with fix(b,'Parcel','Open passage from front to back. Side portholes are for looking out.'):
  squircle(b,(0,0,.0095),.957,1.085,.019,'KraftLight',.018,.004)
  for s in SIDES:
   portal(b,.459*s,s)
   for q in SIDES:
    x=q*.397
    box(b,(x,s*.52,.46),.15,.026,.889,'Kraft',.006)
    box(b,(q*.327,s*.521,.408),.019,.031,.79,'Corrugation',.004)
   box(b,(0,s*.518,.851),.674,.024,.103,'KraftLight',.006)
   for d in SIDES:
    convex(b,(d*.31,s*.518,.793),[(d*.018,-.076),(d*.018,.048),(-d*.094,.048)],.022,'Kraft')
  for s in SIDES:box(b,(s*.239,0,.905),.476,1.073,.022,'KraftLight',.007)
  box(b,(0,0,.916),.111,1.065,.008,'Tape',.003)
  for y in (-.431,.431):box(b,(0,y,.918),.932,.054,.009,'Tape',.004)
  b.dowel((0,-.565,.851),.011,.838,'Teak',X,n=12)
  for d in SIDES:
   box(b,(d*.391,-.545,.851),.046,.074,.064,'Paint',.006)
   button(b,(d*.418,-.566,.851),scale(X,d),.016)
  ship(b,'Floor',(0,0,.019),'Floor level. Keep the centreline free.')
  ship(b,'Exit',(0,.552,.019),'Rear threshold')
 with b.part('Hatch',(0,-.565,.851),note='Outward hinge about X. Opens towards the player.'):
  plate(b,(0,-.567,.434),.692,.795,.026,'KraftLight',.031)
  for s in SIDES:
   b.mount((s*.228,-.565,.851),.013,.025,.083,'Brass',X,n=12)
   plate(b,(s*.228,-.581,.764),.081,.151,.009,'Tape',.01)
   plate(b,(s*.318,-.58,.42),.026,.69,.006,'Kraft',.007)
  plate(b,(0,-.58,.125),.677,.076,.01,'Tape',.014)
  plate(b,(0,-.581,.482),.49,.297,.008,'Canvas',.021)
  fish(b,(0,-.590,.482),.347,'Rim','Flag')
  grab(b,(0,-.587,.128),.166,.059)
  ship(b,'FlapLoop',(0,-.646,.122),'Pull the red loop')
 b.notes=dict(clearWidth=.60,clearHeight=.727,threshold=.019,hinge='X')
 return b
register('BoxTunnel',tunnel)
EYES['BoxTunnel']=((6.18,-10.3,4.4),.265)
def wool(b,c):
 with b.at(c):
  oval(b,Z,.153,'Yarn1',n=12 if b.lite else 24)
  # Interlaced bands of individually wound thread. Halfway tucks sit under the next course.
  for j,normal in enumerate(((.46,.89,.19),(.33,-.15,1.),(1.,-.48,.07),(.31,.53,-.82))):
   with b.at(axes=side_frame(normal)):
    count=6 if b.lite else (12 if j<3 else 8)
    delta=.021 if b.lite else .01369
    for k in range(count):
     z=(k-(count-1)*.5)*delta
     n=16 if b.lite else 34
     r=.1555 if not b.lite else .1525
     stroke=[]
     for a in [TAU*(i+k*.103)/n for i in range(n)]:
      h=z+.0036*sin(2*a+.29*j)+.003*cos(a)
      rr=sqrt((r+.00195*sin(3*a+j*2.15))**2-h*h)
      stroke.append((rr*cos(a),rr*sin(a),h))
     b.rope(stroke,.01055 if b.lite else .00647,('Yarn3','Yarn2','Yarn4','Yarn2','Yarn5','Yarn4')[(k+j*2)%6],5 if b.lite else 6,True,guide=UP)
def yarn(lite=False):
 b=Kit('YarnBall',lite)
 with fix(b,'Trough'):
  footing(b,.592,2.069,.072,wood='Chestnut',paint='Teak2')
  for s in SIDES:
   box(b,(s*.243,0,.104),.066,2.036,.088,'Paint',.011)
   for t in SIDES:
    x=s*.243;y=t*.848
    box(b,(x,y,.264),.069,.087,.324,'Fir',.009)
    button(b,(x+s*.037,y,.402),scale(X,s),.022)
   b.dowel((0,.848*s,.402),.012,.527,'Iron',X,n=10)
   box(b,(0,.989*s,.132),.465,.048,.132,'Teak',.007)
  for y in (-.57,0,.57):
   for x in (-.177,.177):b.dowel((x,y,.072),.017,.004,'Rim',n=10)
  ship(b,'Lane',(0,0,.072),'Rolling plane')
 with b.part('Ball',(0,0,.236),note='Roll towards +Z with positive X spin. Effective radius 0.164 m.'):
  wool(b,(0,0,.236))
  ship(b,'WoolHit',(0,0,.236),'Target centre of the ball')
 for s,n in ((-1,'SouthTip'),(1,'NorthTip')):
  y=.848*s
  with b.part(n,(0,y,.402),note='Spring flag above the stop. A tap releases it outwards.'):
   b.mount((0,y,.402),.015,.024,.295,'Brass',X,n=12)
   plate(b,(0,y,.313),.217,.149,.022,'GreenCord' if s<0 else 'Flag',.026)
   for direction in SIDES:
    b.dowel((0,y+.011*direction,.303),.035,.006,'Sail',Y,n=14)
 b.notes=dict(axis='X',radius=.164,rangeMetres=[-.698,.698])
 return b
def ballaction(t):return dict(Roll=.698*sin(TAU*t))
register('YarnBall',yarn)
schedule('YarnBall',dict(Roll=(-.698,.698,'Movement in metres. Spin and both flags follow the rolling distance.')),
 [('Ball','position.z','Roll'),('Ball','rotation.x','Roll',1/.164),('SouthTip','rotation.x','Roll',-.169,[.672,.698]),('NorthTip','rotation.x','Roll',.169,[-.672,-.698])],ballaction,(7.48,-5.5,6.1),.005,3.5)
def wicket(lite=False):
 b=Kit('FishLatch',lite)
 with fix(b,'Piers'):
  for s in SIDES:
   x=.633*s
   squircle(b,(x,0,.035),.225,.464,.07,'Chestnut',.034,.005)
   box(b,(x,0,.513),.139,.136,.914,'Paint',.01)
   box(b,(x,0,.12),.164,.169,.12,'Rim',.007)
   box(b,(x,0,.938),.168,.171,.041,'Brass',.003)
   squircle(b,(x,0,.985),.199,.201,.063,'Teak',.025,.006)
   button(b,(x,-.071,.853),SOUTH,.016)
  b.dowel((.515,.073,.473),.012,.742,'Iron',UP,n=12)
  for z in (.154,.473,.856):
   box(b,(.565,.063,z),.15,.059,.049,'Brass',.006)
  box(b,(-.637,-.073,.487),.081,.043,.106,'Rim',.006)
  b.mount((-.635,-.125,.487),.023,.034,.11,'Brass',X,14)
  ship(b,'Doorway',(0,0,0),'Pass between the feet when clear.')
 with b.part('Gate',(.515,.073,.473),note='Turn inwards only after the fish retracts.'):
  for i in range(7):
   x=(i-3)*.142
   top=.793+.103*cos(x*3.66)
   box(b,(x,0,(top+.098)/2),.138,.059,top-.098,OAK[i%5],.008)
  for z in (.247,.731):
   box(b,(0,.041,z),.963,.037,.099,'Chestnut',.008)
   for x in (-.426,.426):button(b,(x,-.032,z),SOUTH,.015)
   b.mount((.515,.073,z),.015,.027,.121,'Oxide',n=12)
   box(b,(.466,.065,z),.065,.047,.054,'Brass',.005)
  b.rod((-.417,.042,.285),(.407,.042,.682),.073,.032,'Walnut',ref=Y,bevel=.005)
  plate(b,(-.074,-.043,.484),.814,.205,.045,'Sea',.031)
  for x in (-.41,.167):
   box(b,(x,-.073,.487),.074,.043,.107,'Rim',.008)
   b.mount((x,-.125,.487),.023,.034,.087,'Brass',X,n=14)
  ship(b,'DoorEdge',(-.49,0,.44),'Leading edge of the wicket.')
 with b.part('Fish',(-.142,-.125,.487),'Gate','Slide along X before moving Gate.'):
  b.dowel((-.213,-.125,.487),.019,.956,'Iron',X,bevel=.006,n=12)
  b.dowel((-.161,-.148,.487),.023,.061,'Brass',SOUTH,n=12)
  fish(b,(-.117,-.181,.487),.463,'Brass','Flag')
  b.rope([(-.22,-.188,.439),(-.204,-.195,.37),(-.167,-.199,.339),(-.116,-.20,.339),(-.082,-.198,.372),(-.073,-.186,.446)],.013,'Marker',7,guide=Y)
  ship(b,'FinLoop',(-.145,-.199,.34),'Red lanyard for the paw.')
 b.notes=dict(boltTravel=.196,openYaw=-1.57,clearWidth=.864)
 return b
register('FishLatch',wicket)
EYES['FishLatch']=((5.14,-10.66,4.23),.185)
def bridge(lite=False):
 b=Kit('PlankBridge',lite)
 with fix(b,'Banks'):
  for s in SIDES:
   y=s*.868
   footing(b,1.041,.353,.093,(0,y))
   for x in (-.42,.42):
    box(b,(x,y,.25),.121,.157,.36,'Chestnut',.01)
    box(b,(x,y,.133),.149,.183,.084,'Sea',.008)
   if s==1:
    box(b,(0,.87,.389),.957,.279,.109,'Rim',.008)
    planks(b,(0,.868,.459),.956,.281,.041,2)
  for x in (-.418,.418):
   box(b,(x,-.763,.389),.102,.312,.101,'Paint',.008)
   button(b,(x+(.054 if x>0 else -.054),-.64,.405),X if x>0 else WEST,.034)
  b.dowel((0,-.64,.405),.022,.909,'Iron',X,n=14)
  ship(b,'FarLip',(0,.741,.48),'Landing over the far bank')
 with b.part('Bridge',(0,-.64,.405),note='Rotate +X to raise the bridge. The heavy heel descends on the other side.'):
  b.mount((0,-.64,.405),.026,.046,.667,'Brass',X,n=14)
  for x in (-.285,.285):
   box(b,(x,.041,.396),.071,1.292,.079,'Paint',.008)
   b.rod((x,-.678,.413),(x,-.847,.413),.062,.059,'Teak',ref=UP,bevel=.004)
  planks(b,(0,.026,.454),.687,1.321,.052,9)
  box(b,(0,-.867,.409),.649,.107,.138,'Rim',.014)
  for s in SIDES:
   box(b,(s*.24,-.867,.408),.057,.118,.147,'Brass',.005)
   for q in (-.505,.554):b.screw((s*.283,q,.48),.012,UP)
  ship(b,'BridgeTip',(0,.681,.48),'Moving edge.')
 b.notes=dict(deckHeight=.48,pivot=(-.64,.405))
 return b
register('PlankBridge',bridge)
one('PlankBridge','Raise','Bridge','rotation.x',1.15,'Raise the far end and lower the heel.',span=4.,eye=(8.5,-6.35,5.15),t=.208)
def steps(lite=False):
 b=Kit('NestSteps',lite)
 for j,n in enumerate(['Tower','Middle','Toe']):
  w=.984-.206*j;z=.756-j*.241
  with b.part(n,(0,0,z),note='Pull towards +Z.' if j else 'Upper step and nest for the two moving stools.'):
   planks(b,(0,0,z-.025),w,.589-.033*j,.05,4)
   for s in SIDES:
    x=s*(w/2-.049)
    box(b,(x,0,(z-.062)/2+.017),.074,.558-j*.038,z-.064,'Paint'if j!=1 else'Wake',.007)
    for q in SIDES:
     y=q*(.206-.021*j)
     squircle(b,(x,y,.024),.081,.099,.048,'Chestnut',.017,.004)
     button(b,(x,-q*(.279-.019*j),z-.094),scale(Y,-q),.012)
   box(b,(0,-.205+j*.014,z-.08),w-.084,.093,.077,'Rim',.009)
   if j:grab(b,(0,-.251+j*.014,z-.082),.147,.059,mat='Marker' if j==2 else'Sail')
   ship(b,n+'Top',(0,0,z),'Tread centre')
 return b
register('NestSteps',steps)
schedule('NestSteps',dict(Deploy=(0,1,'Slide out both stools in stages.')),[
 ('Middle','position.z','Deploy',.547,[0,.594]),('Toe','position.z','Deploy',1.066,[.084,1])],lambda t:dict(Deploy=cliptime(t)),(5.85,-9.58,6.7),.465,4.)
