"""The last ten lights, seen across the roofs."""
from shops import *
def dome(b):
 x=-.092
 stand(b,x,.071,1.17,.615,'Oak')
 b.lathe((x,.022,.086),[(0,.363),(.073,.371),(.089,.337),(.524,.337),(.54,.373),(.583,.373)],['Sea','Sea','Cream','Brass','Teal'],n=24)
 for j in range(8):
  with b.local((x,.022,.412),yaw=j*45):
   b.plate((0,-.335,0),(.099,.046,.226),'Teal',.045)
   b.plate((0,-.361,0),(.071,.029,.179),'Glow',.033)
 with b.moving('Dome',(x,.022,.669),lambda t:-93*beat(t)*pulse(t,.012,.221,.739,.984),UP):
  b.lathe((x,.022,.669),[(0,.361),(.076,.356),(.211,.296),(.298,.211),(.348,.121),(.362,.037)],'Lagoon',n=24)
  b.dowel((x,.022,.693),.368,.038,'Gold',UP,n=24)
  b.arc((x,.022,.669),Y,UP,.368,.368,.026,'Rim',3,177,17)
  v=unit((.337,-.729,.669))
  p=(x,.022,.674)
  b.rod2(plus(p,scale(v,.256)),plus(p,scale(v,.648)),.061,'Gold')
  b.dowel(plus(p,scale(v,.606)),.087,.122,'Brass',v)
  b.dowel(plus(p,scale(v,.671)),.065,.012,'Blue',v)
def comet(b):
 x=-.063
 stand(b,x,.035,1.204,.402,'Amber',.071)
 faceboard(b,x,.06,.615,1.149,1.124,'Night','Teal',.147)
 for i in range(13):
  u=x+.424*cos(i*2.4)*sqrt((i+1)/13);z=.61+.452*sin(i*2.4)*sqrt((i+1)/13)
  b.star((u,.028,z),.026+.009*(i%3),.014,'Cream')
 b.disc((x,.02,.624),.164,.041,'Wedge')
 b.disc((x,.006,.615),.096,.043,'Mist')
 with b.moving('Comet',(x,0,.615),lambda t:360*t):
  b.arc((x,-.024,.615),X,UP,.398,.398,.016,'Glow',18,115,14)
  b.arc((x,-.025,.615),X,UP,.366,.366,.009,'Milk',23,74,10)
  b.star((x+.375,-.027,.742),.123,.021,'Amber')
  b.rod2((x,-.024,.615),(x+.352,-.023,.742),.009,'Steel')
 sprig(b,(.723,-.147,0),.745,'Rose')
def mooncat(b):
 stand(b,0,0,.991,.45,'Sea')
 b.block((0,.116,.497),(.091,.076,.876),'Teak')
 b.disc((0,0,.621),.057,.299,'Gold')
 with b.moving('Cradle',(0,-.055,.621),lambda t:12*beat(t,2)):
  pts=[(.461*cos(u),-.068,.683+.454*sin(u)) for u in graded(157*DEG,366*DEG,24)]
  b.bend(pts,[.021+.119*sin(pi*j/24)for j in range(25)],'Amber',b.lod(12,9,6))
  b.rod2((0,-.059,.631),(0,-.066,.272),.029,'Brass')
  b.block((0,-.064,.349),(.612,.199,.072),'Teak2')
  b.oval((.048,-.061,.452),(.241,.118,.104),'Ginger')
  with b.local((-.157,-.102,.512),roll=-17):
   b.oval(Z,(.127,.114,.112),'Ginger')
   for s in SIDES:
    b.cyl((s*.074,0,.087),.041,.107,'Toffee',n=7,r2=.009)
    b.arc((s*.047,-.101,.002),X,UP,.021,.009,.005,'Coffee',185,355,5)
   b.peb((0,-.105,-.021),.014,'Coffee')
  b.bend([(.236,-.048,.434),(.304,-.109,.538),(.236,-.162,.553),(.119,-.183,.492),(.034,-.189,.466)],[.037,.034,.031,.028,.017],'Honey')
 b.star((0,-.164,.639),.073,.023,'Glow')
def cloud(b):
 x=-.039
 stand(b,x,0,.942,.44,'Harbour')
 b.dowel((x,.062,.509),.033,.979,'Gold')
 for i in range(3):
  p=(x+(i-1)*.264,0,1.084-.084*abs(i-1))
  b.oval(p,(.211,.141,.181+.071*(i%2)),'Mist' if not i%2 else 'Foam')
  with b.moving('Streamer'+str(i),p,lambda t,i=i:16*beat(t,2,.16*i)):
   pt=plus(p,(0,0,-.595+.075*(i%2)))
   b.rod2(p,pt,.009,'Brass')
   b.star(pt,.112,.034,'GlowAmber'if i!=2 else 'Glow')
def phase(b):
 stand(b,0,.022,1.142,.514,'Old',.132)
 b.plate((0,.109,.605),(1.046,.199,.996),'Harbour',.173)
 b.disc((0,-.033,.613),.439,.112,'Brass',n=32)
 b.disc((0,-.093,.614),.412,.042,'Night',n=30)
 b.disc((0,-.122,.616),.237,.034,'Glow',n=29)
 for i in range(8):
  with b.local((0,-.116,.613),roll=45*i):b.star((0,0,.341),.043,.016,'Gold')
 with b.moving('Eclipse',(0,-.148,.615),move=lambda t:(.196*beat(t),0,0)):
  b.disc((0,-.159,.615),.226,.052,'Night',n=28)
  b.rod2((0,-.146,.405),(0,-.143,.227),.009,'Blue')
  b.rod2((0,-.143,.227),(0,-.04,.208),.009,'Steel')
def balloon(b):
 x=-.176
 stand(b,x,.025,1.148,.433,'Teal')
 b.rod2((x,.185,.045),(x,.185,1.022),.013,'Brass')
 with b.moving('Lift',(x,.093,.289),move=lambda t:(0,0,.344*cycle(t))):
  b.rod2((x,.185,.612),(x,0,.612),.014,'Brass')
  for i in range(8):
   with b.local((x,0,.639),yaw=45*i):
    b.oval((0,.149,0),(.095,.131,.291),'Red' if i%2 else 'Cream')
  b.dowel((x,0,.368),.089,.096,'Old')
  for s in SIDES:b.rod2((x+s*.083,0,.369),(x+s*.092,0,.206),.009,'Brass')
  b.block((x,0,.18),(.229,.191,.127),'Teak2')
  b.block((x,0,.229),(.246,.209,.042),'Honey')
 for j in range(3):
  with b.at((-.496+j*.322,-.151,.086-.001*j),tilt=pi/2):
   b.poly([(-.225,0),(.226,0),(0,.305-.044*j)],-.024+j*.013,.041,pick(['Ink','Sea','Mist'],j))
 bookrow(b,(.587,-.09,0),3,.387)
def satellite(b):
 stand(b,-.029,0,.827,.45,'Indigo')
 b.dowel((-.029,.064,.468),.018,.869,'Brass')
 b.disc((-.029,-.016,.621),.034,.214,'Gold')
 with b.moving('Relay',(-.029,-.115,.639),lambda t:360*t):
  b.plate((-.029,-.119,.621),(.241,.212,.312),'Amber',.044)
  b.rod2((-.659,-.09,.624),(.601,-.09,.624),.023,'Gold')
  for s in SIDES:
   x=-.029+.365*s
   b.block((x,-.094,.622),(.389,.043,.271),'Wedge')
   for i in range(3):
    for j in range(2):
     b.block((x+.118*(i-1),-.124,.547+.137*j),(.107,.023,.111),'Indigo')
  b.disc((-.029,-.244,.624),.111,.071,'Nickel')
  b.rod2((-.029,-.26,.624),(-.03,-.332,.663),.018,'Steel')
  b.peb((-.03,-.33,.666),.024,'Red')
 jar(b,.718,.104,'Sea',1.023)
def camera_box(b):
 # Folding field camera, a captive carriage on two rails.
 x=-.084
 stand(b,x,0,1.014,.586,'Oak')
 b.block((x-.164,.152,.392),(.503,.276,.616),'Teak2')
 b.block((x-.167,.012,.422),(.417,.052,.349),'Old')
 b.block((x-.179,.141,.729),(.231,.144,.081),'Brass')
 for s in SIDES:b.block((x-.17+s*.18,-.114,.139),(.034,.531,.111),'Steel')
 with b.moving('Bellows',(x-.164,.012,.421),size=lambda t:(1,.495+.505*pulse(t),1)):
  for j in range(8):
   d=.355+.03*(j%2)
   b.block((x-.164,-.003-j*.031,.424),(d,.031,d),'Charcoal'if j%2 else 'Wine',.004)
 with b.moving('Lens',(x-.164,-.216,.423),move=lambda t:(0,.132*(1-pulse(t)),0)):
  b.plate((x-.164,-.245,.426),(.431,.067,.447),'Teak2',.024)
  b.disc((x-.164,-.294,.425),.158,.093,'Gold')
  b.disc((x-.164,-.352,.424),.114,.041,'Night')
  b.disc((x-.187,-.375,.447),.039,.009,'Mist')
  b.block((x-.164,-.247,.197),(.405,.067,.041),'Brass')
 # A stationary amber flash reflector and a small bulb.
 b.rod2((x+.019,.078,.521),(x+.224,.079,.702),.021,'Gold')
 b.disc((x+.223,.051,.708),.167,.047,'Nickel')
 b.peb((x+.223,.013,.715),.073,'Glow')
 bookrow(b,(.516,.021,0),4,.424)
def glowjar(b):
 x=-.099
 b.lathe((x,0,0),[(0,.244),(.043,.293),(.647,.292),(.746,.246),(.764,.232),(.781,.206),(.674,.263),(.041,.267)],'Glazing',n=22)
 b.dowel((x,0,.813),.251,.079,'Cork',bevel=.008,n=20)
 b.loop((x,0,.913),.073,.014,'Gold')
 b.dowel((x,0,.104),.266,.141,'Moss')
 for i in [-1,0,1]:b.leaf((x+.069*i,0,.114),(x+.167*i,.036,.382+.124*(i==0)),.049,'Leaf')
 for i in range(6):
  p=(x+.121*cos(TAU*i/6),.112*sin(TAU*i/6),.399+.087*(i%3))
  with b.moving('Glowworm'+str(i),p,move=lambda t,i=i:(.076*beat(t,2,i*.306),.078*beat(t,1,i*.327),.113*beat(t,2,i*.178)),size=lambda t,i=i:.739+.321*cycle(t,3,i*.154)):
   b.oval(p,.039,'Glow')
   b.peb(plus(p,(.022,0,.041)),.021,'Iron')
   for sg in SIDES:b.leaf(p,plus(p,(.047*sg,0,.066)),.017,'Butter')
 sprig(b,(.546,.021,0),1.059,'Peony')
def town(b):
 b.dowel((0,.031,.051),.382,.102,'Teak',UP,bevel=.008,n=30)
 with b.moving('District',(0,.035,.116),lambda t:360*smooth(t),UP):
  b.dowel((0,.035,.139),.431,.076,'Sea',UP,n=30)
  for j in range(6):
   with b.local((0,.035,.175),yaw=j*360/6,s=(.864,1,1)):
    hh=.231+.074*cos(j*4)
    b.block((0,-.276,hh/2),(.197,.183,hh),pick(['Cream','Wheat','Linen'],j))
    for s in SIDES:
     with b.local((s*.058,-.275,hh+.037),roll=36*s):b.block(Z,(.148,.229+.002*s,.036),pick(['Brick','Teal','Harbour'],j))
     b.plate((s*.047,-.368,hh*.534),(.042,.017,.064),'Glow',.007)
  b.dowel((0,.035,.533),.114,.713,'Wedge',n=8)
  b.dowel((0,.035,.894),.15,.051,'Milk',n=8)
  b.dowel((0,.035,.978),.1,.162,'Glow',n=8)
  b.cyl((0,.035,1.095),.158,.123,'Red',n=8,r2=.022)
  b.star((0,.035,1.213),.096,.023,'Amber')
 sprig(b,(-.641,.045,0),.699,'Rose')
 mug(b,(.682,-.034,0),'Cream',1.144)
STORIES=[
 ('Roof survey','The observatory dome sweeps across the neighbourhood.',dome),
 ('Comet trail','A gilded comet circles the night dial.',comet),
 ('A cat on the moon','A sleeping ginger cat rocks in a crescent cradle.',mooncat),
 ('Cloud mobile','Three stars swing on separate hangers.',cloud),
 ('Passing shadow','A dark disc travels over a golden moon.',phase),
 ('Balloon over the hills','A striped balloon rises above three cut-paper ridges.',balloon),
 ('Small satellite','Two blue panels orbit the radio mast.',satellite),
 ('First exposure','An accordion camera focuses on the street.',camera_box),
 ('Six fireflies','Six lights drift at different heights inside a jar.',glowjar),
 ('All the lights','A model of the neighbourhood turns one last time.',town)]
