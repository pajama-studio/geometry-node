"""The bluff above the harbour. Red mill, watering tower and wind toys."""
from sailcloth import *
def arch(b,p,w,h,d,col,bead=.008):
 # Arched transom, square foot and softened front arris.
 r=min(w*.5,h*.79);n=b.lod(26,14,9);x,y,z=p
 def section(delta,depth):
  l=w*.5-delta
  return [(x-l,y+depth,z+delta),(x+l,y+depth,z+delta)]+[(x+l*cos(t),y+depth,z+h-r+(r-delta)*sin(t))for t in graded(0,pi,n)]
 e=min(bead,d*.41)
 with b.direct():b.loft([section(0,d*.5),section(0,-d*.5+e),section(e*.214,-d*.5+e*.395),section(e,-d*.5)]if b.detail else [section(0,d*.5),section(0,-d*.5)],col,False,True)
def mill_window(b,angle,z,sector,shutters=True):
 r=1.42-.129*z
 with b.local(yaw=angle):
  with b.local((0,-r,z),tip=-7.34):
   # Slightly recessed warm backing, glazing, two angled folds on the inside.
   arch(b,(0,.058,0),.553,.728,.248,'Oiled',.016)
   arch(b,(0,-.071,.032),.501,.673,.041,'SailWhite')
   arch(b,(0,-.094,.074),.414,.591,.012,'Swede' if sector%2 else 'SeaGlass')
   for s in [-1,1]:
    with b.local((s*.162,-.104,.288),roll=-s*2.2):
     b.block(Z,(.052,.013,.411),'Ecru',.003)
   arch(b,(0,-.117,.073),.418,.596,.011,'Glazing')
   b.block((0,-.128,.366),(.031,.021,.619),'SailWhite',.005)
   b.block((0,-.127,.441),(.425,.022,.033),'SailWhite',.003)
   b.plate((0,-.109,.069),(.477,.053,.041),'SailWhite',.012,.003)
   b.chamfer((0,-.046,.022),(.618,.272,.064),'Linseed',.017,.007)
   if shutters:
    for s in [-1,1]:
     with b.local((s*.35,.035,.327),yaw=s*21):
      b.plate(Z,(.205,.163,.525),'SprucePaint',.023,.006)
      for k in [-1,1]:b.plate((0,-.087,.167*k),(.213,.022,.043),'Creek',.009,.003)
      if b.detail:
       b.plate((0,-.082,0),(.009,.011,.505),'Nori',.003,.002)
       for k in [-1,1]:b.nail((-.065*s,-.097,.167*k),.012,'Brass')
def mill(b):
 # A gently battered tower on a dark stone plinth.
 b.lathe(Z,[(0,1.493),(.079,1.493),(.116,1.477),(.207,1.438),(.231,1.398)],'Gale')
 b.lathe(Z,[(.186,1.394),(.422,1.367),(3.543,.961),(3.639,.945)],'Oat')
 for z,r,h,c in [(.323,1.413,.228,'LimeStone'),(.48,1.394,.079,'Dune'),(2.03,1.192,.055,'Linseed'),(3.492,1.073,.094,'Oiled'),(3.622,1.119,.183,'Creek')]:
  b.dowel(vz(z),r,h,c,bevel=.018)
 for j in range(16):
  with b.local(yaw=j*22.5+11.25):
   b.chamfer((0,-1.381,.318),(.034,.091,.161),'Dune',.013,.007)
   b.rod2((0,-.977,3.354),(0,-1.114,3.56),.038,'Oiled')
 for j,a in enumerate([0,126,222,295]):mill_window(b,a,.83,j)
 for j,a in enumerate([0,90,180,270]):mill_window(b,a,2.36,j+1,False)
 # A doorstep, one round-headed entrance and a little service hatch at the back.
 with b.local(yaw=56):
  b.chamfer((0,-1.715,.063),(1.18,.42,.126),'LimeStone',.068,.014)
  b.chamfer((0,-1.489,.164),(1.09,.541,.132),'Dune',.041,.012)
  b.chamfer((0,-1.431,.272),(1.023,.338,.131),'LimeStone',.037,.012)
  arch(b,(0,-1.302,.294),.902,1.675,.324,'Linseed',.029)
  arch(b,(0,-1.472,.329),.784,1.566,.058,'SprucePaint',.017)
  for j in range(-3,4):
   b.plate((.102*j,-1.507,.868),(.096,.02,1.04),'Creek',.008,.003)
  b.plate((0,-1.519,1.446),(.821,.046,.069),'Oiled',.012,.006)
  b.disc((0,-1.504,1.619),.134,.047,'Brass',bev=.009)
  b.disc((0,-1.531,1.619),.106,.018,'SeaGlass')
  for h in [.517,1.216]:
   b.plate((-.274,-1.53,h),(.256,.047,.056),'IronGrey',.021,.004)
   b.nail((-.185,-1.554,h),.018)
  b.disc((.273,-1.54,.924),.059,.051,'Oiled')
  b.oval((.273,-1.588,.924),.053,'Brass')
 with b.local(yaw=180):
  b.plate((0,-1.344,.717),(.732,.246,.563),'Oiled',.046,.015)
  b.plate((0,-1.468,.72),(.611,.032,.466),'BloodOrange',.029,.009)
  for h in [.616,.822]:b.plate((0,-1.485,h),(.628,.048,.06),'Linseed',.014,.007)
 # A rolled seam cap seated over a separate timber drain.
 b.lathe(Z,[(3.691,1.117),(3.721,1.219),(3.798,1.219),(3.826,1.172),(3.843,1.117)],'SprucePaint')
 b.lathe(Z,[(3.792,1.09),(3.862,1.12),(4.013,1.077),(4.222,.985),(4.462,.827),(4.645,.626),(4.749,.407),(4.791,.168)],'HarbourRed')
 for z,r in [(3.897,1.117),(4.177,1.012),(4.452,.83),(4.655,.605)]:
  b.loop(vz(z),r,.022,'Baked',UP,n=b.lod(68,32,14))
 b.lathe(Z,[(4.738,.234),(4.804,.233),(4.876,.132),(4.921,.057),(5.103,.039)],'Creek')
 b.oval(vz(5.101),.092,'Brass')
 # Outside thrust bearing. The sails clear the upper door trim even at their lowest point.
 h=4.008;y=-1.739
 b.disc((0,-1.064,h),.341,.401,'SprucePaint',bev=.019)
 b.disc((0,-1.291,h),.237,.181,'Brass',bev=.018)
 b.disc((0,-1.503,h),.124,.493,'Oiled',bev=.012)
 with b.rotor('Sails',(0,y,h),-1,Y,.023,33):
  with b.local((0,y,h)):
   b.disc(Z,.252,.242,'Creek',bev=.025)
   for k in range(4):
    with b.local(roll=90*k):
     b.plate((0,.016,1.338),(.114,.121,2.516),'Oiled',.029,.01)
     b.plate((-.511,.016,1.566),(.052,.056,2.046),'Oiled',.018,.004)
     # Removable cloth panels and an exposed lattice root.
     for j in range(8):
      t=.573+j*.283
      b.block((-.225,-.016,t),(.669,.049,.044),'Linseed',.009)
     b.block((-.246,.032,1.576),(.036,.041,2.023),'Linseed',.006)
     b.textile(lambda u,v:(-.499+.498*v,.037+.025*sin(pi*v)+.014*sin(TAU*u),1.119+u*1.459),lambda u,v:'HarbourRed' if .758<u<.827 or u>.926 else 'Canvas',18 if b.detail else 11,8 if b.detail else 4,.016)
     b.plate((0,.014,2.503),(.134,.149,.094),'Baked',.012,.006)
   b.disc((0,-.116,0),.197,.096,'HarbourRed',bev=.016)
   b.disc((0,-.186,0),.083,.077,'Brass',bev=.018)
   for px,pz in circ(6):b.nail((px*.148,-.164,pz*.148),.024)
def assemble(b,j):
 [mill,pump,meter,box,woodpecker][j](b)

def pump(b):
 h=3.257;y=-.662
 # Riveted tower legs with diagonal braces.
 b.chamfer((0,.064,.071),(1.264,1.393,.142),'LimeStone',.107,.023)
 def corner(k,j,z):
  u=(z-.131)/2.88
  return k*(.511-.394*u),j*(.482-.381*u),z
 for i in [-1,1]:
  for j in [-1,1]:
   a=corner(i,j,.124);q=corner(i,j,3.036)
   b.rod2(a,q,.044,'SprucePaint',.029)
   b.chamfer((a[0],a[1],.181),(.166,.143,.094),'Creek',.024,.007)
   for k,z in enumerate([.436,1.338,2.198,2.982]):
    p=corner(i,j,z)
    b.oval(p,.052,'Brass')
    if i==-1:b.rod2(p,corner(1,j,z),.019,'Creek')
    if j==-1:b.rod2(p,corner(i,1,z),.017,'Creek')
    if k<3:
     r=[1.338,2.198,2.982][k]
     if i*j==(-1)**k:b.rod2(p,corner(-i,j,r),.015,'BlueTin')
     else:b.rod2(p,corner(i,-j,r),.015,'BlueTin')
 b.chamfer(vz(3.019),(.354,.373,.111),'Baked',.026,.012)
 b.plate(vz(3.173),(.258,.301,.287),'Creek',.074,.016)
 b.disc(vz(h),.169,.44,'Deeps',bev=.019)
 for s in [-1,1]:
  b.disc((0,s*.235,h),.142,.062,'Brass',bev=.007)
 # Front fan, linked shaft, offset crank on the far side.
 rate=2
 with b.rotor('Rim',(0,y,h),rate,Y):
  b.disc((0,-.161,h),.053,1.042,'Steel',bev=.004)
  b.disc((0,.345,h),.198,.093,'PumpRed',bev=.015)
  b.disc((0,.433,h+.144),.034,.117,'Brass',bev=.01)
  with b.local((0,y,h)):
   b.disc(Z,.179,.177,'HarbourRed',bev=.023)
   b.disc((0,-.091,0),.091,.088,'Brass',bev=.015)
   for r in [.32,1.034]:
    b.loop((0,.011,0),r,.016,'IronGrey',Y,b.lod(64,36,18))
   for j in range(12):
    with b.local(roll=j*30):
     if j%2==0:b.rod2((0,.012,.133),(0,.012,1.068),.018,'Creek')
     def foil(u,v):
      r=.302+.793*u
      a=(v-.5)*.409
      return r*sin(a),.036-.172*v*.55+.043*sin(v*pi),r*cos(a)
     b.textile(foil,lambda u,v:'PumpRed'if u>.835 else 'Oat'if u<.117 else 'Tin',7 if b.detail else 4,7 if b.detail else 3,.019,edge='IronGrey')
 # The crank pin is on the back face of the eccentric, clear of the shaft.
 yp=.447
 def pin(t):
  a=TAU*rate*hitch(t)
  return (.144*sin(a),yp,h+.144*cos(a))
 def foot(t):
  x,_,z=pin(t)
  return (0,yp,z-sqrt(.962**2-x*x))
 with reach(b,'Pitman',foot,pin,note='Pin to crosshead, 962 mm')as l:
  b.dowel(vz(.5*l),.021,l,'Oiled')
  for z in [0,l]:b.disc(vz(z),.05,.053,'IronGrey',bev=.006)
 p=foot(0)
 with b.moving('Plunger',p,move=lambda t:sub(foot(t),p),par=b.layer,note='288 mm stroke'):
  b.disc(p,.031,.104,'Brass',bev=.005);b.dowel((0,yp,p[2]-.677),.028,1.347,'Brass',bevel=.004)
  b.dowel((0,yp,p[2]-.142),.042,.093,'PumpRed',bevel=.008)
 with b.local((0,yp,0)):
  b.lathe(Z,[(.127,.16),(.209,.16),(.253,.128),(.261,.093),(1.483,.093),(1.536,.129),(1.659,.129),(1.694,.092),(1.698,.051),(1.697,.038),(.276,.038),(.211,.018)],'Creek')
  for z in [.295,.866,1.518,1.66]:
   b.sleeve(vz(z),.047,.144 if z>1.49 else .113,.032,'Brass',bead=.005)
  b.rodcurve([(.06,0,1.281),(.305,0,1.354),(.4,0,1.323),(.4,0,1.139)],.045,'Creek',9)
  b.sleeve((.401,0,1.138),.024,.056,.072,'Brass',bead=.006)
def meter(b):
 # A rain-exposed instrument with an azimuth ring and three hollow measuring cups.
 b.lathe(Z,[(0,.32),(.047,.32),(.083,.296),(.117,.214),(.197,.186),(.203,.111)],'Deeps')
 b.dowel(vz(.794),.077,1.291,'Tin',bevel=.021)
 for z in [.212,.295,.961,1.103,1.385]:
  b.dowel(vz(z),.097,.061,'Brass',bevel=.009)
 b.dowel(vz(.694),.081,.49,'Creek',bevel=.019)
 b.loop(vz(1.117),.469,.022,'Oiled',UP,b.lod(55,31,16))
 for j in range(4):
  with b.local(yaw=90*j):
   b.rod2((0,0,1.117),(0,-.531,1.117),.013,'Brass')
   b.plate((0,-.497,1.091),(.183,.055,.186),'SprucePaint' if j else 'HarbourRed',.071,.009)
   for x,z,u,v in [[-.049,0,.014,.112],[.049,0,.014,.112]]if j==0 else [[0,0,.07,.07]]:
    if j==0:b.block((x,-.529,1.091+z),(u,.014,v),'Salt',.004)
    else:b.disc((0,-.53,1.091),.023,.021,'Oat')
   if j==0:
    with b.local((0,-.529,1.091),roll=-43):
     b.block(Z,(.014,.015,.144),'Salt',.003)
 with b.sway('Pointer',vz(1.326),lambda t:14*wash(t,0,2),UP):
  b.dowel(vz(1.308),.106,.091,'Creek',bevel=.016)
  b.rod2((-.551,0,1.326),(.56,0,1.326),.019,'Brass')
  b.plate((-.428,0,1.328),(.234,.032,.112),'Saffron',.035,.006)
  b.rod2((.404,0,1.326),(.582,0,1.326),.072,'HarbourRed',.006,n=18 if b.detail else 9)
 b.dowel(vz(1.526),.044,.319,'Steel')
 with b.rotor('Cups',vz(1.654),4,UP):
  b.dowel(vz(1.647),.112,.181,'Deeps',bevel=.025)
  b.oval(vz(1.746),(.076,.076,.056),'Brass')
  for j in range(3):
   with b.local(yaw=j*120+15):
    b.rod2((0,0,1.651),(.425,0,1.651),.024,'Brass')
    with b.at((.582,.065,1.651),tilt=-pi/2):
     c=['HarbourRed','Creek','Creek'][j]
     profile=[(-.213,.019),(-.198,.071),(-.167,.122),(-.114,.157),(-.053,.178),(.008,.177),(.019,.18),(.024,.165),(.01,.153),(-.063,.152),(-.125,.127),(-.172,.075),(-.186,.009)]
     b.lathe(Z,profile,[c]*5+['Brass']*4+['Oiled']*4,seal=True)

def pinwheel(b,p,speed,size,inks,offset=0,key='Paper'):
 with b.rotor(key,p,speed,Y,.04,offset):
  with b.local(p,s=size):
   b.disc(Z,.084,.122,'Brass')
   for k in range(4):
    with b.local(roll=90*k):
     # The folded tip comes back to the axle. It passes over the root of the next wing.
     def curl(u,v):
      s=.5-.5*cos(pi*u)
      return (.008+(.031+.281*u)*v,.012+.178*v*(1.-v)*2*(u+.124)+.021*u,.037+u*(.364-.168*v)+.091*u*sin(pi*v))
     b.textile(curl,lambda u,v:inks[2]if v>.85 else inks[k%2],7 if b.detail else 4,12 if b.detail else 6,.012,edge=inks[1-k%2])
   b.oval((0,-.074,0),(.064,.042,.064),'Buttercup')
def box(b):
 b.chamfer(vz(.213),(1.462,.537,.376),'SprucePaint',.061,.015)
 for x in [-.563,.563]:
  b.chamfer((x,0,.049),(.174,.451,.098),'Oiled',.022,.007)
 for z in [.091,.38]:
  b.chamfer(vz(z),(1.512,.584,.071),'JadePaint',.059,.012)
 b.chamfer(vz(.422),(1.389,.466,.065),'Oiled',.053,.009)
 for x in [-.633,.633]:
  for y in [-.275,.275]:
   b.disc((x,y,.224),.036,.042,'Brass',bev=.005)
 for x,z,s,r,t,ink,name in [(-.319,1.499,3,1.04,-7,['Koi','PearlPaint','BloodOrange'],'Tall'),(.372,1.192,4,.687,37,['Creek','Cider','SeaGlass'],'Small')]:
  b.rod2((x,.069,.399),(x,.069,z+.045),.027,'Linseed',.022)
  b.disc((x,-.012,z),.031,.243,'IronGrey')
  pinwheel(b,(x,-.117,z),s,r,ink,t,name)
 for j in range(9):
  x=(j-4)*.146;h=.642+.057*cos(j*3.77)
  p=(x,-.071,.432);q=(x+.045*sin(j),-.108,h)
  b.rod2(p,q,.009,'Ivy',.006)
  for k in [-1,1]:
   b.leaf(lerpv(p,q,.216),(x+.106*k,-.17,h+.037*cos(j*k+.725)),.049,'Leaf'if k<0 else'Moss',curve=.018)
  if j in [0,2,3,6,8]:
   blossom(b,q,.078,'PearlPaint' if j%2 else 'Cider','Tea',5,(0,-1,.473))
def pecker(t):
 # Two circles intersect at the end of the bird's tail. The positive branch is a 562 mm connecting rod.
 a=TAU*3*hitch(t);x=-.48+.064*sin(a);z=-.493+.064*cos(a)
 d=hypot(x,z);c=(.48**2-.562**2+d**2)/(2*d);s=sqrt(.48**2-c*c)
 u=(c*x+s*z)/d;v=(c*z-s*x)/d
 return (x+.192,.21,z+.928),(u+.192,.21,v+.928),atan2(v,-u)/DEG
def woodpecker(b):
 b.chamfer((.158,0,.057),(1.784,.52,.114),'Oiled',.091,.014)
 b.chamfer((.16,0,.131),(1.753,.489,.072),'Creek',.065,.012)
 for x,h in [(-.288,.435),(.192,.928)]:
  b.plate((x,0,(h+.164)/2),(.126,.115,h-.056),'Linseed',.052,.012)
  b.chamfer((x,0,.218),(.211,.216,.118),'SprucePaint',.033,.009)
  b.disc((x,0,h),.078,.164,'Creek',bev=.012)
 b.dowel((.944,0,.759),.085,1.217,'Linseed',bevel=.018)
 for z in [.267,1.277]:
  b.dowel((.944,0,z),.097,.06,'Baked',bevel=.009)
 b.dowel((.944,0,1.361),.104,.034,'Brass',bevel=.01)
 b.rod2((.937,0,.724),(1.049,0,.868),.039,'Linseed',.026)
 b.leaf((1.036,0,.838),(1.171,0,.954),.045,'Ivy')
 with b.rotor('DaisyDrive',(-.288,-.367,.435),3,Y):
  b.disc((-.288,-.14,.435),.031,.534,'Brass')
  b.disc((-.288,.113,.435),.101,.051,'HarbourRed',bev=.007)
  b.disc((-.288,.169,.499),.024,.128,'Brass',bev=.005)
  b.disc((-.288,-.367,.435),.097,.094,'Oiled',bev=.01)
  with b.local((-.288,-.367,.435)):
   for k in range(7):
    with b.local(roll=k*360/7):
     b.textile(lambda u,v:((.011+.073*sin(pi*u*.83))*(2*v-1)+.031*u, .063*(v-.5)+.011*sin(pi*u),.05+.266*u+.032*sin(pi*v)*u),lambda u,v:'Cider' if u<.216 else 'Salt',11 if b.detail else 6,7 if b.detail else 4,.021)
   b.oval((0,-.064,0),(.093,.042,.093),'Buttercup')
 with reach(b,'Eccentric',lambda t:pecker(t)[0],lambda t:pecker(t)[1],note='562 mm link')as span:
  b.dowel(vz(span/2),.022,span,'Deeps')
  for z in [0,span]:b.disc(vz(z),.039,.041,'Brass')
 with b.moving('Peck',(.192,0,.928),lambda t:pecker(t)[2],Y,par=b.layer):
  with b.local((.192,0,.928)):
   b.disc(Z,.036,.293,'Brass',bev=.005)
   b.plate((-.19,-.079,0),(.674,.068,.068),'Baked',.031,.007)
   b.disc((-.48,.039,0),.028,.421,'Brass',bev=.006)
   b.disc((0,-.116,0),.06,.046,'Brass',bev=.009)
   with b.local((.06,0,.153),roll=-22):
    b.oval(Z,(.314,.151,.172),'Deeps')
    b.oval((.111,-.002,-.061),(.184,.132,.143),'Oat')
    for k in [-1,1]:
     b.oval((-.084,k*.113,.029),(.218,.054,.102),'Gale')
     b.oval((-.139,k*.151,.024),(.091,.016,.051),'SailWhite')
    b.oval((-.391,0,.013),(.209,.078,.067),'Deeps')
   b.oval((.292,0,.327),(.174,.144,.161),'Baked')
   b.oval((.276,0,.409),(.18,.139,.101),'Koi')
   b.oval((.209,0,.456),(.136,.099,.06),'Koi')
   for k in [-1,1]:
    b.oval((.35,k*.118,.343),(.089,.044,.061),'Ecru')
    b.oval((.377,k*.153,.351),.028,'TarBlue')
    b.oval((.387,k*.174,.358),.009,'Salt')
   b.rod2((.412,0,.329),(.608,0,.294),.051,'Deeps',.007,n=18 if b.detail else 10)

