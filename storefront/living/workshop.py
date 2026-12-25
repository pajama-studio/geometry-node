"""Workshop lights and small moving instruments."""
from pantry import *
def stand(b,x,y,w,d,col='Teak',h=.088):
 b.chamfer((x,y,h*.5),(w,d,h),col,.052,.011)
def jar(b,x,y,col='Sea',s=1):
 with b.local((x,y,0),s=s):
  b.lathe(Z,[(0,.098),(.013,.116),(.206,.112),(.228,.117),(.228,.1),(.016,.099)],col)
  for i in range(4):
   tilt=-.104+i*.067
   b.rod2((tilt*.25,(i-1.5)*.022,.009),(tilt,(i-1.5)*.019,.367+i%3*.045),.0115,pick(['Red','Wedge','Teak2','Gold'],i))
def gear(b,p,r,m='Gold',axis=Y,n=12,inner=.65):
 with b.at(p,axes=side_frame(axis)):
  b.tube(Z,r*inner,r*.87,r*.204,m,n*2)
  for j in range(n):
   with b.at(rot=j*TAU/n):
    b.block((r*.924,0,0),(r*.166,r*2.61/n,r*.158),m,r*.022)
  b.dowel(Z,r*.182,r*.225,m,UP,n=12)
  for j in range(4):
   with b.at(rot=j*pi*.5):b.block((0,r*.424,0),(r*.128,r*.552,r*.119),m,.002)
def watches(b):
 # A new watch is being timed under a lens, the second hand springs through a test sweep.
 with b.at(layer='Grip'):
  for j in [-1,1]:
   x=j*.154
   b.dowel((x,0,.017),.095,.034,'Gold',UP)
   b.loop((x,.106,.03),.034,.009,'Brass',UP)
   with b.at((x,0,.044),tilt=-pi*.5):clockface(b,Z,.084,'Brass')
def watch(b):
 lift=lambda t:-13*pulse(t,.173,.457,.538,.813)
 skin,sleeve=standing(b,'watch',lambda t:10+9*beat(t)*pulse(t))
 tray(b,skin,sleeve,lift,watches,'Teak2')
 x=-.637
 stand(b,x,-.059,.545,.339)
 b.plate((x,.004,.407),(.313,.112,.682),'Teak',.106)
 clockface(b,(x,-.085,.579),.194,'Gold')
 with b.moving('Sweep',(x,-.141,.579),lambda t:360*t,Y):
  b.block((x,-.151,.637),(.011,.018,.158),'Poppy')
  b.disc((x,-.147,.579),.015,.032,'Brass')
 with b.moving('Bob',(x,-.062,.381),lambda t:18*beat(t,4)):
  b.rod2((x,-.063,.397),(x,-.063,.184),.009,'Brass')
  b.disc((x,-.068,.183),.054,.043,'Gold')
 jar(b,.662,-.117,'Lagoon')
def letters(b):
 stand(b,-.031,0,.997,.638,'Harbour',.12)
 b.block((-.026,.117,.231),(.908,.299,.227),'Sea',.029)
 with b.local((-.029,-.127,.172),tip=19):
  b.block(Z,(.897,.336,.113),'Rim',.012)
  for j in range(3):
   for i in range(9):
    if j==0 and i in [1,5]:continue
    b.dowel(((i-4)*.09,(j-1)*.096,.083),.032,.06,'Cream',n=9)
 for i in [1,5]:
  with b.moving('Key'+str(i),((i-4)*.09-.029,-.243,.22),move=lambda t,i=i:(0,0,-.031*peak(t,.25 if i==1 else .503,.092))):
   b.dowel(((i-4)*.09-.029,-.243,.22),.034,.056,'Amber',n=9)
 with b.moving('Carriage',(0,.112,.4),move=lambda t:(.207*(peak(t,.25,.244)*.16-pulse(t,.074,.301,.752,.878))-.108*pulse(t,.361,.538,.672,.848),0,0)):
  b.dowel((.082,.107,.41),.088,.94,'Coal',X)
  for x in [-.426,.595]:b.dowel((x,.107,.41),.061,.123,'Gold',X)
  with b.at((.064,.14,.682),tilt=-.15):
   b.block(Z,(.615,.025,.521),'Milk',.011)
   for j in range(4):
    w=.451-(j%3)*.054
    b.block((-.203+w*.5,-.014,.149-j*.073),(w,.014,.014),'Old')
 mug(b,(.739,.063,0),'Berry',1.175)
def needle(b):
 x=-.279
 stand(b,0,0,1.176,.536,'Chestnut',.091)
 b.block((.281,.054,.431),(.203,.241,.708),'Ink',.049)
 b.chamfer((-.035,.044,.769),(.849,.279,.176),'Ink',.109,.033)
 b.plate((-.055,-.094,.773),(.647,.028,.044),'Gold')
 b.dowel((x,.011,.622),.096,.282,'Rim',bevel=.009)
 b.dowel((.146,.025,.89),.026,.178,'Gold')
 b.dowel((.146,.025,.93),.075,.12,'Poppy')
 with b.moving('Wheel',(.422,.053,.716),lambda t:1440*t,X):
  gear(b,(.438,.053,.716),.179,'Gold',X)
 b.dowel((.409,.053,.716),.033,.103,'Brass',X)
 with b.moving('Needle',(x,0,.5),move=lambda t:(0,0,-.125*cycle(t,4))):
  b.dowel((x,0,.451),.025,.342,'Steel')
  b.dowel((x,0,.281),.011,.087,'Nickel')
 with b.moving('Patch',(x,0,.102),move=lambda t:(-.055*pulse(t),0,0)):
  b.block((-.219,-.052,.102),(.544,.338,.022),'Petal')
  for j in range(3):b.block((-.414+j*.158,-.052,.116),(.033,.334,.008),'Cream')
 jar(b,.791,.093,'Rose',.842)
def gram(b):
 x=-.108
 stand(b,x,.003,1.061,.631,'Old',.144)
 b.block((x,-.306,.074),(.846,.04,.066),'Teak2',.007)
 b.disc((x,-.329,.078),.03,.018,'Gold')
 b.dowel((-.212,-.053,.167),.277,.053,'Gold',n=32)
 with b.moving('Record',(-.212,-.053,.199),lambda t:720*t,UP):
  b.dowel((-.212,-.053,.199),.263,.022,'Charcoal',n=32)
  b.dowel((-.212,-.053,.215),.091,.019,'Poppy',n=18)
  b.peb((-.167,-.056,.224),.016,'Linen')
  if b.detail:b.loop((-.212,-.053,.212),.209,.004,'Steel',UP,n=36)
 b.dowel((-.212,-.053,.231),.017,.063,'Brass')
 b.bend([(.222,.178,.11),(.222,.178,.42),(.29,.158,.531),(.367,.09,.596),(.369,0,.647)],[.057,.05,.044,.051,.064],'Brass')
 with b.local((.374,.021,.65),yaw=20,tip=55):
  b.lathe(Z,[(-.027,.054),(.064,.097),(.16,.131),(.26,.187),(.353,.296),(.386,.345),(.407,.346),(.404,.317),(.27,.166),(.156,.11),(.038,.065)],['Brass','Brass','Gold','Brass','Gold','Gold','Fillet','Honey','Honey','Brass'],n=16,soft=False)
  b.loop((0,0,.396),.343,.014,'Gold',UP)
 with b.moving('Stylus',(.222,.178,.287),lambda t:17*pulse(t,.018,.148,.788,.948),UP):
  b.bend([(.222,.178,.287),(.123,.134,.286),(.014,.095,.251),(-.029,.026,.229)],.017,'Steel')
  b.disc((-.023,.024,.236),.029,.056,'Gold')
 bookrow(b,(-.864,.074,0),2,.49)
def potter(b):
 x=-.114
 stand(b,x,0,.713,.558,'Old',.071)
 b.dowel((x,0,.131),.079,.155,'Brass')
 with b.moving('ClayTurn',(x,0,.177),lambda t:360*t,UP):
  b.dowel((x,0,.204),.39,.071,'Teak2',bevel=.011,n=28)
  b.lathe((x,0,.2395),[(0,.149),(.054,.142),(.212,.246),(.319,.259),(.485,.123),(.587,.094),(.631,.147),(.65,.151),(.654,.122),(.592,.067),(.485,.092),(.313,.22),(.222,.21),(.063,.118)],['Clay','Clay','DuckEgg','Clay','Clay','Clay','Sea','Sea','Clay','Clay','Clay','Clay','Clay'],n=20)
  b.arc((x+.214,0,.417),X,UP,.149,.156,.033,'Clay',-92,128)
  if not b.far:
   for i in range(7):
    with b.at((x,0,.513),rot=TAU*i/7):b.disc((0,-.254,0),.024,.023,'Ivory',n=9)
 jar(b,.561,.094,'Lagoon',1.083)
 littlepot(b,(.62,-.213,0),'Rose',.843)
def truing(b):
 stand(b,-.106,.025,1.201,.492,'Sea')
 x=-.102;z=.57
 for s in SIDES:
  b.rod2((x+.09*s,s*.10,.078),(x,s*.123,z),.03,'Steel')
 b.disc((x,0,z),.033,.329,'Brass')
 with b.moving('Rim',(x,0,z),lambda t:720*(t+.3*beat(t)/TAU),Y):
  b.loop((x,0,z),.408,.043,'Ink',Y,n=b.lod(41,31,22))
  b.loop((x,0,z),.369,.022,'Nickel',Y,n=b.lod(40,30,20))
  b.disc((x,0,z),.069,.109,'Blue')
  for j in range(b.lod(20,14,10)):
   with b.local((x,0,z),roll=j*360/b.lod(20,14,10)):b.rod2((0,0,.048),(0,0,.356),.007,'Steel')
  b.plate((.112,-.017,.759),(.112,.046,.101),'Poppy',.014)
 jar(b,.641,-.038,'Amber',.864)
def mill(b):
 stand(b,0,0,1.146,.541,'Indigo')
 for s in SIDES:
  b.block((s*.493,.113,.429),(.107,.119,.717),'Teak',.011)
 b.block((0,.126,.794),(1.114,.159,.117),'Old',.008)
 b.block((0,.056,.284),(1.17,.315,.08),'Teak2',.007)
 for j in range(3):
  b.block((0,-.026,.351+j*.054),(.419,.098,.054),pick(['Linen','Rose','Mist'],j))
 with b.moving('Press',(0,-.013,.587),move=lambda t:(0,0,-.1555*pulse(t))):
  b.block((0,-.027,.682),(.769,.187,.081),'Wine')
  b.dowel((0,.056,.846),.048,.293,'Brass')
  b.block((0,.003,.98),(.296,.167,.073),'Teak')
 with b.moving('PrintWheel',(0,.056,.992),lambda t:360*pulse(t),UP,move=lambda t:(0,0,-.1555*pulse(t))):
  gear(b,(0,.056,1.05),.205,'Brass',UP,10)
  b.dowel((0,.056,1.023),.027,.103,'Gold')
 bookrow(b,(-.912,-.106,0),3,.424,4)
def scope(b):
 x=-.127;z=.648
 for i in range(3):
  p=circlepoint(x,.053,.391,TAU*i/3+.515,.024)
  b.rod2(p,(x,.055,z),.027,'Teak')
  b.dowel(p,.041,.048,'Gold')
 b.disc((x,.021,z),.086,.199,'Brass')
 with b.moving('Scope',(x,-.085,z),lambda t:-16-21*cycle(t),Y):
  b.dowel((x,-.084,z),.079,.783,'Teal',X)
  b.dowel((x-.405,-.084,z),.061,.143,'Brass',X)
  b.dowel((x-.493,-.084,z),.047,.084,'Ink',X)
  for i in [-1,0,1]:b.dowel((x+i*.319,-.084,z),.097,.042,'Gold',X)
  b.dowel((x+.405,-.084,z),.124,.124,'Brass',X)
  b.dowel((x+.47,-.084,z),.101,.015,'Harbour',X)
  b.dowel((x+.479,-.084,z),.086,.009,'Mist',X)
 bookrow(b,(.489,-.186,0),4,.428,1)
def bellows(b):
 # A pair of hinged wings feed a hearth at the right.
 x=.091
 b.block((-.309,.027,.066),(.932,.421,.132),'Teak',.011)
 b.dowel((x,.016,.142),.041,.517,'Gold',Y)
 with b.moving('Bellows',(x,0,.138),lambda t:13+24*cycle(t,3)):
  b.block((-.311,.016,.166),(.861,.4,.055),'Teak2')
  b.dowel((-.718,.017,.211),.044,.46,'Gold',Y)
 for i in range(1,6):
  with b.moving('Folds'+str(i),(x,0,.138),lambda t,i=i:(13+24*cycle(t,3))*i/6):
   b.block((-.267,.02,.147),(.707,.364+.004*i,.072),'Wine'if i%2 else 'Leather',.016)
 # Side gussets fill a triangular wedge. Tilt is half the moving lid angle.
 with b.moving('Gusset',(x,.02,.138),lambda t:(13+24*cycle(t,3))*.5,Y,size=lambda t:(cos((13+24*cycle(t,3))*.5*DEG),1.,sin((13+24*cycle(t,3))*.5*DEG))):
  with b.at((x,.17,.138),tilt=pi/2):
   b.poly([(-.691,-.69),(-.011,-.009),(-.011,.009),(-.691,.69)],0,.313,'Wine')
 b.rod2((x,.03,.129),(.352,.036,.138),.039,'Brass')
 b.lathe((.498,.036,0),[(0,.151),(.043,.166),(.075,.13),(.264,.247),(.29,.235),(.144,.118)],'Iron')
 b.dowel((.498,.036,.189),.177,.032,'Coal')
 for i in range(5):
  p=circlepoint(.498,.036,.083,i*TAU/5,.193)
  with b.moving('Spark'+str(i),p,size=lambda t,i=i:(1.,1.,1.262-.521*cycle(t,3,i*.031))):
   b.leaf(p,plus(p,(.06*cos(i),0,.281+.091*(i%3))),.067,'GlowAmber' if i%2 else 'Firefly')
def cobbler(b):
 stand(b,-.175,.02,.681,.441,'Teak',.103)
 b.block((-.201,.027,.247),(.133,.125,.316),'Iron',.018)
 b.chamfer((-.257,-.044,.408),(.651,.254,.065),'Coffee',.069)
 b.chamfer((-.264,-.044,.481),(.632,.246,.107),'Leather',.087)
 b.oval((-.415,-.052,.515),(.147,.127,.069),'Chestnut')
 b.dowel((-.073,-.044,.635),.127,.275,'Leather',bevel=.018)
 for j in range(3):b.block((-.184,-.153,.571+.063*j),(.117,.024,.024),'Cream')
 b.rod2((-.201,.138,.085),(-.201,.134,.822),.031,'Steel')
 b.block((-.416,.131,.757),(.527,.078,.048),'Gold')
 with b.moving('Brush',(-.401,.13,.714),move=lambda t:(.113*beat(t,3),0,0)):
  b.block((-.401,.042,.714),(.198,.283,.057),'Teak2',.011)
  b.block((-.401,.02,.763),(.078,.294,.048),'Steel')
  for i in range(7):b.block((-.476+.025*i,-.026,.637),(.022,.159,.112),'Hemp')
 jar(b,.459,-.125,'Teal')
STORIES=[
 ('The watch tester','A watchmaker steadies a pair of pocket watches as a test clock runs.',watch),
 ('Type and return','Two keystrokes move the writer’s carriage back and forth.'.replace('’',"'"),letters),
 ('One last seam','The needle follows the handwheel over pink cloth.',needle),
 ('Silent record','The stylus settles on a turning record. No audio is bundled.',gram),
 ('Throwing clay','A newly glazed jug turns on a kick wheel.',potter),
 ('Rim check','A reflector traces a circle on the truing stand.',truing),
 ('Book press','The handwheel lowers the platen over a stack of paper.',mill),
 ('The telescope','A brass scope searches a little higher.',scope),
 ('Bellows and coal','The fire brightens when the upper board descends.',bellows),
 ('A fresh shine','A guided brush polishes a little leather boot.',cobbler)]
