"""Behind the conservatory glass. Real leaves, captured petals and small counter mechanisms."""
from workshop import *
def planter(b):
 b.chamfer((0,0,.041),(.561,.265,.082),'Sea',.049)
 b.chamfer((0,0,.114),(.593,.286,.096),'Lagoon',.055)
 b.chamfer((0,0,.156),(.545,.243,.021),'Chocolate',.039)
 for i in range(3):
  x=(i-1)*.175;d=.286+.021*(i%2)
  b.rod2((x,0,.137),(x,.01,d),.011,'Ivy',.007)
  b.leaf((x,0,.194),(x-.071,0,d),.039,'Leaf')
  b.leaf((x,.01,.223),(x+.077,0,d),.035,'Lime')
  blossom(b,(x,-.004,d),.087,pick(['Rose','Amber','Petal'],i))
def grans(b):
 rise=lambda t:-11*pulse(t,.123,.415,.69,.975)
 sk,m=standing(b,'gardener',lambda t:17*pulse(t,.095,.417,.647,.896)-5)
 tray(b,sk,m,rise,planter)
 sprig(b,(-.599,-.151,0),.872,'Amber')
 littlepot(b,(.621,-.16,0),'Clay',1.084)
 b.rod2((.613,-.16,.18),(.723,-.176,.551),.017,'Teak')
 b.oval((.73,-.176,.549),(.071,.024,.103),'Steel')
def openpetal(b,p,r,m='Petal',ph=0,stem='Stem',count=8):
 with b.local(p,s=r):
  b.oval((0,0,0),(.333,.242,.333),'Amber')
  for j in range(count):
   with b.local(Z,roll=j*360/count):
    with b.moving(stem+str(j),(0,0,.21),lambda t,j=j:58*(1-pulse(t,.055+ph+j*.005,.43+ph,.61+ph,.966)),X):
     b.leaf((0,0,.18),(0,-.05,1.12),.238,m,curve=.144)
def flower(b):
 x=-.168
 littlepot(b,(x,.019,0),'Red',1.48)
 b.bend([(x,.019,.225),(x-.06,.009,.506),(x,.012,.892)],[.029,.025,.017],'Ivy')
 b.leaf((x-.057,.01,.504),(x-.316,.017,.713),.084,'Leaf')
 b.leaf((x-.033,.011,.608),(x+.254,.003,.701),.088,'Sprout')
 openpetal(b,(x,-.009,.882),.296,'Milk')
 sprig(b,(.529,-.076,0),.921,'Rose')
def vine(b):
 b.chamfer((-.09,0,.148),(1.17,.44,.296),'Oak')
 b.chamfer((-.09,0,.294),(1.209,.475,.061),'Teak2')
 b.chamfer((-.09,0,.326),(1.051,.39,.044),'Chocolate')
 for j in range(6):b.rod2((-.576+.191*j,.124,.31),(-.576+.191*j,.124,1.127),.013,'Honey')
 for j in range(3):b.rod2((-.621,.108,.422+.286*j),(.453,.108,.422+.286*j),.015,'Teak2')
 for j in range(3):
  x=-.413+j*.358
  with b.moving('Bean'+str(j),(x,0,.321),size=lambda t,j=j:(1,1,.116+.884*pulse(t,.041+j*.075,.411+j*.067,.704,.972))):
   pts=[(x+cos(i*.98)*.048,.073+.022*sin(i),.314+i*.077)for i in range(11)]
   b.bend(pts,graded(.014,.006,10),'Ivy')
   for i in range(2,10,2):
    p=pts[i];s=1 if i%4 else -1;b.leaf(p,plus(p,(s*.158,-.024,.071)),.052,'Leaf'if i<7 else 'Lime')
   blossom(b,pts[-1],.059,'Peony')
def cactus(b):
 for i in range(3):
  x=(i-1)*.427;y=-.081+.139*(i%2)
  littlepot(b,(x,y,0),['Wedge','Teal','Honey'][i],1.21)
  h=.282 if i%2 else .186
  b.oval((x,y,.258+h*.74),(.111,.103,h),'Ivy' if i%2 else 'Leaf')
  for j in SIDES:
   with b.local((x+j*.10,y,.254+h*.883),roll=j*36):b.oval((0,0,.071),(.063,.069,.15),'Sprout')
  if b.detail:
   for u in [-1,1]:
    for v in range(3):b.peb((x+u*.039,y-.085,.362+.049*v),.011,'Wheat')
  c=(x,y,.281+1.745*h)
  b.rod2((x,y,.212+1.433*h),c,.015,'Ivy')
  with b.moving('Bud'+str(i),c,size=lambda t,i=i:.152+.848*pulse(t,.033+.129*i,.259+.131*i,.652+.03*i,.852+.061*i)):
   blossom(b,c,.126,pick(['Rose','Poppy','Amber'],i),count=7)
def mist(b):
 stand(b,-.207,.04,1.217,.632,'Wake')
 for s in SIDES:
  for y in (-.202,.28):b.rod2((-.207+s*.537,y,.063),(-.207+s*.537,y,.92),.015,'Brass')
  b.rod2((-.207+s*.537,-.202,.92),(-.207+s*.537,.28,.92),.017,'Brass')
 for y in [-.202,.28]:
  b.rod2((-.771,y,.911),(.358,y,.911),.018,'Brass')
  for s in SIDES:b.rod2((-.207+s*.547,y,.909),(-.207,y,1.217),.022,'Brass')
 b.rod2((-.207,-.24,1.21),(-.207,.323,1.21),.023,'Brass')
 for s in SIDES:
  par='Vent'+str(s)
  with b.moving(par,(-.207,0,1.21),lambda t,s=s:-s*34*pulse(t),Y):
   with b.local((-.207+s*.272,.033,1.065),roll=s*28):
    b.box(Z,(.607,.458,.013),'Glazing')
    b.block((0,0,.018),(.62,.029+.003*s,.029),'Sea')
  b.block((-.207+s*.542,.034,.502),(.012,.477,.838),'Glazing')
 for j in range(3):sprig(b,(-.56+.339*j,.024,.088),.81+.192*(j%2),pick(['Rose','Amber','Milk'],j),'Clay',j)
 bottle(b,(.607,-.08,0),'Sea',1.42)
def bonsai(b):
 x=-.113
 b.dowel((x,0,.061),.311,.122,'Oak',bevel=.01)
 with b.moving('Display',(x,0,.119),lambda t:360*smooth(t),UP):
  b.chamfer((x,0,.178),(.646,.4,.114),'Lagoon',.059)
  b.chamfer((x,0,.231),(.591,.357,.06),'Chocolate',.039)
  path=[(x,0,.213),(x+.139,.014,.371),(x+.148,.026,.482),(x-.041,.015,.584),(x-.102,.02,.698),(x+.069,.024,.88)]
  b.bend(path,[.079,.061,.049,.039,.034,.021],'Bark')
  for i in range(2,6):
   p=path[i];q=plus(p,((.312 if i%2==0 else -.342)*(1.-i*.093),-.046+.021*i,.087))
   b.rod2(p,q,.025,'Bark',.011)
   for j in range(b.lod(8,6,4)):
    u=TAU*j/b.lod(8,6,4)+i
    end=plus(q,(.135*cos(u),.119*sin(u),.088+.05*(j%2)))
    b.leaf(q,end,.042,pick(['Ivy','Sprout','Leaf'],j+i),(0,-.27,.96))
   if i%2:blossom(b,q,.056,'Petal')
 b.plate((.626,0,.21),(.083,.123,.42),'Teak')
 b.rod2((.626,0,.382),(.626,0,.627),.018,'Teak')
 b.disc((.626,0,.651),.098,.033,'Brass')
def birdhouse(b):
 x=-.132
 stand(b,x,.031,.77,.422,'Old')
 b.block((x,.066,.312),(.139,.148,.531),'Teak2')
 # Aperture cut through both faces of the front panel.
 b.block((x,.257,.693),(.601,.049,.514),'Cinnamon')
 b.block((x,.055,.462),(.611,.42,.079),'Wheat')
 for s in SIDES:b.block((x+.279*s,.071,.708),(.049,.382,.493),'Wheat')
 with b.at((x,-.159,.718),tilt=pi/2):
  shape=[(-.305,-.266),(.305,-.266),(.305,.222),(-.305,.222)]
  corners=[lerpv((*a,0),(*c,0),j/6) for a,c in zip(shape,shape[1:]+shape[:1])for j in range(6)]
  b.loft([[(*scale(unit(u),.161)[:2],z) if inside else (u[0],u[1],z) for u in corners]for z,inside in [(-.054,False),(0,False),(0,True),(-.054,True)]],'Wheat',seal=False)
 b.loop((x,-.16,.718),.164,.016,'Honey')
 b.dowel((x,-.217,.561),.023,.26,'Teak2',Y)
 for s in SIDES:
  with b.local((x+s*.194,.066,1.003),roll=s*21):
   b.block(Z,(.446,.526+.003*s,.064),'Sea')
 b.dowel((x,.067,1.071),.041,.533,'Rim',Y)
 with b.moving('Bluebird',(x,-.128,.658),rot=lambda t:24*beat(t,3)*pulse(t),axis=UP,move=lambda t:(0,-.172*pulse(t),0)):
  bird(b,(x,-.093,.584),.54,'Rain')
 sprig(b,(.59,.097,0),1.12,'Peony','Lagoon')
def butterfly(b):
 for i in range(3):sprig(b,(-.518+.471*i,.083 if i%2 else -.004,0),.952+.189*(i%2),pick(['Milk','Petal','Amber'],i),'Teak2',4+i)
 p=(-.032,-.108,.868)
 with b.moving('Visitor',p,rot=lambda t:24*beat(t),move=lambda t:(.494*beat(t),.041*beat(t,2),.14*beat(t,3))):
  b.oval(p,(.019,.026,.09),'Coffee')
  for i in SIDES:b.rod2(plus(p,(0,0,.059)),plus(p,(i*.047,0,.141)),.006,'Old',.003)
 for s in SIDES:
  with b.moving('Wing'+str(s),p,lambda t,s=s:s*(16+36*beat(t,7)),UP,par='Visitor'):
   with b.local(p,roll=28*s):
    b.oval((s*.086,0,.08),(.101,.019,.13),'Tangerine')
    b.oval((s*.075,0,-.073),(.071,.017,.084),'Poppy')
    b.peb((s*.132,-.016,.13),(.034,.009,.038),'Cream')
def dripper(b):
 stand(b,.217,.04,.814,.457,'Teak2')
 b.dowel((.441,.111,.639),.035,1.156,'Brass')
 b.dowel((.215,.111,1.144),.019,.617,'Gold',X)
 b.lathe((.016,.039,.685),[(0,.031),(.071,.053),(.108,.12),(.337,.124),(.381,.089),(.423,.073)],'Mist')
 b.dowel((.016,.039,1.127),.074,.066,'Sea')
 littlepot(b,(.016,.039,.088),'Clay',1.259)
 for j in range(7):
  u=TAU*j/7
  b.leaf((.016,.039,.319),(.016+.192*cos(u),.039+.128*sin(u),.442),.041,'Sprout')
 with b.moving('Drop',(.016,.039,.663),move=lambda t:(0,0,-.286*cycle(t,3)),size=lambda t:.18+.82*max(0,beat(t,3))):
  b.oval((.016,.039,.663),(.026,.025,.039),'Rain')
 sprig(b,(-.541,-.021,0),.952,'Poppy')
def windbloom(b):
 # A hanging planter swings about the beam. The soil, straps and foliage all travel together.
 x=-.138
 stand(b,x,.073,1.134,.407,'Oak')
 for s in SIDES:b.rod2((x+s*.497,.133,.067),(x+s*.497,.133,1.211),.029,'Rim')
 b.dowel((x,.133,1.176),.038,1.135,'Sea',X)
 b.dowel((x,.044,1.184),.019,.269,'Brass',Y)
 with b.moving('Orchid',(x,0,1.184),lambda t:15*beat(t,2),Y):
  for s in SIDES:b.rod2((x,s*.004,1.184),(x+.192*s,s*.004,.324),.011,'Hemp')
  sprig(b,(x,0,.203),1.268,'Peony','Wedge',2)
  b.loop((x,0,1.179),.043,.015,'Brass')
  b.rod2((x,0,1.131),(x,0,1.188),.019,'Brass')
 mug(b,(.681,-.027,0),'Amber',1.137)
STORIES=[
 ('The new seedlings','A gardener lifts her tray and looks at the flowers.',grans),
 ('Moon daisy','A folded daisy opens its eight blades of white.',flower),
 ('Bean ladder','Three vines climb a wooden trellis in sequence.',vine),
 ('Cactus festival','Three little cacti break into bloom at different times.',cactus),
 ('A little air','Two glazed roof vents open over a row of flowers.',mist),
 ('Spring display','A flowering bonsai turns on its plinth.',bonsai),
 ('Nest box','A bluebird edges out onto a small perch.',birdhouse),
 ('An evening visitor','A butterfly flutters from bloom to bloom.',butterfly),
 ('Drip garden','The bottle waters one small succulent.',dripper),
 ('Hanging orchid','A woven sling lets a hanging plant swing.',windbloom)]
