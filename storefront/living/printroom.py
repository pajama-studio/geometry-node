"""Hand tools, paper displays and simple textile machines."""
from workshop import *
def spool(b,p,s=1,m='Wine',axis=UP):
 with b.at(p,axes=side_frame(axis)):
  with b.local(s=s):
   b.dowel(Z,.088,.293,'Teak2')
   for sg in SIDES:b.dowel((0,0,sg*.137),.131,.03,'LightGrain')
   b.wind((0,0,0),.103,.245,.021,m,m if b.lite else 'Pale',n=b.lod(16,9,7))
def loom(b):
 stand(b,0,0,1.301,.421)
 for s in SIDES:
  b.block((s*.553,.0,.537),(.086,.106,.928),'Teak2')
  b.dowel((0,0,.585+.366*s),.044,1.224,'Old',X)
  b.disc((s*.556,-.059,.949),.022,.016,'Gold')
 n=b.lod(25,15,9)
 for i in range(n):
  x=.867*(i/(n-1)-.5)
  b.rod2((x,.041*(1 if i%2 else -1),.211),(x,.041*(1 if i%2 else -1),.939),.005,'Linen',n=5)
 for i in range(5):b.block((0,-.053,.273+i*.06299),(.89,.039,.06299),pick(['Sea','Milk','Rose','Amber','Sea'],i),.003)
 with b.moving('Shuttle',(0,0,.638),move=lambda t:(.444*beat(t),0,.031*cycle(t,2))):
  b.oval((0,0,.642),(.188,.034,.048),'Teak')
  b.dowel((0,0,.642),.043,.098,'Vermilion',X)
 spool(b,(.815,-.272,.152),1,'Petal')
def treadle(b):
 # Rim and a moving connecting rod, with the lower pivot following the rocker.
 x=-.173;y=.042;z=.537
 stand(b,-.017,.024,1.331,.438)
 b.rod2((x,.17,.067),(x,.171,z),.039,'Old')
 b.disc((x,.066,z),.041,.301,'Gold')
 with b.moving('Flywheel',(x,y,z),lambda t:720*t):
  b.loop((x,y,z),.37,.03,'Teak',Y,n=b.lod(38,24,14))
  for j in range(10):
   with b.local((x,y,z),roll=j*36):b.rod2((0,0,.056),(0,0,.365),.016,'Honey')
  b.disc((x,y,z),.067,.107,'Teak')
  b.disc((x,y-.084,z+.097),.026,.215,'Brass')
 b.block((x,-.13,.208),(.08,.037,.257),'Rim')
 b.block((.448,0,.315),(.106,.101,.471),'Rim',.009)
 b.disc((.448,-.014,.5),.039,.382,'Gold')
 with b.moving('Yarn',(.448,-.051,.5),lambda t:-1440*t):
  spool(b,(.448,-.144,.5),.66,'Berry',Y)
  b.rod2((.444,-.251,.502),(.499,-.251,.548),.008,'Gold')
 # A pair of level runners guide the two-pin bar at the hand crank.
 with b.moving('Drive',(x,-.13,z+.097),rot=lambda t:math.degrees(math.asin(.097*beat(t,2)/.458)),move=lambda t:(.097*beat(t,2),0,.097*(cos(TAU*2*t)-1))):
  b.block((x,-.13,z-.132),(.047,.034,.49),'Chestnut',.007)
  b.disc((x,-.144,z+.097),.024,.046,'Gold')
  b.disc((x,-.141,z-.361),.026,.049,'Gold')
def chop(b):
 stand(b,-.049,.025,1.228,.613,'Old')
 x=-.165
 for s in SIDES:b.rod2((x+s*.279,.111,.087),(x+s*.279,.111,.946),.023,'Gold')
 b.block((x,.081,.862),(.673,.168,.123),'Brick')
 b.block((x,-.019,.191),(.554,.43,.206),'Milk',.01)
 for i in range(3):b.block((x,-.232,.156+i*.046),(.52,.014,.005),'Linen')
 with b.moving('Stamp',(x,.03,.619),move=lambda t:(0,0,-.231*pulse(t,.168,.29,.442,.642))):
  b.block((x,.022,.57),(.361,.321,.09),'Teak')
  b.dowel((x,.042,.807),.034,.418,'Brass')
  b.oval((x,.043,1.064),(.112,.105,.079),'Brick')
 with b.moving('Seal',(x,.023,.294),size=lambda t:(1,1,.074+.926*pulse(t,.32,.411,.8,.98))):
  b.dowel((x,.023,.302),.109,.021,'Wine',UP,n=12)
  b.dowel((x,.023,.317),.068,.016,'Brick',UP,n=12)
 berryjar(b,(.792,-.184,0),.789)
 jar(b,(.786),.142,'Amber',.87)
def popup(b):
 # Back cover rises off the pages. Mast, hills and waves all have separate hinge timings.
 stand(b,0,.01,1.169,.601,'Sea')
 b.block((0,0,.105),(1.074,.546,.053),'Milk',.006)
 b.dowel((0,.268,.164),.05,1.14,'Old',X)
 with b.moving('BackCover',(0,.264,.194),lambda t:-88*pulse(t,.04,.372,.768,.95),X):
  b.block((0,-.033,.211),(1.126,.631,.046),'Lagoon',.011)
  b.dowel((.329,.064,.184),.116,.02,'Wheat')
 for i in [0,1]:
  b.dowel((0,.088-.164*i,.137),.016,.922,'Gold',X)
  with b.moving('Wave'+str(i),(0,.09-.164*i,.138+.005*i),lambda t,i=i:-82*pulse(t,.221+i*.039,.434+i*.018,.66,.863-i*.02),X):
   b.block((0,.024-.164*i,.144+.004*i),(.91,.138,.012),pick(['Wedge','Mist'],i))
   for j in range(7):b.dowel(((j-3)*.129,-.028-.164*i,.147+.004*i),.057,.016,'Cloud'if i else 'SlateBlue')
 b.dowel((0,.178,.149),.023,.439,'Cream',X)
 with b.moving('PaperYacht',(0,.178,.156),lambda t:-87*pulse(t,.172,.417,.662,.844),X):
  b.poly([(-.265,.058),(.267,.058),(.188,.178),(-.175,.178)],.155,.011,'Brick')
  b.block((0,-.058,.163),(.028,.444,.019),'Honey')
  b.poly([(-.209,.049),(-.012,-.307),(-.012,.062)],.164,.016,'Cream')
  b.poly([(.011,.049),(.011,-.21),(.181,.063)],.164,.017,'Petal')
 bookrow(b,(-.918,.071,0),3,.619,3)
def crane(b):
 # A faceted folded crane held by the breast on a gilded stand.
 stand(b,0,0,.807,.527,'Indigo',.09)
 b.dowel((0,0,.311),.017,.479,'Gold')
 b.oval((-.017,0,.553),(.248,.129,.108),'Poppy',n=7,l=4)
 b.bend([(.138,0,.524),(.281,0,.782),(.386,0,.823),(.477,0,.74)],[.092,.046,.06,.005],'Rose',4)
 b.rod2((-.181,0,.528),(-.517,0,.791),.067,'Rose',.003,n=4)
 for s in SIDES:
  with b.moving('Fold'+str(s),(0,s*.09,.555),lambda t,s=s:s*(52+27*beat(t,2)),X):
   with b.local((0,s*.087,.55),yaw=0 if s==1 else 180):
    b.poly([(-.216,0),(.122,0),(-.132,.493)],-.011,.022,'Petal')
    b.rod2((-.03,0,.006),(-.132,.493,.001),.019,'Cream',.002,n=4)
 sprig(b,(.674,.178,0),.833,'Rose')
def hangingroll(b):
 stand(b,-.108,0,1.225,.311,'Rim')
 for s in SIDES:b.rod2((-.108+s*.541,0,.044),(-.108+s*.541,0,1.026),.028,'Teak')
 b.dowel((-.108,0,.967),.036,1.246,'Brass',X)
 with b.moving('Roll',(-.108,0,.968),lambda t:470*pulse(t),X):
  b.dowel((-.108,0,.968),.066,.874,'Linen',X)
  for j in SIDES:b.dowel((-.108+j*.449,0,.968),.082,.049,'Sea',X)
  b.dowel((.359,-.078,.969),.018,.032,'Gold',X)
 with b.moving('Cloth',(-.108,-.062,.966),size=lambda t:(1,1,.278+.722*pulse(t))):
  b.block((-.108,-.062,.583),(.847,.02,.766),'Oyster')
  b.disc((.095,-.074,.749),.106,.009,'Poppy')
  for j in range(2):
   with b.at((-.108,-.075-j*.009,.319+j*.011),tilt=pi/2):
    b.poly([(-.392,0),(.392,0),(-.19+.39*j,.462-.228*j)],0,.009,pick(['Lagoon','Ivy'],j))
  b.block((-.108,-.094,.28),(.843,.024,.152),'Wedge')
 with b.moving('Weight',(-.108,-.068,.207),move=lambda t:(0,0,.548*(1-pulse(t)))):
  b.dowel((-.108,-.066,.207),.032,.953,'Teak',X)
 spool(b,(.659,-.075,.152))
def compass(b):
 x=-.108
 stand(b,x,0,1.145,.456,'Teak')
 b.block((x,.136,.581),(1.087,.084,.986),'Old',.013)
 b.block((x,.092,.597),(.981,.018,.875),'Milk')
 for i in range(3):b.loop((x,.078,.615),.132+.102*i,.006,'Wedge',Y,n=32)
 b.disc((x,.042,.615),.033,.147,'Gold')
 with b.moving('Divider',(x,.013,.615),lambda t:360*smooth(t)):
  b.disc((x,.015,.615),.065,.038,'Brass')
  b.rod2((x,.015,.615),(x+.326,-.029,.614),.027,'Teak')
  b.rod2((x+.326,-.031,.614),(x+.336,.082,.614),.017,'Old',.009)
  b.rod2((x+.137,-.009,.615),(x+.137,-.13,.615),.023,'Gold')
 jar(b,.65,-.094,'Lagoon',1.137)
def easel(b):
 x=-.174
 for s in SIDES:
  b.rod2((x+.391*s,-.119,.008),(x+.114*s,.126,1.077),.029,'Honey')
 b.rod2((x,.341,.006),(x,.116,1.031),.033,'Teak')
 b.dowel((x,.036,.662),.033,.689,'Old',X)
 b.dowel((x,.122,1.03),.04,.331,'Teak2',X)
 b.disc((x,.024,.669),.046,.208,'Brass')
 # Pivot about the picture normal to alternate a square canvas and a diamond.
 with b.moving('Canvas',(x,-.081,.671),lambda t:44*pulse(t)):
  faceboard(b,x,-.079,.671,.761,.761,'Mist','Old')
  b.disc((x,-.111,.671),.289,.014,'Lagoon')
  for j in range(6):
   with b.local((x,-.122,.671),roll=j*60):
    b.oval((0,0,.132),(.057,.014,.122),'Milk')
  b.disc((x,-.132,.671),.083,.037,'Amber')
 jar(b,.61,-.153,'Rose',1.286)
def diecut(b):
 # A rotating shop card with two punched pinwheels.
 stand(b,0,0,1.233,.349,'SlateBlue')
 x=-.186
 b.block((x,.14,.569),(.111,.116,.994),'Teak2')
 b.disc((x,.046,.647),.032,.216,'Gold')
 for i in range(2):
  y=.027-.126*i
  with b.moving('Rosette'+str(i),(x,y,.647),lambda t,i=i:(-1 if i else 1)*360*t):
   b.disc((x,y,.647),.078,.081,'Gold'if i else 'Lagoon')
   for j in range(8):
    with b.local((x,y,.647),roll=j*45+i*22.5,s=.59 if i else 1):
     with b.at(tilt=pi/2):b.poly([(-.101,.298),(-.004,.021),(.113,.308),(.051,.424)],-.016,.031,pick(['Amber','Red']if i else ['Mist','Teal'],j))
 spool(b,(.598,-.311,.152),1,'Poppy')
def winding(b):
 stand(b,0,0,1.39,.531,'Wake')
 b.rod2((-.592,.116,.064),(-.592,.116,.611),.026,'Gold')
 b.rod2((.574,.116,.064),(.574,.116,.611),.026,'Gold')
 for s in SIDES:
  x=-.372 if s==-1 else .37
  b.dowel((x+s*.158,.115,.461),.038,.279,'Teak',X)
  with b.moving('Spindle'+str(s),(x,.115,.461),lambda t:720*t,X):
   spool(b,(x,.115,.461),1.32,'Wine' if s==-1 else 'Honey',X)
   b.rod2((x-s*.189,.115,.461),(x-s*.189,.202,.52),.014,'Gold')
 b.rod2((-.293,-.002,.545),(.288,-.002,.545),.007,'Amber')
 b.dowel((0,-.013,.271),.014,.697,'Teak',X)
 b.rod2((-.342,-.013,.271),(-.342,-.013,.055),.012,'Teak')
 b.rod2((.342,-.013,.271),(.342,-.013,.056),.012,'Teak')
 with b.moving('Guide',(0,-.013,.271),move=lambda t:(.123*beat(t),0,0)):
  b.rod2((0,-.013,.271),(0,-.013,.505),.013,'Brass')
  b.loop((0,-.004,.542),.037,.008,'Gold',X,n=14)
STORIES=[
 ('Warp and weft','A red shuttle glides through the warp.',loom),
 ('Spinning wheel','The crank works a wooden rod as yarn winds on.',treadle),
 ('A seal for tomorrow','A stamp descends on a stack of letters.',chop),
 ('Folded harbour','A sailboat rises from an opening book.',popup),
 ('One paper crane','Two creased wings open above a blue plinth.',crane),
 ('Mountain scroll','A weighted landscape unrolls between two poles.',hangingroll),
 ('Compass rose','The pencil arm follows the outer guide circle.',compass),
 ('A turn of daisies','An artist rotates a square study of a flower.',easel),
 ('Paper wheels','Two punched rosettes turn in opposite directions.',diecut),
 ('From skein to spool','A guide slides under a taut thread.',winding)]
