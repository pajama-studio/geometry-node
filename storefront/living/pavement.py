"""A station forecourt, a corner barber and the lane down to the kiosk."""
from mending import *
def assemble(b,j):globals()['clock punch scale pump shine trolley pole bench keys sweets'.split()[j]](b)
def clock(b):
 p=(-.19,0,0)
 b.plinth(.589,.213,.048,'Shale',.027)
 b.lathe(p,[(.043,.069),(.062,.068),(.084,.057),(.108,.039),(.43,.023),(.622,.022),(.655,.035),(.669,.026),(.742,.023)],['Tarnish','Cast','LakePaint','LakePaint','Cast','Crown','Tarnish','Cast'])
 b.oval((-.19,0,.759),.036,'Brass')
 b.rod2((-.204,0,.682),(.225,0,.682),.018,'Cast')
 b.rodcurve([(-.18,0,.478),(-.165,0,.646),(-.104,0,.635),(-.006,0,.685)],.011,'Tarnish',12)
 b.oval((.23,0,.683),.023,'Crown')
 b.dowel((.083,0,.634),.017,.113,'Cast',UP,.004)
 b.dowel((.083,0,.606),.029,.027,'Brass',UP,.004)
 with b.split('Drum',(.083,0,.613),(.126,0,-.064),25,Y,(.005,0,-.009),.53):
  b.dowel((.083,0,.44),.18,.099,'Cast',Y,.014)
  with b.local((.083,.045,.44),yaw=180):b.meter(Z,.163,-64)
  with b.split('Face',(.083,-.05,.44),(.014,-.177,.038),-54,Y,(0,-.011,0),.17):
   b.meter((.083,-.052,.44),.168,54,'BoneWhite','Cast',12,'CopperLeaf')
   b.sleeve((.083,-.083,.44),.147,.159,.028,'Brass',Y,.002)
   b.dowel((.083,-.094,.44),.152,.005,'Glazing',Y,.002)
def punch(b):
 b.plinth(.275,.141,.036,'Cast',.033)
 b.chamfer((.051,0,.042),(.135,.112,.026),'CopperLeaf',.01,.003)
 b.disc((.086,0,.056),.019,.008,'Carbon',UP,bev=.002)
 b.plate((-.076,0,.094),(.081,.103,.136),'LakePaint',.027,.006)
 b.plate((-.02,0,.127),(.181,.098,.066),'LakePaint',.029,.006)
 p=(-.076,0,.169)
 b.disc(p,.021,.128,'Tarnish',Y,bev=.004)
 b.pin((-.076,-.065,.169),.014)
 b.chamfer((.07,.036,.061),(.136,.134,.007),'Ermine',.009,.002)
 for j in range(4):b.plate((.139,.009+j*.027,.061),(.005,.011,.006),'Cherry',.002,.001)
 b.sleeve((.086,0,.12),.012,.032,.065,'Brass',UP,.004)
 with b.split('Punch',(.086,0,.112),(.101,0,.098),22,Y,(-.002,0,-.003),.32):
  b.dowel((.086,0,.123),.011,.11,'Blade',UP,.002)
  b.dowel((.086,0,.101),.015,.018,'Cast',UP,.003)
  b.dowel((.086,0,.18),.023,.026,'Tarnish',UP,.005)
 with b.split('HandLever',p,(-.028,.015,.142),-8,Y,order=.66):
  with b.local(p,roll=-7):
   b.plate(vx(.122),(.258,.027,.024),'EnamelBlue',.012,.003)
   b.dowel(vx(.229),.025,.094,'Fire',X,.009)
   b.dowel(Z,.028,.076,'LakePaint',Y,.004)
def scale(b):
 b.plinth(.318,.236,.043,'Cast',.031)
 b.lathe(vz(.036),[(0,.113),(.022,.108),(.067,.078),(.106,.069),(.185,.073),(.253,.051),(.285,.033)],['Tarnish','Fox','Fire','Fire','SealRed','CopperLeaf'])
 b.disc((0,-.046,.191),.128,.082,'Whistle',Y,bev=.008)
 with b.split('ScaleFace',(0,-.091,.191),(.0,-.151,.032),order=.74):
  b.meter((0,-.093,.191),.122,19,'Ermine','Cast',20,'Brass')
  b.dowel((0,-.124,.191),.105,.006,'Glazing',Y,.002)
 b.dowel(vz(.317),.025,.093,'Cast',UP,.005)
 with b.split('Pan',vz(.357),(0,0,.148),-17,X,(.0,-.023,-.001),.28):
  b.dowel(vz(.353),.058,.023,'CopperLeaf',UP,.006)
  b.chamfer(vz(.368),(.384,.261,.019),'LakePaint',.024,.004)
  for k in SIDES:
   b.chamfer((k*.187,0,.384),(.011,.261,.033),'LakePaint',.005,.003)
   b.chamfer((0,k*.126,.383),(.361,.012,.029),'TeaGreen',.006,.002)
def pump(b):
 b.plinth(.302,.203,.052,'Cast',.031)
 b.chamfer(vz(.236),(.238,.161,.381),'Whistle',.05,.018)
 b.plate(vz(.48),(.284,.207,.297),'Fox',.069,.012)
 b.chamfer(vz(.36),(.275,.218,.026),'Crown',.042,.006)
 b.plate((0,-.107,.49),(.226,.019,.171),'Ermine',.04,.004)
 b.plate((0,-.118,.527),(.16,.014,.046),'Hull',.005,.002)
 for j in range(5):
  x=(j-2)*.028
  b.plate((x,-.126,.526),(.021,.005,.032),'Linden'if j==4 else 'Ermine',.004,.002)
  b.oval((x,-.129,.524),(.005,.002,.008),'Carbon')
  b.rod2((x,-.118,.442),(x,-.118,.46+.007*(j%2)),.003,'CopperLeaf')
 b.disc((0,-.083,.228),.061,.018,'Cherry',Y,bev=.004)
 b.star((0,-.094,.228),.045,.007,'Crown',5)
 b.dowel(vz(.647),.048,.067,'Cast',UP,.004)
 with b.split('TopLight',vz(.675),(.079,0,.164),25,Y,(.036,0,-.014),.21):
  b.dowel(vz(.761),.105,.087,'SealRed',Y,.019)
  for k in SIDES:
   b.disc((0,.043*k,.761),.088,.019,'Ermine',Y,bev=.005)
   b.star((0,k*.054,.761),.064,.007,'Fox',6)
 b.rodcurve([(.097,0,.559),(.309,0,.624),(.281,0,.084),(.211,0,.082)],.013,'Carbon',23)
 b.rodcurve([(.211,0,.082),(.141,0,.084),(.194,0,.243),(.18,0,.294)],.013,'Carbon',18)
 b.rod2((.122,0,.354),(.196,0,.35),.011,'Cast')
 with b.split('Nozzle',(.175,0,.315),(.118,-.038,.047),order=.69):
  b.rod2((.18,0,.285),(.175,0,.387),.019,'Walnut',.017)
  b.rod2((.175,0,.372),(.133,0,.416),.012,'Blade')
  b.rod2((.133,0,.416),(.101,0,.412),.011,'Tarnish')
def shine(b):
 b.plinth(.439,.301,.194,'Walnut',.023)
 b.plate((0,-.149,.108),(.377,.021,.108),'Beech',.009,.003)
 b.knob((0,-.16,.113),.019,'Tarnish',(0,-1,0))
 b.chamfer(vz(.197),(.451,.32,.033),'Varnish',.024,.006)
 for k in SIDES:b.plate((k*.19,-.156,.172),(.029,.017,.047),'CopperLeaf',.005,.003)
 b.lathe((.059,0,.21),[(0,.06),(.017,.056),(.024,.041),(.094,.021),(.115,.024),(.125,.034)],['Tarnish','Brass','Cast','Cast','Tarnish'])
 with b.split('Step',(.058,0,.331),(.048,0,.152),21,Y,(.013,.003,-.007),.21):
  b.oval((.107,0,.332),(.112,.054,.017),'Cast')
  b.chamfer((.018,0,.331),(.154,.069,.03),'Tarnish',.024,.006)
  b.chamfer((-.036,0,.344),(.024,.083,.036),'Walnut',.008,.004)
 b.dowel((-.143,.063,.232),.049,.052,'Cast',UP,.004)
 b.dowel((-.143,.063,.262),.052,.016,'Fire',UP,.004)
 with b.split('Brush',(-.14,-.056,.222),(-.073,-.144,.096),order=.74):
  b.chamfer((-.134,-.067,.249),(.103,.083,.022),'Beech',.022,.006)
  for i in range(4):
   for j in range(3):b.dowel((-.172+.025*i,-.092+.025*j,.227),.011,.032,'Snuff',UP,.002)

def trolley(b):
 b.dowel((0,.045,.086),.016,.449,'Blade',X,.003)
 for k in SIDES:
  prior=b.n
  if b.lite:b.n=16  # Place a flat on the floor at this wheel radius.
  b.wheel((k*.189,.045,.086),.086,X,'Carbon','Whistle',.054,7)
  b.n=prior
  b.rod2((.139*k,.031,.028),(.139*k,.048,.735),.015,'LakePaint')
  b.rodcurve([(.139*k,.047,.704),(.137*k,.059,.84),(.113*k,.147,.792),(.114*k,.148,.747)],.015,'TeaGreen',13)
  b.rod2((.139*k,.049,.19),(.139*k,-.137,.014),.011,'Tarnish')
 for h in [.184,.317,.465,.657]:
  b.plate((0,.039,h),(.293,.021,.067),'Beech',.012,.004)
  b.pads(.123,.027,h,.007)
 with b.split('BaggagePlate',(0,.021,.027),(0,-.222,.024),order=.73):
  b.chamfer((0,-.086,.015),(.329,.261,.03),'Cast',.027,.006)
  for j in range(4):b.chamfer((-.114+j*.076,-.111,.032),(.021,.132,.011),'LakePaint',.009,.003)
 with b.split('Handle',(-.118,.146,.753),(.012,.04,.167),27,Y,(.0,-.014,-.009),.15):
  b.dowel((0,.146,.753),.022,.304,'Varnish',X,.009)
  for k in SIDES:b.dowel((.119*k,.146,.753),.025,.017,'Crown',X,.003)
def pole(b):
 b.lathe(Z,[(0,.132),(.018,.138),(.033,.136),(.054,.112),(.064,.086),(.098,.07),(.148,.044),(.171,.041),(.189,.069),(.211,.096),(.232,.096)],['Cast','Tarnish','Cast','Cast','LakePaint','LakePaint','Cast','Tarnish','Brass','CopperLeaf'])
 with b.split('StripedDrum',vz(.231),(.146,0,.087),-14,Y,(.011,0,0),.71):
  n=b.lod(60,32,24);m=b.lod(36,19,10)
  dye=['Fire','Ermine','EnamelBlue','Ermine']
  with b.direct():
   rows=[[(u*.081,v*.081,.223+t*.39)for u,v in circ(n,t*TAU*.84)]for t in graded(0,1,m)]
   b.loft(rows,[[dye[int(j*8/n)%4]for j in range(n)]]*m,True)
  b.sleeve(vz(.419),.084,.087,.38,'Glazing',UP,.001)
  for k in SIDES:b.dowel(vz(.418+k*.186),.094,.026,'Brass',UP,.005)
  with b.split('Crown',vz(.61),(.0,0,.172),order=.14):
   b.bell(vz(.61),.103,.075,'CopperLeaf')
   b.dowel(vz(.677),.047,.036,'Cast',UP,.005)
   b.oval(vz(.748),.074,'Ermine')
def bench(b):
 for k in SIDES:
  x=.504*k
  for p in SIDES:
   b.rodcurve([(x,p*.192,.019),(x,p*.131,.044),(x,p*.07,.239),(x,p*.143,.329)],.019,'Cast',13)
   b.chamfer((x,p*.191,.016),(.074,.087,.032),'Hull',.026,.009)
  b.rod2((x,-.196,.323),(x,.201,.323),.024,'LakePaint')
  b.rod2((x,.148,.309),(x,.237,.772),.021,'Cast')
  b.rodcurve([(x,-.155,.319),(x,-.24,.601),(x,-.204,.586),(x,.201,.571)],.019,'LakePaint',19)
  b.plate((x,.011,.586),(.056,.324,.036),'Varnish',.018,.007)
 b.rod2((-.51,.101,.198),(.51,.101,.198),.018,'Cast')
 for i in range(4):
  b.chamfer((0,-.152+i*.096,.354),(1.197,.087,.043),'Beech'if i%2 else 'Varnish',.018,.006)
  for k in SIDES:b.pin((k*.438,-.152+i*.096,.376),.008,'Tarnish',UP,False)
 for j in range(3):
  z=.469+.117*j;y=.151+.023*j
  def slat():
   with b.local((0,y,z),tip=-11):
    b.plate(Z,(1.18,.061,.105),'Beech'if j==1 else 'Varnish',.014,.006)
    b.pads(.504,-.033,0,.011)
    b.spill((-.387,-.03,-.03),.044)
  if j:
   with b.split('TopSlat'if j==2 else 'Rail',(-.504,y,z),(.068,-.281,.198)if j==2 else(.0,-.536,.124),5.4 if j==2 else 0,Y,shift=(0,-.033,.0)if j==2 else Z,order=.18 if j==2 else .73):slat()
  else:slat()
def keys(b):
 b.plinth(.422,.149,.037,'Walnut',.016)
 b.plate((0,.037,.239),(.35,.033,.4221),'LakePaint',.009,.003)
 b.chamfer(vz(.455),(.407,.139,.027),'Varnish',.015,.004)
 for k in SIDES:b.plate((.179*k,0,.237),(.028,.121,.422),'Beech',.011,.004)
 b.chamfer(vz(.241),(.341,.087,.013),'Walnut',.007,.003)
 for j in range(6):
  x=.102*(j%3-1);z=.376 if j<3 else .176
  b.dowel((x,.003,z),.006,.054,'Tarnish',Y,.002)
  b.plate((x,.019,z+.031),(.067,.006,.028),'Ermine',.005,.002)
  for s in range(j%3+1):b.plate((x-.011+s*.011,.016,z+.031),(.004,.003,.014),'Fox',.002,.001)
  if j==4:continue
  with b.local((x,-.005,z-.013),roll=6*(j%3-1)):
   b.loop(Z,.018,.005,'Brass')
   b.rod2(vz(-.015),vz(-.087),.006,'Crown')
   b.plate((.009,0,-.076),(.024,.012,.014),'Crown',.004,.002)
   b.dowel(vz(-.031),.009,.008,'CopperLeaf',UP,.002)
 for h in [.116,.373]:b.dowel((-.172,-.067,h),.011,.039,'Tarnish',UP,.003)
 with b.split('GlazedDoor',(-.174,-.063,.119),(-.073,-.156,.049),9,Y,(.006,-.009,.023),.27):
  for k in SIDES:
   b.plate((.157*k,-.064,.239),(.03,.029,.407),'Varnish',.009,.004)
   b.plate((0,-.063,.239+k*.19),(.316,.032,.029),'Beech',.011,.004)
  b.plate((0,-.062,.239),(.301,.009,.364),'Glazing',.011,.003)
  with b.split('Catch',(.158,-.081,.239),(.093,-.09,-.007),-28,Y,order=.7):
   b.plate((.158,-.08,.236),(.03,.017,.076),'CopperLeaf',.009,.004)
   b.knob((.158,-.089,.239),.017,'Crown',(0,-1,0))
def sweets(b):
 # The candy and the bowl lift as a single serviceable reservoir.
 b.lathe(Z,[(0,.135),(.016,.147),(.032,.147),(.042,.134),(.068,.128),(.169,.119),(.204,.098),(.222,.088),(.236,.109),(.251,.109)],['Tarnish','Whistle','Fox','SealRed','Fire','Whistle','SealRed','Brass','CopperLeaf'])
 b.plate((0,-.119,.121),(.132,.031,.148),'Cherry',.021,.007)
 b.plate((0,-.134,.093),(.084,.009,.063),'CoalBlack',.011,.003)
 b.plate((0,-.138,.083),(.071,.014,.041),'Tarnish',.008,.002)
 with b.split('CoinSlot',(0,-.133,.161),(0,-.149,.034),13,Y,(.01,-.002,0),.26):
  b.plate((0,-.139,.164),(.107,.018,.065),'Brass',.016,.004)
  b.plate((0,-.149,.181),(.036,.004,.006),'Carbon',.003,.001)
  b.disc((0,-.155,.153),.019,.021,'Tarnish',Y,bev=.003)
  b.plate((0,-.167,.153),(.064,.011,.013),'Cast',.006,.002)
 with b.split('Bowl',vz(.239),(.107,0,.178),16,Y,(.024,0,.001),.16):
  ctr=vz(.371);outer=[(.151*sin(a),.151*cos(a))for a in graded(-.977,.987,b.lod(18,11,8))]
  inner=[(z,r-.004)for z,r in reversed(outer)]
  b.lathe(ctr,outer+inner,'Glazing',seal=False)
  b.dowel(vz(.251),.089,.018,'Linden',UP,.003)
  # Neighbouring balls sit in staggered rows. Leave a shallow empty space at the top.
  for j,count in enumerate([7,10,11,9]):
   r=[.064,.094,.103,.084][j];z=.282+.047*j
   for i,(x,y) in enumerate(circ(count,j*.27)):
    b.oval((x*r,y*r,z),.0296,['Fox','Topaz','TeaGreen','Fire','Celluloid','LakeBlue','Ermine'][(i*4+j*3)%7],n=16,l=10)
  for i,(x,y) in enumerate(circ(5)):b.oval((x*.041,y*.041,.436),.028,['Fox','TeaGreen','Linden','Fire','Whistle'][i])
  with b.split('Lid',vz(.496),(-.022,0,.132),order=.5):
   b.lathe(vz(.483),[(0,.079),(.009,.097),(.026,.097),(.043,.082),(.05,.048)],['Tarnish','Crown','Fire','Whistle'])
   b.knob(vz(.528),.022,'Brass')

