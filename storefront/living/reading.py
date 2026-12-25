"""Rooms for a last chapter, with quiet mechanisms."""
from port import *
def openbook(b,p,s=1):
 with b.local(p,s=s):
  b.plate((0,.034,.032),(.881,.44,.064),'Wine',.011)
  for sg in SIDES:
   with b.local((sg*.208,.034,.095),roll=-sg*9):
    b.block(Z,(.409,.427+.003*sg,.109),'Cream')
    for i in range(5):b.block((sg*.007,.153-i*.066,.055),(.304-.033*(i%2),.009,.008),'Bark')
  b.dowel((0,.037,.086),.031,.465,'RedShade',Y)
def reading(b):
 stand(b,0,0,1.054,.514,'Rim',.077)
 with b.local((0,.058,.268),tip=52):
  openbook(b,Z,1.112)
  b.dowel((0,.039,.125),.019,.464,'RedShade',Y)
  with b.moving('Page',(0,.039,.134),lambda t:-156*pulse(t)-12,Y):
   b.block((.213,.039,.135),(.425,.462,.007),'Oyster',.001)
   for j in range(5):b.block((.207,.19-j*.062,.135),(.298-j*.014,.011,.012),'Teak')
 b.block((0,.139,.229),(.36,.167,.337),'Teak')
 b.dowel((0,.038,.244),.046,.55,'Old',X)
 mug(b,(.791,-.062,0),'Rose',1.269,-1)
def desklight(b):
 x=.346
 b.dowel((x,.046,.055),.237,.11,'Sea',bevel=.009)
 b.disc((x,.044,.183),.071,.117,'Gold')
 b.dowel((x,.046,.129),.043,.168,'Brass')
 for y in [.013,.08]:b.rod2((x,y,.183),(x+.13,y,.668),.018,'Teak')
 b.disc((x+.13,.051,.66),.057,.143,'Gold')
 with b.moving('Arm',(x+.13,.051,.66),lambda t:-23*pulse(t),Y):
  b.rod2((x+.13,.05,.663),(x-.325,.05,.841),.026,'Sea')
  b.disc((x-.325,.051,.836),.051,.126,'Brass')
 with b.moving('Shade',(x-.325,.05,.836),lambda t:32*pulse(t),Y,par='Arm'):
  with b.local((x-.325,.05,.836),roll=32):
   b.lathe(Z,[(-.246,.209),(-.224,.211),(-.03,.087),(-.02,.074),(-.037,.058),(-.211,.172)],'Teal',seal=False)
   b.dowel((0,0,-.104),.043,.205,'Brass')
   b.oval((0,0,-.208),.086,'Glow')
   b.light('BookLight',(0,0,-.307),.244,(1.,.72,.38),.928,'Shade')
 openbook(b,(-.315,-.116,0),.856)
 bookrow(b,(-.899,.128,0),4,.518)
def globe(b):
 x=-.092
 b.lathe((x,0,0),[(0,.261),(.048,.262),(.098,.171),(.143,.039),(.318,.047)],'Teak')
 with b.local((x,0,.674),roll=21):
  b.arc(Z,X,UP,.453,.453,.021,'Gold',85,292,24)
  b.dowel(Z,.017,.962,'Gold')
  with b.moving('Globe',Z,lambda t:360*t,UP):
   b.oval(Z,.367,'Wedge',n=b.lod(28,18,13),l=b.lod(18,12,9))
   for i in range(7):
    with b.local(Z,yaw=i*52,tip=28*sin(i*2)):
     b.oval((0,-.329,.011),(.122,.052,.171),'Sprout',n=9,l=7)
     b.peb((.073,-.314,-.118),(.061,.044,.068),'Lime')
 bookrow(b,(.563,-.136,0),4,.478)
def slide(b):
 stand(b,-.084,0,.961,.514,'Old')
 b.block((-.103,.018,.348),(.698,.376,.524),'Lagoon',.028)
 b.plate((-.102,-.165,.341),(.623,.052,.387),'Harbour')
 b.disc((-.196,-.247,.362),.143,.164,'Brass')
 b.disc((-.196,-.329,.362),.114,.016,'Glow')
 for j in [-1,1]:
  x=-.105+j*.236
  b.rod2((x,.031,.498),(x,.038,.824),.039,'Iron')
  b.disc((x,-.04,.816),.031,.198,'Gold')
  with b.moving('Reel'+str(j),(x,-.112,.816),lambda t:720*t,Y):
   b.disc((x,-.079,.816),.216,.096,'Steel')
   b.disc((x,-.139,.816),.039,.039,'Gold')
   for i in range(5):
    with b.local((x,-.133,.816),roll=72*i):b.disc((0,0,.122),.048,.015,'Coal')
 b.rod2((-.34,-.096,1.012),(.141,-.096,1.012),.012,'Old')
 for j in range(3):b.dowel((.641,-.043,.051+.102*j),.168,.102,'Teak2'if j!=1 else 'Wedge',n=18)
def pigeon(b):
 stand(b,0,0,1.076,.532,'Teak')
 b.block((0,.208,.441),(.808,.111,.758),'Old')
 b.block((.189,.056,.441),(.421,.238,.751),'Teak')
 for z in (.111,.336,.566,.774):b.block((-.195,.027,z),(.428,.177,.054),'Old')
 for x in (-.393,.001):b.block((x,.047,.457),(.026,.212,.744),'Old')
 for s in SIDES:
  for j in range(3):
   if s<0 and j==1:continue
   z=.219+j*.235;x=.194*s
   b.block((x,-.07,z),(.362,.046,.206),'Honey')
   b.plate((x,-.098,z),(.183,.021,.088),'Cream')
   b.disc((x,-.116,z),.03,.032,'Gold')
 # Hollow receiving bay in front of a recessed carrier.
 with b.moving('Drawer',(-.194,-.087,.451),move=lambda t:(0,-.168*pulse(t),0)):
  b.block((-.194,-.078,.452),(.358,.053,.218),'Teak2')
  b.block((-.194,.083,.387),(.335,.304,.063),'Honey')
  b.disc((-.194,-.128,.449),.032,.062,'Gold')
  for j in [0,1,2]:b.block((-.194,.076,.434+j*.031),(.277,.203,.031),pick(['Oyster','Rose','Cream'],j))
 jar(b,.692,.008,'Sea',1.023)
def hourglass(b):
 x=-.083;z=.562
 stand(b,x,.062,.991,.364,'Old')
 for s in SIDES:b.block((x+s*.404,.066,.327),(.067,.117,.543),'Teak2')
 b.dowel((x,.072,z),.029,.954,'Brass',X)
 # Spindle turns about X. Two opposed cones define the glass and sand volume.
 with b.moving('Time',(x,.072,z),lambda t:180*pulse(t,.05,.287,.7,.975),X):
  for s in SIDES:
   b.dowel((x,.072,z+s*.411),.264,.051,'Teak',bevel=.008)
   with b.local((x,.072,z+s*.019),tip=0 if s==1 else 180):
    b.lathe(Z,[(0,.032),(.096,.091),(.257,.19),(.327,.209),(.376,.192)],'Glazing')
   b.dowel((x+s*.235,.069,z),.019,.815,'Gold')
  b.lathe((x,.072,.174),[(0,.157),(.034,.173),(.082,.157),(.121,.093),(.156,.016)],'Amber')
 mug(b,(.668,-.097,0),'Harbour',1.146)
def drawer_radio(b):
 # Silent frequency dial, driven by the same shaft as the tuning knob.
 stand(b,0,0,1.139,.489,'Old')
 b.plate((0,.019,.443),(1.007,.364,.746),'Honey',.126,.021)
 b.plate((0,-.176,.442),(.904,.045,.622),'Berry',.093)
 b.plate((0,-.198,.61),(.726,.025,.147),'Glow',.018)
 for j in range(21):b.block(((j-10)*.032,-.216,.648),(.009,.013,.047 if j%3==0 else .023),'Old')
 for j in range(6):b.block((-.096,-.216,.218+j*.047),(.535,.038,.021),'Teak2')
 for j in range(2):b.disc((.307,-.227,.247+.144*j),.062,.078,'Gold')
 with b.moving('Dial',(.307,-.241,.391),lambda t:240*cycle(t)):
  b.disc((.307,-.266,.391),.052,.032,'Lagoon')
  b.disc((.307,-.286,.421),.013,.015,'Milk')
 with b.moving('Pointer',(0,-.223,.611),move=lambda t:(-.273+.562*cycle(t),0,0)):
  b.block((0,-.221,.611),(.018,.022,.133),'Poppy')
 b.rod2((-.389,.066,.746),(-.571,.087,1.132),.009,'Steel')
 b.peb((-.571,.087,1.132),.026,'Gold')
def mouseclock(b):
 stand(b,0,0,.858,.483,'Ink')
 b.block((0,.096,.337),(.697,.347,.554),'Teak2')
 b.block((0,.227,.761),(.677,.078,.288),'Old')
 for s in SIDES:b.block((s*.252,.087,.745),(.189,.325,.284),'Teak2')
 b.block((0,.092,.89),(.401,.374,.061),'Honey')
 for s in SIDES:
  with b.local((s*.21,.067,.97),roll=s*27):
   b.block(Z,(.504,.469+.004*s,.068),'Sea')
 b.dowel((0,.081,1.083),.04,.487,'Gold',Y)
 clockface(b,(0,-.089,.356),.207,'Old')
 # A pocket built proud of the gable lets the cuckoo perch come forward.
 b.block((0,.166,.737),(.317,.061,.246),'Chocolate')
 b.block((0,-.079,.619),(.368,.208,.026),'Honey')
 for s in SIDES:b.dowel((.159*s,-.126,.737),.023,.316,'Brass')
 for s in SIDES:
  with b.moving('Shutter'+str(s),(.159*s,-.136,.734),lambda t,s=s:s*109*pulse(t,.027,.164,.731,.972),UP):
   b.block((s*.081,-.139,.734),(.152,.029,.246),'Red')
 with b.moving('Cuckoo',(0,-.096,.667),move=lambda t:(0,-.251*pulse(t,.185,.391,.561,.727),0)):
  b.block((0,.022,.64),(.137,.301,.018),'Teak')
  bird(b,(0,.003,.649),.431,'Amber')
 sprig(b,(.673,.041,0),.712)
def shade(b):
 x=-.183
 stand(b,x,.025,.647,.394,'Old')
 b.dowel((x,.062,.516),.032,.929,'Gold')
 b.disc((x,.013,.873),.068,.167,'Gold')
 with b.moving('Fan',(x,-.085,.833),lambda t:1440*t,Y):
  b.disc((x,-.086,.838),.077,.113,'Brass')
  for j in range(4):
   with b.local((x,-.083,.834),roll=j*90):
    b.leaf((0,0,.041),(.072,0,.331),.079,'Teal')
 b.loop((x,-.139,.835),.369,.021,'Gold',Y,n=28)
 for j in range(8):
  with b.local((x,-.159,.835),roll=j*45):
   b.rod2((0,0,0),(0,.019,.371),.008,'Brass')
 b.disc((x,-.159,.835),.052,.061,'Gold')
 openbook(b,(.521,-.084,0),.633)
def lanternbox(b):
 x=-.209
 b.chamfer((x,0,.206),(.746,.487,.412),'Teal',.059)
 for s in SIDES:
  b.block((x+.355*s,.017,.624),(.042,.318,.482),'Gold')
 b.block((x,.052,.893),(.754,.342,.072),'Teak')
 with b.moving('Panels',(x,.009,.644),lambda t:360*t,UP):
  b.dowel((x,0,.646),.212,.454,'Wheat',n=12)
  b.dowel((x,0,.645),.033,.536,'Gold')
  for j in range(5):
   with b.local((x,0,.641),yaw=j*72):
    b.star((0,-.219,0),.109,.018,pick(['Rose','Lagoon','Gold'],j))
    b.disc((0,-.219,.163),.031,.017,'Amber')
 b.block((x,-.243,.211),(.522,.014,.244),'Sea')
 b.plate((x,-.255,.203),(.232,.024,.088),'Gold')
 bottle(b,(.509,.02,0),'Mist',1.338)
STORIES=[
 ('Just one chapter','An illustrated leaf turns across the bookrest.',reading),
 ('Reading pool','A jointed lamp lowers towards an open notebook.',desklight),
 ('Across the world','The globe revolves on a tilted axis.',globe),
 ('Home movies','Two film reels move through a projector. Silent animation.',slide),
 ('Secret drawer','A small drawer opens to reveal three folded notes.',pigeon),
 ('Hour of gold','An hourglass rolls on its spindle.',hourglass),
 ('Looking for a station','A tuning needle travels with the dial. Silent animation.',drawer_radio),
 ('Cuckoo time','Small shutters fold aside for a bird.',mouseclock),
 ('Warm evening','Four blades turn behind a wire guard.',shade),
 ('Star lantern','A drum of stars turns in a wooden lamp.',lanternbox)]
