"""Tide mechanisms at a model-maker's table."""
from playroom import *
def boat(b,p,s,m='Brick',sails=True):
 with b.local(p,s=s):
  plan=[(-.499,-.084),(-.122,-.148),(.292,-.129),(.536,0),(.292,.129),(-.122,.148),(-.499,.084)]
  b.loft([[(x*f,y*f,z)for x,y in plan]for f,z in [(.692,0),(.944,.142),(1,.182),(.967,.197)]],[m,'Cream','Old'])
  b.block((-.096,0,.218),(.334,.192,.083),'Honey')
  if sails:
   b.dowel((-.045,0,.537),.013,.717,'Old')
   with b.at((-.045,0,.259),tilt=pi/2):
    b.poly([(-.422,.018),(-.009,.023),(-.009,.584)],-.008,.016,'Cream')
    b.poly([(.006,.032),(.366,.048),(.006,.476)],-.009,.018,'Wheat')
    b.poly([(-.003,.568),(.151,.609),(-.003,.64)],-.011,.021,'Poppy')
   b.rod2((-.484,0,.271),(.021,0,.281),.011,'Old')
  else:
   b.block((.01,0,.292),(.411,.215,.173),'Cream')
   b.block((.014,0,.394),(.438,.231,.047),'Teal')
   b.dowel((-.088,0,.466),.044,.156,'Red')
   for i in range(4):b.disc((-.122+.09*i,-.112,.304),.03,.025,'Denim')
def modelboat(b):
 stand(b,0,0,1.196,.522,'Teak')
 b.block((0,.128,.244),(.096,.089,.372),'Gold')
 b.disc((0,.008,.319),.056,.273,'Brass')
 with b.moving('Hull',(0,0,.318),lambda t:9*beat(t,2),Y):
  boat(b,(0,0,.266),1.034)
  b.block((0,-.023,.242),(.358,.222,.064),'Old')
 b.plate((0,-.261,.055),(.393,.014,.042),'Gold')
 bottle(b,(-.735,.024,0),'Lagoon',1.632)
def beacon(b):
 x=-.146
 stand(b,x,.023,.68,.589,'Ink',.091)
 b.lathe((x,0,.091),[(0,.247),(.064,.246),(.073,.211),(.245,.193),(.381,.179),(.546,.161),(.658,.153),(.684,.219),(.727,.219)],['Old','Old','Oyster','Red','Oyster','Red','Ink','Rim'],n=16)
 b.plate((x,-.185,.268),(.093,.113,.197),'Harbour')
 b.disc((x,-.18,.525),.043,.033,'Glow')
 for j in range(6):
  p=circlepoint(x,0,.146,j*TAU/6,.809);b.rod2(p,plus(p,(0,0,.264)),.012,'Brass')
 b.lathe((x,0,1.064),[(0,.208),(.037,.208),(.147,.072),(.165,.017)],'Brick',n=12)
 b.dowel((x,0,1.248),.022,.083,'Gold')
 with b.moving('Lens',(x,0,.959),lambda t:720*t,UP):
  b.dowel((x,0,.94),.062,.268,'Gold')
  b.disc((x,-.054,.943),.093,.071,'Brass')
  b.disc((x,-.093,.943),.073,.025,'Glow',Y)
  b.light('LensLight',(x,-.115,.943),.13,(1.,.716,.227),.517,'Lens')
 bookrow(b,(.419,-.106,0),5,.474)
def crab(b):
 x=-.097
 b.dowel((x,0,.061),.443,.122,'Teal',n=28,bevel=.011)
 for s in SIDES:
  for i in range(3):
   b.bend([(x+.16*s,.05*(i-1),.312),(x+(.275+.019*i)*s,.089*(i-1),.255),(x+(.339+.022*i)*s,.143*(i-1),.121)],[.039,.034,.021],'Vermilion')
 b.oval((x,0,.337),(.291,.19,.147),'Red')
 for s in SIDES:
  b.rod2((x+.079*s,-.078,.407),(x+.094*s,-.104,.558),.026,'Red')
  b.peb((x+.094*s,-.101,.563),.052,'Cream')
  b.peb((x+.094*s,-.149,.569),.029,'Coffee')
  with b.moving('Arm'+str(s),(x+.176*s,-.061,.353),lambda t,s=s:-s*25*pulse(t,.032+(1+s)*.121,.318+(1+s)*.122,.658+(1+s)*.061,.913+.04*(1+s)),Y):
   b.rod2((x+.169*s,-.061,.348),(x+.433*s,-.126,.494),.037,'Poppy')
   b.oval((x+.445*s,-.127,.523),(.108,.078,.108),'Red')
   b.rod2((x+.497*s,-.127,.564),(x+.492*s,-.127,.713),.051,'Red',.01)
  with b.moving('Claw'+str(s),(x+.405*s,-.129,.568),lambda t,s=s:24*s*beat(t,3),Y,par='Arm'+str(s)):
   b.rod2((x+.411*s,-.129,.569),(x+.387*s,-.128,.688),.038,'Poppy',.007)
 sprig(b,(.739,.093,0),.67)
def portcrane(b):
 stand(b,0,.04,1.33,.483,'Old')
 x=.319
 b.block((x,.042,.651),(.104,.108,1.154),'Teak2')
 b.block((-.016,.042,1.137),(.967,.127,.089),'Teak2')
 b.rod2((x,.04,.601),(-.162,.04,1.108),.027,'Old')
 for i,c in enumerate((-.34,x)):
  b.disc((c,-.061,1.094),.028,.203,'Brass')
  with b.moving('Pulley'+str(i),(c,-.099,1.094),lambda t:360*pulse(t),Y):
   gear(b,(c,-.087,1.094),.097,'Gold',Y,11)
 b.rod2((-.34,-.097,1.182),(.319,-.097,1.182),.009,'Hemp')
 with b.moving('Downline',(-.428,-.096,1.094),size=lambda t:(1,1,1.-.787*pulse(t))):
  b.rod2((-.428,-.096,1.094),(-.428,-.096,.405),.01,'Hemp')
 with b.moving('Parcel',(-.428,-.096,.406),move=lambda t:(0,0,.5422*pulse(t))):
  b.block((-.428,-.096,.247),(.316,.25,.318),'Honey',.017)
  b.block((-.428,-.096,.248),(.051,.259,.328),'Red')
  b.block((-.428,-.096,.251),(.323,.053,.327),'Red')
 b.rod2((.406,-.089,1.094),(.406,-.087,.386),.009,'Hemp')
 b.disc((x,-.049,.388),.029,.219,'Nickel')
 with b.moving('Winch',(x,-.098,.388),lambda t:360*pulse(t)):
  b.disc((x,-.089,.388),.091,.089,'Teal')
  b.disc((x,-.16,.422),.018,.142,'Gold')
def tide(b):
 stand(b,0,0,1.333,.46,'Ink')
 b.block((0,.089,.618),(1.16,.084,1.068),'Rain')
 b.disc((-.285,.039,.891),.147,.024,'Glow')
 b.block((.453,-.081,.58),(.128,.057,1.084),'Cream')
 for i in range(10):b.block((.423,-.111,.192+i*.091),(.073,.011,.023),'Red'if i%2 else 'Coal')
 with b.moving('Level',(0,-.025,.081),size=lambda t:(1,1,.303+.697*cycle(t))):
  b.block((0,-.003,.402),(1.153,.117,.638),'Lagoon')
 with b.moving('Float',(-.104,-.066,.714),move=lambda t:(0,0,-.442*(1-cycle(t)))):
  boat(b,(-.104,-.106,.682),.675,'Red',False)
  b.block((.372,-.119,.707),(.097,.041,.04),'Amber')
def windrose(b):
 b.dowel((-.101,0,.067),.316,.134,'Old')
 b.rod2((-.101,0,.106),(-.101,0,.641),.038,'Gold')
 clockface(b,(-.101,-.081,.666),.473,'Sea',False)
 b.disc((-.101,-.01,.665),.087,.16,'Gold')
 for j in range(8):
  with b.local((-.101,-.126,.666),roll=j*45):b.rod2((0,0,.156),(0,0,.268),.011,'Teal',.028)
 with b.moving('North',(-.101,-.154,.666),lambda t:47*beat(t,2)*(1-.71*cycle(t))):
  b.rod2((-.101,-.164,.646),(-.101,-.164,.999),.068,'Brick',.005,n=4)
  b.rod2((-.101,-.164,.678),(-.101,-.164,.339),.059,'Denim',.005,n=4)
  b.disc((-.101,-.157,.666),.047,.079,'Gold')
 b.disc((-.101,-.132,.666),.024,.102,'Brass')
 bottle(b,(.611,-.086,0),'Wedge',1.512)
def wheel(b):
 stand(b,-.064,0,.977,.516,'Teak2')
 x=-.105;z=.621
 b.block((x,.095,.383),(.126,.112,.638),'Teak')
 b.disc((x,-.063,z),.059,.298,'Gold')
 with b.moving('Helm',(x,-.059,z),lambda t:110*beat(t)*pulse(t,.01,.146,.772,.991)):
  b.disc((x,-.084,z),.099,.106,'Gold')
  b.loop((x,-.084,z),.337,.046,'Chestnut',Y,n=28)
  for j in range(8):
   with b.local((x,-.084,z),roll=45*j):
    b.dowel((0,0,.265),.024,.433,'Honey')
    b.oval((0,0,.456),(.034,.039,.074),'Honey'if j else 'Poppy')
    b.dowel((0,0,.322),.045,.064,'Gold')
 bookrow(b,(.573,-.036,0),3,.446)
def ferry(b):
 stand(b,0,.012,1.562,.447,'Teal')
 b.block((0,.076,.151),(1.559,.327,.128),'Mist')
 for s in SIDES:
  b.dowel((s*.684,.047,.416),.048,.704,'Teak')
  b.dowel((s*.684,.047,.769),.061,.055,'Red')
 b.rod2((-.684,.047,.698),(.684,.047,.698),.011,'Brass')
 with b.moving('Ferry',(0,0,.19),move=lambda t:(.324*beat(t),0,0)):
  boat(b,(0,-.061,.198),.583,'Berry',False)
  b.rod2((.059,.045,.268),(.059,.047,.699),.012,'Steel')
  b.disc((.059,.048,.696),.033,.046,'Gold')
def bell(b):
 stand(b,-.117,0,.967,.502,'Old')
 for s in SIDES:
  b.rod2((-.117+s*.393,.08,.064),(-.117+s*.393,.08,1.031),.039,'Sea')
 b.dowel((-.117,.08,.99),.036,.911,'Teak2',X)
 b.disc((-.117,-.004,.918),.037,.226,'Brass')
 with b.moving('Bell',(-.117,-.084,.918),lambda t:32*beat(t,3)*pulse(t)):
  b.dowel((-.117,-.084,.886),.055,.119,'Brass')
  b.lathe((-.117,-.084,.389),[(0,.297),(.042,.284),(.13,.211),(.339,.166),(.422,.093),(.46,.044),(.446,.023),(.392,.079),(.339,.134),(.121,.179),(.018,.253)],'Gold',n=24,seal=False)
 with b.moving('Clapper',(-.117,-.084,.77),lambda t:-26*beat(t,3)*pulse(t)):
  b.rod2((-.117,-.084,.837),(-.117,-.084,.347),.012,'Gold')
  b.oval((-.117,-.084,.339),.066,'Iron')
 mug(b,(.599,-.06,0),'Cream',1.36)
def lock(b):
 # Lower and upper leaves pivot out of a single deck to reveal a canal.
 stand(b,0,0,1.678,.63,'Lagoon')
 for s in SIDES:
  b.block((s*.681,0,.223),(.327,.586,.289),'Limestone')
  b.disc((s*.501,0,.366),.042,.619,'Gold')
  with b.moving('Bridge'+str(s),(s*.501,0,.365),lambda t,s=s:56*s*pulse(t)):
   b.block((s*.253,0,.368),(.49,.39,.063),'Oak')
   for u in [-.178,.178]:
    b.block((s*.253,u,.524),(.471,.028,.033),'Teal')
    for v in [.064,.273,.467]:b.rod2((v*s,u,.38),(v*s,u,.518),.013,'Rim')
 with b.moving('Tender',(0,.239,.111),move=lambda t:(0,-.511*pulse(t,.396,.538,.618,.779),0)):
  with b.local((0,.207,.086),yaw=-90,s=.339):boat(b,Z,1.,'Red',False)
STORIES=[
 ('Sea trial','A model cutter rolls at the boatwright’s bench.'.replace('’',"'"),modelboat),
 ('The harbour light','A little brass lens turns under a red roof.',beacon),
 ('Claws for thought','A toy crab signals with two brightly coloured pincers.',crab),
 ('The mail hoist','Two pulleys hoist a parcel from the quay.',portcrane),
 ('Tide marks','A little launch rises alongside a painted depth gauge.',tide),
 ('Magnetic north','A bicolour compass needle swings back to north.',windrose),
 ('Helmsman','The red grip tracks a sweep of the wheel.',wheel),
 ('The cable ferry','A tug crosses its basin along the guide cable.',ferry),
 ('Last orders at sea','A clapper swings under a cast brass bell. Silent animation.',bell),
 ('Room to pass','Two bridge leaves lift while the tender crosses.',lock)]
