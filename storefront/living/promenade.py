"""Admission, concessions and the twin seahorse gate."""
from marquee import *
from arcade import gearcase,stud
def assemble(b,j):[ticket,popcorn,floss,press,gate][j](b)
def ticket(b):
 platform(b,2.221,1.711,.139,'SeaBlue','Gold','Teak')
 with b.local((-.526,.036,.124)):
  gearcase(b,.963,1.092,.853,'PierRed')
  for k in SIDES:
   for j in SIDES:
    x=.379*k;y=.396*j
    b.disc((x,y,1.256),.044,.819,'Gold',UP)
    b.disc((x,y,1.607),.07,.128,'SeaBlue',UP)
   b.plate((.369*k,0,1.22),(.035,.803,.748),'Glazing',.017,.003)
  b.plate((0,.395,1.22),(.754,.086,.814),'Midnight',.064,.012)
  for k in [-1,0,1]:b.plate((k*.211,.341,1.38),(.157,.054,.244),'SunCream',.009,.003)
  b.chamfer((0,0,1.698),(1.006,1.124,.154),'Pond',.142,.021)
  tent(b,(0,0,1.748),.561,.451,'PierRed','SunCream',10)
  b.chamfer((0,-.267,1.01),(.52,.443,.246),'SeaBlue',.061,.015)
  b.plate((0,-.499,.988),(.357,.068,.077),'Midnight',.024,.004)
  stud(b,(.124,-.491,1.072),.039,'PierRed')
  b.disc((0,-.199,1.248),.119,.277,'SunCream',X,bev=.011)
  f=lambda t:pulse(t,.045,.332,.503,.659)
  with active(b,'Spool',(0,-.199,1.248),lambda t:148*f(t),X):
   b.disc((0,-.199,1.248),.048,.339,'Brass',X)
   for k in SIDES:
    b.disc((k*.151,-.199,1.248),.107,.032,'CherryPaint',X)
    b.disc((k*.171,-.199,1.309),.017,.023,'SunCream',X)
  with active(b,'Stub',(0,-.496,.987),move=lambda t:(0,-.247*f(t),0)):
   b.chamfer((0,-.383,.986),(.214,.344,.013),'SunCream',.016,.004)
   for j in range(2):
    b.chamfer((0,-.479+.137*j,.993),(.182,.119,.004),'PierRed',.012,.001)
    with b.local((0,-.479+.137*j,.994),tip=-90):b.star(Z,.057,.009,'SunCream')
  token(b,(0,-.493,.471),.222,'SeaBlue')
 band_at=(.584,.053,.119)
 with b.local(band_at):
  b.lathe(Z,[(0,.224),(.055,.264),(.148,.165),(.205,.092),(.682,.072),(.719,.164),(.777,.139)],['SeaBlue','Midnight','Gold','SeaBlue','Brass','Pond'])
  # A single entry advances one quarter turn. Four strokes bring the mechanism home.
  def turn(t):return -90*sum(pulse(t,i*.237+.059,i*.237+.201,2,3)for i in range(4))
  with active(b,'Turnstile',(0,0,.772),turn,UP):
   b.disc((0,0,.791),.136,.164,'PierRed',UP,bev=.033)
   b.disc((0,0,.878),.095,.048,'Gold',UP)
   for j in range(4):
    with b.local(Z,yaw=j*90):
     b.rod2((.116,0,.804),(.484,0,.806),.024,'Brass')
     b.disc((.381,0,.806),.038,.212,'SeaBlue',X,bev=.012)
def corn(b,p,r):
 with b.local(p):
  b.oval(Z,(r,r*.871,r*.916),'SunCream')
  b.oval((.622*r,.16*r,.451*r),(.667*r,.568*r,.582*r),'HoneyGold')
  b.oval((-.392*r,.062*r,.612*r),(.76*r,.866*r,.741*r),'Oyster')
def popcorn(b):
 gearcase(b,.964,.767,.491,'PierRed')
 for k in SIDES:
  for i in SIDES:b.disc((k*.394,.289*i,.948),.032,1.023,'Brass',UP)
  b.plate((.398*k,0,1.019),(.021,.614,.924),'Glazing',.009,.002)
  b.block((.394*k,0,1.132),(.093,.646,.078),'CherryPaint')
  b.plate((0,.289*k,.978),(.763,.021,.96),'Glazing',.011,.003)
 b.chamfer((0,0,1.46),(.983,.796,.165),'PierRed',.079,.026)
 for i in range(7):
  b.plate(((i-3)*.124,-.381,1.371),(.118,.076,.172),'SunCream'if i%2 else 'PierRed',.046,.009)
 b.plate((0,-.341,.323),(.347,.044,.151),'Midnight',.022,.006)
 b.disc((0,-.351,.314),.024,.314,'Gold',X)
 b.disc((0,.024,1.137),.032,.841,'Iron',X)
 b.chamfer((0,0,.635),(.716,.506,.203),'HoneyGold',.094,.046)
 for j in range(4 if b.detail else 3):
  for i in range(6):
   x=(i-2.5)*.109+.017*sin(j*4+i)
   y=j*(.114 if b.detail else .167)-.174
   b.oval((x,y,.718+.024*cos(i+j*2)),(.086,.09,.069),'SunCream' if (i+j)%3 else 'HoneyGold')
 with active(b,'Kettle',(0,.024,1.137),lambda t:124*pulse(t,.152,.432,.633,.923),X):
  b.lathe((0,.024,.97),[(0,.116),(.036,.173),(.125,.199),(.184,.191),(.1845,.156),(.069,.132)],['Midnight','SeaBlue','Gold','Midnight','Copper'])
  for j in range(6):b.oval((.114*cos(j*TAU/6),.024+.114*sin(j*TAU/6),1.133),(.067,.061,.051),'SunCream')
 # Kernels take different ballistic arcs from the lip, disappearing inside the rounded pile.
 for j in range(5):
  def frac(t,j=j):return max(0,min(1,(t-.28-.042*j)/.198))
  def fall(t,j=j,f=frac):
   u=f(t,j)
   # Draw the tiny idle kernels back to the copper kettle on the concealed rear path.
   start=smooth((t-.228-.042*j)/.064)
   back=smooth((t-.725-.021*j)/.119)
   lift=smooth((t-.843-.012*j)/.093)
   y=lerp(lerp(.029,-.126-.025*beat(u,1),start),.067,back)-.038*lift
   return ((j-2)*.055,y,1.108-.427*u*u*(1-lift))
  with active(b,'Kernel'+str(j+1),Z,move=fall,size=lambda t,j=j:.024+.976*pulse(t,.278+.042*j,.313+.042*j,.454+.042*j,.476+.042*j)):
   corn(b,Z,.035)
 token(b,(0,-.413,1.524),.156,'Pond')
def floss(b):
 band(b,0,.447,.433,'Pond')
 b.lathe((0,0,.426),[(0,.22),(.041,.287),(.161,.446),(.229,.488),(.252,.47),(.244,.437),(.097,.283),(.092,.201)],['Brass','IceGreen','Nickel','Gold','SunCream','Nickel','Steel'])
 stud(b,(.093,-.423,.267),.083,'PierRed')
 b.disc((0,0,.548),.122,.091,'SeaBlue',UP)
 # Roller on the outside of the motor bowl, with a guided paper cone.
 with active(b,'CandyOrbit',Z,lambda t:360*t,UP):
  b.disc((0,0,.616),.154,.079,'Brass',UP)
  b.disc((0,0,.647),.116,.057,'PierRed',UP)
  b.rod2((.115,0,.624),(.307,0,.624),.022,'Steel')
  b.disc((.291,0,.648),.043,.063,'SeaBlue',UP)
  with active(b,'PaperCone',(.291,0,.661),lambda t:1080*t,UP):
   b.rod2((.291,0,.662),(.291,0,1.141),.018,'SunCream',.043)
   with active(b,'CandyCloud',(.291,0,.96),size=lambda t:tuple(.271+.729*rise(t)for j in range(3))):
    b.oval((.291,0,1.093),(.144,.15,.236),'Sugar')
    for j in range(7):
     a=j*TAU*.377;r=.087+.012*cos(3*j)
     b.oval((.291+r*cos(a),r*sin(a),.991+.043*j),(.097,.105,.099),'Sugar' if j%2 else 'Peony')
def press(b):
 platform(b,.807,.799,.096,'Pond','Gold','Honey')
 b.plate((0,.279,.506),(.224,.137,.851),'Pond',.075,.027)
 b.chamfer((0,.127,.894),(.229,.444,.164),'SeaBlue',.079,.017)
 b.disc((0,.042,.884),.096,.325,'Brass',X)
 for k in SIDES:b.disc((.158*k,.042,.884),.055,.036,'SunCream',X)
 b.lathe((0,0,.086),[(0,.117),(.061,.145),(.245,.157),(.25,.145),(.047,.132)],['SeaBlue','Glazing','Gold','Glazing'])
 b.disc((0,0,.178),.146,.098,'HoneyGold',UP)
 b.rod2((0,.213,.404),(0,0,.404),.046,'Nickel')
 b.lathe((0,0,.371),[(0,.029),(.076,.066),(.136,.201),(.193,.231),(.204,.207),(.177,.176),(.15,.096)],['Gold','Pond','Pond','Gold','SeaBlue','SeaBlue'])
 b.bell((0,0,.51),.124,.058,'SunCream')
 with active(b,'Lever',(0,.042,.884),lambda t:-51*(1-rise(t)),X):
  b.rod2((0,.023,.924),(0,-.291,1.041),.029,'Brass')
  b.disc((0,-.295,1.041),.046,.403,'SeatHide',X)
 with active(b,'Piston',(0,0,.746),move=lambda t:(0,0,-.077*rise(t))):
  b.disc((0,0,.821),.042,.238,'Brass',UP)
  b.disc((0,0,.706),.131,.063,'SeaBlue',UP,bev=.021)
 with active(b,'LemonHalf',(0,0,.541),size=lambda t:(1+.092*rise(t),1+.092*rise(t),1-.569*rise(t))):
  b.bell((0,0,.541),.126,.134,'HoneyGold')
  b.loop((0,0,.559),.124,.010,'SunCream',UP)
 with active(b,'Juice',(0,0,.371),size=lambda t:(1,1,.037+.963*pulse(t,.252,.384,.684,.798))):
  b.rod2((0,0,.374),(0,0,.204),.009,'HoneyGold')
def horse(b,m):
 # The ridged neck tapers into the curled tail without an ellipsoid joint.
 spine=[(.201,-.081,.052),(.214,-.041,.061),(.198,.006,.069),(.157,.061,.102),(.091,.119,.142),(.014,.177,.161),(-.027,.223,.163),(-.05,.289,.151),(-.056,.372,.134),(-.022,.471,.117),(.032,.549,.115),(.107,.642,.098)]
 b.loft([[(x+w*u,.81*w*v,z)for u,v in circ(b.lod(21,12,8))] for x,z,w in spine],m,True)
 b.arc((.083,0,-.059),X,UP,.127,.137,.04,m,142,364,n=24)
 b.peb((-.016,0,.024),.05,'Gold')
 b.oval((.159,0,.632),(.187,.111,.129),m)
 b.rod2((.228,0,.616),(.382,0,.554),.059,m,.043)
 b.disc((.379,0,.554),.06,.047,'SunCream',(.138,0,-.061))
 for k in SIDES:
  b.oval((.178,k*.092,.663),.052,'SunCream')
  b.peb((.183,.136*k,.669),.029,'Midnight')
 b.oval((-.193,0,.273),(.135,.063,.137),'IceGreen')
 for j in range(5):b.peb((-.173+.013*j*j,0,.391+.072*j),.06,'HoneyGold')
def gate(b):
 platform(b,3.286,1.167,.121,'SeaBlue','Gold','Teak')
 for k in SIDES:
  x=1.192*k
  b.plate((x,0,1.354),(.216,.309,2.541),'Pond',.069,.012)
  for z in [.266,1.171,2.521]:b.chamfer((x,0,z),(.298,.383,.167),'HoneyGold',.061,.017)
  p=(1.05*k,-.231,.706)
  b.disc(p,.055,1.096,'Brass',UP)
  for zh in [.268,1.175]:b.rod2((x,-.089,zh),(1.05*k,-.231,zh),.043,'Brass')
  b.disc((x,-.224,2.306),.087,.304,'Brass',Y)
  with active(b,'Seahorse'+str(k),(x,-.314,2.306),lambda t,k=k:k*(17*pulse(t,.062,.217,.34,.481)-7*peak(t,.753,.149)),Y):
   with b.local((x,-.329,2.306),yaw=180 if k>0 else 0,s=.914):
    horse(b,'PierRed' if k<0 else 'HoneyGold')
  with active(b,'Barrier'+str(k),p,lambda t,k=k:k*79*pulse(t,.13,.359,.661,.848),UP):
   with b.local(p):
    for z in [-.293,.293]:b.disc((-.503*k,0,z),.049,1.025,'PierRed',X)
    for j in range(6):b.disc((-k*(.092+j*.168),0,0),.022,.605,'Gold',UP)
    token(b,(-.539*k,-.021,0),.182,'SeaBlue')
 b.chamfer((0,.022,2.648),(3.264,.459,.199),'SeaBlue',.079,.029)
 b.plate((0,-.024,2.85),(1.35,.326,.531),'PierRed',.189,.021)
 for j in range(5):b.star((.237*(j-2),-.192,2.827+.067*cos(j*3.14)),.113,.033,'SunCream')

