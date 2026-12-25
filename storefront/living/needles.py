"""Repair tickets from a tailor, a milliner and the weaving room."""
from mending import *
def assemble(b,j):globals()['machine iron rack hoop ribbon mushroom loom form box hat'.split()[j]](b)
def spool(b,c='Fire',r=.034,h=.08):
 b.dowel(Z,r*.64,h,'Walnut',UP,.002)
 for k in SIDES:b.dowel(vz(k*h*.452),r,h*.107,'Linden',UP,.03*h)
 b.dowel(Z,r*.837,h*.843,c,UP,.055*h)
 if b.detail:
  for j in range(6):b.loop(vz(h*(j-2.5)*.12),r*.838,r*.034,c,UP)
 b.dowel(vz(.51*h),.242*r,h*.047,'Snuff',UP,.013*h)
def machine(b):
 b.plinth(.484,.223,.061,'Walnut',.035,'Varnish')
 b.chamfer(vz(.065),(.444,.187,.019),'Cast',.025,.005)
 b.chamfer((-.121,0,.073),(.106,.124,.007),'Blade',.024,.003)
 b.lathe((.108,0,.071),[(0,.082),(.022,.08),(.029,.069),(.038,.061),(.07,.046),(.121,.042),(.169,.049),(.211,.056)],['Cast','Brass','Cast','Carbon','Carbon','Carbon','Cast'])
 b.dowel((.108,0,.248),.049,.146,'Cast',X,.01)
 b.plate((-.041,0,.244),(.266,.083,.089),'Cast',.036,.013)
 b.plate((-.139,0,.212),(.075,.089,.132),'Carbon',.032,.009)
 b.plate((-.14,-.045,.221),(.059,.012,.093),'CopperLeaf',.02,.005)
 b.rod2((-.123,0,.165),(-.123,0,.081),.004,'Blade')
 b.rod2((-.146,0,.156),(-.146,0,.084),.006,'Tarnish')
 b.plate((-.132,0,.08),(.047,.018,.01),'Steel',.005,.002)
 b.disc((-.139,-.054,.221),.017,.022,'Brass',Y,bev=.003)
 b.dowel((.202,0,.25),.013,.071,'Tarnish',X,.004)
 b.plate((-.019,-.041,.22),(.146,.005,.005),'Brass',.002,.001)
 b.plate((-.019,-.041,.267),(.142,.005,.005),'Crown',.002,.001)
 b.star((-.019,-.043,.244),.019,.004,'Crown',6)
 for k in SIDES:b.rod2((-.019+.029*k,-.041,.244),(-.019+.06*k,-.041,.244),.002,'Brass')
 with b.split('DriveWheel',(.195,0,.25),(.152,0,.062),-23,Y,(.011,0,-.009),.15):
  b.wheel((.201,0,.25),.087,X,'Cast','CopperLeaf',.03,8)
  b.loop((.218,0,.25),.077,.003,'Brass',X)
  b.dowel((.246,-.059,.208),.01,.073,'Beech',X,.004)
 b.dowel((.068,0,.306),.005,.097,'Brass',UP,.002)
 with b.split('Bobbin',(.068,0,.296),(0,0,.124),order=.68):
  with b.local((.068,0,.32)):spool(b,'Whistle',.026,.07)
def iron(b):
 # Low, solid sole, steeper at the nose. Cantilever grip with brass ears.
 def last(x):
  return (x[0]*.179,x[1]*.082*(.972-.46*x[0]))
 path=[last(q)for q in circ(b.lod(52,26,16))]
 rows=[[(x*u,y*u,z)for x,y in path]for z,u in [(0,.964),(.006,1),(.022,1),(.03,.997),(.035,.954),(.082,.872),(.092,.837),(.096,.779)]]
 b.loft(rows,['Blade','Steel','Blade','Cast','EnamelBlue','EnamelBlue','Cast'],soft=True)
 b.dowel((.109,0,.091),.021,.033,'Tarnish',UP,.003)
 b.knob((.109,0,.109),.012,'Crown')
 b.plate((-.131,0,.062),(.049,.136,.082),'Cast',.019,.004)
 for k in SIDES:
  p=(k*.083-.026,0,.092)
  def foot():
   b.rodcurve([p,(k*.086-.026,0,.122),(k*.106-.026,0,.168),(k*.092-.026,0,.183)],.013,'CopperLeaf',10)
   b.dowel((p[0],0,.095),.024,.019,'Tarnish',UP,.004)
   b.dowel((k*.091-.026,0,.183),.022,.026,'Brass',X,.004)
  if k==1:
   with b.split('BentEar',p,(-.024,-.123,.018),23,Y,(.003,0,-.002),.12):foot()
  else:foot()
 with b.split('Grip',(-.117,0,.184),(.031,0,.125),5,Y,order=.77):
  b.turnedbar((-.119,0,.183),(.065,0,.183),[(0,.015),(.11,.023),(.33,.026),(.66,.026),(.89,.023),(1,.015)],'Varnish')
def rack(b):
 b.plinth(.322,.204,.028,'Walnut',.019)
 b.plate((0,.057,.081),(.312,.089,.118),'Linden',.014,.005)
 for j in range(6):
  x=.103*((j%3)-1);z=.026 if j<3 else .141;y=-.049 if j<3 else .056
  p=(x,y,z)
  def reel():
   b.dowel((x,y,z+.059),.008,.124,'CopperLeaf',UP,.003)
   with b.local((x,y,z+.049)):spool(b,['TeaGreen','SealRed','Celluloid','Tulip','Indigo','LakeBlue'][j],.041,.097)
  if j in (0,5):
   with b.split('BluePeg'if j==5 else 'GreenPeg',p,(.065,0,.142)if j==5 else(-.063,-.108,.067),26 if j==5 else 0,Y,(.005,0,.004)if j==5 else Z,.14 if j==5 else .59):reel()
  else:reel()
def hoop(b):
 b.plinth(.26,.127,.026,'Varnish',.023)
 b.dowel((0,.02,.071),.018,.107,'Beech',UP,.004)
 b.plate((0,.011,.098),(.075,.052,.059),'Linden',.012,.004)
 p=vz(.238)
 b.sleeve(p,.138,.151,.029,'Beech',Y,.004)
 b.disc((0,-.011,.103),.015,.022,'CopperLeaf')
 with b.split('Stitches',p,(.025,-.172,.041),-27,Y,(.012,-.019,-.006),.48):
  b.sleeve(p,.126,.1386,.026,'Linden',Y,.002)
  b.disc(p,.132,.015,'Ermine',Y,bev=.003)
  # An embroidered branch. Each petal is a tapered stitch.
  b.rodcurve([(-.011,-.008,.144),(-.03,-.008,.195),(.062,-.008,.226),(.009,-.008,.284)],.004,'TeaGreen',14)
  for i,(x,z,h) in enumerate([(-.013,.175,32),(-.002,.198,-38),(.03,.236,56),(.027,.249,-62)]):
   with b.local((x,-.008,z),roll=h):b.oval(vz(.02),(.013,.005,.029),'Celery'if i<2 else 'TeaGreen')
  for i in range(6):
   with b.local((.009,-.009,.293),roll=i*60):b.oval(vz(.029),(.012,.006,.023),'Fire'if i%2==1 else 'Fox')
  b.oval((.009,-.01,.293),(.017,.006,.017),'Crown')
 with b.split('Tightener',vz(.38),(0,0,.098),11,Y,order=.29):
  for k in SIDES:b.plate((.023*k,0,.393),(.013,.016,.032),'Brass',.004,.002)
  b.dowel(vz(.4),.006,.074,'Blade',X,.002)
  b.dowel((.043,0,.4),.011,.018,'Crown',X,.003)
def ribbon(b):
 b.plinth(.293,.123,.031,'Beech',.018)
 for k in SIDES:b.plate((-.046,k*.046,.085),(.148,.018,.123),'LakePaint',.043,.006)
 b.dowel((-.048,0,.132),.014,.151,'Brass',Y,.003)
 with b.split('Ribbon',(-.048,0,.132),(-.104,-.03,.136),23,X,(.009,-.007,.006),.21):
  b.sleeve((-.048,0,.132),.033,.091,.068,'BerryPaint',Y,.003)
  b.sleeve((-.048,0,.132),.009,.036,.071,'Ermine',Y,.003)
  for k in SIDES:b.loop((-.048,k*.034,.132),.071,.0016,'Fox')
  # Satin strip leaves the reel at a tangent.
  with b.local((.032,0,.187),roll=23):b.chamfer(Z,(.183,.059,.004),'BerryPaint',.006,.001)
 b.plate((.113,0,.077),(.039,.107,.113),'TeaGreen',.01,.004)
 with b.split('Cutter',(.114,0,.128),(.103,.006,.046),order=.78):
  b.chamfer((.114,0,.139),(.051,.101,.02),'Tarnish',.007,.003)
  b.chamfer((.135,0,.149),(.012,.094,.022),'Blade',.003,.002)
  for j in range(7):b.oval((.135,j*.013-.039,.16),(.006,.005,.007),'Blade')

def mushroom(b):
 b.lathe(Z,[(0,.041),(.009,.044),(.016,.04),(.021,.032),(.029,.025),(.051,.019),(.104,.019),(.129,.027),(.146,.028),(.161,.021)],['Varnish','Walnut','Beech','Beech','Linden','Beech','Linden','Tarnish','Varnish'])
 with b.split('Crown',vz(.149),(.019,0,.11),-27,Y,(-.009,0,.001),.12):
  b.lathe(vz(.142),[(0,.029),(.008,.061),(.017,.074),(.031,.079),(.044,.077),(.062,.066),(.071,.053),(.08,.033),(.084,.013)],['Beech','Linden','Beech','Fire','Fox','Fox','Whistle','Whistle'])
  for x,y,t in [(0,0,.225),(-.034,.031,.216),(.033,.021,.22),(-.017,-.038,.217),(.045,-.022,.215),(-.054,-.018,.211)]:
   a=(x,y,t-.151)
   with b.at((x,y,t),axes=side_frame(a)):b.oval(Z,(.012,.012,.003),'Ermine')
  with b.split('SockBand',vz(.181),(0,-.012,.097),order=.4):
   b.loop(vz(.18),.079,.005,'Linden',UP)
   b.loop((.081,-.014,.18),.009,.003,'CopperLeaf',Y)
def loom(b):
 for k in SIDES:
  b.chamfer((k*.18,0,.016),(.063,.227,.032),'Walnut',.012,.004)
  b.plate((k*.18,.018,.222),(.029,.053,.436),'Beech',.01,.004)
  b.rod2((.18*k,-.093,.022),(.18*k,.021,.172),.011,'Varnish')
  b.disc((k*.18,-.012,.088),.014,.015,'Brass',Y,bev=.002)
 b.dowel((0,.015,.067),.024,.428,'Varnish',X,.006)
 with b.split('WarpBar',(.183,.017,.416),(.043,0,.146),-8,Y,shift=(0,-.01,0),order=.2):
  b.dowel((0,.017,.416),.022,.447,'Varnish',X,.007)
  for k in SIDES:b.dowel((.217*k,.017,.416),.027,.021,'Crown',X,.004)
 for i in range(21):
  x=(i-10)*.014
  # Thread length follows the sag of the upper rail.
  d=.183-x
  with b.moving('Warp%02d'%i,(x,.008,.068),size=lambda t,d=d:(1,1,1-.394*d*(1-cut(repairtime(t),.07,.199))),par=b.layer):
   b.rod2((x,.008,.068),(x,.008,.415),.002,'Ermine'if i%3 else 'Crown')
 for i in range(10):
  c=['EnamelBlue','EnamelBlue','DoveBlue','Fire','Fire','Linden','Ermine','Linden','TeaGreen','TeaGreen'][i]
  b.plate((0,.005,.092+i*.013),(.293,.013+.0017*(i%2),.0138),c,.006,.002)
 with b.split('Heddle',(.146,0,.266),(0,-.17,.023),-10,Y,shift=(0,-.004,0),order=.76):
  b.chamfer((0,-.009,.269),(.385,.056,.031),'Beech',.013,.005)
  for i in range(12):b.plate(((i-5.5)*.024,-.032,.253),(.007,.011,.039),'Walnut',.003,.002)
  for k in SIDES:b.pin((.173*k,-.038,.269),.007)
def form(b):
 # Elliptical cross sections through the neck, back, shoulders, waist and hem.
 b.lathe(Z,[(0,.113),(.014,.117),(.027,.097),(.039,.049),(.057,.022),(.215,.016),(.231,.029),(.257,.026)],['Walnut','Varnish','Beech','Walnut','Tarnish','Brass','Beech'])
 rows=[(.224,.116,.091,0),(.231,.119,.094,0),(.261,.125,.099,.003),(.316,.131,.106,.002),(.362,.116,.088,0),(.399,.091,.074,0),(.433,.089,.068,0),(.468,.098,.078,-.002),(.505,.117,.096,-.007),(.534,.13,.101,-.009),(.555,.136,.09,-.002),(.579,.144,.073,.002),(.597,.136,.059,.002),(.607,.104,.055,.004),(.62,.053,.049,.005),(.632,.043,.042,.006),(.669,.042,.04,.006),(.676,.036,.034,.005)]
 with b.split('LinenForm',vz(.238),(.016,0,.137),14,Y,(.006,0,.007),.21):
  n=b.lod(44,22,16)
  b.loft([[(a*r,s*d+q,z)for a,s in circ(n)]for z,r,d,q in rows],['CopperLeaf']+['Marble']*4+['TeaGreen']*2+['Ermine']*8+['Linden','Varnish'],soft=True)
  for a in [0,.64,-.64,pi]:
   b.rope([(sin(a)*r,q-cos(a)*d,z)for z,r,d,q in rows[1:-1]],.0019,'Linden')
  for k in SIDES:b.dowel((.138*k,.0,.577),.032,.02,'Beech',X,.006)
  b.plate((0,-.074,.418),(.031,.013,.023),'Crown',.004,.003)
  with b.split('NeckBlock',vz(.673),(-.06,.015,.116),order=.74):
   b.dowel((0,.006,.673),.051,.018,'Walnut',UP,.005)
   b.knob((0,.006,.681),.024,'Crown')
def box(b):
 b.plinth(.383,.195,.096,'Walnut',.012)
 b.plate((0,-.098,.068),(.054,.018,.044),'Brass',.007,.002)
 b.knob((0,-.107,.068),.011,'Crown',(0,-1,0))
 for k in SIDES:
  b.plate((k*.096,0,.127),(.189,.193,.063),'Varnish',.011,.003)
  for j in SIDES:
   for t in [.056,.143]:
    p=(t*k,j*.101,.048);q=((t-.017)*k,j*.101,.196)
    b.rod2(p,q,.009,'Linden')
    for h in [p,q]:b.dowel(h,.011,.022,'Brass',Y,.003)
  with b.split(hand(k)+'Tray',(.035*k,.0,.188),(.134*k,0,.119),17 if k==1 else 0,Y,(.009,0,.008)if k==1 else Z,.23 if k==1 else .8):
   b.plate((k*.096,0,.189),(.185,.19,.061),'Beech',.009,.003)
   b.chamfer((k*.096,0,.221),(.186,.193,.019),'TeaGreen',.009,.004)
   b.knob((k*.14,0,.232),.012,'Crown')
def hat(b):
 b.lathe(Z,[(0,.113),(.017,.113),(.031,.087),(.04,.042),(.061,.022),(.14,.021),(.16,.038),(.176,.073),(.191,.093),(.247,.097),(.274,.082),(.296,.044),(.299,.023)],['Walnut','Beech','Walnut','Beech','Walnut','Brass','Linden','Beech','Linden','Linden','Beech','Beech'])
 with b.split('FeltBrim',vz(.207),(.035,-.111,.152),18,Y,(.029,0,.017),.14):
  with b.local(vz(.202),s=(1,.851,1)):
   b.lathe(Z,[(0,.104),(-.007,.169),(-.004,.19),(.008,.216),(.014,.217),(.016,.21),(.007,.186),(.003,.173),(.014,.101)],['EnamelBlue','LakePaint','LakePaint','Crown','Crown','TeaGreen','TeaGreen','TeaGreen','LakePaint'],seal=False)
 with b.split('Crown',vz(.218),(-.038,.009,.257),order=.68):
  with b.local(vz(.209),s=(1,.91,1)):
   b.lathe(Z,[(.119,.026),(.111,.087),(.089,.096),(.002,.108),(0,.122),(.015,.124),(.043,.12),(.096,.119),(.122,.11),(.134,.079),(.136,.036),(.134,.014)],['Cast','Cast','Cast','LakePaint','TeaGreen','Cherry','LakePaint','LakePaint','TeaGreen','TeaGreen','TeaGreen'])
   b.loop(vz(.045),.12,.004,'Linden',UP)
   blossom(b,(.074,-.096,.035),.044,'Fox','Celluloid',6,(.41,-1,.15))

