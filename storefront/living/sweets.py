"""Five tabletop drink and dessert vignettes."""
from crockery import *
def dessert(b,j):[whisk,coffee,ice,cake,float_soda][j](b)
def whisk(b):
 seat(b,.364,.446,'Teak','Pitch',.037)
 pot(b,(0,-.043,.035),.141,.131,'WasabiBowl','Gold','Pearl','TeaLeaf')
 b.plate((0,.175,.211),(.078,.058,.361),'MintPot',.035,.011)
 b.plate((0,.175,.382),(.269,.064,.062),'JadePan',.029,.008)
 b.disc((0,.174,.378),.047,.08,'VermilionPan',Y)
 b.disc((0,.135,.379),.009,.021,'Brass',Y)
 for k in SIDES:
  b.rod2((k*.119,.173,.378),(k*.119,.049,.378),.012,'Gold')
  b.disc((0,.059,.378+k*.018),.006,.242,'Brass',X,bev=.001)
 with mover(b,'FigureEight',(0,.059,.376),move=lambda t:(.062*beat(t,3),0,0)):
  b.chamfer((0,.058,.38),(.044,.035,.075),'MintPot',.016,.003)
  with mover(b,'ForwardBack',(0,.1,.378),move=lambda t:(0,.026*beat(t,6),0)):
   b.rod2((0,.091,.378),(0,-.051,.378),.009,'Gold')
   b.disc((0,-.043,.378),.026,.04,'JadePan',UP)
   with mover(b,'BambooWhisk',(0,-.043,.378),lambda t:34*beat(t,6),UP):
    b.disc((0,-.043,.313),.018,.18,'BambooTip',UP)
    for z in [.237,.338]:b.disc((0,-.043,z),.0204,.012,'BambooEdge',UP)
    for i,(x,y,_)in enumerate(around(b.lod(22,12,7),1)):
     pts=[(.014*x,-.043+.014*y,.226),(.019*x,-.043+.019*y,.199),(.038*x,-.043+.038*y,.169),(.044*x,-.043+.044*y,.138),(.036*x,-.043+.036*y,.125)]
     b.bend(pts,.0027,'BambooTip'if i%2 else 'Cane',b.lod(7,5,4))
    b.loop((0,-.043,.199),.018,.0036,'Pitch',UP)
def coffee(b):
 # The level in the lower globe and in the upper cylinder move in opposite directions.
 pressed(b,.394,.324,.05,'PlumPot')
 x=.043
 b.rod2((-.102,0,.047),(-.102,0,.528),.012,'Brass')
 finial(b,(-.102,0,.526),.019)
 b.disc((x,0,.079),.061,.064,'IronPan',UP)
 b.disc((x,0,.116),.042,.019,'Gold',UP)
 b.oval((x,0,.13),(.024,.021,.035),'GlowAmber')
 b.oval((x,0,.251),(.105,.105,.094),'Glazing')
 b.sleeve((x,0,.33),.032,.045,.039,'IronPan',bead=.004)
 for z in [.334,.461]:
  b.rod2((-.112,0,z),((-.038 if z>.4 else .01),0,z),.01,'Brass')
  b.disc((-.104,0,z),.018,.044,'Gold',UP)
 b.sleeve((x,0,.449),.074,.08,.211,'Glazing')
 b.disc((x,0,.349),.082,.022,'IronPan',UP)
 for z in [.456,.551]:b.sleeve((x,0,z),.078,.084,.021 if z<.55 else .012,'Brass',bead=.002)
 b.rod2((x,0,.217),(x,0,.39),.009,'TeaGlass')
 # A glass handle is held by the collar and the return to the carafe.
 b.bend([(.080,0,.329),(.161,0,.329),(.205,0,.301),(.201,0,.249),(.164,0,.224),(.145,0,.234)],.011,'Chestnut')
 with mover(b,'LowerBrew',(x,0,.216),size=lambda t:(.953-.217*glide(t),.953-.217*glide(t),.946-.539*glide(t)),move=lambda t:(0,0,-.019*glide(t))):
  b.lathe((x,0,.216),[(-.044,.018),(-.033,.049),(-.015,.076),(.009,.092),(.032,.099),(.066,.094)],'ChocolateDip')
 with mover(b,'UpperBrew',(x,0,.357),size=lambda t:(1,1,.114+.886*glide(t))):
  b.disc((x,0,.442),.072,.177,'Soup',UP,bev=.003)
  b.disc((x,0,.536),.0725,.019,'Cinnamon',UP)
 with mover(b,'SpiritFlame',(x,0,.123),size=lambda t:(1,1,.697+.341*beat(t,8))):
  b.oval((x,0,.136),(.016,.016,.029),'Firefly')
def strawberry(b,p,s=1):
 with b.local(p,s=s):
  b.oval(Z,(.023,.021,.025),'BerrySyrup')
  sprout(b,(0,0,.019),.018)
  if b.detail:
   for x in [-1,0,1]:b.peb((x*.011,-.018,.007*cos(x*4)),.0026,'Wheat')
def ice(b):
 pressed(b,.412,.323,.063,'BlueTile')
 for k in SIDES:
  x=k*.14
  b.plate((x,.04,.296),(.052,.089,.486),'JadePan',.021,.007)
  for z in [.081,.357,.504]:b.plate((x,.038,z),(.064,.113,.024),'Gold',.008,.004)
  b.plate((x,-.008,.202),(.018,.009,.201),'MintPot',.007,.003)
 b.chamfer((0,.042,.315),(.366,.221,.049),'BlueTile',.031,.008)
 b.chamfer((0,.042,.526),(.339,.146,.046),'JadePan',.034,.009)
 b.disc((0,.035,.343),.105,.017,'Nickel',UP)
 b.disc((0,.035,.547),.032,.032,'Brass',UP)
 # The same stroke lowers the clamp, reduces the ice and fills the bowl.
 def step(t):return pulse(t,.078,.591,.731,.971)
 p=(.195,.037,.51)
 b.rod2((.136,.037,.51),p,.014,'Brass')
 with mover(b,'Crank',p,lambda t:720*step(t),X):
  wheel(b,p,.123,X,'VermilionPan',5)
 with mover(b,'Clamp',(0,.035,.46),move=lambda t:(0,0,-.091*step(t))):
  b.disc((0,.035,.47),.103,.024,'IronPan',UP)
  b.disc((0,.035,.574),.012,.207,'Brass',UP)
  finial(b,(0,.035,.67))
 with mover(b,'IceBlock',(0,.035,.35),size=lambda t:(1,1,1-.814*step(t))):
  b.chamfer((0,.035,.404),(.142,.142,.11),'Cloud',.017,.011)
  b.chamfer((0,.035,.424),(.143,.143,.013),'Foam',.018,.004)
 pot(b,(0,-.037,.061),.117,.114,'BlueTile','VermilionPan','Pearl','Rice')
 with mover(b,'Snow',(0,-.037,.149),size=lambda t:(1,1,.24+.76*step(t))):
  b.bell((0,-.037,.149),.106,.083,'Pearl')
  b.bell((0,-.037,.174),.094,.065,'BerrySyrup')
  for j in range(9):
   with b.local((0,-.037,0),yaw=40*j):
    b.oval((.082,0,.194),(.014,.011,.014+.013*sin(j*3.788)),'BerrySyrup')
  strawberry(b,(-.023,-.046,.254))
 with mover(b,'IceFlakes',(0,-.023,.295),size=lambda t:(.29+.71*pulse(t,.13,.23,.5,.597),)*2+(.059+.869*pulse(t,.12,.231,.488,.58),)):
  b.rod2((0,-.023,.299),(0,-.023,.152),.012,'Foam',.017)

def slice_(b,p,i):
 with b.local(p):
  height=[.067,.051,.075,.061,.052][i]
  z0=0;coats=[];rings=[]
  for j,h in enumerate([.36,.195,.376,.122]):
   m=[['Dough','Pearl','Dough','Pearl'],['ChocolateDip','RosyCream','ChocolateDip','Chocolate'],['TeaLeaf','Pearl','TeaLeaf','Mochi'],['Dough','RosyCream','Wheat','Pearl'],['Wheat','Mochi','Wheat','Caramel']][i][j]
   path=[(-.051,0),(.03,-.042),(.046,-.035),(.051,0),(.046,.035),(.03,.042)]
   coats.append(m);rings.append([(x,y,z0)for x,y in path]);z0+=height*h
  rings.append([(x*.964,y*.964,z0)for x,y in path]);b.loft(rings,coats)
  b.oval((.012,0,z0),(.022,.019,.014),'Mochi')
  if i%2==0:strawberry(b,(.023,.0,z0+.017),.676)
  else:
   b.rod2((.013,0,z0),(.035,.003,z0+.049),.005,'ChocolateDip')
   b.rod2((.009,-.006,z0),(-.004,-.015,z0+.037),.005,'Bamboo')
def cake(b):
 hot(b,Z,.238,.106,'PlumPot')
 # A half-cylinder display cabinet leaves the service side completely open.
 b.disc((0,0,.304),.241,.034,'JadePan',UP)
 b.disc((0,0,.32),.237,.012,'Brass',UP)
 b.bell((0,0,.325),.229,.069,'MintPot');finial(b,(0,0,.391),.029,'Brass')
 for i in range(5):
  a=i*pi/4
  b.disc((.226*cos(a),.226*sin(a),.196),.009,.186,'Brass',UP)
 for i in range(4):
  with b.local(Z,yaw=22.5+45*i):
   b.plate((.21,0,.196),(.006,.162,.192),'Glazing',.002,.0005)
 b.disc((0,0,.111),.092,.027,'Gold',UP)
 with mover(b,'CakeTurntable',(0,0,.122),lambda t:360*t,UP):
  b.disc((0,0,.133),.202,.023,'Teak',UP,bev=.005)
  for j in range(6):
   with b.local(Z,yaw=j*60):
    h=saucer(b,(.124,0,.142),.059)
    if j!=2:slice_(b,(.124,0,h-.001),j if j<2 else j-1)
    else:
     for k in range(4):b.peb((.121+.015*cos(k),.012*sin(k*4),h+.001),(.004,.003,.002),'Dough')
def float_soda(b):
 pressed(b,.337,.418,.069,'VermilionPan')
 b.chamfer((0,.131,.284),(.291,.134,.472),'MintPot',.048,.009)
 b.chamfer((0,.023,.494),(.332,.355,.137),'JadePan',.072,.014)
 b.plate((0,-.134,.49),(.241,.059,.094),'Pearl',.041,.007)
 b.disc((0,-.167,.491),.043,.012,'TeaLeaf',Y)
 b.disc((0,-.176,.491),.037,.011,'Pearl',Y)
 b.disc((0,-.181,.491),.031,.007,'GreenHeart',Y)
 b.disc((0,-.064,.413),.037,.042,'Brass',UP)
 b.disc((0,-.064,.39),.019,.04,'IronPan',UP)
 b.disc((0,-.064,.071),.117,.014,'IronPan',UP)
 p=(.164,-.027,.481)
 b.disc(p,.029,.043,'TeaGlass',X)
 with mover(b,'OpenSoda',p,lambda t:71*pulse(t,.034,.187,.515,.656),X):
  b.rod2(p,(.197,-.027,.613),.009,'Brass');b.peb((.197,-.027,.613),.026,'VermilionPan')
 b.sleeve((0,-.064,.167),.065,.071,.174,'Glazing',bead=.002)
 b.disc((0,-.064,.085),.074,.015,'TeaGlass',UP)
 b.loop((0,-.064,.254),.069,.004,'TeaGlass',UP)
 rise=lambda t:pulse(t,.084,.591,.729,.976)
 with mover(b,'MelonSoda',(0,-.064,.091),size=lambda t:(1,1,.354+.646*rise(t))):
  b.disc((0,-.064,.163),.064,.15,'TeaLeaf',UP)
  b.disc((0,-.064,.235),.065,.012,'GreenHeart',UP)
 with mover(b,'IceCream',(0,-.064,.13),move=lambda t:(0,0,.097*rise(t))):
  b.oval((-.016,-.068,.155),(.044,.044,.046),'Mochi')
  b.peb((-.023,-.078,.2),.018,'BerrySyrup')
  b.bend([(-.023,-.078,.21),(-.013,-.078,.233),(-.017,-.078,.251)],.0026,'Chive')
 with mover(b,'SodaStream',(0,-.064,.372),size=lambda t:(.21+.79*glide(t),.21+.79*glide(t),.027+.98*pulse(t,.126,.251,.519,.651))):
  b.rod2((0,-.064,.382),(.04,-.064,.173),.006,'TeaLeaf')
 b.rod2((.043,-.103,.093),(.071,-.11,.351),.0063,'Poppy')

