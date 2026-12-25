"""Salt flats. Appliances, water control and a field office."""
from field import *
P.update(SeaSalt='F9F6E9',Cold='CDDCD7',Bloom='E88579',ReedPink='BD5158',Sunpink='DEA27D',Barrel='956340')
def pump(b):
 h=3.793
 for s in SIDES:
  for t in SIDES:
   footed(b,s*.904,t*.899,0,.36,.338,.159,'Ashlar',.018)
   b.timber((s*.914,t*.903,.113),(s*.234,t*.231,3.527),.139,.151,'Wood')
 for s in SIDES:
  for i in range(2):
   with b.at(rot=(pi if s<0 else 0)+i*.5*pi):
    b.timber((-.802,-.793,.579),(.47,-.472,2.307),.081,.077,'Teak')
    b.timber((.797,-.718,.574),(-.468,-.389,2.304),.073,.069,'Rawhide')
    b.box((0,-.817,.548),(1.755-i*.031,.134,.116+i*.026),'Juniper',.008)
    b.box((0,-.471,2.32),(1.076-i*.029,.114,.122+i*.026),'Salt',.009)
    for t in SIDES:b.stud((t*.732,-.886,.544),.027,'Pewter')
 for s in SIDES:b.box((s*.233,0,3.345),(.104,1.068,.119),'Bole',.009)
 b.stave((0,0,3.413),(1.089,1.052,.107),1,6,b=.006)
 b.turned([(3.444,.262),(3.774,.229),(3.865,.198),(3.909,.19)],'Turquoise',12)
 b.cyl((0,0,3.913),.236,.076,'Brass',12)
 # the bearing and tail remain stationary. Only the front rotor is keyed
 b.bar((0,-1.034,h),(0,.31,h),.078,'Steel',12)
 b.bar((0,.144,h+.083),(0,1.772,h+.186),.034,'Iron',8)
 b.bar((0,.14,h-.098),(0,1.772,h+.181),.029,'Iron',8)
 with b.at((0,1.524,h+.113),rot=pi/2):
  flat_front(b,Z,[(-.364,-.135),(.342,-.276),(.418,.383),(-.329,.21)],.047,'Chili')
  tick(b,.062,-.027,.034,.422,.059,'Cream',.035)
 with b.part('Fan',(0,-.914,h),'Y',tilt=pi/2,motion=dict(kind='cycle',degrees=720,seconds=8)):
  b.cyl(Z,.183,.306,'Red',20,b=.012)
  b.cyl((0,0,.16),.114,.075,'Brass',14,b=.009)
  for r in [.527,1.228]:b.tube((0,0,-.016),r-.032,r,.042,'Tin',48)
  for j in range(16):
   with b.at(rot=j*TAU/16):
    if j%2==0:b.box((.352,0,0),(.391,.054,.069),'Brass',.004)
    with b.at((.915,0,.026),tilt=.24):
     b.poly([(-.452,-.045),(.437,-.195),(.484,.154),(-.408,.099)],-.02,.041,'Ceramic' if j%4 else 'Red')
     if b.med:b.poly([(.339,-.169),(.423,-.184),(.463,.152),(.374,.143)],.019,.009,'Sunred' if j%4 else 'Milk')
     nail(b,(.294,0,.024),.021,'Brass')
 b.cyl((0,0,1.715),.061,3.428,'Iron',12)
 b.turned([(0,.237),(.122,.254),(.187,.178),(.619,.143),(.678,.183),(.723,.159)],'Ocean',14)
 b.rope([(0,-.084,.502),(0,-1.214,.502),(0,-1.327,.465),(0,-1.38,.363)],.089,'Copper',10)
 band(b,(0,-1.379,.369),.102,.069,'Brass',12)
 b.info['outlet']=[0,-1.38,.331]
def gauge(b):
 footed(b,0,0,0,.288,.289,.105,'Stone')
 footed(b,0,0,.078,.098,.105,1.712,'Juniper')
 footed(b,0,-.072,.104,.167,.051,1.622,'Cream',.005)
 for j in range(16):
  if j%2==0 or b.med:
   tick(b,-.023 if j%2 else -.008,-.098,.171+j*.098,.111 if j%2 else .142,.016 if j%2 else .047,'Chili')
 b.box((0,-.02,1.737),(.202,.172,.089),'Chili',.012)
 b.box((.127,-.027,1.116),(.111,.074,.205),'Brass',.009)
 flat_front(b,(.128,-.11,1.036),[(-.119,.042),(.068,-.067),(.068,.12)],.054,'Juniper')
def crystal(b,c,r,h,j):
 with b.at(c,rot=2.398*j,tilt=.082+.113*sin(j*7.255+1.22)):
  q=sin(j*16.5)
  b.loft([[(x+dx,y,z) for x,y in cutrect(r*u,r*u*(.764+q*.136),r*.192)]for z,u,dx in [(0,1.78,0),(.697*h,1.937,r*.146),(h,.866,r*(.172+.233*q))]],('SeaSalt','Cold','Snow','Quartz')[j%4])
def pan(b):
 core=b.n==23
 b.info.update(pitch=3,water=.193)
 b.box((0,0,.077),(2.889,2.885,.154),'Rock',.021)
 b.box((0,0,.164),(2.745,2.743,.058),'Pale' if core else 'Shallow',.014)
 for s in SIDES:
  b.box((0,s*1.407,.171),(2.929,.146,.227),'Bleach' if core else'Plank',.015)
  b.box((s*1.406,0,.157),(.152,2.706,.213),'Weather',.012)
  for t in SIDES:
   footed(b,s*1.398,t*1.392,.017,.181,.178,.335,'Bole',.014)
   nail(b,(s*1.398,t*1.392,.351),.039,'Steel')
 if core:
  # A lee corner of the bed is left dry. Crystals step up towards its edge.
  pts=[(-1.352,-1.368),(1.355,-1.353),(1.342,.877),(.731,.51),(-.314,-.231)]
  b.poly(pts,.183,.033,'Salt')
  for i in range(49):
   if b.lod==2 and i%3:continue
   x=b.rng.uniform(-1.208,1.221);y=b.rng.uniform(-1.228,.525*x-.036)
   crystal(b,(x,y,.184),.059+.057*b.rng.random(),.058+.134*b.rng.random(),i)
 else:
  for i in range(8):
   t=1.012-i*.283
   b.box((.878*cos(i*3.355),t,.194),(.26+.067*(i%4),.033,.008),'Water' if i%2 else 'Breaker',.004)
  for t in SIDES:b.box((.261*t,1.258,.313),(.061,.52,.167),'Bark',.01)
  b.box((0,1.256,.292),(.504,.545,.058),'Wood',.006)
  b.box((0,1.274,.323),(.479,.517,.033),'Water',.005)
def sluice(b):
 for s in SIDES:
  footed(b,.682*s,0,0,.281,.758,.131,'Stone',.014)
  footed(b,.682*s,0,.102,.157,.167,1.509,'Bark',.009)
  b.box((s*.601,-.066,.746),(.084,.156,1.409),'Pewter',.005)
 b.box((0,0,1.466),(1.524,.217,.183),'Juniper',.013)
 for s in SIDES:b.stud((s*.683,-.109,1.464),.037)
 b.stave((0,0,.642),(1.244,.11,.978),axis=2,boards=5,mat=['Teak','Wood','Plank'],b=.008)
 b.box((0,-.056,1.051),(1.182,.093,.127),'Iron',.007)
 b.cyl((0,0,1.479),.044,.981,'Steel',10)
 if b.med:
  b.rope([(.046*cos(t),.046*sin(t),1.119+t*.00281) for t in ramp(0,TAU*41,369)],.008,'Iron',5)
 b.cyl((0,0,1.57),.103,.109,'Brass',12,b=.008)
 with b.at((0,0,1.925),tilt=pi/2):rolling(b,Z,.292,.054,6,'Red','Chili','Brass')
 b.cyl((.276,0,2.005),.029,.191,'Iron',8)
 b.cyl((.276,0,2.073),.04,.124,'Wood',8,b=.005)
def heap(b):
 profile=[(0,.839),(.091,.804),(.35,.473),(.63,.218),(.733,.057)]
 # Keep an eight-sided base in the distance so both axes retain the full footprint.
 if b.med:b.turned(profile,'Salt',12)
 else:b.loft([ring(r,z,8) for z,r in profile],'Salt')
 for i in range(43):
  j=i*.61803;d=.719-i*.016;r=.1+.063*sin(i*7.13)
  if b.lod==2 and i%2 and i<37:continue
  z=max(.038,.706-.818*d)+(.068 if .258<d<.28 else 0)
  crystal(b,(d*cos(j*6.28),d*sin(j*6.28),z),r,.139+.086*cos(i*2.142),i)
def comb(b):
 b.box((0,0,.166),(1.265,.097,.068),'Rawhide',.008)
 for i in range(13):
  footed(b,(i-6)*.097,0,0,.041,.037,.154,'Cut',.004)
 b.bar((0,.008,.16),(0,1.621,.041),.033,'Wood',8)
 for s in SIDES:b.bar((.44*s,0,.163),(0,.461,.122),.018,'Steel',7)
 with b.at((0,1.493,.049),tilt=pi/2+.067):band(b,Z,.039,.228,'Juniper',12)
def balance(b):
 b.turned([(0,.201),(.037,.224),(.065,.185),(.118,.103),(.171,.051),(.739,.041),(.779,.076),(.812,.07)],'Juniper',14)
 pin(b,(0,-.074,.726),.061,'Brass',.142)
 with b.at((0,-.11,.726),axes=xz(.029)):
  b.box(Z,(1.301,.053,.068),'Brass',.009)
 for s in SIDES:
  with b.at((s*.588,-.109,.244+s*.017)):
   b.turned([(-.067,.062),(-.049,.173),(.023,.274),(.038,.277),(.038,.252),(-.036,.147),(-.037,.067)],'Brass',20,seal=False)
   b.cyl((0,0,-.051),.081,.026,'Brass',12)
   for v,u in ring2(3,.01):
    b.bar((0,0,.482),(.265*v,.265*u,.022),.009,'Steel',5)
   if s==1:
    for j in range(5):
     crystal(b,(.101*cos(j*1.756),.101*sin(j*1.756),-.046),.069,.124+j*.015,j)
   else:
    profile(b,Z,[(-.041,.105),(.045,.109),(.122,.047),(.138,.071),(.176,.055)],'Pewter',12)
def sack(b,r=.272,h=.687,mat='Parchment'):
 # angular section pleats with an off-axis mouth
 layers=[(0,.724),(.072,.977),(.414,1),(.689,.703),(.858,.201),(.886,.195),(1,.362)]
 count=[18,12,8][b.lod]
 b.loft([[(r*(a*w+.148*t*t),r*.767*d*w*(1+.083*sin(i*5.1+t)),h*(t+.016*(t>.96)*sin(i*2.7)))for i,(a,d) in enumerate(ring2(count,.016+t*.241))]for t,w in layers],mat,soft=True)
 lacing(b,(r*.112,0,h*.86),r*.212,r*.033,0,2,'Rust')
 b.rope([(r*x,-r*y,h*z)for x,y,z in [(.19,.156,.877),(.288,.343,.743),(.361,.628,.51),(.312,.735,.246),(.245,.684,.076)]],.008,'Wood',5)
 if b.med:
  b.box((-.054,-.192,.336),(.143,.063,.123),'Salt',.007)
  for j in range(3):tick(b,-.054,-.224,.301+j*.031,.117-j*.013,.009,'Rust')
def basket(b):
 n=18 if b.med else 12
 def oval(t,f):return [(u*f*.389,v*f*.267,.301*t) for u,v in ring2(n)]
 b.loft([oval(0,.762),oval(.273,.893),oval(.977,1),oval(.983,.904),oval(.121,.747)],'Plank')
 for j in range(6 if b.med else 3):
  t=(j+.71)/(6 if b.med else 3)
  b.rope(oval(t,.85+t*.17),.016 if b.med else .021,'Wheat'if j%2 else 'Wood',5,closed=True)
 b.rope(oval(.941,1),.023,'Bark',6,closed=True)
 for j in range(8):
  crystal(b,(.218*cos(j*.814),.129*sin(j*.814),.034),.087,.19+j*.016,j)
 b.bar((.028,0,.156),(.422,.066,.464),.026,'Teak',7)
 with b.at((.065,.014,.206),axes=xz(.711)):
  b.box(Z,(.239,.135,.022),'Tin',.009)
  for s in SIDES:b.box((0,s*.063,.022),(.211,.025,.06),'Tin',.004)
def punt(b):
 rows=[(-1.614,.129),(-1.428,.425),(.906,.566),(1.393,.412),(1.781,.075)]
 def shape(z,f):
  return [(a*f,-w*f,z+.095*(abs(a)/1.78)**4)for a,w in rows]+[(a*f,w*f,z+.095*(abs(a)/1.78)**4)for a,w in rows[::-1]]
 # rim, outer and inner skin. Bottom panels run across the beam to prevent a fan over a long open hold.
 n=len(rows);ext=[[ (x,y,0.)for x,y,_ in shape(0,.797)],shape(.152,.889),shape(.411,1),shape(.461,1.005),shape(.452,.923),shape(.084,.773)]
 vs=sum(ext,[]);fs=[];cols=[]
 for i in range(5):
  a=i*n*2;k=(i+1)*n*2
  for j in range(n*2):
   p=(j+1)%(n*2)
   fs.append((a+j,a+p,k+p,k+j));cols.append(('RedIron','Turquoise','Salt','Wood','Cedar')[i])
 for j in range(n-1):
  a=10*n;z=2*n-1
  fs.extend([(j,z-j,z-j-1,j+1),(a+j,a+j+1,a+z-j-1,a+z-j)]);cols.extend(['Ink','Wood'])
 b.raw(vs,fs,cols)
 for x,w in [(-.902,.884),(.17,.972),(.925,1.089)]:
  b.box((x,0,.359),(.236,w,.071),'Plank',.013)
  if b.med:
   for t in SIDES:nail(b,(x,w*.428*t,.393),.021,'Brass')
 footed(b,-1.238,0,.077,.081,.069,.552,'Bark')
 b.box((-1.238,0,.575),(.046,.281,.069),'Bark',.009)
 for s in SIDES:footed(b,-1.238,s*.112,.563,.05,.054,.133,'Bole')
def pole(b):
 b.bar((-1.338,0,.038),(1.072,0,.038),.035,'Plank',10)
 for x in(-1.184,-1.046):
  with b.at((x,0,.038),axes=axes_z(A)):band(b,Z,.038,.094,'Juniper',10)
 for s in SIDES:b.bar((.952,.012*s,.038),(1.293,.096*s,.038),.031,'Steel',7,.017)
def moor(b):
 for t in SIDES:
  x=t*.304;h=.87+.091*t
  b.cyl((x,0,h*.5),.121,h,'Weather',12,b=.011)
  b.cyl((x,0,h-.004),.105,.034,'Cut',12)
  lacing(b,(x,0,h-.099),.13,.017,n=2)
 b.box((0,-.116,.374),(.923,.074,.127),'Teak',.01)
 for s in SIDES:
  b.rope([(-.317,-.102,.486+s*.199),(-.203,-.18,.486+s*.123),(0,-.191-s*.015,.481),(.204,-.17,.478-s*.144),(.343,-.089,.479-s*.223)],.014,'Cord',6)
def samphire(b):
 b.cyl((0,0,.028),.145,.056,'Stone',9,.105)
 for i in range(13):
  a=i*2.3992;length=.283+.131*sin(i*7.429)
  u=scale(ray(a),.34+.351*i/13);v=across(a)
  root=scale(ray(a),.079)
  start=moved(root,C,.024);tip=moved(start,plus(C,u),length)
  c=('Bloom','Rosehip','ReedPink','Sunpink')[i%4]
  b.rope([start,moved(mix(start,tip,.521),v,.019),tip],.022,c,6 if b.med else 4,taper=.014)
  for j in range(3):
   p=mix(start,tip,.232+.232*j)
   r=moved(p,plus(plus(C,u),scale(v,(-1 if j%2 else 1)*.76)),.107)
   b.bar(p,r,.014,'Bloom',6 if b.med else 4,.008)
   blade(b,p,sub(moved(r,u,.051),p),.038 if b.med else .041,c,bow=.229,normal=v)
def barrel(b):
 b.turned([(0,.271),(.091,.317),(.341,.359),(.614,.35),(.828,.297),(.881,.298)],'Barrel',20)
 for h,r in [(.101,.333),(.284,.364),(.676,.352),(.831,.308)]:
  band(b,(0,0,h),r,.055,'Pewter',20)
 if b.med:
  for j,a in enumerate(ramp(0,TAU,16)[:-1]):
   b.rope([(r*cos(a),r*sin(a),z)for z,r in [(.044,.297),(.109,.319),(.341,.362),(.614,.354),(.842,.301)]],.009,'Wood'if j%2 else'Cocoa',5)
 b.cyl((0,0,.886),.277,.031,'Wood',20,b=.006)
 b.cyl((.139,.07,.905),.048,.037,'Bark',12,b=.005)
 b.rope([(0,-.304,.273),(0,-.516,.281),(0,-.567,.257),(0,-.573,.183)],.032,'Brass',8)
 b.cyl((0,-.479,.334),.015,.111,'Iron',8)
 b.bar((-.089,-.479,.376),(.089,-.479,.376),.021,'Chili',8)
def cart(b):
 R=.329;ax=R*1.049
 b.bar((0,-.58,ax),(0,.58,ax),.048,'Iron',10)
 for s in SIDES:
  rolling(b,(0,s*.508,ax),R,.087,10,'Wood','Juniper')
  b.box((.399,s*.309,.431),(1.897,.081,.117),'Bark',.009)
  b.box((1.293,s*.309,.436),(.257,.091,.124),'Wood',.015)
  footed(b,.849,s*.31,0,.082,.087,.413,'Bark')
 b.stave((0,0,.498),(1.124,.829,.068),axis=1,boards=6)
 for s in SIDES:
  b.box((s*.529,0,.629),(.058,.818,.226),'Wood',.012)
  b.box((0,s*.388,.627),(1.059,.052,.219),'Juniper',.008)
  for t in SIDES:footed(b,.489*t,.364*s,.427,.066,.068,.415,'Teak')
def shade(b):
 for s in SIDES:
  for t in SIDES:
   footed(b,1.273*s,.94*t,.076,.085,.093,2.148,'Wood',.007)
   footed(b,1.273*s,.94*t,0,.14,.149,.155,'Steel',.01)
  b.box((0,s*.94,2.136),(2.839,.095,.106),'Teak',.007)
  b.box((s*1.273,0,2.167),(.091,2.118,.094),'Bole',.009)
 for i in range(9):
  x=(i-4)*.318;m='Cream' if i%2==0 else'Chili'
  pts=[(x,y,2.156+.397*(1-(y/1.049)**2))for y in ramp(-1.054,1.054,12 if b.med else 6)]
  ribbon(b,pts,.022,.315,m,A)
  for s in SIDES:
   with b.at((x,s*1.055,2.159)):
    flat_front(b,Z,[(-.156,-.108),(-.082,-.177),(.075,-.177),(.156,-.108),(.156,.019),(-.156,.019)],.052,m)
def ledger(b):
 b.box((0,0,.017),(.604,.404,.034),'Juniper',.014)
 for s in SIDES:
  along(b,(.143*s,0,.057),.276,.376,.065,.076*s,'Paper',.012)
  if b.med:
   for j in range(8):
    with b.at((.143*s,(j-3.5)*.037,.091),axes=xz(.076*s)):
     b.box(Z,(.186-.031*(j%3),.006,.004),'Rawhide'if j>0 else 'Red')
 ribbon(b,[(.012,-.142,.073),(.117,-.152,.101),(.261,-.131,.119),(.304,-.139,.164),(.277,-.142,.19),(.23,-.131,.184)],.004,.084,'Snow')
 profile(b,(-.127,.014,.088),[(0,.047),(.063,.043),(.071,.018),(.083,.034),(.092,.029)],'Brass',12)
def build(b):
 if b.n==32:
  b.info.update(length=3,deck=.216)
  b.stave((0,0,.177),(3,1.372,.078),0,19,['Weather','Plank','Cedar','Wood'],gap=.017,b=.006)
  for t in SIDES:
   b.box((0,t*.465,.098),(2.967,.101,.128),'Bole',.007)
   b.box((0,t*.683,.217),(2.982,.082,.099),'Turquoise',.008)
   for x in(-1.178,0,1.178):
    footed(b,x,.465*t,0,.129,.131,.118,'Bark')
    nail(b,(x,.671*t,.267),.02,'Brass')
  return
 return {21:pump,22:gauge,23:pan,24:pan,25:sluice,26:heap,27:comb,29:balance,30:sack,31:basket,33:punt,34:pole,35:moor,36:samphire,37:barrel,38:cart,39:shade,40:ledger}[b.n](b)
