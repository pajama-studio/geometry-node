"""Ovens, kettles, warm crust and a hand-held tray."""
from houses import *
from residents import *
def bun(b,p,s=1,crust='Honey'):
 with b.local(p,s=s):
  b.lathe(Z,[(0,.066),(.012,.089),(.063,.103),(.094,.088),(.128,.045),(.132,.018)],crust)
  for j in (-1,0,1):
   with b.local((j*.036,0,.13-.004*abs(j)),roll=j*21,yaw=11):
    b.oval(Z,(.009,.037,.009),'Wheat',8,4)
def breadtray(b):
 for j in range(3):
  for k in (-1,1):bun(b,((j-1)*.204,k*.078,0),.746,'Honey'if j%2==0 else 'Cork')
def baker(b):
 lift=lambda t:-24*pulse(t,.143,.424,.71,.932)
 skin,sleeve=standing(b,'baker',lambda t:13-13*pulse(t,.073,.389,.646,.888)+5*peak(t,.52,.093))
 tray(b,skin,sleeve,lift,breadtray,'Old')
 board(b,(-.545,-.215,0),(.584,.311,.052))
 for i in (-1,1):bun(b,(-.55+i*.121,-.215,.052),.983)
 mug(b,(.644,-.168,0),'Wedge',1.46)
def board(b,p,d,m='Teak2'):
 with b.at(p):b.chamfer((0,0,d[2]*.5),d,m,.045)
def saucer(b,p,s=1,m='Porcelain'):
 with b.local(p,s=s):b.lathe(Z,[(0,.144),(.016,.155),(.052,.22),(.061,.219),(.027,.135)],m)
def hob(b,p,s=1):
 with b.local(p,s=s):
  b.chamfer((0,0,.07),(.654,.508,.14),'Sea',.038)
  b.disc((0,-.267,.071),.048,.032,'Gold')
  b.dowel((0,0,.152),.244,.034,'Charcoal')
  b.loop((0,0,.18),.193,.018,'GlowAmber',UP)
  for i in range(4):
   with b.at(rot=i*pi*.5):b.block((0,.183,.176),(.025,.184,.038),'Iron',.004)
def simmer(b):
 hob(b,(-.155,.015,0),1.16)
 with b.local((-.155,.015,.226)):
  b.lathe(Z,[(0,.208),(.03,.247),(.125,.299),(.36,.302),(.372,.327),(.398,.329),(.398,.281),(.045,.219)],'Red')
  b.dowel((0,0,.331),.278,.017,'Ochre')
  for s in SIDES:b.arc((s*.284,0,.295),scale(X,s),Y,.132,.091,.021,'Gold',-92,92)
  with b.moving('Lid',(.313,0,.397),lambda t:19*peak(t,.357,.11)+10*peak(t,.69,.115)+2.8*cycle(t,7)):
   b.lathe(Z,[(.397,.326),(.413,.338),(.445,.263),(.479,.129),(.481,.055)],'Brick')
   b.dowel((0,0,.503),.033,.065,'Brass')
   b.oval((0,0,.545),(.087,.074,.038),'Coffee')
 bottle(b,(.564,.172,0),'Sea',1.38);mug(b,(.624,-.202,0),'Cream',1.063)
def toaster(b):
 x=-.139
 board(b,(x,-.03,0),(.849,.512,.073),'Old')
 b.chamfer((x,-.015,.247),(.774,.423,.364),'Lagoon',.08,.03)
 b.chamfer((x,-.015,.432),(.753,.405,.037),'Nickel',.084)
 for y in (-.108,.074):b.chamfer((x,y,.453),(.567,.089,.011),'Charcoal',.028)
 for j,y in enumerate([-.109,.072]):
  f=lambda t,j=j:.205*pulse(t,.26+.044*j,.333+.044*j,.698,.898)+.047*peak(t,.353+.044*j,.077)
  with b.moving('Toast'+str(j),(x,y,.423),lambda t,j=j:(-1 if j else 1)*6*peak(t,.353+.044*j,.077),Y,move=lambda t,f=f:(0,0,f(t))):
   b.plate((x,y,.318),(.424,.067,.391),'Toffee',.072)
   b.plate((x,y-.032,.321),(.385,.012,.349),'Wheat',.065)
   if b.detail:
    for k in range(3):b.disc((x+.087*(k-1),y-.039,.418-.023*(k%2)),.016,.007,'Honey')
 b.disc((x,-.23,.247),.077,.06,'Brass')
 b.block((x,-.265,.272),(.015,.019,.066),'Cream')
 with b.moving('Catch',(.285,0,.22),move=lambda t:(0,0,.156*pulse(t,.26,.341,.71,.891))):
  b.rod2((.222,0,.18),(.34,0,.18),.015,'Nickel')
  b.dowel((.346,0,.18),.045,.091,'Toffee',X)
 berryjar(b,(.624,-.031,0),1)
def berryjar(b,p,s=1):
 with b.local(p,s=s):
  b.lathe(Z,[(0,.115),(.026,.132),(.245,.13),(.276,.115),(.311,.103)],'Wine')
  b.dowel((0,0,.319),.121,.046,'Cream',bevel=.006)
  b.plate((0,-.127,.156),(.152,.021,.12),'Milk',.011)
  b.peb((0,-.142,.145),(.037,.014,.033),'Poppy')
  b.leaf((.002,-.141,.168),(.043,-.145,.205),.017,'Leaf')
def mixer(b):
 # Hand crank egg beater with a captive bowl.
 x=-.083
 b.chamfer((x,.018,.048),(.885,.584,.096),'Berry',.106)
 b.block((x+.282,.097,.429),(.169,.242,.696),'Berry',.047)
 b.chamfer((x,.046,.789),(.739,.349,.174),'Rose',.144,.042)
 b.plate((x,-.133,.803),(.61,.026,.036),'Gold',.019)
 x-=.128
 b.lathe((x,0,.096),[(0,.116),(.038,.158),(.19,.274),(.303,.285),(.321,.259),(.07,.123)],'Cream')
 b.dowel((x,0,.346),.241,.028,'Wheat')
 with b.moving('Whisk',(x,0,.704),lambda t:1080*t,UP):
  b.dowel((x,0,.616),.024,.186,'Steel')
  b.dowel((x,0,.675),.054,.074,'Brass')
  for j in range(3):
   with b.at((x,0,.411),rot=j*pi/3):b.arc(Z,X,UP,.123,.151,.011,'Steel',0,360-7,15)
 for j in range(3):b.oval((.456+.137*j,-.125+.015*j,.07),(.063,.061,.07),'Linen')
 bottle(b,(.611,.146,0),'Oyster',1.37)
def press(b):
 with b.local((-.203,-.112,0),yaw=-65):press_body(b)
 saucer(b,(.496,.035,0),1.08)
 for j in range(3):
  x,y=circlepoint(.496,.035,.115,j*TAU/3)[:2];b.oval((x,y,.127),.098,'Tangerine')
def press_body(b):
 # Spring-operated orange squeezer. Linkage itself turns on the back pin.
 x=0
 board(b,(x,.064,0),(.75,.667,.083),'Sea')
 b.rod2((x,.274,.071),(x,.274,.981),.056,'Teal')
 b.dowel((x,.274,.708),.068,.218,'Gold',X)
 b.lathe((x,-.07,.083),[(0,.086),(.052,.118),(.241,.157),(.254,.161),(.255,.145),(.03,.076)],'Mist')
 b.dowel((x,-.07,.297),.146,.019,'Amber')
 b.rod2((x,.274,.372),(x,-.06,.372),.025,'Brass')
 b.lathe((x,-.067,.333),[(0,.126),(.092,.197),(.118,.195),(.069,.069)],'Ivory')
 b.oval((x,-.067,.474),(.107,.105,.075),'Tangerine')
 with b.moving('Lever',(x,.274,.706),lambda t:-39+39*pulse(t,.117,.359,.618,.881),X):
  b.rod2((x,.274,.706),(x,-.362,.706),.037,'Brass')
  b.dowel((x,-.322,.706),.045,.141,'Old',Y)
  b.dowel((x,-.067,.629),.032,.12,'Steel')
  b.dowel((x,-.067,.568),.117,.045,'Nickel')

def teapot(b):
 # Infuser dips, then clears the cup with a held drip.
 x=-.271
 b.chamfer((x,.047,.046),(.694,.53,.092),'Teak',.049)
 b.rod2((x,.187,.064),(x,.187,1.015),.027,'Brass')
 b.dowel((x,.187,.971),.076,.097,'Old',Y)
 b.rod2((x,.185,.97),(x,-.054,.97),.019,'Brass')
 b.dowel((x,-.054,.918),.026,.219,'Brass')
 mug(b,(x,-.053,.092),'Lagoon',2.35,-1)
 with b.moving('Strainer',(x,-.053,.925),move=lambda t:(0,0,-.309*cycle(t,2))):
  b.rod2((x,-.053,1.275),(x,-.053,.717),.012,'Gold')
  b.disc((x,-.053,.998),.039,.04,'Tea')
  b.oval((x,-.053,.686),(.079,.079,.093),'Nickel')
  b.loop((x,-.053,.682),.081,.009,'Gold',UP)
 with b.local((.406,.075,0)):
  b.lathe(Z,[(0,.132),(.045,.179),(.138,.203),(.254,.142),(.28,.119)],'Glaze')
  b.arc((.13,0,.145),X,UP,.159,.11,.026,'Glaze',-88,89)
  b.bend([(-.12,0,.098),(-.218,0,.148),(-.28,0,.276),(-.337,0,.304)],[.068,.05,.035,.048],'Glaze')
  b.oval((0,0,.274),(.142,.142,.047),'Brick')
  b.peb((0,0,.346),.037,'Gold')
def grinder(b):
 b.chamfer((-.17,-.008,.192),(.566,.481,.384),'Teak',.051,.017)
 b.plate((-.17,-.257,.172),(.482,.037,.226),'Old',.033)
 with b.moving('Drawer',(-.17,-.242,.171),move=lambda t:(0,-.149*pulse(t,.632,.775,.851,.979),0)):
  b.block((-.17,-.174,.171),(.411,.302,.149),'Teak2',.01)
  b.disc((-.17,-.337,.17),.038,.053,'Gold')
 b.lathe((-.17,0,.378),[(0,.213),(.044,.201),(.082,.139),(.197,.248),(.221,.238),(.10,.094)],'Brass')
 b.dowel((-.17,0,.553),.185,.013,'Coffee')
 with b.moving('Crank',(-.17,0,.654),lambda t:720*smooth(t/.625),UP):
  b.dowel((-.17,0,.638),.022,.163,'Brass')
  b.rod2((-.17,0,.704),(.133,0,.704),.018,'Iron')
  b.dowel((.133,0,.768),.031,.161,'Old')
 mug(b,(.427,-.147,0),'Oyster',1.47)
 bottle(b,(.596,.213,0),'Foam',1.267)
def icing(b):
 b.dowel((0,0,.034),.391,.068,'Lagoon',n=24)
 b.lathe((0,0,.062),[(0,.193),(.128,.099),(.224,.083),(.243,.107)],'Milk')
 with b.moving('Cake',(0,0,.311),lambda t:360*t,UP):
  b.dowel((0,0,.332),.459,.057,'Cream',bevel=.014,n=32)
  b.lathe((0,0,.357),[(0,.339),(.046,.354),(.126,.354),(.144,.366),(.177,.366),(.202,.352),(.298,.352),(.326,.359),(.337,.329)],['Honey','Honey','Cream','Cream','Milk','Tea','Milk','Milk'],n=24)
  for j in range(7):
   p=circlepoint(0,0,.279,TAU*j/7,.699)
   b.oval(p,(.056,.056,.052),'Peony')
   b.peb(plus(p,(0,0,.063)),.039,'Poppy')
  b.dowel((0,0,.766),.021,.179,'Teal')
  b.oval((0,0,.89),(.022,.019,.053),'Glow')
 sprig(b,(-.665,.113,0),.69,'Rose')
def ice(b):
 x=.105
 board(b,(x,.017,0),(.708,.482,.07),'Lagoon')
 for s in SIDES:b.dowel((x+s*.271,.041,.482),.027,.887,'Brass')
 b.block((x,.041,.813),(.617,.15,.107),'Sea',.029)
 b.dowel((x,.037,.554),.18,.065,'Steel')
 b.dowel((x,.037,.646),.149,.164,'Foam')
 with b.moving('ShavingWheel',(x,.035,.881),lambda t:-720*t,UP):
  b.dowel((x,.032,.848),.022,.285,'Steel')
  b.loop((x,.035,.944),.225,.019,'Vermilion',UP)
  for i in range(3):b.rod2((x,.035,.944),circlepoint(x,.035,.225,i*TAU/3,.944),.014-.0008*i,'Vermilion')
  b.dowel((x+.225,.035,1.005),.025,.132,'Old')
 b.lathe((x,.037,.07),[(0,.097),(.123,.163),(.148,.166),(.149,.142),(.035,.081)],'Petal')
 b.oval((x,.037,.213),(.144,.142,.069),'Oyster')
 for i in range(3):
  with b.moving('Flake'+str(i),(x,0,.496),move=lambda t,i=i:(i*.043-.046,0,-.229*cycle(t,3,i/3)),size=lambda t,i=i:.18+.82*max(0,beat(t,3,i/3))):
   b.peb((x,0,.496),(.017,.014,.029),'Mist')
 bottle(b,(-.476,.12,0),'Berry',1.27)
def turner(b):
 x=-.115
 b.chamfer((x,.038,.059),(1.181,.593,.118),'Harbour',.056)
 for s in SIDES:
  b.block((x+s*.496,.076,.379),(.077,.083,.564),'Coal',.012)
  b.disc((x+s*.496,.076,.56),.073,.095,'Steel',X)
 for i in range(4):b.dowel((x-.275+.186*i,.049,.151),.078,.075,'GlowAmber',n=9)
 with b.moving('Spit',(x,.076,.565),lambda t:720*t,X):
  b.dowel((x,.076,.565),.018,1.217,'Nickel',X)
  for j in range(-2,3):
   with b.local((x+j*.149,.076,.565),tip=j*31):
    b.block(Z,(.123,.241,.211),pick(['Poppy','Amber','Leaf','Honey','Red'],j+2),.038)
  b.rod2((x-.584,.078,.565),(x-.584,.078,.743),.018,'Steel')
  b.dowel((x-.633,.076,.741),.028,.136,'Old',X)
 bottle(b,(.682,-.035,0),'Berry',1.18)
STORIES=[
 ('First tray','The baker brings six fresh rolls up to eye level.',baker),
 ('A rolling boil','The enamel lid ticks against the rim twice.',simmer),
 ('Two slices','One slice pops out a little later than the other.',toaster),
 ('Whipping cream','The whisk turns inside its bowl.',mixer),
 ('Morning press','A lever descends over half an orange.',press),
 ('Three minute tea','A brass infuser dips gently into a mug.',teapot),
 ('One more cup','The crank grinds beans, then the coffee drawer opens.',grinder),
 ('Birthday turntable','A little cake revolves on its porcelain stand.',icing),
 ('Summer ice','A wheel turns above a bowl of shaved ice.',ice),
 ('Supper skewers','Peppers and onions turn over a row of embers.',turner)]
