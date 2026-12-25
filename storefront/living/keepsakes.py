"""Cabinet one. The hand crank, the bell and a very crooked clock."""
from mending import *
def assemble(b,j):globals()['mantel receiver receiverbox camera fan lamp projector weather alarm scope'.split()[j]](b)
def mantel(b):
 b.plinth(.434,.185,.054,'Walnut',.037,'Brass')
 b.chamfer(vz(.065),(.377,.156,.031),'Varnish',.025,.007)
 b.plate((0,.009,.151),(.287,.141,.188),'Cherry',.054,.014)
 b.disc((0,.009,.234),.149,.147,'Varnish',Y,bev=.016)
 for k in SIDES:
  b.rodcurve([(.121*k,-.026,.211),(.137*k,-.024,.106),(.172*k,-.031,.139),(.172*k,-.026,.072)],.018,'CopperLeaf',15)
  b.pin((.16*k,-.047,.09),.014)
 b.dowel((0,-.063,.234),.027,.047,'Tarnish',Y,.008)
 with b.split('Dial',(0,-.089,.234),(0,-.192,.019),-68,Y,(0,-.008,0),.31):
  b.meter((0,-.084,.234),.117,37,'Ermine','Carbon',12,'LakePaint')
  b.plate((-.011,-.1035,.295),(.004,.005,.019),'Varnish',.002,.0007)
  b.rod2((-.017,-.1034,.298),(-.011,-.1034,.303),.002,'Varnish')
  b.bend([(.001,-.1034,.301),(.007,-.1034,.305),(.014,-.1034,.301),(.012,-.1034,.296),(.001,-.1034,.287),(.016,-.1034,.287)],.0018,'Varnish')
  b.arc((0,-.1034,.286),X,UP,.031,.006,.0017,'Brass',196,345,12)
 with b.split('Bezel',(0,-.085,.234),(0,-.301,.018),0,Y,(0,-.011,0),.07):
  b.sleeve((0,-.086,.234),.11,.131,.052,'Brass',Y,.006)
  b.sleeve((0,-.107,.234),.105,.12,.016,'Gold',Y,.003)
  b.disc((0,-.114,.234),.11,.004,'Glazing',Y,bev=.001)
 with b.split('ChimeCap',vz(.368),vz(.113),order=.49):
  b.dowel(vz(.385),.038,.015,'Tarnish',UP,.003)
  b.knob(vz(.391),.027)
 b.spill((-.133,-.0927,.034),.019)
def receiver(b):
 b.plinth(.292,.241,.038,'Carbon',.061,'LakePaint')
 b.chamfer((0,.003,.069),(.282,.222,.097),'LakePaint',.054,.018)
 b.chamfer((0,.066,.112),(.221,.087,.104),'LakePaint',.042,.016)
 for k in SIDES:
  b.chamfer((k*.091,.049,.179),(.049,.079,.098),'Tarnish',.024,.006)
  b.rod2((k*.091,.017,.205),(k*.091,.011,.253),.01,'Gold')
 with b.split('NumberWheel',(0,-.041,.124),(0,-.095,.105),order=.35,twist=40,axis=UP):
  b.dowel((0,-.04,.116),.072,.029,'Tarnish',UP,.006)
  b.dowel((0,-.04,.133),.068,.013,'Brass',UP,.004)
  for i in range(10):
   a=TAU*i/10
   b.dowel((.053*sin(a),-.04+.053*cos(a),.139),.011,.005,'Carbon',UP,.001)
  b.dowel((0,-.04,.138),.032,.01,'Ermine',UP,.002)
  b.rod2((.027,-.091,.142),(.061,-.091,.144),.004,'Fire')
 with b.split('Handset',(-.084,.049,.218),(.02,0,.18),21,UP,(0,0,.006),.16):
  b.rodcurve([(-.137,.051,.241),(-.072,.045,.286),(.074,.045,.286),(.137,.051,.241)],.027,'Carbon',19)
  for s in SIDES:
   b.lathe((.133*s,.05,.193),[(0,.043),(.009,.049),(.023,.048),(.029,.043),(.059,.039),(.08,.028),(.083,.017)],['Brass','Iron','Tarnish','Carbon','Carbon','Carbon'])
   b.dowel((.134*s,.05,.195),.037,.012,'LakePaint',UP,.003)
 b.disc((-.134,-.006,.076),.026,.045,'Brass',X,bev=.005)
 b.rope([(-.162+.009*cos(8*TAU*t),-.006+.009*sin(8*TAU*t),.076+.145*t)for t in graded(0,1,b.lod(142,82,63))],.0036,'Carbon',b.lod(8,6,5))
 b.rodcurve([(-.155,-.006,.221),(-.19,-.003,.249),(-.158,.027,.249),(-.136,.048,.237)],.006,'Carbon',12)
def receiverbox(b):
 b.footed(.164,.052,.03,.022)
 b.plate((0,0,.139),(.421,.157,.245),'Varnish',.043,.014)
 b.plate((0,-.073,.14),(.391,.018,.221),'Brass',.036,.005)
 b.plate((0,-.079,.14),(.379,.016,.207),'Ermine',.03,.004)
 b.plate((-.063,-.086,.148),(.223,.013,.163),'Cast',.024,.003)
 b.disc((-.161,-.1,.219),.01,.027,'Brass',Y,bev=.003);b.disc((.036,-.092,.086),.01,.019,'Brass',Y,bev=.003)
 with b.split('FrontGrille',(-.161,-.098,.219),(0,-.158,.03),17,Y,(0,-.007,0),.03):
  b.plate((-.063,-.097,.149),(.219,.014,.151),'Tarnish',.024,.004)
  for i in range(8):
   b.plate((-.063,-.104,.093+.016*i),(.196,.009,.011),'Walnut',.005,.002)
  b.plate((-.063,-.109,.165),(.065,.009,.024),'Brass',.011,.002)
  b.pin((-.063,-.115,.165),.008,'Fire')
 b.plate((.12,-.089,.184),(.118,.013,.063),'LakePaint',.017,.003)
 for j in range(9):
  b.block((.081+j*.01,-.096,.193),(.002,.003,.014 if j%2 else .021),'Wax',.0006)
 b.block((.144,-.097,.186),(.003,.004,.047),'Fire',.0008)
 for k in SIDES:
  x=.117+k*.032
  with b.split(hand(k)+'Knob',(x,-.097,.107),(.042*k,-.077,-.016),order=.45):
   b.disc((x,-.092,.107),.027,.029,'Brass',Y,bev=.004)
   b.disc((x,-.109,.107),.022,.025,'Carbon',Y,bev=.005)
   b.plate((x,-.122,.118),(.005,.003,.013),'Ermine',.002)
 for k in SIDES:b.chamfer((k*.136,.004,.267),(.037,.045,.029),'CopperLeaf',.012,.005)
 b.rodcurve([(-.139,.008,.272),(-.117,.005,.351),(.094,.005,.351),(.139,.008,.272)],.013,'Walnut',15)
 b.spill((.119,-.0786,.245),.013)
def camera(b):
 b.chamfer((0,.013,.016),(.259,.136,.032),'Walnut',.014,.004)
 b.plate((0,.003,.117),(.243,.13,.192),'Carbon',.033,.009)
 b.plate((0,-.048,.115),(.237,.037,.176),'CopperLeaf',.022,.006)
 b.plate((0,-.064,.115),(.214,.016,.156),'Varnish',.016,.003)
 for k in SIDES:
  b.dowel((k*.102,-.094,.044),.012,.169,'Brass',Y,.002)
  b.disc((k*.102,-.176,.044),.017,.02,'Tarnish',Y,bev=.004)
 with b.split('Bellows',(0,-.083,.116),(0,-.131,.015),9,Y,(.009,0,.002),.9):
  for j in range(6):
   y=-.072-j*.015
   b.plate((.0,y,.117),(.17-j*.008,.018,.126-j*.005),'Walnut'if j%2 else 'Carbon',.018,.003)
 with b.split('LensBoard',(0,-.161,.118),(0,-.23,.024),17,Y,(.014,.002,.002),.39):
  b.plate((0,-.158,.115),(.149,.029,.144),'Walnut',.015,.005)
  b.plate((0,-.171,.115),(.137,.006,.128),'Brass',.015,.001)
  b.pads(.053,-.175,.164,.006)
 with b.split('Lens',(0,-.182,.116),(0,-.322,.023),15,Y,(.015,.003,.002),.18):
  b.disc((0,-.185,.115),.056,.033,'Carbon',Y,bev=.006)
  b.disc((0,-.208,.115),.044,.034,'CopperLeaf',Y,bev=.006)
  b.sleeve((0,-.225,.115),.031,.043,.018,'Gold',Y,.003)
  b.oval((0,-.221,.115),(.034,.012,.034),'EnamelBlue')
  b.oval((.011,-.232,.13),(.007,.002,.006),'Ermine')
 b.dowel((.065,0,.22),.023,.036,'Brass',UP,.005)
 b.plate((-.067,-.011,.226),(.048,.051,.036),'Blade',.013,.004)
 b.disc((-.067,-.037,.226),.012,.007,'Cast')
def fan(b):
 b.plinth(.197,.163,.033,'TeaGreen',.064)
 b.lathe(vz(.021),[(0,.07),(.031,.067),(.065,.035),(.189,.025),(.253,.023),(.282,.037),(.306,.039)],'TeaGreen')
 b.disc((0,0,.316),.05,.088,'Brass',X,bev=.007)
 p=(0,-.051,.323)
 # Head, front guard and rotor share the same displaced mount while they are out of square.
 for idx,(label,d)in enumerate([('Motor',.209),('Rotor',-.117),('Basket',-.264)]):
  with b.split(label,(0,0,.316),vy(d),-23,X,order=.46 if idx!=2 else .06):
   if idx==0:
    b.disc((0,.011,.323),.069,.158,'LakePaint',Y,bev=.018)
    b.disc((0,.082,.323),.061,.051,'CopperLeaf',Y,bev=.011)
    b.disc((0,-.083,.323),.014,.076,'Tarnish',Y,bev=.003)
    for k in SIDES:b.pin((.066*k,.017,.324),.019,'Brass',X)
   elif idx==1:
    b.disc((0,-.101,.323),.031,.043,'Carbon',Y,bev=.006)
    for a in range(4):
     with b.local((0,-.101,.323),roll=90*a):
      with b.local((.066,0,.011),roll=-14):
       b.oval(Z,(.064,.015,.032),'Celluloid')
   else:
    b.disc((0,-.131,.323),.029,.027,'LakePaint',Y,bev=.006)
    b.pin((0,-.146,.323),.013,'Gold')
    for r in [.052,.093,.139]:b.loop((0,-.14,.323),r,.0034,'Brass',Y)
    b.loop((0,-.063,.323),.138,.004,'Brass',Y)
    for u,v in circ(10):
     b.bend([(.022*u,-.138,.323+.022*v),(.136*u,-.142,.323+.136*v),(.141*u,-.131,.323+.141*v),(.14*u,-.068,.323+.14*v),(.136*u,-.063,.323+.136*v)],.0027,'Brass')

def lamp(b):
 b.plinth(.196,.176,.026,'Cast',.065,'CopperLeaf')
 b.dowel(vz(.032),.069,.039,'LakePaint',UP,.011)
 b.dowel(vz(.199),.015,.335,'Brass',UP,.004)
 b.ridges(vz(.109),.024,.013,'CopperLeaf')
 b.disc((.064,.008,.033),.015,.029,'SealRed',UP,bev=.005)
 b.oval(vz(.336),(.042,.042,.061),'Ermine')
 with b.split('Shade',vz(.35),vz(.207),-31,Y,(.011,0,-.012),.46):
  b.lathe(vz(.319),[(0,.145),(.005,.154),(.014,.153),(.019,.144),(.078,.117),(.124,.089),(.141,.071),(.145,.031),(.14,.019),(.13,.029),(.126,.058),(.085,.094),(.023,.133),(.006,.137)],['Brass','CopperLeaf','Brass','Fire','Fire','Fox','Fire','Tarnish','Ermine','Ermine','Ermine','Ermine','Ermine','Gold'],seal=False)
  for u,v in circ(3):b.rod2((0,0,.424),(.086*u,.086*v,.419),.003,'Brass')
  b.dowel(vz(.403),.012,.098,'Tarnish',UP,.003)
 with b.split('Finial',vz(.35),vz(.304),-31,Y,(.011,0,-.012),.01):
  b.dowel(vz(.464),.033,.014,'Cast',UP,.003);b.knob(vz(.47),.015)
def projector(b):
 b.plinth(.389,.237,.049,'Cast',.042)
 b.plate((0,.019,.167),(.267,.187,.255),'Celery',.035,.008)
 b.plate((.117,.023,.168),(.057,.151,.196),'Cast',.023,.007)
 for i in range(7):b.plate((.012+i*.014,-.08,.223),(.007,.016,.069),'Cast',.003,.002)
 for k in SIDES:
  x=k*.112;h=.384+(.045 if k<0 else 0)
  b.rod2((k*.067,-.031,.263),(x,-.031,h),.021,'Cast')
  b.disc((x,-.094,h),.014,.166,'Brass',Y)
  with b.split(hand(k)+'Reel',(x,-.111,h),(.056*k,-.139,.082),-24 if k<0 else 0,X,(0,-.008,0),.46):
   b.disc((x,-.119,h),.084,.041,'Walnut',Y,bev=.003)
   for s in SIDES:
    y=-.119+.024*s
    b.sleeve((x,y,h),.084,.107,.01,'CopperLeaf',Y,.002)
    for c,a in circ(5):b.rod2((x+.015*c,y,h+.015*a),(x+.093*c,y,h+.093*a),.008,'Gold')
   b.disc((x,-.119,h),.021,.062,'Brass',Y,bev=.004)
   b.disc((x,-.148,h),.013,.017,'SealRed',Y,bev=.004)
 with b.split('Lens',(.146,0,.199),(.107,.012,-.022),order=.37):
  b.dowel((.165,.011,.19),.05,.072,'Carbon',X,.007)
  b.dowel((.201,.011,.19),.041,.043,'Brass',X,.004)
  b.oval((.217,.011,.19),(.01,.035,.035),'LakeBlue')
 b.disc((-.048,-.082,.155),.056,.043,'Walnut',Y,bev=.008)
 b.disc((-.048,-.101,.155),.037,.031,'Brass',Y,bev=.007)
 b.pin((-.05,-.114,.154),.016,'Carbon')
def weather(b):
 b.plinth(.218,.127,.032,'Tarnish',.023)
 b.plate((0,.012,.221),(.18,.061,.398),'Walnut',.047,.006)
 b.plate((0,-.012,.228),(.156,.021,.34),'Varnish',.031,.004)
 b.disc((0,.015,.356),.112,.072,'Walnut',Y,bev=.013)
 with b.split('PressureDial',(0,-.03,.356),(0,-.098,.053),order=.3):
  b.meter((0,-.024,.356),.091,63,'Ermine','Carbon',17)
 b.disc((.0,-.031,.225),.013,.041,'Brass',Y)
 with b.split('Thermometer',(0,-.036,.225),(.107,-.122,-.017),-36,Y,(0,-.003,0),.05):
  b.plate((0,-.034,.151),(.068,.019,.178),'Ermine',.016,.004)
  b.pin((0,-.044,.225),.008)
  b.dowel((0,-.045,.151),.005,.119,'LakeBlue',UP,.003)
  b.oval((0,-.046,.09),.011,'Fire')
  b.dowel((0,-.049,.126),.004,.07,'Fire',UP,.002)
  for i in range(11):b.block((.016,-.044,.099+i*.011),(.016 if i%5==0 else .009,.004,.0027),'Carbon',.0007)
 b.loop((0,.008,.481),.026,.006,'Gold',Y)
def alarm(b):
 for k in SIDES:
  b.rod2((.039*k,0,.058),(.063*k,0,.011),.009,'Brass')
  b.chamfer((.063*k,0,.008),(.038,.062,.016),'Cast',.014,.003)
 b.disc((0,.007,.116),.084,.085,'Fire',Y,bev=.009)
 with b.split('ClockFace',(0,-.048,.116),(0,-.11,.017),order=.74):
  b.meter((0,-.038,.116),.08,13,c='Gold')
 b.strap((-.049,.021,.171),(.049,.021,.171),.069,.005,'CopperLeaf')
 for k in SIDES:
  p=(.044*k,0,.182)
  b.rod2(p,(.061*k,0,.219),.006,'Tarnish')
  with b.split(hand(k)+'Bell',p,(.059*k,0,.071),43 if k==1 else 0,Y,order=.43):
   with b.local((.056*k,0,.207),roll=k*24):
    b.bell(Z,.043,.035,'Gold')
    b.dowel((0,0,.0),.046,.006,'Tarnish',UP,.001)
    b.dowel(vz(.038),.007,.014,'Cast',UP,.002)
def scope(b):
 for k,(u,v)in enumerate(circ(3,pi*.5)):
  q=(.186*u,.186*v,.016)
  b.rod2(q,(.029*u,.029*v,.369),.014,'Beech',.023)
  b.dowel(q,.018,.032,'Carbon',UP,.005)
  b.rod2((.131*u,.131*v,.137),vz(.144),.008,'Gold')
 b.dowel(vz(.38),.063,.061,'Tarnish',UP,.009)
 b.plate((0,.017,.433),(.091,.066,.116),'LakePaint',.027,.006)
 b.disc((0,-.031,.476),.029,.145,'CopperLeaf',Y,bev=.005)
 p=(0,-.075,.476)
 for j,(key,off) in enumerate([('MainTube',(.022,-.116,.07)),('EyePiece',(-.151,-.117,.012)),('Objective',(.169,-.12,.162))]):
  with b.split(key,p,off,49,Y,order=.731 if j==0 else .23):
   with b.local(p,roll=-21):
    if j==0:
     b.rod2((-.151,0,0),(.202,0,0),.038,'Brass',.059)
     b.disc(Z,.05,.103,'Cast',Y,bev=.008)
     for k in SIDES:b.dowel((.111*k,0,0),.046 if k<0 else .058,.024,'LakePaint',X,.004)
    elif j==1:
     b.dowel((-.177,0,0),.026,.082,'Cast',X,.003)
     b.dowel((-.222,0,0),.033,.025,'Carbon',X,.005)
    else:
     b.dowel((.217,0,0),.068,.052,'Tarnish',X,.007)
     b.oval((.241,0,0),(.012,.052,.052),'LakeBlue')

