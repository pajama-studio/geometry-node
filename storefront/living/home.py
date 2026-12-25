"""The first floor • small animal stories."""
from houses import *
from mascots import *
def curious(b):
 sit(b,(-.36,-.04,0),s=1.22,reach=True)
 # Once the porcelain starts rocking, the rim of the foot stays planted.
 def action(t):return peak(t,.42,.118)+.64*peak(t,.715,.128)
 def strike(t):return pulse(t,.11,.30,.78,.955)
 with b.moving('Tap',(-.235,-.159,.37),lambda t:22*(1-strike(t))-9.8*action(t),axis=Y):
  b.rodcurve([(-.281,-.12,.407),(-.195,-.169,.356),(-.2,-.194,.122),(.064,-.204,.153)],(.084,.057),'Ginger',b.lod(11,7,5))
  b.oval((.071,-.202,.151),(.073,.075,.068),'Milk')
  if b.detail:
   for j in range(-1,2):b.peb((.097+j*.022,-.254,.144),(.018,.021,.021),'Milk')
 with b.moving('Balance',(.44,-.196,0),lambda t:10.68*action(t)+2.52*peak(t,.593,.058)):
  b.lathe((.329,-.196,0),[(0,.111),(.031,.126),(.145,.184),(.149,.191),(.168,.191),(.172,.187),(.257,.164),(.367,.072),(.428,.066),(.441,.086),(.469,.086),(.469,.058),(.396,.051)],['Lagoon']*3+['Milk','Milk']+['Lagoon']*4+['Gold','Lagoon','Lagoon'])
  for i in range(3):
   q=(.31+.147*(i-1),-.171+.023*i,.70+.109*(i%2))
   b.rod2((.329,-.196,.357),q,.009,'Ivy')
   b.leaf(lerpv((.329,-.196,.357),q,.55),plus(q,((1 if i else -1)*.12,0,-.045)),.038,'Sprout')
   blossom(b,q,.096,['Poppy','Peony','Amber'][i])
 bookrow(b,(.694,.054,0),3,.387,3)
def dogcatch(b):
 sit(b,(-.363,-.053,0),'dog','Toffee',1.17,active=None)
 with b.moving('MailFlap',(.384,-.018,.59),lambda t:-95*pulse(t,.026,.165,.734,.861),X):
  b.plate((.384,-.018,.475),(.49,.035,.244),'Gold',.03)
  b.plate((.384,-.039,.475),(.405,.02,.151),'Honey',.022)
 with b.moving('Note',(.38,.08,.4),move=lambda t:(0,-.252*pulse(t,.147,.325,.567,.692),0)):
  b.block((.384,.278,.37),(.394,.533,.026),'Milk',.004)
  b.block((.48,.085,.384),(.084,.08,.008),'Rose')
 for x in (.09,.685):b.block((x,.121,.337),(.073,.132,.674),'Harbour')
 b.block((.385,.112,.635),(.597,.138,.064),'Indigo')
 b.block((.385,.12,.315),(.551,.205,.083),'Indigo')
 b.block((.385,.123,.514),(.564,.164,.208),'Indigo')
 b.disc((.385,-.018,.592),.021,.61,'Brass',X)
 for xx in (.096,.679):b.block((xx,.033,.598),(.041,.131,.061),'Brass')
 b.block((.384,.322,.276),(.457,.461,.162),'Harbour')
def rabbit(b):
 sit(b,(-.304,-.04,0),'rabbit','Oyster',1.03)
 littlepot(b,(.36,-.133,0),'Sea',1.6)
 with b.moving('Carrot',(.36,-.133,.322),lambda t:12*beat(t,3)*pulse(t),axis=Y,move=lambda t:(0,0,.17*pulse(t,.18,.35,.54,.78))):
  b.rod2((.36,-.133,.152),(.36,-.133,.484),.021,'Tangerine',.089)
  b.oval((.36,-.133,.484),(.093,.093,.037),'Tangerine')
  for i in range(-2,3):b.leaf((.36,-.133,.49),(.36+i*.081,-.122+.027*i,.768-.028*abs(i)),.052,'Ivy'if i%2 else 'Sprout')
 sprig(b,(.735,.126,0),.64)
def wheelpet(b):
 # Large open exercise wheel, rolling cage carried on a rear pier.
 x=-.164;y=-.019;z=.513;r=.422
 b.chamfer((x,.094,.043),(1.096,.479,.086),'Teak',.077)
 b.rod2((x,.178,.08),(x,.178,z),.063,'Rim')
 b.disc((x,.087,z),.053,.311,'Brass')
 with b.moving('Treadmill',(x,y,z),lambda t:-360*smooth(t),Y):
  b.mount((x,y,z),.395,.418,.232,'Honey',Y,n=b.lod(36,24,18))
  for s in SIDES:
   b.loop((x,y+.123*s,z),r,.021,'Sea',n=b.lod(32,22,16))
  for i in range(b.lod(24,16,10)):
   with b.local((x,y,z),roll=i*360/b.lod(24,16,10)):
    b.block((0,0,r),(.042,.242,.024),'LightGrain'if i%2==0 else 'Teak2',.003)
  for i in range(5):
   with b.local((x,y,z),roll=i*72):b.block((0,.127,.228),(.034,.029,.389),'Teal')
  b.disc((x,.129,z),.071,.046,'Amber')
 with b.moving('Runner',(x,y,z),lambda t:12*beat(t)*pulse(t),Y):
  with b.local((x,y,.098),s=.576):
   b.oval((-.089,.034,.206),(.279,.181,.172),'Honey')
   pet_head(b,(.102,-.057,.295),'hamster','Honey',.81,yaw=29)
   for j in range(2):
    with b.moving('Step'+str(j),(j*.294-.206,-.056,.11),lambda t,j=j:34*beat(t,6,.5*j),axis=Y,par='Runner'):
     b.oval((j*.294-.206,-.048,.062),(.084,.062,.059),'Cream')
 sprig(b,(.676,-.112,0),.92,'Amber')
def aquarium(b):
 b.block((0,.046,.058),(1.392,.665,.116),'Harbour',.03)
 for s in SIDES:
  for t in SIDES:b.block((s*.646,.046+t*.274,.484),(.054,.053,.764),'Brass',.007)
 b.block((0,.046,.86),(1.392,.667,.086),'Sea',.011)
 b.block((0,.312,.452),(1.295,.026,.701),'DuckEgg')
 with b.group('Water'):b.block((0,.044,.451),(1.282,.533,.661),'WaterTint')
 b.light('TankLight',(0,-.098,.726),.34,color=(1.,.872,.59),reach=1.05)
 b.block((0,.05,.144),(1.315,.562,.082),'Sand')
 for i in [-1,1]:
  for j in [-1,0,1]:
   b.leaf((i*.455,.211,.167),(i*.462+.106*j,.179,.46+.131*abs(j)),.046,'Ivy'if j==0 else 'Sprout')
   b.peb((i*.44+.124*j,.061,.202),(.082,.059,.049),'Limestone')
 with b.moving('Goldfish',(-.116,-.077,.457),rot=lambda t:20*beat(t,2),move=lambda t:(.25*beat(t),0,.073*beat(t,3))):
  fish(b,(-.116,-.077,.457),.82)
 with b.moving('Fry',(.077,.123,.57),rot=lambda t:13*beat(t,3),move=lambda t:(-.302*beat(t,1,.12),0,.083*beat(t,2,.17))):
  fish(b,(.077,.123,.57),.51,'Rose',flip=-1)
 for i in range(3):
  with b.moving('Pearl'+str(i),(.491,-.126,.227),move=lambda t,i=i:(.022*beat(t,3,i*.3),0,.49*cycle(t,1,i/3)),size=lambda t,i=i:.15+.85*abs(beat(t,1,i/3))):
   b.peb((.491,-.126,.227),.024,'Milk')
def songbird(b):
 x=-.135
 b.block((x,.025,.044),(1.052,.493,.088),'Oak',.023)
 for s in SIDES:
  b.rod2((x+s*.431,.109,.065),(x+s*.431,.109,.99),.033,'Teak')
 b.rod2((x-.495,.109,.989),(x+.495,.109,.989),.033,'Teak')
 with b.moving('Perch',(x,.109,.981),lambda t:17*beat(t,2),Y):
  for s in SIDES:
   b.rod2((x+s*.285,.109,.989),(x+s*.285,-.021,.313),.011,'Hemp')
   b.loop((x+s*.285,.108,.989),.043,.012,'Brass',X)
  b.rod2((x-.348,-.021,.31),(x+.348,-.021,.31),.03,'Teak2')
  with b.moving('Warbler',(x,-.022,.336),lambda t:11*beat(t,4)*pulse(t),UP,par='Perch'):
   bird(b,(x,-.022,.336),1.02,'Amber')
 sprig(b,(.604,-.093,0),.8,'Poppy')
def turtle(b):
 b.chamfer((0,.015,.039),(1.57,.746,.078),'Sea',.131)
 b.oval((-.128,.013,.197),(.432,.289,.107),'Sprout')
 b.oval((-.17,.03,.266),(.399,.287,.263),'Ivy')
 if not b.far:
  for i in [-1,0,1]:
   b.oval((-.168+i*.154,-.158,.39-.05*abs(i)),(.087,.04,.079),'Moss',n=7,l=4)
 for x in (-.361,.088):
  for y in [-.168,.18]:b.oval((x,y,.138),(.084,.104,.063),'Moss')
 with b.moving('Lookout',(.196,0,.254),lambda t:-18*pulse(t),Y,move=lambda t:(.205*pulse(t),0,0)):
  b.rod2((-.051,0,.22),(.23,0,.262),.058,'Leaf',.079)
  b.oval((.244,0,.261),(.136,.119,.121),'Sprout')
  button_eye(b,(.31,-.097,.302),.627)
  b.arc((.321,-.087,.244),X,UP,.029,.012,.005,'Coffee',181,359)
 b.rod2((.645,.105,.069),(.645,.105,.704),.012,'Ivy')
 blossom(b,(.645,.105,.669),.142,'Peony')
def mouse(b):
 # Cuckoo style mouse peeking from a half-open paper-wrapped parcel.
 b.block((0,.04,.185),(.94,.544,.37),'Vermilion',.018)
 for s in SIDES:
  b.block((s*.323,-.232,.185),(.055,.018,.364),'Wheat',.003)
  b.block((s*.439,.042,.429),(.054,.495,.163),'RedShade')
 b.block((0,.306,.418),(.884,.038,.184),'RedShade')
 b.block((0,-.21,.422),(.872,.042,.179),'RedShade')
 with b.moving('Lid',(0,.306,.508),lambda t:-72*pulse(t,.045,.267,.723,.93),X):
  b.block((0,.043,.552),(.989,.602,.091),'Brick',.014)
  for s in SIDES:b.block((s*.323,.043,.557),(.057,.609,.102),'Wheat',.004)
 with b.moving('Peek',(0,.041,.305),lambda t:33*beat(t,2)*pulse(t,.35,.43,.59,.7),UP,move=lambda t:(0,0,.348*pulse(t,.201,.375,.602,.765))):
  b.dowel((0,.04,.122),.122,.344,'Dust')
  pet_head(b,(0,.04,.313),'mouse','Dust',.69)
 sprig(b,(.729,.05,0),.789,pot='Wake')
def owl(b):
 b.chamfer((-.118,.058,.076),(.927,.504,.152),'Teak',.083)
 b.rod2((-.112,.086,.141),(-.22,.066,.492),.085,'Bark',.052)
 b.rod2((-.206,.076,.382),(.243,.078,.765),.046,'Bark',.023)
 for i in range(3):b.leaf((.231,.078,.756),(.174+.139*i,.067,.952-.016*i),.061,'Leaf')
 b.oval((-.216,.007,.495),(.217,.162,.231),'Cork')
 for s in SIDES:
  b.leaf((-.215+.19*s,-.04,.615),(-.215+.203*s,-.07,.321),.071,'Chocolate')
  b.peb((-.216+s*.075,-.018,.347),(.06,.072,.046),'Amber')
 with b.moving('Owl',(-.216,.018,.677),lambda t:71*pulse(t,.09,.283,.336,.493)-66*pulse(t,.497,.715,.775,.963),UP):
  pet_head(b,(-.216,.012,.797),'owl','Honey',1.056)
 bookrow(b,(.475,-.166,0),4,.353,2)
def kitten(b):
 # The kitten stays on the ledge. The bob traces the pendulum arc about the stand.
 sit(b,(-.268,-.065,0),'cat','Mist',1.05)
 b.chamfer((.594,.127,.038),(.406,.464,.076),'Oak',.051)
 b.rod2((.664,.216,.052),(.664,.216,1.028),.023,'Brass')
 b.bend([(.664,.216,1.018),(.664,.217,1.084),(.614,.198,1.118),(.38,-.192,1.118),(.38,-.199,1.087)],.024,'Brass')
 with b.moving('Pom',(.38,-.199,1.087),lambda t:22*beat(t,2)+7*beat(t),Y):
  b.rod2((.38,-.199,1.087),(.38,-.199,.532),.007,'Thread')
  b.oval((.38,-.199,.472),.101,'Poppy')
  b.loop((.38,-.199,.468),.101,.009,'Butter',UP)
  for j in [-1,0,1]:b.leaf((.38,-.199,.415),(.38+j*.07,-.216,.259),.028,'Amber')
STORIES=[
 ('Not the vase','A ginger paw tests a bottle of daisies twice.',curious),
 ('Special delivery','A dog waits at the slot as the envelope slides through.',dogcatch),
 ('The tug','A rabbit watches a carrot pull loose and bob back.',rabbit),
 ('Before bedtime','A hamster takes a last lap on its exercise wheel.',wheelpet),
 ('Goldfish hour','Two fish cross the tank as air pearls rise.',aquarium),
 ('Canary swing','A brass-hung perch swings with its little singer.',songbird),
 ('Slow supper','A tortoise stretches towards a flower.',turtle),
 ('Mouse in the mail','The parcel lid lifts, then a small face appears.',mouse),
 ('Who is up','An owl searches both ends of the street.',owl),
 ('Still awake','A kitten follows a red bob on its pendulum.',kitten)]
