"""The chandlery. Curved brass lamps, timber joinery and cast iron deck fittings."""
from mending import *
def assemble(b,j):globals()['trunk lantern helm binnacle drum grapnel diver float_lamp bollard trumpet'.split()[j]](b)
def trunk(b):
 b.plinth(.498,.291,.027,'Walnut',.011,'Cast')
 b.chamfer(vz(.121),(.489,.281,.213),'Varnish',.019,.006)
 for j in range(4):
  b.plate((0,-.141,.053+j*.045),(.461,.008,.042),'Beech',.006,.002)
 for k in SIDES:
  b.chamfer((k*.16,0,.116),(.037,.298,.221),'Hull',.014,.005)
  for z in [.045,.133,.183]:b.pin((k*.16,-.15,z),.007,'Brass')
  for s in SIDES:
   b.chamfer((k*.227,s*.124,.033),(.046,.046,.049),'CopperLeaf',.014,.004)
  b.rodcurve([(.237*k,-.067,.132),(.294*k,-.064,.102),(.296*k,.061,.102),(.237*k,.067,.132)],.01,'Snuff',13)
 b.plate((0,-.144,.188),(.073,.013,.06),'Crown',.014,.004)
 b.plate((0,-.154,.187),(.013,.008,.028),'Walnut',.006,.002)
 with b.split('BarrelLid',(0,.133,.219),(.0,.04,.169),-12,X,order=.32):
  # Arch profile is extruded from port to starboard.
  with b.at((0,0,.217),axes=(Y,UP,X)):
   profile=[(-.143,.0),(.143,.0)]+[(.143*cos(a),.014+.075*sin(a))for a in graded(0,pi,b.lod(23,12,9))]
   b.fan(profile,-.247,.494,'Beech')
  for k in SIDES:
   b.arc((k*.161,0,.23),Y,UP,.143,.075,.013,'Cast',-3,183,b.lod(32,16,11))
   b.dowel((k*.161,-.148,.217),.008,.047,'Brass',X,.002)
  b.plate((0,-.143,.234),(.086,.018,.031),'CopperLeaf',.009,.003)
  with b.split('Clasp',(0,-.151,.229),(0,-.127,-.03),32,Y,(0,-.003,-.003),.19):
   b.plate((0,-.155,.216),(.037,.013,.06),'Tarnish',.007,.002)
   b.pin((0,-.162,.227),.007)
def lantern(b):
 b.lathe(Z,[(0,.089),(.015,.096),(.029,.091),(.064,.072),(.072,.088),(.087,.09)],['Tarnish','Crown','Whistle','Whistle','CopperLeaf'])
 b.dowel(vz(.113),.024,.065,'Cast',UP,.006)
 b.oval(vz(.166),(.026,.026,.054),'Firefly')
 b.sleeve(vz(.175),.067,.073,.187,'Glazing',UP,.002)
 for j in range(5):
  z=.106+j*.033
  b.loop(vz(z),.073,.005,'DoveBlue',UP)
 for p in around(4,.08,pi/4):b.dowel(zoff(p,.179),.005,.202,'Brass',UP,.002)
 with b.split('CageRim',vz(.27),(0,-.03,.148),19,Y,(.016,0,-.003),.28):
  b.lathe(vz(.261),[(0,.089),(.017,.093),(.029,.077),(.062,.052),(.068,.041)],['Crown','SealRed','Fire','Whistle'])
  with b.split('Vent',vz(.327),(.091,0,.105),order=.83):
   b.sleeve(vz(.343),.025,.034,.044,'Tarnish',UP,.001)
   for j in range(11):
    with b.local(vz(.343),yaw=j*360/11):b.plate(vy(-.034),(.008,.005,.026),'Hull',.004,.002)
   b.dowel(vz(.365),.041,.011,'Brass',UP,.004)
   b.loop(vz(.402),.036,.007,'Tarnish')
def helm(b):
 b.plinth(.308,.137,.037,'Walnut',.019)
 b.lathe((0,.026,.031),[(0,.061),(.019,.064),(.033,.041),(.092,.03),(.288,.026),(.311,.037),(.336,.029)],['Brass','Varnish','Beech','Varnish','Tarnish','Brass'])
 p=(0,-.037,.338)
 b.dowel((0,-.011,.338),.022,.135,'Brass',Y,.005)
 with b.split('Wheel',p,(0,-.165,.034),order=.75):
  b.sleeve(p,.188,.224,.039,'Varnish',Y,.006)
  b.loop((0,-.057,.338),.203,.004,'Brass')
  b.disc(p,.061,.067,'Beech',Y,bev=.007)
  b.disc((0,-.077,.338),.042,.021,'Brass',Y,bev=.004)
  b.pin((0,-.09,.338),.019,'Tarnish')
  for i in range(8):
   with b.local(p,roll=45*i):
    b.lathe(vz(.052),[(0,.022),(.013,.022),(.026,.015),(.051,.011),(.093,.012),(.107,.021),(.119,.021),(.128,.014),(.177,.014)],['CopperLeaf','Crown','Beech','Beech','Walnut','Varnish','Walnut','Beech'])
    def grip():
     b.lathe(vz(.214),[(0,.015),(.018,.02),(.024,.017),(.031,.013),(.057,.019),(.073,.017),(.079,.011)],['Tarnish','Brass','Walnut','Beech','Beech','Walnut'])
     b.oval(vz(.294),(.012,.012,.005),'Fox'if i==0 else 'CopperLeaf')
    if i==1:
     with b.split('LooseHandle',vz(.219),(.026,0,.138),27,Y,(.005,0,.003),.19):grip()
    else:grip()
def binnacle(b):
 b.lathe(Z,[(0,.118),(.022,.118),(.027,.107),(.045,.091),(.177,.076),(.201,.093),(.214,.112),(.229,.111)],['Cast','Brass','Varnish','Beech','Varnish','Brass','Tarnish'])
 for i in range(9):
  with b.local(Z,yaw=i*40):b.rod2((0,-.091,.046),(0,-.076,.172),.002,'Varnish')
 for k in SIDES:
  b.rod2((k*.102,0,.213),(k*.164,0,.211),.009,'Brass')
  b.oval((k*.163,0,.216),.038,'Fire'if k<0 else 'TeaGreen')
 with b.split('Hood',vz(.228),(0,.04,.148),23,Y,(.012,0,.004),.26):
  b.bell(vz(.214),.108,.139,'CopperLeaf')
  b.dowel(vz(.352),.03,.016,'Brass',UP,.004)
  b.knob(vz(.357),.014,'Tarnish')
  with b.local((0,-.076,.286),tip=-29):
   b.disc(Z,.09,.067,'Tarnish',Y,bev=.011)
   with b.split('Compass',vy(-.03),(.019,-.119,.055),24,Y,(.008,-.005,0),.75):
    b.sleeve(vy(-.034),.072,.086,.023,'Crown',Y,.003)
    b.disc(vy(-.036),.076,.013,'Ermine',Y,bev=.003)
    for i in range(16):
     with b.local(vy(-.043),roll=22.5*i):b.plate(vz(.061),(.003,.003,.009+.004*(i%2)),'Hull',.001,.0007)
    b.star(vy(-.043),.057,.003,'EnamelBlue',4)
    for k in SIDES:b.rod2((-.0012*k,-.046,-.002*k),(.027*k,-.046,.049*k),.0084,'Fire'if k==1 else 'Cast',.001)
    b.disc(vy(-.051),.009,.008,'Brass',Y,bev=.002)
    b.disc(vy(-.055),.074,.005,'Glazing',Y)
def drum(b):
 b.plinth(.368,.302,.036,'EnamelBlue',.026)
 for k in SIDES:
  b.plate((k*.13,.042,.122),(.025,.156,.193),'LakePaint',.011,.004)
  b.disc((k*.13,.042,.224),.069,.034,'Cast',X)
 b.dowel((.021,.042,.224),.021,.388,'Blade',X,.006)
 with b.split('Hawser',(.0,.042,.224),(-.013,.028,.246),order=.69):
  b.dowel((0,.042,.224),.081,.187,'Walnut',X,.007)
  for k in SIDES:b.dowel((k*.097,.042,.224),.152,.019,'Fox',X,.005)
  for i in range(13):b.loop(((i-6)*.013,.042,.224),.087,.007,'Twine',X)
  for i in range(7):b.loop(((i-4)*.013,.042,.224),.099,.007,'Linden',X)
 b.dowel((0,-.116,.064),.023,.275,'Brass',X,.005)
 for k in SIDES:b.chamfer((.119*k,-.116,.048),(.023,.061,.054),'LakePaint',.008,.003)
 with b.split('Windlass',(.178,.042,.224),(.15,-.047,.011),51,X,(.021,0,-.013),.16):
  b.dowel((.183,.042,.224),.048,.048,'Brass',X,.009)
  b.rod2((.191,.042,.224),(.191,-.101,.299),.013,'Tarnish',.017)
  b.dowel((.238,-.101,.299),.022,.115,'Walnut',X,.01)

def grapnel(b):
 # A bench mount holds the lower ring even when both flukes are removed.
 b.plinth(.331,.131,.034,'Walnut',.018)
 b.plate((0,.036,.093),(.086,.049,.141),'Beech',.027,.006)
 b.plate(vz(.281),(.043,.04,.417),'Cast',.019,.004)
 b.disc(vz(.108),.041,.059,'EnamelBlue',Y,bev=.006)
 b.pin((0,-.03,.108),.018)
 b.loop(vz(.523),.043,.012,'Brass')
 b.disc(vz(.408),.043,.057,'Tarnish',Y,bev=.008)
 with b.split('Stock',vz(.414),(0,-.124,.067),18,Y,(.056,-.006,0),.15):
  b.dowel(vz(.412),.018,.336,'Beech',X,.006)
  for k in SIDES:
   b.dowel((k*.139,0,.412),.022,.017,'CopperLeaf',X,.003)
   b.oval((k*.172,0,.412),.022,'Hull')
 for k in SIDES:
  with b.split(hand(k)+'Fluke',vz(.106),(.159*k,0,.039),order=.7):
   b.rodcurve([(.013*k,0,.107),(.084*k,0,.114),(.161*k,0,.167),(.169*k,0,.235)],(.023,.012),'Cast',12)
   with b.local((k*.168,0,.219),roll=-9*k):
    # Taper the face, with an inlaid ferrule where it meets the shank.
    rows=[]
    for h,w,d,f in [(-.031,.019,.013,0),(-.018,.044,.018,.001),(-.009,.047,.019,0),(.021,.029,.014,-.008),(.053,.009,.006,-.016),(.059,.002,.002,-.017)]:
     rows.append([(k*f+w*a,d*s,h)for a,s in circ(16 if b.detail else 10)])
    b.loft(rows,['CopperLeaf','Tarnish','EnamelBlue','Cast','Cast'],soft=True)
def diver(b):
 # An old copper bonnet, heavy neck ring, two side lights and a removable faceplate.
 b.lathe(Z,[(0,.135),(.011,.146),(.028,.15),(.046,.128),(.072,.098),(.105,.093),(.119,.103)],['Tarnish','Brass','CopperLeaf','CopperLeaf','Tarnish','Crown'])
 for p in around(10,.139,pi*.1):b.dowel(zoff(p,.03),.007,.013,'Cast',UP,.002)
 with b.split('Bonnet',vz(.105),(.012,.042,.163),order=.68):
  b.oval(vz(.192),(.133,.128,.134),'CopperLeaf')
  b.loop(vz(.106),.105,.007,'Brass',UP)
  for k in SIDES:
   b.dowel((.121*k,0,.2),.061,.042,'Tarnish',X,.004)
   b.dowel((.144*k,0,.2),.044,.009,'Hull',X,.003)
   b.sleeve((.147*k,0,.2),.043,.058,.018,'Brass',X,.002)
   for j in [-1,0,1]:b.rod2((.152*k,.021*j,.16),(.152*k,.021*j,.24),.004,'Crown')
   b.rod2((.152*k,-.049,.2),(.152*k,.049,.2),.004,'Crown')
  b.rodcurve([(-.044,.036,.299),(-.052,.061,.376),(.062,.061,.376),(.044,.036,.299)],.008,'Tarnish',16)
  b.disc((0,.119,.222),.044,.063,'Brass',Y,bev=.009)
  b.disc((0,-.104,.206),.093,.058,'Brass',Y,bev=.006)
  b.disc((0,-.131,.206),.081,.018,'Hull',Y,bev=.005)
  with b.split('Port',(0,-.135,.254),(.009,-.165,-.012),-22,X,(.004,0,-.018),.16):
   b.sleeve((0,-.143,.206),.072,.094,.026,'Tarnish',Y,.005)
   b.disc((0,-.144,.206),.077,.007,'Glazing',Y,bev=.003)
   for u,w in circ(8):b.pin((u*.083,-.156,.206+w*.083),.006)
   for k in [-1,0,1]:
    b.rod2((.034*k,-.152,.135),(.034*k,-.152,.277),.005,'Brass')
    b.rod2((-.071,-.154,.206+.034*k),(.071,-.154,.206+.034*k),.004,'Crown')
def float_lamp(b):
 b.lathe(Z,[(0,.106),(.018,.129),(.056,.164),(.091,.172),(.123,.168),(.145,.154),(.169,.129),(.185,.091),(.202,.081)],['Cast','SealRed','Fox','Ermine','Ermine','Fox','Whistle','Whistle'])
 b.loop(vz(.084),.171,.007,'Tarnish',UP)
 for y in SIDES:b.loop((0,y*.153,.159),.027,.006,'Tarnish',X)
 with b.split('Cage',vz(.204),(.0,.026,.143),-23,Y,(-.016,0,-.001),.26):
  b.dowel(vz(.208),.086,.026,'SealRed',UP,.005)
  for u,v in circ(4,pi/4):
   b.rod2((.075*u,.075*v,.214),(.042*u,.042*v,.417),.008,'Fox')
  b.loop(vz(.304),.061,.007,'Ermine',UP)
  b.dowel(vz(.411),.058,.018,'Tarnish',UP,.004)
  with b.split('Marker',vz(.417),(.066,0,.105),order=.72):
   b.dowel(vz(.445),.036,.067,'GlowAmber',UP,.006)
   for z in [.425,.443,.46,.476]:b.loop(vz(z),.036,.003,'Brass',UP)
   b.bell(vz(.477),.048,.032,'Whistle')
   b.knob(vz(.503),.013,'Cast')
def bollard(b):
 b.plinth(.503,.212,.051,'Cast',.036,'Tarnish')
 for u in SIDES:
  x=.129*u
  b.lathe(vx(x),[(.047,.091),(.064,.088),(.085,.065),(.178,.063),(.216,.07),(.221,.07)],['Tarnish','Cast','Hull','LakePaint','LakePaint'])
  for k in SIDES:b.dowel((.217*u,.072*k,.055),.014,.021,'Brass',UP,.003)
  b.dowel((x,0,.213),.024,.074,'Tarnish',UP,.005)
  with b.split(hand(u)+'Head',(x,0,.222),(.067*u,0,.126),19 if u==1 else 0,Y,(.02,0,-.012)if u==1 else Z,.17 if u==1 else .77):
   b.lathe(vx(x),[(.213,.084),(.22,.096),(.249,.096),(.26,.088),(.266,.077),(.269,.046)],['Tarnish','Topaz','Crown','Crown','Topaz'])
 for i in range(3):b.loop((-.129,0,.088+.021*i),.073,.011,'Twine',UP)
 b.rodcurve([(-.079,-.057,.128),(-.002,-.071,.104),(.013,-.039,.047),(.117,-.097,.055)],.01,'Twine',13)
def trumpet(b):
 b.plinth(.386,.153,.027,'Varnish',.026)
 b.lathe((-.094,0,.02),[(0,.063),(.024,.061),(.037,.032),(.139,.024),(.174,.044),(.187,.043)],['Tarnish','Brass','TeaGreen','LakePaint','Tarnish'])
 p=(-.099,0,.229)
 b.dowel(p,.045,.156,'Cast',X,.008)
 b.dowel((-.109,0,.229),.024,.126,'Crown',Y,.007)
 with b.split('Horn',(-.046,0,.229),(.159,0,.068),24,Y,(.004,0,0),.24):
  with b.at((-.048,0,.229),axes=(Y,UP,X)):
   prof=[(0,.038),(.019,.039),(.044,.031),(.121,.034),(.161,.043),(.194,.056),(.224,.078),(.241,.099),(.254,.122),(.259,.129),(.265,.13),(.269,.123),(.26,.118),(.249,.094),(.23,.072),(.196,.046),(.154,.033),(.047,.022),(0,.023)]
   b.lathe(Z,prof,['Crown']*2+['Brass']*7+['CopperLeaf']*3+['Tarnish']*7,seal=False)
   b.loop(vz(.259),.126,.007,'Gold',UP)
 with b.split('Bellows',(-.169,0,.229),(-.135,0,.017),order=.75):
  b.dowel((-.179,0,.229),.031,.038,'Brass',X,.005)
  b.oval((-.245,0,.229),(.069,.053,.053),'Cherry')
  for k in [-1,0,1]:b.loop((-.245+.017*k,0,.229),.052 if k==0 else .051,.004,'Walnut',X)

