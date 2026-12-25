"""Independent industrial branch. The rail envelope matches the studio's Juniper joints."""
from field import *
P.update(Shale='9D7863',Ironwood='855439',Oil='414B45',Patched='A0593D',Face='939692',Sleeper='81513A',Split='955D42',Blood='873428',Siding='3E635D')
HALF=.4
HEAD=.15
def route(b):
 bend=b.n==84;broken=b.n==98;trestle=b.n==83
 n=[64,48,32][b.lod]if bend else 1
 R=6;length=R*pi*.5 if bend else 3
 def here(x,y,z):
  u=x/R
  return ((R-y)*sin(u),R-(R-y)*cos(u),z)if bend else (x,y,z)
 b.info.update(base='joint',approach='+X',gauge=.8,head=HEAD,pitch=3,radius=R if bend else None,end=None if broken else list(here(length,0,0)),turn=90 if bend else 0)
 count=round(length/.375)
 for k in range(count):
  d=(k+.5)*length/count
  damaged=broken and k>3
  dy=.105*sin(1.391*k)if damaged else 0
  x=d+.067*cos(k)if damaged else d
  with b.at(here(x,dy,0),rot=(d/R if bend else 0)+(.169*cos(k*2.334) if damaged else 0)):
   m=['Sleeper','Ironwood','Split','Mocha','Bole'][k%5]
   b.box((0,0,.037),(.174,1.229-.024*cos(k*2.816),.074),m,.011)
   if b.close:
    for j in range(2):b.box((-.044+.071*j,.087*sin(k+j),.073),(.012,.22+.102*cos(k*1.218+j),.006),'Weather' if j else 'Bark',.002)
   for t in SIDES:
    if damaged and k>(5 if t>0 else 4):continue
    b.box((0,t*.4,.079),(.136,.189,.018),'Oil',.005)
    if b.med:
     for s in SIDES:b.cyl((0,t*.4+s*.069,.091),.015,.023,'Patched',6,b=.003)
 if trestle:
  b.info.update(drop=1.469)
  for s in SIDES:b.box((1.5,s*.449,-.082),(2.994,.14,.179),'Bark',.008)
  for j in range(3):
   x=.231+j*1.269
   b.box((x,0,-.241),(.178,1.437,.179),'Wood',.009)
   for s in SIDES:
    b.timber((x,.573*s,-1.406),(x,.422*s,-.209),.142,.146,'Teak')
    footed(b,x,.571*s,-1.469,.309,.287,.163,'Ashlar')
  for s in SIDES:
   for x in(.231,1.5):
    b.timber((x,.568*s,-1.329),(x+1.27,.441*s,-.215),.084,.096,'Plank')
    b.timber((x,.369*s,-.276),(x+1.27,.484*s,-1.343),.073,.078,'Cedar')
 for s in SIDES:
  run=length if not broken else 1.947+s*.214
  # Single continuous I profile. Caps are made from three joined strips rather
  # than a fan across a concave rail end. Adjacent modules own separate faces.
  pp=[(-.05,.086),(.05,.086),(.05,.1),(.0165,.1),(.0165,.13),(.0295,.13),(.0295,HEAD),(-.0295,HEAD),(-.0295,.13),(-.0165,.13),(-.0165,.1),(-.05,.1)]
  # A 1.4 mm back-bevel below the crown keeps both modules independently
  # sealed. The full-width contact edge at 150 mm stays exactly on the joint.
  vv=[here(run*j/n+((1 if j==0 else -1 if j==n else 0)*min(.0014,(HEAD-z)*.072)),.4*s+t,z)for j in range(n+1)for t,z in pp]
  ff=[];col=[]
  for j in range(n):
   a=12*j
   for k in range(12):
    x=a+k;y=a+(k+1)%12
    ff.append((x,y,y+12,x+12))
    col.append('Face' if k==6 else 'Patched' if k in(3,9) else 'RedIron')
  # A profile divided into nonoverlapping polygons with shared side vertices.
  caps=[(0,1,3),(1,2,3),(0,3,10),(0,10,11),(3,4,9,10),(4,5,6),(4,6,7),(4,7,9),(7,8,9)]
  for f in caps:
   ff.extend([f[::-1],tuple(n*12+i for i in f)]);col.extend(['Patched','Patched'])
  b.raw(vv,ff,col)
 if broken:
  for j in range(4):patch(b,(2.241+.381*sin(j*3.81),.463*cos(j*1.827),0),.216+.047*j,8)
  with b.at((2.609,.323,.089),rot=-.331):
   b.box(Z,(.527,.098,.031),'Patched',.006)
   b.box((0,0,.029),(.482,.043,.052),'Oil',.004)
def wheels(b,ax,r,stock):
 b.info.update(base='railhead',wheelbase=2*ax,railHeight=.15,gauge=.8,radius=r)
 for t in SIDES:
  x=t*ax
  for s in SIDES:
   footed(b,x,s*.236,r-.049,.181,.093,.252,'Oil',.011)
  with b.part('Forward axle' if t>0 else'Rear axle',(x,0,r),axis='Y'):
   b.bar((0,-.511,0),(0,.511,0),.041,'Steel',12)
   for s in SIDES:
    with b.at((0,s*.4,0),tilt=pi*.5):
     b.tube(Z,r*.681,r,.126,'Coal',32)
     b.tube((0,0,.058*s),r*.774,r+.014,.028,'Face',32)
     b.cyl((0,0,-.047*s),r*.316,.089,'Brass',14,b=.004)
     for j in range(8):
      with b.at(rot=j*TAU/8):
       b.box((r*.51,0,0),(.436*r,.146*r,.071),stock,.004)
def engine(b):
 wheels(b,.625,.206,'Red')
 b.box((0,0,.366),(2.163,.424,.141),'Iron',.017)
 b.stave((0,0,.469),(2.233,1.061,.118),1,8,mat=['Wood','Teak','Cedar'],b=.007)
 for s in SIDES:
  b.box((s*1.061,0,.401),(.11,1.093,.165),'Red',.011)
  b.box((0,s*.505,.498),(2.201,.092,.15),'Green',.005)
  with b.at((s*1.143,0,.383),axes=axes_z((s,0,0))):
   b.cyl(Z,.056,.141,'Oil',10)
   b.cyl((0,0,.068),.088,.043,'Brass',10)
  if b.med and s<0:
   for i in range(5):worn(b,(-.71+.317*i,-.551,.52),.096,.022,'Wheat')
 # short hood and a forward cab with a genuine cut-through entry
 b.box((.771,0,.827),(.581,.912,.644),'Red',.037)
 b.box((.78,0,1.162),(.606,.962,.082),'Station',.013)
 if b.med:
  for s in SIDES:
   for j in range(5):b.box((.611+j*.084,.461*s,.806),(.042,.029,.251),'Ink',.008)
 with b.at((1.07,0,.814),rot=pi*.5):
  b.box((0,0,0),(.518,.043,.382),'Iron',.014)
  for i in range(5):b.box(((i-2)*.091,-.027,0),(.042,.026,.342),'Tarnish',.005)
  for t in SIDES:
   face(b,(t*.364,-.023,.097),.084,.092,'Brass',16,b=.005)
   face(b,(t*.364,-.074,.097),.061,.026,'Lamp',14,b=.006)
 for s in SIDES:
  x=-.067+s*.491
  b.box((x,0,.872),(.081,1.01,.759),'Chili',.011)
  b.box((x,0,1.573),(.013,.932,.719),'Clear',.004)
  b.box((x,0,1.536),(.061,.048,.739),'RedIron',.005)
  for t in SIDES:
   footed(b,x,t*.471,.509,.097,.105,1.43,'RedIron',.008)
  b.box((.256,s*.477,1.221),(.317,.089,1.403),'Red',.011)
  b.box((-.096,s*.478,1.867),(1.091,.102,.151),'Cream',.009)
  with b.at((-.183,s*.571,.314)):
   b.box(Z,(.583,.119,.063),'Steel',.008)
   for t in SIDES:b.box((t*.193,-s*.039,.068),(.049,.078,.111),'Iron',.004)
 b.box((-.169,0,.768),(.422,.544,.081),'Rawhide',.021)
 footed(b,-.172,0,.502,.193,.167,.257,'Steel',.017)
 b.cyl((.312,-.051,1.061),.036,1.103,'Iron',10)
 with b.at((.312,-.051,1.595),tilt=.366):b.torus(Z,.137,.019,'Bark',16)
 with b.part('Roof',(-.076,0,1.956)):
  b.box(Z,(1.368,1.233,.14),'Juniper',.033)
  b.box((0,0,.078),(1.318,1.144,.072),'Green',.032)
  profile(b,(.351,.297,.097),[(0,.067),(.117,.054),(.149,.067),(.186,.048),(.274,.041),(.312,.083)],'Brass',11)
  b.cyl((-.199,0,.135),.146,.051,'Bark',14,b=.007)
 parcel(b,(-.819,.078,.524),.38,.714,.231,'Sail','Red')
 parcel(b,(-.829,.159,.751),.291,.391,.162,'Paper','Ocean',-.087)
 letter(b,(-.838,-.28,.638),.259,.147,'Cream','Ribbon')
 for s in SIDES:b.box((-.852,.445*s,.645),(.481,.067,.244),'Bark',.012)
 b.box((-1.073,0,.658),(.081,.972,.273),'Green',.008)
def signal(b):
 b.turned([(0,.278),(.123,.286),(.246,.157),(.667,.145),(.713,.118)],'Pewter',12)
 b.cyl((0,0,1.738),.086,2.339,'Milk',12,.074,b=.009)
 for z in (.971,1.687,2.405):b.tube((0,0,z),.069,.095,.214,'Red',12)
 face(b,(0,-.106,2.694),.106,.309,'Iron',12)
 with b.part('Signal arm',(0,-.23,2.694),'Y',motion=dict(kind='lift',degrees=-49,seconds=8)):
  b.box((.492,0,0),(1.341,.076,.199),'Red',.015)
  b.box((.918,0,0),(.145,.088,.211),'Milk',.01)
  face(b,(0,-.043,0),.101,.108,'Brass',12,b=.007)
  b.box((-.194,.009,.034),(.259,.088,.452),'Iron',.015)
  for s in SIDES:
   face(b,(-.213,-.033,.105*s+.027),.087,.061,'Brass',14,b=.004)
   face(b,(-.213,-.068,.105*s+.027),.067,.04,'Rosehip' if s>0 else'Jade',14,b=.009)
  b.box((-.391,0,.022),(.19,.102,.228),'Coal',.016)
 b.cyl((0,0,2.905),.114,.093,'Coal',12,b=.007)
 with b.at((-.126,.17,0)):
  for s in SIDES:
   footed(b,s*.138,0,.021,.036,.047,2.563,'Iron',.005)
  for j in range(9):b.box((0,0,.238+.281*j),(.316,.042,.039),'Pewter',.006)
 b.box((-.135,.159,2.556),(.448,.365,.067),'Iron',.011)
def buffer(b):
 b.info.update(base='railhead',approach='-X')
 for s in SIDES:
  b.box((.153,s*.406,.088),(1.191,.138,.176),'Ironwood',.011)
  b.timber((-.161,.41*s,.111),(.02,.41*s,.584),.121,.11,'RedIron')
  b.timber((.669,.41*s,.143),(.031,.41*s,.565),.114,.118,'Bark')
 b.box((-.166,0,.514),(.257,1.376,.246),'Chili',.009)
 for s in SIDES:
  b.box((-.168,.458*s,.516),(.274,.217,.259),'Cream',.011)
  b.bar((-.264,.311*s,.523),(-.38,.311*s,.523),.091,'Iron',12)
def platform(b):
 b.info.update(length=3,deck=.503)
 for s in SIDES:
  for t in SIDES:footed(b,s*1.241,.468*t,0,.271,.271,.416,'Shale')
  b.box((0,.446*s,.358),(2.976,.164,.18),'Bark',.009)
 b.stave((0,0,.45),(3,1.382,.106),0,14,b=.006)
 b.box((0,-.676,.446),(2.991,.089,.125),'Cream',.011)
 for j in range(6):b.box((-1.209+j*.487,-.658,.505),(.326,.098,.027),'Ochre',.008)
 worn(b,(-.717,-.72,.454),.219,.045,'Bark')
def telegraph(b):
 b.cyl((0,0,1.972),.088,3.944,'Bole',10,.052,b=.008)
 b.cyl((0,0,.271),.101,.503,'Bark',10,.103)
 b.box((0,0,3.516),(1.398,.092,.113),'Wood',.011)
 for s in SIDES:
  b.timber((s*.031,0,2.933),(.527*s,0,3.51),.055,.059,'Bark')
  for j in range(2):
   x=s*(.251+.34*j)
   b.cyl((x,0,3.593),.027,.246,'Iron',8)
   profile(b,(x,0,3.61),[(0,.058),(.069,.081),(.085,.046),(.117,.067),(.16,.041)],'Ceramic',12)
 b.box((0,-.099,1.589),(.332,.211,.437),'Green',.013)
 b.box((0,-.203,1.586),(.291,.041,.388),'Patina',.009)
 for j in range(4):tick(b,-.031,-.224,1.66-j*.046,.128,.012,'Coal')
 b.rope([(.063,-.141,1.768),(.068,-.135,2.135),(.031,-.071,2.221),(.029,-.071,3.456)],.014,'Oil',6)
def trolley(b):
 wheels(b,.497,.173,'Juniper')
 b.stave((0,0,.398),(1.456,1.074,.083),1,7,b=.007)
 for s in SIDES:
  b.box((0,.239*s,.332),(1.431,.123,.099),'RedIron',.008)
  b.timber((s*.287,0,.417),(s*.046,0,1.251),.079,.086,'Green')
  b.box((s*.679,0,.391),(.131,1.097,.129),'Chili',.012)
 face(b,(0,0,1.261),.086,.231,'Brass',14,b=.009)
 with b.part('Walking beam',(0,0,1.261),'Y',motion=dict(kind='lift',degrees=22,seconds=8)):
  with b.at((0,-.097,0),axes=xz(.19199)):
   b.box(Z,(1.297,.102,.081),'Wood',.009)
   for s in SIDES:
    b.bar((.572*s,-.316,0),(.572*s,.428,0),.039,'Iron',8)
    for t in SIDES:
     b.bar((.572*s,.053+.183*t,0),(.572*s,.052+.379*t,0),.048,'Teak',10)
def clock(b):
 b.turned([(0,.237),(.062,.261),(.121,.182),(.322,.119),(.47,.111),(.522,.081)],'Juniper',13)
 b.cyl((0,0,1.131),.053,1.293,'Iron',12)
 face(b,(0,0,2.136),.497,.194,'Juniper',32,b=.012)
 for i in range(2):
  with b.at((0,0,2.136),rot=i*pi):
   face(b,(0,-.094,0),.431,.039,'Milk',28,b=.008)
   wheel(b,(0,-.124,0),.448,.028,.029,'Brass',28)
   for j in range(12):
    a=j*pi/6
    tick(b,.348*cos(a),-.114,.348*sin(a),.078 if j%3==0 else.048,.021,'Iron',a)
   for j,(length,a)in enumerate([(.191,2.549),(.294,1.257)]):
    b.timber((0,-.124-j*.009,0),(length*cos(a),-.124-j*.009,length*sin(a)),.032-.011*j,.011,'Red'if j else'Coal')
   pin(b,(0,-.129,0),.037,'Brass',.042)
def cage(b):
 b.stave((0,0,.043),(1.165,.863,.086),axis=1,boards=6,b=.007)
 for s in SIDES:
  for t in SIDES:footed(b,.538*s,.389*t,.015,.067,.068,.943,'Ocean',.005)
  b.box((0,.386*s,.914),(1.142,.066,.056),'Green',.008)
  b.box((.532*s,0,.916),(.071,.799,.077),'Green',.009)
  for j in range(8):
   b.box((-.436+.1246*j,.391*s,.493),(.018,.022,.863),'Pewter')
   b.box((.531*s,-.31+j*.089,.492),(.021,.019,.861),'Oil')
  for z in (.278,.508,.723):
   b.box((0,.401*s,z),(1.122,.016,.016),'Pewter')
   b.box((.539*s,0,z+.007),(.016,.779,.016),'Oil')
 for j in range(4):
  parcel(b,(-.244+.491*(j%2),-.173+(j//2)*.344,.084),.451,.31,.253,'Cream','Chili' if j<3 else'Ocean',.023*j)
 parcel(b,(-.12,.019,.333),.411,.54,.316,'Wood','Ink',.029)
 parcel(b,(.322,.131,.334),.302,.284,.255,'Sail','Red',.117)
def bag(b):
 taper(b,Z,[(0,.411,.272,0,0),(.114,.467,.396,0,0),(.436,.481,.322,.033,0),(.641,.23,.193,.059,.021),(.7,.131,.129,.047,.02),(.803,.259,.187,.089,.037)],'Rawhide',.077)
 lacing(b,(.047,.023,.694),.084,.014,n=2,m='Cord')
 b.rope([(.091,-.032,.681),(.163,-.101,.584),(.169,-.188,.458),(.124,-.207,.385),(.074,-.201,.438)],.009,'Cream',5)
 with b.at((.09,-.183,.391),axes=xz(-.166)):letter(b,Z,.232,.141,'Cream','Chili')
def bench(b):
 table(b,Z,1.451,.692,.813,'Teak','Juniper')
 with b.at((-.364,.034,.811)):
  b.box((0,0,.046),(.351,.441,.092),'Iron',.012)
  footed(b,0,.143,.071,.23,.116,.324,'Green')
  b.box((0,.014,.347),(.232,.364,.088),'Juniper',.008)
  b.cyl((0,-.085,.302),.039,.312,'Steel',10)
  b.timber((0,.106,.434),(0,-.356,.551),.044,.059,'Iron',A)
  b.bar((-.154,-.317,.537),(.154,-.317,.537),.044,'Chili',10)
  b.rope([(.066*cos(a),-.085+.066*sin(a),.211+a*.0036)for a in ramp(0,TAU*4.47,61)],.008,'Brass',5)
  b.box((0,-.092,.098),(.163,.241,.022),'Paper',.006)
 with b.at((.304,0,.81)):
  b.box((0,0,.028),(.62,.434,.056),'Wood',.007)
  for s in SIDES:
   b.box((.29*s,0,.109),(.061,.433,.136),'Bark',.009)
   b.box((0,.187*s,.115),(.558,.045,.139),'Cut',.006)
  for j in range(4):
   with b.at((-.173+.116*j,0,.102),rot=.044*j):
    b.box(Z,(.102,.29,.105),'Paper',.009)
    b.box((0,.046,.053),(.096,.042,.007),'Chili' if j%2 else'Juniper',.004)
def crossing(b):
 b.box((0,0,.081),(.485,.416,.162),'Stone',.018)
 for s in SIDES:footed(b,0,s*.131,.121,.155,.119,1.182,'Green')
 face(b,(0,0,1.11),.072,.468,'Pewter',14,b=.009)
 with b.part('Barrier',(0,0,1.11),'Y',motion=dict(kind='lift',degrees=-78,seconds=8)):
  b.box((1.156,0,0),(3.933,.112,.118),'Milk',.009)
  for j in range(6):b.box((.253+j*.505,0,0),(.27,.124,.131),'Chili',.009)
  b.box((-.596,0,.016),(.412,.141,.221),'Iron',.017)
  for x in (-.691,-.524):pin(b,(x,-.074,.04),.033,'Brass',.025)
  plate4(b,(1.44,-.071,-.054),.184,'Red','Cream')
def ties(b):
 for j in range(5):
  with b.at((.02*sin(j*.81),0,.077+j*.145),rot=(j%2)*.024):
   b.stave(Z,(1.283,.916,.147),1,5,mat=['Sleeper','Teak','Bark','Weather'],b=.011,gap=.018)
 for x in(-.409,.409):
  b.box((x,0,.379),(.084,.942,.758),'Steel',.013)
  b.stud((x,-.474,.669),.021,'Brass')
def lever(b):
 b.box((0,0,.067),(.618,.33,.134),'Bole',.017)
 b.box((0,0,.159),(.495,.263,.087),'Steel',.011)
 face(b,(0,0,.238),.087,.311,'Iron',14)
 for s in SIDES:
  b.rope([(.264*sin(t),.104*s,.237+.241*cos(t))for t in ramp(-1.2,1.2,13)],.026,'Oil',6)
  for x in(-.232,.232):footed(b,x,.106*s,.186,.039,.052,.204,'Iron',.006)
 with b.part('Switch',(0,0,.238),'Y'):
  with b.at(axes=xz(-.814)):
   b.cyl((0,0,.422),.031,.946,'Pewter',9)
   b.cyl((0,0,.263),.083,.131,'Chili',12,b=.009)
   b.cyl((0,0,.788),.055,.244,'Wood',10,b=.008)
def lantern(b):
 b.turned([(0,.139),(.051,.158),(.077,.138),(.289,.123),(.34,.151),(.361,.14),(.399,.089),(.437,.074)],'Juniper',16)
 for i in range(2):
  with b.at(rot=i*pi):
   face(b,(0,-.111,.197),.114,.134,'Brass',16,b=.01)
   face(b,(0,-.179,.197),.092,.044,'Rosehip'if not i else'Glass',16,b=.011)
   face(b,(0,-.179,.197),.086,.011,'Lamp',16)
 b.rope([(.136*cos(a),0,.342+.239*sin(a))for a in ramp(0,pi,13)],.015,'Oil',6)
 for j in range(6):
  with b.at(rot=j*pi/3):b.box((0,-.081,.397),(.044,.023,.016),'Coal',.004)
def marker(b):
 for s in SIDES:
  footed(b,.612*s,0,0,.248,.351,.168,'Stone',.014)
  footed(b,.612*s,0,.113,.139,.149,1.846,'Green')
  b.box((s*.612,0,1.916),(.192,.192,.125),'Brass',.012)
 b.box((0,0,1.361),(1.719,.161,.895),'Red',.033)
 b.box((0,-.07,1.356),(1.591,.058,.763),'Cream',.029)
 plate4(b,(-.389,-.104,1.379),.29,'Green','Milk')
 letter(b,(.301,-.104,1.496),.518,.323,'Milk','Red')
 for j in range(3):
  b.rope([(.002+.068*i,-.107,1.094+.069*j+.03*sin(i*1.73+j*.076))for i in range(10)],.014,'Ocean',6)
def build(b):
 if b.n in [82,83,84,98]:return route(b)
 return {85:engine,86:signal,87:buffer,88:platform,89:telegraph,90:trolley,91:clock,92:cage,93:bag,94:bench,95:crossing,96:ties,97:lever,99:lantern,100:marker}[b.n](b)
