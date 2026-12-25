"""The lean-to behind the joiner's yard."""
from mending import *
def assemble(b,j):[seat,stairs,vice,mallet,oil,plane,drill,caddy,lantern,stone][j](b)
def seat(b):
 # A three-legged stool keeps two feet and a heel on the floor even with one loose tenon.
 for i,(x,y)in enumerate([(-.141,-.091),(.141,-.091),(0,.154)]):
  def leg(lean):
   a=(x,y,.024);q=(x*.761,y*.761,.344)
   b.rod2(a,q,.023,'Beech',.031)
   b.oval(a,(.025,.025,.024),'Walnut')
   b.dowel((x*.763,y*.763,.301),.037,.051,'Varnish',UP,.007)
  if i==1:
   with b.split('LooseLeg',(.11,-.069,.34),(.196,-.081,.027),0,Y,(.031,0,0),.05,twist=-9):leg(True)
  else:leg(False)
 b.dowel(vz(.322),.161,.037,'Walnut',UP,.009)
 b.sleeve((0,.012,.319),.13,.159,.026,'Varnish',UP,.007)
 with b.split('Seat',vz(.339),vz(.156),order=.53):
  b.dowel(vz(.367),.202,.061,'Beech',UP,.014)
  b.dowel(vz(.39),.179,.02,'Linden',UP,.009)
  for x,y in circ(3):b.dowel((.148*x,.148*y,.398),.014,.009,'Walnut',UP,.002)
def stairs(b):
 for k in SIDES:
  x=.163*k
  for j in SIDES:
   b.rod2((x,.216*j,.014),(x,0,.585),.023,'TeaGreen'if j==1 else'Beech')
   b.chamfer((x,.215*j,.018),(.062,.078,.036),'Carbon',.011,.004)
  b.disc((x,0,.562),.031,.074,'Tarnish',X,bev=.006)
  b.rod2((x,.109,.291),(x,-.116,.291),.008,'Brass')
 for j in range(3):
  z=.143+j*.141
  b.chamfer((0,-.224+z*.382,z),(.331,.094,.03),'Beech',.009,.006)
 b.rod2((-.166,.131,.241),(.166,.131,.241),.016,'TeaGreen')
 with b.split('TopStep',(-.163,0,.584),(.0,0,.191),-13,Y,order=.37):
  b.chamfer(vz(.602),(.414,.162,.047),'Varnish',.015,.007)
  for k in SIDES:b.dowel((k*.163,0,.625),.013,.01,'Brass',UP,.003)
 with b.split('JointPin',(.158,0,.563),(.159,0,0),order=.19):
  b.dowel((.184,0,.563),.017,.105,'CopperLeaf',X,.003)
  b.dowel((.229,0,.563),.027,.025,'Brass',X,.003)
def vice(b):
 b.dowel(vz(.019),.125,.038,'Cast',UP,.007)
 b.dowel(vz(.044),.106,.026,'LakePaint',UP,.007)
 b.plate((-.045,0,.099),(.188,.149,.116),'LakePaint',.034,.007)
 b.plate((-.096,0,.158),(.08,.168,.122),'LakePaint',.02,.009)
 b.chamfer((-.069,0,.207),(.052,.211,.061),'Blade',.009,.005)
 b.chamfer((.029,0,.099),(.286,.072,.062),'Tarnish',.014,.004)
 with b.split('MovingJaw',(.104,0,.103),(.187,0,.07),-18,X,(.023,0,.012),.8):
  b.plate((.099,0,.15),(.071,.156,.157),'LakePaint',.023,.009)
  b.chamfer((.078,0,.207),(.05,.214,.061),'Blade',.009,.006)
  b.pin((.094,-.083,.149),.019,'Brass')
 with b.split('LeadScrew',(.139,0,.098),(.348,0,0),order=.15,axis=X,twist=81):
  b.dowel((.151,0,.104),.022,.146,'Blade',X,.006)
  b.dowel((.218,0,.104),.037,.051,'Cast',X,.005)
  b.disc((.222,0,.104),.009,.171,'Brass',UP,bev=.004)
  for k in SIDES:b.oval((.222,0,.104+.081*k),.016,'Gold')
def mallet(b):
 # The joiner's handle stands in a short bored bench block.
 b.plinth(.14,.135,.041,'Walnut',.022)
 b.sleeve(vz(.061),.025,.049,.073,'Varnish',UP,.006)
 b.dowel(vz(.186),.027,.332,'Beech',UP,.004)
 b.dowel(vz(.186),.032,.102,'LakePaint',UP,.009)
 with b.split('Head',vz(.29),(.04,0,.151),-19,Y,(.004,-.014,-.054),.74):
  b.plate(vz(.298),(.217,.112,.114),'Linden',.022,.009)
  for k in SIDES:b.plate((.093*k,0,.298),(.016,.117,.119),'Varnish',.006,.003)
  b.spill((-.044,-.055,.27),.026)
 with b.split('Wedge',vz(.35),(.061,-.061,.227),27,X,(0,-.006,.009),.067):
  b.chamfer(vz(.356),(.016,.051,.051),'Walnut',.006,.004)
def oil(b):
 b.lathe(Z,[(0,.074),(.011,.083),(.024,.084),(.051,.074),(.104,.039),(.117,.031),(.137,.029)],['Tarnish','CopperLeaf','Red','Fire','Fire','Cast'])
 b.sleeve(vz(.125),.026,.036,.027,'Brass',UP,.004)
 b.arc((.053,0,.079),X,UP,.065,.044,.009,'Cast',-111,119,19)
 with b.split('Neck',vz(.133),(-.071,0,.087),-39,Y,order=.73):
  b.dowel(vz(.147),.023,.027,'Tarnish',UP,.004)
  b.rodcurve([(0,0,.15),(0,0,.218),(-.07,0,.242),(-.13,0,.281)],(.013,.006),'Brass',18)
 with b.split('OilTip',vz(.133),(-.155,0,.156),-39,Y,order=.04):
  b.dowel((-.133,0,.282),.01,.032,'Cast',(-.84,0,.54),.003)
def plane(b):
 b.plinth(.321,.104,.049,'Beech',.013,'Cast')
 b.plate((-.062,0,.057),(.176,.074,.033),'Tarnish',.014,.004)
 b.rope([(-.069,0,.066),(-.092,0,.085),(-.076,0,.152),(-.119,0,.177),(-.133,0,.147),(-.139,0,.08),(-.124,0,.062)],.012,'Walnut')
 b.dowel((.104,0,.059),.019,.046,'CopperLeaf',UP,.004)
 with b.split('HandGrip',(.104,0,.061),(.087,0,.119),37,Y,(.01,0,0),.21):
  b.knob((.104,0,.065),.037,'Walnut')
  b.dowel((.104,0,.129),.008,.014,'Brass',UP,.002)
 with b.split('Iron',(.011,0,.033),(-.012,-.013,.137),-9,Y,order=.74):
  with b.local((.011,0,.053),roll=-21):
   b.chamfer(vz(.043),(.021,.078,.141),'Blade',.006,.004)
   b.chamfer((.012,0,.04),(.016,.053,.095),'Cast',.004,.003)
   b.dowel((.033,0,.058),.019,.036,'Brass',X,.006)
def drill(b):
 b.plinth(.131,.125,.047,'Cast',.021)
 b.dowel(vz(.216),.014,.36,'Tarnish',UP,.003)
 b.lathe(vz(.031),[(0,.014),(.041,.021),(.052,.034),(.095,.031),(.107,.017)],['Blade','Cast','Carbon','Cast'])
 b.dowel(vz(.339),.029,.117,'Varnish',UP,.011)
 b.oval(vz(.401),(.032,.033,.026),'Varnish')
 p=(.054,-.024,.207)
 b.rod2((0,0,.166),p,.016,'Cast')
 b.dowel(p,.017,.09,'Blade',Y,.004)
 with b.split('Flywheel',p,(0,-.146,.025),27,X,(0,-.017,0),.67):
  b.wheel((.054,-.049,.207),.092,Y,'Fire','Tarnish',.022,6)
  b.disc((.11,-.064,.218),.011,.046,'Brass',Y,bev=.003)
 with b.split('CrankKnob',p,(.056,-.251,.019),27,X,(0,-.017,0),.12):
  b.dowel((.11,-.098,.218),.016,.048,'Walnut',Y,.007)
def caddy(b):
 b.plinth(.424,.189,.022,'Beech',.013)
 for k in SIDES:
  b.chamfer((0,.083*k,.068),(.394,.016,.107),'Whistle',.004,.003)
  b.plate((.192*k,0,.109),(.021,.169,.194),'Beech',.008,.004)
  b.pin((.178*k,-.092,.049),.009)
 b.dowel((.19,0,.181),.016,.056,'Brass',X,.003)
 with b.split('HandGrip',(.19,0,.181),(0,0,.14),-19,Y,(0,0,0),.16):
  b.dowel((0,0,.181),.022,.403,'Walnut',X,.006)
  b.dowel((0,0,.181),.024,.127,'LakePaint',X,.005)
 with b.split('Divider',(-.038,0,.053),(-.089,-.144,.131),order=.86):
  b.chamfer((-.038,0,.067),(.014,.157,.108),'Linden',.004,.002)
def lantern(b):
 b.dowel(vz(.024),.094,.048,'LakePaint',UP,.011)
 b.dowel(vz(.049),.088,.021,'CopperLeaf',UP,.006)
 b.dowel(vz(.148),.073,.193,'Glazing',UP,.018)
 b.dowel(vz(.063),.041,.032,'Gold',UP,.007)
 b.oval(vz(.115),(.024,.024,.056),'GlowAmber')
 for u,v in circ(4,.73):b.rod2((.082*u,.082*v,.041),(.082*u,.082*v,.251),.009,'LakePaint')
 b.dowel(vz(.244),.093,.024,'LakePaint',UP,.004)
 with b.split('TopVent',(-.064,0,.253),(.029,0,.133),-24,Y,order=.73):
  b.lathe(vz(.253),[(0,.085),(.014,.101),(.028,.089),(.054,.051),(.092,.047),(.107,.055),(.119,.038)],'LakePaint')
  b.sleeve(vz(.324),.044,.051,.022,'Brass',UP,.005)
  for u,v in circ(8):b.oval((.05*u,.05*v,.324),(.006,.006,.009),'Carbon')
 with b.split('WireBail',vz(.242),(.0,-.046,.309),17,X,order=.18):
  b.arc(vz(.239),X,UP,.104,.223,.006,'Brass',0,180,29)
  b.dowel(vz(.24),.009,.219,'Gold',X,.002)
def stone(b):
 for k in SIDES:
  b.chamfer((0,k*.113,.032),(.441,.061,.064),'Walnut',.016,.005)
  for j in SIDES:b.rod2((j*.148,k*.113,.035),(0,k*.113,.261),.022,'Varnish')
 b.dowel(vz(.243),.023,.339,'Cast',Y,.004)
 for j in SIDES:b.rod2((.179*j,.115,.036),(.179*j,-.115,.036),.016,'Cast')
 with b.split('Stone',vz(.243),(0,.287,.114),11,X,order=.5):
  b.dowel(vz(.243),.176,.104,'Dust',Y,.018)
  b.sleeve(vz(.243),.049,.083,.113,'Linden',Y,.007)
  b.dowel(vz(.243),.053,.116,'Walnut',Y,.005)
 with b.split('TreadleArm',(0,-.161,.243),(.041,-.18,0),22,Y,(.006,0,0),.15):
  b.plate((0,-.163,.184),(.034,.028,.163),'Cast',.015,.004)
  b.dowel((0,-.199,.125),.018,.093,'Beech',Y,.005)

