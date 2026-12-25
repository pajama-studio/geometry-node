"""A windmill, cut straw and the harvest rows. Ring moulding and crops are geometry."""
from field import *
P.update(Stonebed='D6AA7E',Young='AFC05F',Wilt='798A3B',Kernel='F8CD70',Flax='D09839',GoldLeaf='E6AB3A',Pea='77A448',Egg='FFF5C8',Nettle='42703F',Oat='DC9942',Patch='55777F')
def mill(b):
 # A real walk-in opening in a tapered ten-sided shell.
 n=10;ang=TAU/n;k=tan(pi/n)
 def r(z):return 1.748-.166*z
 b.loft([ring(rad,z,n) for rad,z in [(1.783,0),(1.824,.028),(1.824,.112),(1.781,.138)]],'Ashlar')
 b.loft([ring(1.718,z,n) for z in (.1015,.1585)],'Cut')
 for i in range(n):
  with b.at(rot=i*ang):
   def sector(z,h,m):
    loops=[]
    for t in(z-.006*(i%2),h+.006*(i%2)):
     a=r(t);q=a-.137
     loops.append([(-a*k-.003,-a,t),(a*k+.003,-a,t),(q*k+.006,-q,t),(-q*k-.006,-q,t)])
    b.loft(loops,m)
   aperture=i in [1,3,5,7,9]
   if aperture:
    sector(.147,1.323,'Milk');sector(2.179,4.131,'Milk')
    a=atan(.166);w=r(1.75)*k
    with b.at((0,-r(1.75)+.031,1.75),tilt=-a):
     b.box(Z,(2*w+.026,.016,.906),'Clear',.004)
     for t in SIDES:
      b.box((0,0,t*.452),(2*w+.133,.173,.107),'Juniper',.011)
      with b.at((w*t,-.022,0),axes=xz(.056*t)):
       b.box(Z,(.114,.153,.918),'Juniper',.011)
     b.box((0,-.059,0),(.054,.083,.875),'Bark',.006)
     b.box((0,-.063,.053),(2*w,.095,.065),'Bark',.005)
   elif i:sector(.143,4.131,'Limewash'if i%4 else'Sail')
   else:
    sector(2.358,4.131,'Milk')
    for t in SIDES:b.timber((t*.558,-1.692,.141),(t*.435,-1.328,2.405),.134,.167,'Red')
    b.box((0,-1.312,2.374),(1.164,.251,.137),'Red',.017)
    footed(b,0,-1.982,0,1.357,.292,.078,'Stone')
   if i:b.timber((k*1.719,-1.716,.211),(k*1.061,-1.062,4.109),.068,.089,'Stone')
   if i and b.med:
    for j in range(3):b.box((0,-r(.412+.165*j),.412+.165*j),(1.022,.096,.115),'Stone' if j%2 else'Sandstone',.015)
 b.tube((0,0,3.028),r(3.03)-.105,r(3.03)+.091,.122,'Juniper',n)
 b.bar((0,-2.142,3.656),(0,-.591,3.656),.123,'Iron',16)
 b.box((0,-1.126,3.633),(.534,.221,.497),'Teak',.015)
 with b.part('Roof',(0,0,4.093)):
  b.turned([(0,1.19),(.094,1.34),(.249,1.341),(.32,1.257),(.856,.783),(1.252,.185),(1.335,.065)],['Beam','Bark','Rawhide','Tile','Red','RedIron'],n)
  for h,r0 in[(.262,1.349),(.82,.864),(1.158,.388)]:band(b,(0,0,h),r0,.064,'RedIron',n)
  b.cyl((0,0,1.377),.057,.317,'Brass',10)
  orb(b,(0,0,1.559),.102,'Gold',10,1.22)
 with b.part('Sails',(0,-1.989,3.656),'Y',tilt=pi/2,motion=dict(kind='cycle',degrees=-360,seconds=8)):
  b.cyl(Z,.272,.417,'Teak',16,b=.016)
  b.cyl((0,0,.204),.186,.087,'Juniper',14,b=.01)
  b.cyl((0,0,.247),.083,.065,'Gold',10,b=.01)
  for j in range(4):
   with b.at(rot=.627+j*pi/2):
    b.box((1.361,0,.012),(2.43,.129,.152),'Bole',.011)
    with b.at((0,0,0),tilt=-.116):
     for y in(.268,.567):
      b.box((1.719,y,-.053),(1.638,.053,.05),'Bole',.006)
     for k in range(9):
      x=.943+.193*k
      b.box((x,.306,.002),(.131,.643,.063),'Cream' if k<7 else'Chili',.006)
      nail(b,(x,.572,.036),.018,'Brass')
 b.info.update(roof='Roof',sill=.1585)
def sheaf(b):
 for i in range(34):
  a=i*2.3999;u=ray(a);v=across(a);r=.064+((i*.3886)%1)*.114
  p=scale(u,r);q=moved((0,0,.365),u,r*.461)
  base=moved((0,0,.593+.188*sin(i*5.633)**2),u,r*1.133)
  b.rope([plus(p,(0,0,.017)),q,base],.019 if b.med else .018,'Chaff' if i%2 else 'GoldLeaf',5 if b.med else 4,taper=.014)
  axis=unit(plus(C,scale(u,r*4.78)));tip=moved(base,axis,.264)
  b.bar(base,tip,.03 if b.med else .04,'Seed',6 if b.med else 5,.006 if b.med else .012)
  if b.med:
   for k in range(6):
    pt=mix(base,tip,.108*k)
    b.bar(pt,plus(moved(pt,axis,.072),scale(v,.031*(1 if k%2 else -1))),.021,'Grain'if k%2 else 'Kernel',5,.009)
  if i%2==0:blade(b,q,plus(scale(u,r*1.436),scale(C,.268)),.025,'Grain',bow=.149)
 b.cyl((0,0,.084),.149,.168,'Oat',12,.106)
 lacing(b,(0,0,.337),.094,.017,n=4,m='RedIron')
def bale(b):
 with b.at((0,0,.582),tilt=pi/2):
  b.cyl(Z,.553,1.031,'Chaff',24,b=.024)
  for s in SIDES:
   b.tube((0,0,s*.34),.536,.582,.051,'Bark',24)
   b.cyl((0,0,s*.511),.507,.034,'Straw',24,b=.004)
   count=157 if b.close else 91 if b.med else 54
   b.rope([(r*cos(t),r*sin(t),s*.529)for t in ramp(0,TAU*5.337,count)for r in[.04+.013*t]],.022,'Grain' if s>0 else'Ochre',5)
  if b.med:
   for j in range(28):
    a=j*TAU/28
    b.bar((.551*cos(a),.551*sin(a),-.481),(.551*cos(a+.048),.551*sin(a+.048),.474),.017,'Grain' if j%2 else'Seed',5,.008)
def rick(b):
 for t in SIDES:
  b.box((0,t*.562,.082),(2.325,.133,.164),'Bark',.012)
 b.stave((0,0,.193),(2.213,1.657,.095),0,11,b=.011)
 for j in range(5):
  w=2.021-.174*j;d=1.489-.154*j
  with b.at((-.039*j,.019*j,.234+j*.294),rot=j*.023):
   taper(b,Z,[(0,w*.861,d*.937,0,0),(.184,w,d,.052,0),(.299,w*.933,d*.915,0,0),(.346,w*.772,d*.791,.024,.023)],'Chaff' if j%2 else'Grain',.158)
   if b.med:
    for s in SIDES:
     for i in range(21):
      u=w*(i-10)*.041;v=d*.433*s
      b.bar((u+.031,v,.194),(u+.044,v*1.26,.059+.053*cos(i*4.1)),.019,'Seed'if i%3==1 else'Flax',5,.005)
 for s in SIDES:
  b.rope([(.374*s,y,z)for y,z in [(-.789,.205),(-.806,.671),(-.405,1.651),(-.227,1.752),(.419,1.74),(.794,.874),(.801,.183)]],.022,'Bark',6)
def bed(b,w=2.739,d=1.273):
 b.box((0,0,.107),(w-.119,d-.112,.214),'Loam',.036)
 for s in SIDES:
  b.box((0,s*(d/2-.047),.135),(w,.094,.218),'Wood',.009)
  b.box((s*(w/2-.051),0,.128),(.081,d-.166,.206),'Bark',.011)
  for t in SIDES:
   footed(b,s*(w/2-.109),t*(d/2-.097),.042,.115,.106,.264,'Teak',.008)
 for t in SIDES:
  taper(b,(0,t*d*.207,.193),[(0,w-.231,d*.328,0,0),(.074,w-.361,d*.171,0,0)],'EarthDark',.044)
def cabbage(b):
 bed(b)
 for t in SIDES:
  for j in range(5):
   if t==-1 and j==3:continue
   x=(j-2)*.499
   with b.at((x,.26*t,.234),rot=1.36*j):
    b.cyl((0,0,.065),.052,.13,'Nettle',8)
    for k in range(18):
     if b.lod==2 and k%3==2:continue
     a=2.403*k;w=k/17
     v=plus(scale(ray(a),.234-.192*w),scale(C,.126+.182*w))
     u=moved((0,0,.013+.044*w),ray(a),.02)
     blade(b,u,v,.097-.054*w,('Nettle','Leaf','Pea','Young','Birch','Bud')[k//3],normal=mix(C,ray(a),.158*w),bow=-.23,twist=.13*sin(k))
def carrots(b):
 bed(b)
 for t in SIDES:
  for i in range(7):
   x=(i-3)*.339
   if t==-1 and i in(1,2):continue
   y=t*.263+.026*sin(i*3.215)
   with b.at((x,y,.229),rot=i*1.763):
    b.turned([(0,.042),(.043,.106),(.087,.113),(.116,.069),(.131,.03)],'Pumpkin',10)
    for j in range(5):
     a=j*2.412;u=ray(a);l=.167+.062*sin(j+i)
     st=(0,0,.116);p=plus(st,plus(scale(u,l*.703),scale(C,.217+l*.444)))
     b.bar(st,p,.008,'Stem',5,.004)
     for k in range(3 if b.med else 1):
      v=plus(scale(across(a),.066*(-1 if k%2 else 1)),scale(C,.088))
      blade(b,mix(st,p,.346+.189*k),v,.027,'Nettle'if k%2 else'Leaf',twist=.317)
     blade(b,mix(st,p,.689),scale(sub(p,st),.491),.037,'LeafLight')
def trellis(b):
 bed(b,2.458,1.164)
 for j in range(5):
  x=(j-2)*.478
  for s in SIDES:
   a=(x+s*.029,.333*s,.142);t=(x+s*.029,-.056*s,1.94)
   b.bar(a,t,.031,'Cut',7,.022)
   if j==1 and s==1:continue
   pts=[plus(mix(a,t,i/19),(.067*cos(i*.941),.069*sin(i*.941),0))for i in range(19)]
   b.rope(pts,.011,'Stem',5 if b.med else 4,taper=.006)
   for i in range(2,18,2):
    q=pts[i];u=ray(i*2.566+s*j)
    blade(b,q,plus(scale(u,.191),(.019,0,.099)),.097,('Leaf','Nettle','Fern')[(i+j)%3],bow=.182)
    if i%3==0:
     b.rope([q,moved(moved(q,C,-.08),u,.061),moved(moved(q,C,-.204),u,.046)],.028,'Young',6,taper=.017)
 b.bar((-1.184,0,1.746),(1.184,0,1.746),.039,'Teak',8)
def scare(b):
 b.cyl((0,0,.081),.141,.162,'Weather',9,.124)
 footed(b,0,0,.073,.075,.079,1.954,'Cocoa')
 with b.at((0,0,1.471),axes=xz(.094)):
  b.bar((-.928,0,0),(.894,0,0),.038,'Bark',8)
  taper(b,(0,0,-.627),[(0,.498,.223,-.046,.014),(.1,.448,.25,0,0),(.544,.583,.331,0,0),(.715,.361,.226,0,0)],'Patch',.091)
  for s in SIDES:
   b.bar((s*.136,0,-.025),(s*.721,0,-.046),.114,'Patch',8,.092)
   b.bar((s*.622,0,-.042),(s*.729,0,-.045),.102,'Chili',8,.098)
   for j in range(7):b.bar((s*.683,.017*sin(j*.56),-.047),(s*(.844+.071*cos(3.66*j)),.081*sin(j*.859),-.163+.037*j),.021,'Straw',5,.007)
  with b.at((.088,-.137,-.429),axes=xz(.154)):
   b.box(Z,(.164,.031,.142),'Chaff',.003)
   if b.med:
    for j in range(4):tick(b,-.06+.04*j,-.016,.044,.026,.009,'Chili')
  for j in range(3):face(b,(-.015,-.14-j*.01,-.338+.154*j),.022,.041,'Brass',9)
 with b.at((-.016,-.013,1.879),axes=xz(-.271)):
  b.turned([(0,.172),(.049,.367),(.084,.344),(.11,.175),(.299,.146),(.335,.104)],'Straw',18)
  band(b,(0,0,.131),.178,.064,'Chili',18)
 b.turned([(1.501,.148),(1.596,.208),(1.851,.197),(1.914,.149)],'Sail',14,smooth=True)
 b.torus((0,0,1.604),.197,.048,'Red',18)
 ribbon(b,[(.11,.02,1.594),(.33,-.02,1.523),(.427,-.088,1.39),(.642,-.196,1.279)],.061,.03,'Chili')
def gate(b):
 for s in SIDES:
  footed(b,s*1.354,0,0,.189,.189,1.291,'Green')
  b.box((1.354*s,0,1.284),(.218,.216,.104),'Red',.014)
 for z in (.363,.979):
  b.timber((-1.352,-.042,z-.11),(-1.203,-.229,z-.11),.056,.055,'Pewter',C)
  b.cyl((-1.205,-.224,z-.024),.025,.219,'Brass',12,b=.005)
  b.cyl((-1.205,-.224,z+.081),.039,.024,'Brass',12,b=.005)
 with b.part('Gate',(-1.205,-.224,.141),'Z',motion={'kind':'lift','degrees':-88,'seconds':8}):
  for x in(.178,2.321):footed(b,x,0,.046,.146,.088,.981,'Bark',.009)
  for j in range(3):
   z=.201+.359*j
   b.box((1.235,-.041,z),(2.307,.083,.153),'Pinewood',.009)
   for s in(.179,2.321):b.stud((s,-.084,z))
  b.timber((.211,.029,.193),(2.272,.029,.918),.135,.067,'Cream')
  for z in(.222,.838):
   b.cyl((0,0,z),.051,.103,'Pewter',14,b=.006)
   b.timber((.017,-.005,z),(.255,-.093,z),.054,.084,'Iron',C)
 b.box((1.24,-.127,.708),(.291,.102,.102),'Brass',.009)
 b.info['swing']=['-Y',2.44]
def fence(b):
 b.info.update(length=3)
 for s in SIDES:
  footed(b,s*1.277,.033,0,.149,.155,1.09,'Teak',.012)
  b.box((s*1.277,.033,1.088),(.171,.181,.079),'Cut',.009)
 for j in range(2):
  z=.341+j*.511
  b.box((0,-.081,z),(2.993,.119,.159),'Plank' if j else'Wood',.011)
  for s in SIDES:
   b.stud((s*1.277,-.141,z))
   worn(b,(s*.764,-.141,z+.021),.226,.021,'Cut')
def wagon(b):
 ax=.408*1.049
 for t in SIDES:
  b.bar((t*.802,-.834,ax),(t*.802,.834,ax),.063,'Steel',10)
  b.box((0,.491*t,.513),(2.442,.119,.146),'Bark',.011)
  for s in SIDES:rolling(b,(t*.802,s*.774,ax),.408,.111,12,'Teak','Red')
 b.stave((0,0,.615),(2.431,1.309,.087),axis=1,boards=9)
 for s in SIDES:
  for j in range(5):
   x=(j-2)*.569
   b.timber((x,.571*s,.59),(x,.78*s,1.401),.081,.082,'Bole',A)
  for j in range(3):
   b.box((0,(.651+.059*j)*s,.761+.242*j),(2.467,.084,.157),'Wood' if j!=1 else'Plank',.012)
  b.box((s*1.15,0,.822),(.071,1.24,.365),'Red',.009)
  b.timber((-1.039,.428*s,.497),(-1.872,.05*s,.336),.079,.084,'Teak',B)
  with b.at((.526*s,0,.661),rot=.041*s):
   b.box((0,0,.323),(.962,1.099,.665),'Grain',.117)
   for t in SIDES:b.box((.271*t,0,.322),(.047,1.124,.699),'Rope',.009)
 b.timber((-1.787,0,.341),(-2.815,0,.126),.096,.102,'Bole')
 b.torus((-2.822,0,.117),.102,.021,'Iron',14)
def churn(b):
 b.turned([(0,.166),(.033,.214),(.408,.211),(.548,.134),(.647,.149),(.667,.17)],'Ceramic',20,smooth=True)
 for z,r in [(.056,.229),(.569,.152),(.669,.177)]:band(b,(0,0,z),r,.047,'Seablue',20)
 b.cyl((0,0,.68),.164,.052,'Tin',16,b=.009)
 b.rope([(-.079,0,.687),(-.064,0,.76),(.062,0,.76),(.079,0,.687)],.014,'Seablue',6)
 for s in SIDES:
  b.rope([(s*.149,0,.502),(s*.271,0,.456),(s*.296,0,.383),(s*.236,0,.31),(s*.183,0,.303)],.019,'Pewter',7)
def well(b):
 b.tube((0,0,.336),.484,.718,.672,'Stone',16)
 b.cyl((0,0,.155),.511,.044,'Deep',16)
 for i in range(3):
  for j in range(12):
   with b.at(rot=(j+i*.5)*TAU/12):
    b.box((0,-.687,.116+.215*i),(.323,.126,.2),'Stonebed' if (i*7+j)%3 else 'Ashlar',.021)
 b.tube((0,0,.688),.463,.771,.102,'Sandstone',16)
 for s in SIDES:
  footed(b,s*.628,0,.61,.129,.141,1.452,'Bark')
  b.timber((s*.628,0,1.661),(s*.628,.383,1.866),.071,.079,'Teak',A)
  with b.at((0,s*.34,2.104),tilt=-s*.514):
   b.box(Z,(1.919,.673,.136),'Tile',.013)
   if b.med:
    for j in range(8):b.box(((j-3.5)*.223,0,.072),(.053,.688,.051),'Sunred',.007)
  b.box((s*.628,0,2.044),(.136,1.146,.101),'Bole',.014)
  b.box((s*.628,0,2.132),(.141,.147,.237),'Bark',.012)
 b.bar((-.996,0,2.286),(.996,0,2.286),.091,'Roof',10)
 b.bar((-.871,0,1.556),(.907,0,1.556),.068,'Wood',12)
 b.bar((-.81,0,1.556),(-.81,-.197,1.369),.029,'Iron',7)
 b.bar((-.794,-.197,1.369),(-1.017,-.197,1.369),.036,'Red',8)
 b.bar((0,-.047,1.524),(0,-.044,1.156),.016,'Rope',7)
 bucket(b,(0,-.045,.663),.185,.335,'Tin','Water')
def packets(b):
 b.box((0,0,.037),(.741,.432,.074),'Teak',.011)
 for s in SIDES:
  b.box((s*.343,0,.126),(.044,.434,.202),'Wood',.007)
  b.box((0,s*.194,.116),(.676,.073,.164),'Green',.009)
  b.box((s*.105,0,.132),(.021,.341,.187),'Cut',.004)
 for i in range(3):
  for j in range(3 if i else 2):
   with b.at(((i-1)*.213,-.102+j*.092,.201),tilt=-.092-.061*j):
    b.box(Z,(.172,.034,.268),'Paper',.009)
    tick(b,0,-.016,.093,.131,.031,('Green','Chili','Chaff')[i])
    face(b,(0,-.017,.031),.029,.014,('Pumpkin','Green','Brass')[i],10)
def can(b):
 b.turned([(0,.203),(.024,.261),(.391,.238),(.463,.172),(.472,.137),(.442,.133),(.375,.213),(.062,.233),(.046,.184)],'Seablue',20)
 band(b,(0,0,.066),.271,.054,'Cream',20)
 b.torus((0,0,.458),.152,.019,'Ocean',19)
 b.rope([(.224,0,.35),(.401,0,.431),(.488,0,.281),(.383,0,.122),(.23,0,.116)],.039,'Ocean',8)
 b.rope([(0,-.207,.398),(0,-.247,.606),(0,-.112,.738),(0,.129,.73),(0,.237,.619),(0,.192,.419)],.03,'Seablue',8)
 u=(-.139,0,.117);p=(-.682,0,.542)
 b.bar((-.174,0,.082),p,.071,'Seablue',13,.041)
 with b.at(p,axes=axes_z(u)):
  b.turned([(-.07,.061),(.069,.129),(.096,.134),(.13,.095)],'Brass',14)
  if b.med:
   for v,w in ring2(7):b.cyl((.064*v,.064*w,.13),.009,.009,'Ink',6)
def ladder(b):
 for s in SIDES:
  a=(s*.405,-.373,.041);p=(s*.231,.019,2.46)
  b.timber(a,p,.078,.086,'Wood')
  b.timber((s*.351,.619,.034),(s*.237,.034,2.276),.057,.066,'Bole')
  footed(b,s*.405,-.373,0,.094,.094,.093,'Pewter',.006)
  footed(b,s*.351,.619,0,.079,.085,.072,'Pewter',.004)
  b.bar((s*.321,-.221,1.018),(s*.281,.354,1.049),.013,'Brass',6)
 for k in range(8):
  t=.087+k*.117
  b.box((0,-.373+.392*t,.041+2.419*t),(.838-.346*t,.092,.051),'Cut',.007)
def pumpkin(b):
 b.rope([(-.692,.033,.028),(-.421,.042,.055),(-.211,.133,.076),(.059,0,.041),(.268,.133,.137),(.551,.088,.067)],.021,'Leaf',6,taper=.012)
 for j,(x,y,r)in enumerate([(-.282,.041,.252),(.348,.098,.184)]):
  with b.at((x,y,0)):
   b.cyl((0,0,.36*r),r*.555,.72*r,'Pumpkin',10)
   for i in range(9):
    a=TAU*i/9
    with b.at(rot=a):
     pts=[(r*u,0,r*h)for u,h in[(.278,.301),(.487,.386),(.619,.671),(.543,1.094),(.266,1.371)]]
     b.rope(pts,r*.329 if j==0 else r*.314,'Pumpkin'if i%3 else 'Orange',7)
   b.rope([(0,0,1.201*r),(.017,0,1.578*r),(.058,.019,1.727*r)],.033,'Stem',6,taper=.023)
   b.rope([(.051+.041*cos(t),.023+.057*sin(t),1.637*r+t*.0047)for t in ramp(0,TAU*1.54,21)],.009,'Nettle',5,taper=.004)
 for i in range(6):
  t=i*2.388;root=(-.262 if i%2 else .249,.012,.065)
  blade(b,root,(.427*cos(t),.284*sin(t),.119),.117,'Fern'if i%2 else'Leaf',bow=.157)
def coop(b):
 for x in (-.648,.648):
  for y in (-.487,.412):footed(b,x,y,0,.102,.116,.564,'Bark')
 b.box((0,0,.562),(1.617,1.26,.11),'Teak',.012)
 for s in SIDES:
  b.box((s*.741,0,.973),(.107,1.152,.788),'Sunred',.012)
  b.box((s*.493,-.538,.965),(.521,.103,.743),'Red',.009)
  b.box((.244*s,-.589,.86),(.057,.065,.568),'Cream',.009)
  flat_front(b,(0,s*.551,1.297),[(-.777,0),(.774,0),(0,.402)],.102,'Chili')
  along(b,(s*.469,.031,1.497),.977,1.481,.101,-s*.449,'Fir',.014)
 b.box((0,.551,.954),(1.477,.091,.754),'Station',.011)
 b.box((0,-.554,1.216),(.519,.076,.214),'Cream',.007)
 b.bar((0,-.713,1.731),(0,.794,1.731),.071,'Juniper',10)
 face(b,(0,-.617,1.449),.119,.041,'Ink',13)
 wheel(b,(0,-.623,1.449),.135,.041,.052,'Cream',13)
 with b.at((0,-1.195,.311),tilt=.442):
  b.box(Z,(.375,1.339,.052),'Plank',.007)
  for j in range(6):b.box((0,(j-2.5)*.203,.032),(.398,.057,.051),'Bark',.004)
def feed(b):
 for s in SIDES:
  footed(b,.612*s,0,0,.132,.572,.287,'Bole')
  with b.at((0,s*.213,.374),tilt=-.476*s):b.box(Z,(1.621,.071,.297),'Wood',.009)
  b.box((s*.771,0,.377),(.078,.423,.261),'Bark',.009)
 b.box((0,0,.261),(1.533,.37,.066),'Teak',.009)
 b.box((0,0,.328),(1.495,.352,.101),'Oat',.026)
 for j in range(32 if b.med else 10):
  x=.184*(j%8-3.5)+.03*sin(j*4.512);y=.083*(j//8-1.5)+.022*cos(j*4.337)
  b.cyl((x,y,.378+.011*sin(j)),.023,.033,'Kernel' if j%3 else'Wheat',6,.014)
def build(b):
 return {62:mill,63:sheaf,64:bale,65:rick,66:cabbage,67:carrots,68:trellis,69:scare,70:gate,71:fence,72:wagon,73:churn,74:well,75:packets,76:can,77:ladder,78:pumpkin,79:coop,80:feed}[b.n](b)
