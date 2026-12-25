"""Kitchen shelf. Turned vessels, cast handles and working clearances."""
from mending import *
def assemble(b,j):[kettle,mill,mixer,pot,tea,press,balance,mincer,churn,biscuits][j](b)
def kettle(b):
 b.lathe(Z,[(0,.079),(.005,.093),(.017,.101),(.043,.107),(.094,.104),(.123,.091),(.14,.072),(.143,.074),(.151,.072),(.151,.064),(.141,.063),(.126,.079),(.096,.094),(.045,.097),(.016,.088),(.011,.062)],['Tarnish','LakePaint','LakePaint','TeaGreen','TeaGreen','LakePaint','Gold','Tarnish','Tarnish']+['Cast']*7,seal=False)
 b.dowel(vz(.008),.081,.013,'Cast',UP,.002)
 b.rodcurve([(-.084,0,.059),(-.126,0,.064),(-.132,0,.114),(-.151,0,.145)],(.033,.016),'LakePaint',16)
 b.sleeve((-.151,0,.147),.011,.019,.012,'Brass',(-.4,0,.93),.002)
 for k in SIDES:
  b.dowel((.083*k,0,.139),.009,.047,'CopperLeaf',UP,.003)
  b.disc((.083*k,0,.163),.016,.038,'Brass',Y,bev=.003)
 with b.split('Handle',vz(.163),(0,.069,.153),41,X,order=.12):
  b.arc(vz(.163),X,UP,.084,.119,.008,'Tarnish',0,180,25)
  b.arc(vz(.163),X,UP,.084,.119,.014,'Walnut',52,128,13)
 with b.split('Lid',(-.061,0,.149),(.103,-.066,.092),-16,Y,(.003,-.011,0),.74):
  b.lathe(vz(.148),[(0,.065),(.009,.073),(.012,.073),(.026,.051),(.03,.022)],['Tarnish','Gold','TeaGreen','LakePaint'])
  b.knob(vz(.178),.014,'Walnut')
 b.disc((0,-.102,.069),.024,.013,'Gold',Y,bev=.003)
 b.pin((0,-.109,.069),.012,'Ermine')
def mill(b):
 b.plinth(.166,.161,.023,'Walnut',.019)
 b.chamfer(vz(.075),(.151,.151,.125),'Beech',.018,.007)
 for x in SIDES:
  for y in SIDES:b.dowel((x*.066,y*.066,.08),.011,.127,'Tarnish',UP,.002)
 b.chamfer(vz(.141),(.172,.178,.023),'Varnish',.019,.004)
 with b.split('Tray',(0,-.079,.069),(0,-.107,.007),order=.62):
  b.plate((0,-.077,.069),(.103,.017,.068),'Walnut',.008,.003)
  b.plate((0,-.086,.069),(.089,.009,.055),'Beech',.008,.002)
  b.knob((0,-.091,.069),.011,'Brass',(0,-1,0))
 with b.split('Burr',vz(.152),vz(.096),order=.69):
  b.lathe(vz(.145),[(0,.057),(.016,.059),(.033,.039),(.047,.052),(.078,.078),(.088,.081),(.09,.07),(.083,.067),(.042,.022)],['Brass','CopperLeaf','Tarnish','CopperLeaf','Gold','Tarnish','Walnut','Snuff','Cast'],seal=False)
  b.dowel(vz(.198),.011,.135,'Cast',UP,.003)
  b.dowel(vz(.201),.033,.017,'Cast',UP,.003)
 with b.split('Crank',vz(.251),(.009,.0,.187),-39,Y,(0,0,.001),.21):
  b.dowel(vz(.253),.019,.042,'Gold',UP,.004)
  b.rodcurve([(0,0,.253),(.064,0,.251),(.076,0,.298),(.129,0,.29)],.009,'Brass',12)
  b.dowel((.123,0,.311),.009,.059,'Cast',UP,.001)
  b.oval((.123,0,.346),(.021,.035,.03),'Walnut')
def mixer(b):
 b.plinth(.259,.173,.031,'Fire',.047)
 b.plate((.084,0,.172),(.083,.101,.297),'Fire',.036,.01)
 b.disc((.078,0,.284),.039,.123,'Gold',Y,bev=.005)
 with b.split('Basin',(-.047,0,.032),(-.19,0,.029),order=.91):
  b.lathe((-.047,0,.026),[(0,.043),(.019,.049),(.03,.051),(.061,.073),(.108,.084),(.122,.087),(.128,.082),(.122,.076),(.069,.064),(.042,.039),(.041,.024)],'Blade',seal=False)
  b.dowel((-.047,0,.056),.043,.031,'Blade',UP,.004)
 with b.split('Motor',(.078,0,.284),(.018,0,.192),24,UP,order=.13):
  b.plate((-.011,0,.296),(.301,.119,.092),'Fox',.045,.014)
  b.plate((-.023,-.061,.301),(.23,.012,.019),'Ermine',.009,.002)
  b.dowel((-.054,0,.248),.026,.044,'Tarnish',UP,.005)
  b.disc((.061,-.067,.279),.017,.023,'Cast',Y,bev=.005)
 with b.split('Whisk',(.078,0,.284),(-.038,-.156,.104),24,UP,order=.45):
  b.dowel((-.054,0,.192),.006,.104,'Brass',UP,.001)
  for j in range(3):
   with b.local((-.054,0,.131),yaw=60*j):
    b.loop(Z,.038,.0035,'Blade',Y)
  b.dowel((-.054,0,.166),.011,.023,'Cast',UP,.003)
def pot(b):
 b.lathe(Z,[(0,.127),(.006,.145),(.019,.153),(.123,.153),(.131,.16),(.143,.161),(.146,.151),(.139,.144),(.017,.141),(.012,.126)],['Cast','Fire','Fire','Whistle','Tarnish','Brass','Cast','Cast','Cast','Cast'],seal=False)
 b.dowel(vz(.009),.132,.015,'Cast',UP,.003)
 for k in SIDES:
  x=k*.156
  b.disc((x,0,.101),.022,.036,'Brass',X,bev=.005)
  with b.split(hand(k)+'Grip',(x,0,.1),(.11*k,0,.028),63 if k>0 else 0,Y,order=.28):
   b.rod2((x,0,.101),(k*.216,0,.101),.011,'Cast')
   b.dowel((k*.213,0,.101),.018,.106,'Walnut',Y,.004)
   for u in SIDES:b.pin((k*.213,.054*u,.101),.013)
 with b.split('PotLid',vz(.145),vz(.16),order=.47):
  b.lathe(vz(.14),[(0,.142),(.009,.16),(.019,.159),(.025,.143),(.047,.102),(.059,.046)],['Cast','Gold','Fire','Fire','Whistle'])
  b.knob(vz(.196),.026,'Cast')
def tea(b):
 b.plinth(.233,.161,.026,'LakePaint',.024)
 for a in SIDES:
  b.chamfer((a*.104,0,.088),(.017,.148,.148),'TeaGreen',.007,.003)
  b.plate((0,a*.069,.087),(.212,.016,.146),'LakePaint',.014,.003)
 b.block((0,0,.087),(.01,.136,.135),'Beech',.003)
 for x in [-.072,.072]:b.disc((x,.069,.159),.014,.051,'Brass',X,bev=.002)
 with b.split('CaddyCover',(-.092,.071,.157),(-.035,.036,.121),-16,Y,(0,.004,.001),.66):
  b.chamfer(vz(.173),(.229,.16,.033),'Walnut',.016,.005)
  b.chamfer(vz(.191),(.189,.132,.015),'Beech',.021,.003)
  b.oval((0,0,.2),(.043,.027,.003),'Gold')
  for a in SIDES:
   with b.local((a*.012,0,.201),yaw=35*a):b.oval(Z,(.014,.008,.004),'LakePaint')
 with b.split('Latch',(0,-.081,.148),(0,-.092,.047),25,Y,(0,-.002,0),.03):
  b.plate((0,-.079,.15),(.047,.012,.059),'Tarnish',.012,.003)
  b.pin((0,-.087,.141),.011,'Gold')
 b.spill((-.072,-.0771,.069),.022)
def press(b):
 b.dowel(vz(.012),.099,.024,'LakePaint',UP,.006)
 b.lathe(vz(.021),[(0,.079),(.031,.073),(.063,.104),(.074,.105),(.077,.094),(.063,.09),(.036,.059)],['Ermine','BoneWhite','Tarnish','Gold','Marble','Marble','Marble'],seal=False)
 b.dowel(vz(.045),.067,.034,'Ermine',UP,.004)
 b.arc((.093,0,.072),X,UP,.063,.039,.009,'LakePaint',-116,111,21)
 with b.split('Strainer',vz(.091),vz(.077),order=.68):
  b.dowel(vz(.09),.093,.016,'Celery',UP,.003)
  for c,a in circ(12):b.dowel((.071*c,.071*a,.098),.0055,.002,'Cast',UP,.0008)
 with b.split('Reamer',vz(.097),vz(.193),35,Y,(.013,0,.011),.04):
  b.bell(vz(.098),.044,.071,'Ermine')
  for c,a in circ(8):
   b.rodcurve([(.041*c,.041*a,.1),(.039*c,.039*a,.129),(.022*c,.022*a,.167),(.004*c,.004*a,.167)],.004,'Celluloid',10)
def balance(b):
 b.plinth(.297,.122,.027,'Walnut',.046)
 b.lathe(vz(.022),[(0,.05),(.021,.045),(.05,.028),(.15,.018),(.161,.031),(.186,.026),(.231,.019)],'CopperLeaf')
 b.disc((0,0,.223),.022,.067,'Tarnish',Y,bev=.003)
 p=(0,-.029,.223)
 with b.split('Beam',p,(0,0,.172),16,Y,order=.12):
  b.plate(p,(.334,.021,.032),'Brass',.011,.005)
  b.disc(p,.023,.042,'Gold',Y,bev=.005)
  b.rod2(p,(0,-.029,.287),.007,'SealRed',.003)
 for k in SIDES:
  with b.split(hand(k)+'Pan',p,(.089*k,-.022,.06),16,Y,order=.51):
   x=.153*k;y=-.029
   for a,u in circ(3):b.rod2((x,y,.226),(x+.067*a,y+.067*u,.105),.0024,'Tarnish')
   b.lathe((x,y,.075),[(0,.033),(.013,.059),(.026,.074),(.033,.075),(.031,.067),(.024,.063),(.012,.044),(.011,.023)],'Brass',seal=False)
   b.dowel((x,y,.083),.039,.011,'Brass',UP,.002)
def mincer(b):
 b.plinth(.174,.138,.023,'Cast',.019)
 b.chamfer(vz(.086),(.059,.081,.137),'Shale',.022,.007)
 b.dowel(vz(.151),.054,.219,'Blade',X,.01)
 b.dowel((-.096,0,.151),.063,.026,'Tarnish',X,.004)
 with b.split('Cutter',(-.11,0,.151),vx(-.107),order=.51):
  b.dowel((-.112,0,.151),.053,.023,'Cast',X,.003)
  for u,v in circ(8):b.dowel((-.125,.036*u,.151+.036*v),.006,.007,'Blade',X,.001)
  b.pin((-.127,0,.151),.017,'Gold',X)
 b.lathe(vz(.192),[(0,.033),(.046,.037),(.071,.071),(.084,.073),(.084,.061),(.046,.024)],'Blade',seal=False)
 b.dowel((.11,0,.151),.013,.067,'Tarnish',X,.002)
 with b.split('Crank',(.13,0,.151),(.123,-.021,0),-27,Y,(.013,0,0),.19):
  b.disc((.128,0,.151),.022,.029,'Cast',X,bev=.004)
  b.plate((.13,0,.208),(.023,.017,.136),'Cast',.009,.003)
  b.dowel((.174,0,.268),.018,.098,'Walnut',X,.009)
def churn(b):
 b.lathe(Z,[(0,.102),(.01,.113),(.067,.117),(.294,.108),(.328,.102),(.331,.092),(.306,.087),(.029,.094)],['Snuff','Walnut','Beech','Beech','Linden','Snuff','Walnut','Snuff'],seal=False)
 b.dowel(vz(.018),.103,.029,'Walnut',UP,.004)
 for h,r in[(.047,.119),(.129,.117),(.293,.112)]:b.sleeve(vz(h),r-.013,r,.026,'Cast',UP,.004)
 for a,u in circ(15):b.rod2((.116*a,.116*u,.065),(.108*a,.108*u,.29),.0019,'Varnish')
 with b.split('Handle',vz(.331),(.081,0,.281),-23,Y,order=.23):
  b.dowel(vz(.407),.014,.308,'Linden',UP,.003)
  b.dowel(vz(.368),.024,.015,'Tarnish',UP,.003)
  b.dowel(vz(.554),.024,.138,'Walnut',X,.009)
  b.disc(vz(.279),.038,.022,'Tarnish',UP,bev=.004)
 with b.split('Lid',vz(.325),(-.092,0,.142),order=.74):
  b.sleeve(vz(.339),.019,.108,.027,'Walnut',UP,.006)
  b.sleeve(vz(.35),.018,.088,.024,'Beech',UP,.004)
def biscuits(b):
 b.lathe(Z,[(0,.087),(.007,.097),(.043,.11),(.156,.109),(.178,.106),(.196,.093),(.206,.097),(.212,.094),(.209,.083),(.194,.079),(.165,.096),(.039,.097),(.015,.081)],['EnamelBlue','Ermine','Ermine','Ermine','Ermine','LakeBlue','EnamelBlue','Ermine','Beech','Beech','Beech','Walnut','Walnut'],seal=False)
 b.dowel(vz(.011),.089,.016,'Ermine',UP,.003)
 b.sleeve(vz(.085),.104,.112,.029,'EnamelBlue',UP,.003)
 b.sleeve(vz(.134),.105,.111,.011,'LakeBlue',UP,.002)
 with b.split('BiscuitLid',(.074,0,.213),(.018,0,.126),16,Y,(.012,0,-.002),.66):
  b.lathe(vz(.207),[(0,.083),(.007,.098),(.018,.102),(.033,.096),(.044,.081),(.054,.058),(.064,.027)],['Ermine','EnamelBlue','LakeBlue','Ermine','Ermine','Ermine'])
 with b.split('Grip',(.074,0,.213),(.018,0,.216),16,Y,(.012,0,-.002),.07):
  b.knob(vz(.266),.023,'EnamelBlue')

