"""Layered banks and a letter crossing in the gorge."""
from field import *
P.update(Wet='806856',Shale='9D7863',Stonebed='D6AA7E',Dust='E6BB95',Sandbar='D39971',IronOxide='9D6047')
def slab(b,c,w,d,h,m='Shale',rot=0,lip=.161):
 with b.at(c,rot=rot):
  e=min(w,d)*lip;a=w/2;r=d/2
  pp=[(-a+e,-r),(a-e*1.22,-r),(a,-r+e*.83),(a,r-e*1.21),(a-.796*e,r),(-a+e*1.311,r),(-a,r-e),(-a,-r+e*1.126)]
  # Distinct broken corners retain convex top surfaces at every level.
  poly=[(x+.017*w*y/d,y-.032*d*x/w)for x,y in pp]
  path=[(0,.909),(.136,1),(.842,.967),(1,.828)]if b.close else[(0,.968),(.785,.99),(1,.869)]if b.med else[(0,1),(1,.844)]
  b.loft([[(x*a+t*.018*w,y*a-.011*d*t,t*h)for x,y in poly]for t,a in path],m)
def channel(b):
 high=b.n==42;z=2.324 if high else .629;L=3. if high else 1.924
 b.info.update(length=L,channel=z,water=z+.105,inlet='+X',outlet='-X')
 for s in SIDES:
  x=(L*.5-.373)*s
  for t in SIDES:
   y=.427*t if high else .269*t
   footed(b,x,y,0,.244,.218,.154,'Stone',.012)
   b.timber((x,y,.116),(x,.273*t,z-.114),.113,.121,'Bole')
   if high:b.timber((x-s*.008,.268*t,z-.175),(x-s*.383,.347*t,z-.882),.092,.104,'Teak')
  b.box((x,0,z-.114),(.172,.911,.182),'Teak',.013)
  if high:
   b.timber((x,.421,.233),(x,-.293,z-.139),.081,.088,'Wood',A)
 if high:
  for t in SIDES:
   b.timber((-1.135,.425*t,.224),(1.165,.263*t,2.192),.079,.086,'Wood')
   b.box((0,t*.415,.322),(2.423,.119,.131),'Juniper',.011)
  b.box((0,0,z),(L-.017,.525,.075),'Wood',.007)
 else:
  b.box((.077,0,z),(L-.154,.525,.075),'Wood',.007)
  b.box((-L/2+.091,0,z),(.156,.284,.071),'Plank',.006)
 for t in SIDES:
  b.box((.034 if not high else 0,.268*t,z+.058),(L-(.07 if not high else .004),.069,.198),'Beam',.009)
  for s in SIDES:
   if b.med:b.box((s*(L*.5-.381),.293*t,z+.027),(.079,.035,.243),'Brass',.006)
 b.box((0 if high else .085,0,z+.066),(L-.009 if high else L-.177,.481,.078),'Water',.007)
 if not high:b.box((-L/2+.097,0,z+.057),(.176,.249,.057),'Shallow',.006)
 for i in range(4):
  b.box((.218*i-.446,.128*cos(i*1.613),z+.105),(.168+.026*i,.027,.009),'Shallow',.004)
def cliff(b):
 for j in range(7):
  h=[.586,.166,.328,.454,.209,.397,.379][j]
  z=sum([.586,.166,.328,.454,.209,.397,.379][:j])
  slab(b,(.059*j,.099*j,max(0,z-.045)),3.68-j*.201,2.364-j*.194,h+.022,('Shale','Sandstone','Stonebed','Terrace','Dust','IronOxide','Sandbar')[j],rot=-.058+j*.019)
 slab(b,(.268,.517,2.409),1.856,1.067,.127,'Moss',.036)
 for i in range(3):patch(b,(-.194+.46*i,.537+.161*sin(i),2.531),.226,7)
def arch(b):
 # Broadest inner gap near Z 1.7, minimum 1.49 m before the lintel
 for s in SIDES:
  for j in range(5):
   x=s*(1.46-.036*j);w=1.191-.049*j
   slab(b,(x,-.088*s,j*.53),w,1.419-.081*j,.559,('Wet','Clay','Shale','Sandbar','Stonebed')[(j+(s==1))%5],.031*s*j)
  slab(b,(s*.983,.012*s,2.135),.914,1.012,.574,'Sandbar',.032*s)
 slab(b,(0,0,2.555),3.51,1.126,.444,'IronOxide',.016)
 slab(b,(.107,0,2.944),3.233,1.065,.319,'Sandstone',-.079)
 slab(b,(-.292,.098,3.235),1.871,.987,.107,'Turf',-.107)
 patch(b,(-.929,.167,3.338),.259)
 b.info['clearance']=[1.019,2.098]
def ridge(b):
 # The open cleft exposes a narrow pale vein on the left half.
 for t in SIDES:
  with b.at((.579*t,.014*t,0),rot=.276-.045*t):
   for j in range(3):
    slab(b,(.02*t*j,0,j*.15),1.014-.059*j,1.524-.114*j,.171 if j!=2 else .298+.085*t,('Shale','Dust','Stonebed')[j],.044*t*j)
 slab(b,(-.201,.371,.065),.147,.407,.201,'Quartz',.201)
def stair(b):
 for j in range(7):
  x=(j-3)*.392
  h=.184*(j+1)
  slab(b,(x,0,0),.356,1.495+.041*sin(j*2.136),h,'Shale' if j%2 else'Rock',0,.082)
  slab(b,(x-.016,.012,h-.058),.368,1.474,.082,'Stonebed'if j%3 else 'Sandstone',0,.056)
 b.info['rise']=1.312
def ravine(b):
 def z(x):return .246+.188*(x/2.13)**2
 for s in SIDES:
  for t in SIDES:
   x=2.093*s; y=t*.687
   footed(b,x,y,0,.266,.272,.261,'Stone',.017)
   footed(b,x,y,.117,.151,.142,1.491,'Bark',.008)
   lacing(b,(x,y,1.361),.104,.018,n=3)
   b.box((x,y,1.564),(.173,.175,.102),'Red',.01)
  for y in [.484*s,.682*s]:
   lift=1.051 if abs(y)>.6 else -.046
   b.rope([(x,y,z(x)+lift)for x in ramp(-2.107,2.107,20)],.029 if lift>0 else .043,'Rope'if lift>0 else'Beam',7)
  for x in ramp(-1.823,1.823,8):
   b.bar((x,.474*s,z(x)-.051),(x,.682*s,z(x)+1.062),.016,'Twine'if 'Twine'in P else'Cord',6)
  for t in SIDES:b.box((2.071*t,.575*s,.384),(.208,.295,.164),'Wood',.012)
 for j in range(23):
  x=(j-11)*.187
  along(b,(x,0,z(x)),.18,1.212,.081,atan(.376*x/(2.13**2)),pinegrain(j),.008)
 b.info.update(length=4.3,deck=.2865,approach='-X')
def bell(b):
 for s in SIDES:
  footed(b,.416*s,0,0,.161,.417,.151,'Stone',.017)
  footed(b,.416*s,0,.092,.103,.119,1.732,'Red',.009)
 b.box((0,0,1.747),(1.229,.176,.13),'Bark',.01)
 b.cyl((0,0,1.583),.043,.274,'Iron',10)
 b.turned([(1.029,.294),(1.084,.301),(1.128,.249),(1.232,.194),(1.396,.156),(1.457,.106),(1.478,.026),(1.429,.022),(1.396,.086),(1.203,.162),(1.054,.246),(1.028,.253)],'Brass',24,seal=False)
 b.torus((0,0,1.112),.279,.016,'Gold',24)
 b.bar((0,0,1.439),(0,0,1.049),.024,'Iron',8)
 orb(b,(0,0,1.061),.059,'Pewter',10,1.37)
 b.rope([(0,0,1.02),(-.009,0,.892),(-.045,-.014,.654),(-.074,-.056,.604),(-.116,-.064,.652),(-.081,-.051,.832),(-.026,0,.907)],.014,'Rope',7)
 for t in SIDES:
  with b.at((0,t*.193,1.882),tilt=-t*.44):
   b.box(Z,(1.356,.367,.089),'Tile',.012)
 for t in SIDES:b.box((.409*t,0,1.859),(.119,.179,.194),'Bark',.007)
 b.bar((-.716,0,1.971),(.716,0,1.971),.061,'Rust',9)
def falls(b):
 for j in range(6):
  slab(b,(0,.145,.298*j),1.711+.065*j,1.042+.018*j,.334,('Rock','Shale','Stonebed','Sandbar','Terrace','IronOxide')[j])
 for t in SIDES:slab(b,(t*.782,.146,1.774),.407,1.109,.207,'Shale',.057*t)
 b.box((0,.097,1.839),(1.201,1.244,.069),'Water',.029)
 for i in range(7):
  w=.156+.017*cos(i*3.832)
  t=i-3;x=t*.167
  pts=[(x,-.359,1.836),(x,-.579,1.834),(x,-.715,1.762),(x,-.776,1.581),(x+.013*t,-.814+.021*i,.916),(x+.02*t,-.912+.027*i,.148)]
  ribbon(b,pts,.044,w,('Water','Shallow','Breaker','Water','Shallow','Water','Foam')[i],A)
  slab(b,(x,-.884+.026*i,.013*i+.019),.312,.296,.235-.014*i,'Foam' if i%2 else'Breaker',rot=i*.42)
def pool(b):
 def loop(z,r):
  return [(1.544*r*u*(1+.046*v),1.131*r*v,z)for u,v in ring2(20)]
 b.loft([loop(0,.954),loop(.054,1),loop(.125,.936)],'Water')
 for i,(u,v)in enumerate(ring2(14,.12)):
  zt=.248+.121*sin(i*8.45)
  if i in (3,4):continue
  slab(b,(1.398*u,1.042*v,.013+.007*(i%4)),.736,.447,zt,'Stonebed' if i%2 else 'Wet',atan2(v,u)+pi/2)
 for i in [0,1,2]:
  pts=[(.14+(.329+.29*i)*cos(t),.082+(.228+.167*i)*sin(t),.126)for t in ramp(.91*i,3.275+i*.921,17)]
  b.rope(pts,.016,'Foam' if i==1 else'Shallow',5)
def saddle(b):
 for s in SIDES:
  b.box((s*.28,0,.051),(.166,.817,.102),'Wood',.008)
  footed(b,s*.28,0,.075,.092,.118,.659,'Bark')
 b.box((0,0,.724),(.833,.134,.127),'Bole',.017)
 for s in SIDES:
  with b.at((0,.264*s,.642),tilt=-s*.652):
   b.box(Z,(.931,.565,.098),'Rawhide',.035)
   b.box((0,-s*.027,.051),(.689,.525,.052),'RedIron',.016)
  with b.at((0,.504*s,.259),rot=0 if s==-1 else pi):
   taper(b,Z,[(0,.497,.204,0,0),(.154,.561,.223,0,0),(.369,.552,.244,0,0)],'Parchment',.036)
   b.box((0,0,.348),(.599,.273,.088),'Bole',.017)
   b.box((0,-.129,.245),(.064,.028,.238),'Cocoa',.008)
   pin(b,(0,-.153,.18),.028,'Gold',.025)
   for t in SIDES:b.bar((t*.184,0,.277),(t*.208,.184,.477),.021,'Bole',8)
def cairn(b):
 z=0
 for j in range(5):
  h=.215+.054*cos(j*2.165)
  slab(b,(.064*sin(j),0,z),.993-.146*j,.726-.111*j,h,('Rock','Sandstone','Wet','Stonebed','Shale')[j],.159*j-.083)
  z+=h*.933
 with b.at((.038,-.307,.37),rot=.083):b.box(Z,(.162,.059,.064),'Chili',.005)
def sax(b):
 slab(b,Z,.752,.561,.184,'Shale')
 slab(b,(.23,.156,.031),.327,.256,.331,'Stonebed',.23)
 for j in range(5):
  p=(.17*cos(j*1.27),.113*sin(j*1.27),.139)
  for i in range(7):
   t=i*2.4
   blade(b,p,(.148*cos(t),.154*sin(t),.095+.066*sin(t*4.1)),.051,'Leaf' if i%2 else 'LightPine')
  top=plus(p,(.092*cos(j*2.211),.066*sin(j*2.71),.292+.072*cos(j*2.061)))
  b.bar(p,top,.012,'Stem',6)
  floret(b,top,(.316*cos(j*2.81),-.382+.166*cos(j*4.126),.65),.081,'Cream'if j%2 else'Petal')
def bench(b):
 for s in SIDES:
  slab(b,(.702*s,0,0),.212,.503,.387,'Wet',.078*s)
  b.box((0,s*.114,.421),(1.962,.216,.094),'Teak' if s<0 else'Plank',.018)
  for t in SIDES:nail(b,(.708*s,t*.111,.468),.029,'Iron')
def pennant(b):
 b.turned([(0,.196),(.081,.211),(.182,.118),(.294,.106)],'Stonebed',10)
 b.cyl((0,0,1.252),.046,2.293,'Bole',12)
 b.bar((-.152,0,2.294),(.64,0,2.294),.034,'Plank',8)
 b.cyl((0,0,2.402),.066,.13,'Brass',10,b=.012)
 for x in (.136,.493):
  b.rope([(x,-.033,2.11),(x,-.041,2.283),(x,.027,2.311),(x,.043,2.212)],.013,'Rope',5)
 with b.at(layer='Bunting'):
  rows=10 if b.med else 6
  verts=[];fs=[]
  for j in range(rows+1):
   t=j/rows
   for k in range(3):
    cut=.205*t**3 if k==1 else 0
    verts.append((.111+.204*k+.331*t*t,.071*sin(t*8.789+.35*k)-.087+.071*t,2.222-1.232*t+cut))
   if j:
    for k in range(2):
     a=3*(j-1)+k;fs.append((a,a+3,a+4,a+1))
  b.raw(verts,fs,['Cream' if i//2 in(1,rows-3)else 'Chili' for i in range(len(fs))],True)
def winch(b):
 for s in SIDES:
  footed(b,.439*s,0,0,.188,.587,.149,'Bole')
  footed(b,.439*s,0,.127,.132,.166,.805,'Teak')
  b.bar((s*.337,0,.716),(s*.539,0,.716),.122,'Iron',11)
 b.bar((-.577,0,.716),(.713,0,.716),.065,'Steel',12)
 with b.at((0,0,.716),axes=axes_z(A)):
  b.cyl(Z,.157,.719,'Wood',16,b=.016)
  for s in SIDES:b.cyl((0,0,s*.315),.253,.061,'Rawhide',16,b=.013)
  b.rope([(.166*cos(t),.166*sin(t),-.247+t/(TAU*33))for t in ramp(0,TAU*16,16*(14 if b.med else 9))],.014,'Rope',6)
 b.bar((.627,0,.716),(.627,.204,.942),.032,'Iron',8)
 b.bar((.604,.204,.942),(.848,.204,.942),.046,'Juniper',8)
 b.rope([(.228,-.153,.682),(.241,-.177,.379),(.241,-.187,.258)],.016,'Rope',6)
 b.rope([(.241,-.187,.276),(.241,-.187,.131),(.181,-.187,.089),(.125,-.187,.13),(.141,-.187,.18)],.022,'Iron',7)
def sling(b):
 # Local origin is at the bottom of the suspended piece. The top hook is explicitly catalogued.
 taper(b,Z,[(0,.284,.201,0,0),(.139,.473,.357,0,0),(.54,.411,.361,.02,0),(.603,.286,.234,.001,.019),(.667,.408,.319,.02,0)],'Sail',.082)
 ribbon(b,[(-.16,0,.598),(-.241,0,.446),(-.217,0,.091),(-.073,0,.014),(.073,0,.014),(.217,0,.091),(.241,0,.446),(.16,0,.598)],.014,.042,'Bole')
 for s in SIDES:
  for t in SIDES:b.rope([(.147*s,.091*t,.566),(.197*s,.126*t,.678),(0,0,1.146)],.014,'Rope',5)
 b.box((0,-.018,.574),(.399,.308,.074),'Bark',.018)
 letter(b,(0,-.174,.351),.266,.162,'Milk','Chili')
 wheel(b,(0,0,1.221),.099,.026,.033,'Brass',14)
 b.info.update(base='hang',hook=1.221)
def mile(b):
 taper(b,Z,[(0,.688,.421,0,0),(.115,.712,.447,0,0),(.161,.566,.332,0,0),(.886,.493,.291,0,0),(1.024,.24,.277,0,0)],'Stonebed',.081)
 for h in (.204,.865):b.box((0,0,h),(.576 if h<.4 else .515,.347 if h<.4 else .321,.062),'IronOxide',.011)
 plate4(b,(0,-.151,.608),.17,'Juniper','Cream')
 flat_front(b,(0,-.165,.344),[(-.178,-.029),(.088,-.029),(.151,0),(.088,.029),(-.178,.029)],.035,'Ribbon')
def build(b):
 return {42:channel,43:channel,44:cliff,45:arch,46:ridge,47:stair,48:ravine,49:bell,50:falls,51:pool,52:saddle,54:cairn,55:sax,56:bench,57:pennant,58:winch,59:sling,60:mile}[b.n](b)
