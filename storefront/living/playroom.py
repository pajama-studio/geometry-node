"""Toy theatre and moving nursery stories."""
from printroom import *
def puppet(b):
 stand(b,0,0,1.473,.458,'Berry',.106)
 faceboard(b,0,.142,.649,1.318,1.027,'Glow','Old')
 for s in SIDES:
  b.block((s*.676,.049,.618),(.109,.229,1.064),'Brick',.019)
  b.dowel((s*.676,.047,1.192),.076,.122,'Gold')
  b.oval((s*.676,.047,1.303),.062,'Gold')
 b.block((0,.038,1.129),(1.487,.103,.126),'Wine',.014)
 for j in range(-3,4):b.star((j*.18,-.023,1.141),.045,.011,'Gold')
 b.disc((.329,.107,.858),.127,.028,'Wheat')
 with b.moving('Rabbit',(0,.053,.218),move=lambda t:(.234*beat(t),0,.23*abs(beat(t,2))),rot=lambda t:7*beat(t,2)):
  b.rod2((0,.058,.037),(0,.058,.413),.013,'Coffee')
  b.oval((0,.052,.299),(.152,.03,.113),'Ink')
  b.oval((.108,.056,.422),(.101,.032,.094),'Ink')
  b.oval((-.133,.047,.368),(.052,.026,.051),'Ink')
  b.peb((.138,.021,.434),.013,'Cream')
  for j in [0,1]:
   with b.local((.047+.049*j,.047,.536),roll=-42+31*j):
    b.oval(Z,(.034,.025,.119),'Ink')
   b.oval((.096-.163*j,.044,.212),(.079,.024,.037),'Coffee')
 # A dark footlight board hides the working end of the rod.
 b.block((0,-.013,.184),(1.276,.124,.238),'Rim',.013)
def engine(b):
 stand(b,0,.025,1.806,.415,'Teak')
 for s in SIDES:b.rod2((-.891,s*.069,.107),(.891,s*.069,.107),.024,'Gold')
 for j in range(11):b.block(((j-5)*.163,.011,.086),(.046,.278,.033),'Old')
 for s in SIDES:
  b.block((s*.764,.125,.37),(.25,.114,.656),'Leaf')
  with b.local((s*.764,.127,.657)):
   b.cyl(Z,.221,.347,'Pine',7,.01)
  b.block((s*.765,-.183,.228),(.241,.048,.381),'Leaf',.018)
 with b.moving('Locomotive',(0,0,.224),move=lambda t:(.407*beat(t),0,0)):
  b.block((0,0,.285),(.66,.218,.097),'Brick')
  b.block((-.179,.0,.448),(.214,.201,.264),'Sea')
  b.plate((-.187,-.102,.484),(.118,.012,.129),'Cream',.017)
  b.block((-.181,0,.587),(.298,.283,.049),'Rim')
  b.dowel((.104,0,.409),.094,.362,'Red',X)
  b.dowel((.203,0,.521),.04,.152,'Coal')
  b.dowel((.203,0,.602),.059,.037,'Gold')
  b.disc((.283,-.019,.407),.053,.043,'Glow',X)
 for i in [-1,0,1]:
  x=i*.218
  with b.moving('Axle'+str(i),(x,0,.21),rot=lambda t:290*beat(t),par='Locomotive'):
   b.disc((x,0,.21),.081,.229,'Coal')
   b.disc((x,-.116,.21),.059,.017,'Gold')
   b.disc((x,-.13,.235),.017,.019,'Red')
def duck(b,p,s=.8,m='Amber'):
 with b.local(p,s=s):
  b.oval(Z,(.209,.127,.138),m)
  b.oval((.129,0,.176),(.114,.104,.109),m)
  b.oval((.233,0,.153),(.081,.087,.026),'Tangerine')
  b.leaf((.085,-.116,.046),(-.133,-.106,-.018),.077,'Butter')
  b.peb((.152,-.093,.196),.019,'Coffee')
def bath(b):
 b.chamfer((0,0,.176),(1.418,.689,.352),'Lagoon',.289,.024)
 b.chamfer((0,0,.342),(1.466,.74,.059),'Milk',.302,.015)
 b.chamfer((0,0,.378),(1.337,.62,.041),'Mist',.256,.008)
 for j in range(2):
  x=-.355+.612*j
  with b.moving('Duck'+str(j),(x,0,.437),lambda t,j=j:12*beat(t,2,.454*j),move=lambda t,j=j:(.114*beat(t,1,.24*j),0,.027*cycle(t,2,.282*j))):
   duck(b,(x,0,.452),.909 if j else .691,'Wheat'if j else 'Amber')
 b.rod2((-.563,.201,.337),(-.563,.201,.869),.035,'Brass')
 b.bend([(-.563,.201,.801),(-.56,.201,.891),(-.532,.192,.936),(-.488,.158,.959),(-.431,.081,.948),(-.409,.052,.899)],.034,'Gold')
def dollhouse(b):
 with b.at((0,.116,0)):doll_body(b)
def doll_body(b):
 stand(b,0,.023,1.393,.617,'Sea')
 b.block((0,.272,.453),(1.126,.065,.739),'Wheat')
 b.block((0,.047,.434),(1.141,.451,.051),'Teak')
 for j in (-1,0,1):b.block((j*.548,.041,.447),(.037,.476,.759),'Cream')
 b.dowel((0,.034,1.169),.046,.635,'Brick',Y)
 for s in SIDES:
  with b.local((s*.313,.034,.984),roll=s*32):
   b.block(Z,(.785,.626+.003*s,.081),'Brick')
  b.block((s*.241,.104,.158),(.294,.172,.14),'Berry'if s>0 else 'Teal')
  b.block((s*.241,.104,.238),(.254,.168,.039),'Cream')
  b.rod2((s*.245,.148,.451),(s*.245,.148,.681),.021,'Honey')
  b.oval((s*.245,.148,.714),(.088,.067,.086),'Glow')
  with b.moving('Hinge'+str(s),(s*.568,-.226,.449),rot=lambda t,s=s:82*s*pulse(t),axis=UP):
   b.block((s*.293,-.226,.449),(.549,.044,.713),'Sand')
   for h in [.269,.604]:faceboard(b,s*.306,-.254,h,.316,.249,'Lagoon','Cream')
   b.disc((s*.104,-.264,.429),.026,.063,'Gold')
def egg(b):
 stand(b,-.092,.003,.911,.543,'Teak')
 for j in range(3):b.loop((-.091,0,.118+.041*j),.291-.025*j,.037,'Honey',UP)
 b.dowel((-.091,0,.135),.281,.103,'Teak')
 b.lathe((-.091,0,.113),[(0,.163),(.056,.227),(.246,.267),(.301,.26),(.302,.229),(.041,.142)],'Mist')
 with b.moving('Shell',(-.091,.219,.418),lambda t:-91*pulse(t,.026,.267,.735,.94),X):
  b.lathe((-.091,0,.414),[(0,.258),(.077,.238),(.207,.166),(.279,.068),(.286,.024)],'Cloud')
  for j in range(6):b.peb(circlepoint(-.091,0,.224,j*TAU/6,.507),(.033,.034,.045),'SeaGlass')
 with b.moving('Chick',(-.091,-.036,.268),rot=lambda t:26*beat(t,3)*pulse(t,.29,.373,.603,.679),axis=UP,move=lambda t:(0,0,.245*pulse(t,.209,.379,.572,.726))):

  b.oval((-.091,-.036,.272),(.154,.145,.151),'Amber')
  b.rod2((-.091,-.14,.245),(-.091,-.238,.222),.047,'Vermilion',.004)
  for s in SIDES:b.peb((-.091+s*.063,-.161,.298),.023,'Coffee')
 with b.moving('Neck',(-.091,-.036,.138),size=lambda t:(1,1,1+2.45*pulse(t,.209,.379,.572,.726))):
  b.dowel((-.091,-.036,.188),.095,.106,'Amber')
 sprig(b,(.541,.014,0),.799,'Poppy')
def horse(b):
 # Curved rockers roll on a common virtual cylinder. Centre translation is radius x angle.
 R=.935;am=.188
 with b.moving('Rockers',(0,0,R+.0191),lambda t:am*beat(t,2)/DEG,Y,move=lambda t:(R*am*beat(t,2),0,0)):
  for s in SIDES:
   b.arc((0,s*.141,R+.0191),X,UP,R,R,.023,'Brick',232,308,b.lod(32,22,16))
   for t in SIDES:b.rod2((t*.285,s*.141,.061),(t*.189,s*.079,.416),.041,'Teak2')
  b.oval( (0,0,.411),(.331,.139,.136),'Wheat')
  b.rod2((.203,0,.44),(.268,0,.732),.107,'Honey',.086)
  b.oval((.349,0,.766),(.173,.1,.096),'Honey')
  b.peb((.331,-.094,.782),.023,'Coffee')
  b.block((0,0,.549),(.284,.302,.072),'Sea',.017)
  b.bend([(-.258,0,.427),(-.403,.003,.383),(-.487,.009,.256),(-.544,-.012,.236)],[.077,.049,.035,.011],'Chestnut')
  for j in range(4):b.peb((.083+.035*j,0,.544+j*.066),(.071,.078,.051),'Old')
  for s in SIDES:b.leaf((.262,s*.043,.788),(.222,s*.057,.945),.038,'Honey')

def solar(b):
 stand(b,-.126,0,.924,.482,'Indigo')
 b.lathe((-.126,0,.086),[(0,.203),(.073,.151),(.113,.041),(.523,.032)],'Brass')
 b.oval((-.126,0,.696),.154,'Glow')
 for j in range(2):
  r=.31+j*.243;z=.372+j*.102
  with b.moving('Orbit'+str(j),(-.126,0,z),lambda t,j=j:(720-360*j)*t+67*j,UP):
   b.rod2((-.126,0,z),(-.126+r,0,z),.014,'Gold')
   b.rod2((-.126+r,0,z),(-.126+r,0,.65+j*.238),.012,'Gold')
   c=(-.126+r,0,.65+j*.238)
   b.oval(c,.084+j*.026,'Sea'if j==0 else 'Clay')
   if j:
    with b.local(c,roll=29):
     b.loop(Z,.153,.019,'Milk',UP)
     b.dowel(Z,.009,.302,'Gold',X)
 bookrow(b,(.61,-.051,0),3,.421)
def top(b):
 b.lathe((0,0,0),[(0,.344),(.066,.437),(.144,.454),(.16,.416),(.11,.361),(.096,.294)],'Lagoon')
 with b.moving('Precession',(0,0,.096),lambda t:360*t,UP):
  with b.local((0,0,.096),roll=15):
   with b.moving('Spin',Z,lambda t:1440*t,UP,par='Precession'):
    b.lathe(Z,[(0,.011),(.086,.036),(.171,.139),(.264,.279),(.305,.316),(.348,.299),(.388,.237),(.421,.099),(.584,.045),(.59,.039)],['Brass','Amber','Brick','Cream','Red','Sea','Amber','Teak','Teak'],n=20)
    for j in range(7):b.peb(circlepoint(0,0,.219,TAU*j/7,.394),.027,'Milk')
 spool(b,(.665,.109,.152),1,'Indigo')
def zeppelin(b):
 stand(b,0,.04,1.366,.466,'Rim')
 b.block((0,.207,.689),(.092,.079,1.266),'Teak2')
 b.block((0,.045,1.316),(1.041,.389,.071),'Old',.028)
 for s in SIDES:
  x=s*.296
  with b.moving('Tether'+str(s),(x,-.069,1.29),size=lambda t:(1,1,1.+.697*cycle(t))):
   b.rod2((x,-.069,1.291),(x,-.069,1.048),.007,'Thread')
 with b.moving('Airship',(0,-.069,.841),move=lambda t:(0,0,-.169*cycle(t))):
  b.oval((0,-.069,.849),(.556,.209,.257),'Wheat')
  for j in [-1,1]:
   with b.local((j*.271,-.069,.85),s=(1,.822,1)):
    b.loop(Z,.227,.016,'Vermilion',X,n=22)
   b.rod2((j*.143,-.067,.612),(j*.131,-.064,.472),.014,'Old')
  b.block((0,-.069,.444),(.375,.199,.144),'Brick',.025)
  for i in range(-1,2):b.disc((i*.099,-.167,.451),.035,.018,'Milk')
  b.block((-.414,-.055,.863),(.149,.057,.494),'Rose',.014)
  b.dowel((-.559,-.069,.838),.03,.139,'Steel',X)
 with b.moving('Propeller',(-.609,-.069,.838),lambda t:-1440*t,X,par='Airship'):
  b.oval((-.609,-.069,.838),(.026,.042,.159),'Teal')
def jack(b):
 stand(b,0,.051,.678,.492,'Sea',.046)
 for s in SIDES:
  b.block((s*.318,.05,.222),(.046,.448,.374),'Sea')
  b.block((0,.051+s*.223,.224),(.675,.047,.372),'Sea')
 b.dowel((0,.066,.052),.113,.036,'Old')
 b.plate((0,-.198,.219),(.487,.021,.284),'Amber')
 b.star((0,-.222,.22),.122,.018,'Wine')
 with b.moving('Latch',(0,.287,.413),lambda t:-99*pulse(t,.046,.169,.712,.971),X):
  b.block((0,.048,.443),(.703,.527,.068),'Old',.012)
 def up(t):return pulse(t,.191,.287,.631,.749)+.171*peak(t,.32,.072)-.062*peak(t,.43,.093)
 with b.moving('Spring',(0,.066,.056),size=lambda t:(1.,1.,.183+1.872*up(t))):
  b.bend([circlepoint(0,.066,.076,j*TAU*.08,.056+.34*j/50)for j in range(51)],.014,'Gold',6)
 with b.moving('Surprise',(0,.066,.201),rot=lambda t:12*beat(t,4)*up(t),move=lambda t:(0,0,.637*up(t))):
  pet_head(b,(0,.033,.205),'mouse','Mist',.71)
  b.dowel((0,.048,.106),.113,.057,'Red')
  b.cyl((0,.043,.334),.107,.104,'Amber',10,r2=.02)
  b.peb((0,.043,.378),.028,'Red')
 b.dowel((.404,.072,.279),.042,.154,'Brass',X)
 with b.moving('Handle',(.461,.072,.279),lambda t:360*smooth(t/.22),X):
  b.block((.457,.072,.368),(.026,.038,.222),'Gold')
  b.dowel((.536,.072,.463),.036,.171,'Glaze',X)
STORIES=[
 ('Rabbit on the wall','A silhouette rabbit leaps past a paper moon.',puppet),
 ('The last train','A wooden locomotive rolls along a bedroom railway.',engine),
 ('Double bubbles','Two toy ducks ride different ripples under the tap.',bath),
 ('The littlest house','Shutters swing clear of a furnished dollhouse.',dollhouse),
 ('First hatch','An egg cracks open for a very small chick.',egg),
 ('A rocking horse','A painted horse rocks along two curved runners.',horse),
 ('The little orrery','Two planets travel around a golden lamp.',solar),
 ('Sleepy top','A striped top spins on a tilted axis in a shallow bowl.',top),
 ('Across the nursery','A little airship climbs as its propeller turns.',zeppelin),
 ('Mouse on a spring','A wind-up toy pops up and settles again.',jack)]
