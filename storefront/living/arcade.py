"""Penny arcade mechanisms. Operation is deterministic and can be scrubbed."""
from marquee import *
def assemble(b,j):[claw,pinball,striker,roll,fortune][j](b)
def stud(b,p,r,m):
 b.disc(p,r,.557*r,'Brass',Y,bev=.084*r)
 b.disc(plus(p,(0,-.27*r,0)),.79*r,.445*r,m,Y,bev=.097*r)
def gearcase(b,w,d,h,m='Pond'):
 platform(b,w,d,.108,'Midnight','Brass',m)
 b.chamfer((0,0,.076+h*.447),(w-.112,d-.115,.916*h),m,.091,.021)
 b.chamfer((0,0,h),(w-.051,d-.047,.091),'SunCream',.065,.014)
def claw(b):
 # The crane drops, grips, lifts and replaces the moon.
 gearcase(b,1.287,1.05,.559,'Pond')
 for k in SIDES:
  for j in SIDES:
   b.block((.54*j,.414*k,1.231),(.084,.082,1.418),'SeaBlue',.014)
   for z in [.609,1.864]:b.chamfer((.54*j,.414*k,z),(.108,.117,.086),'Brass',.03,.007)
  b.block((k*.542,0,1.24),(.018,.811,1.252),'Glazing',.003)
  b.rod2((k*.514,-.39,1.817),(k*.514,.396,1.817),.041,'Brass')
 b.plate((0,.417,1.231),(1.11,.049,1.312),'Midnight',.023,.005)
 b.plate((0,-.42,1.226),(1.13,.014,1.391),'Glazing',.011,.002)
 for j,(x,z)in enumerate([(-.358,1.28),(-.186,1.52),(.119,1.168),(.31,1.624),(.373,.952),(-.361,.876)]):
  b.star((x,.392,z),.063+.028*sin(2*j),.019,'Gold' if j%2 else 'SunCream')
 # Stars cast into the corner prizes.
 for i,(x,y,r)in enumerate([(-.321,.224,.138),(.352,.229,.119),(.389,.01,.084),(-.409,-.137,.084)]):
  b.oval((x,y,.593+r),r,['VioletInk','IceGreen','PierRed','Sugar'][i])
  b.star((x,y-r*.972,.598+r),r*.61,.024,'SunCream')
 b.chamfer((0,0,1.974),(1.241,1.027,.167),'PierRed',.099,.023)
 token(b,(0,-.493,2.006),.171)
 for k in SIDES:
  for j in range(3):stud(b,(k*(.244+.107*j),-.512,1.98),.031,'HoneyGold')
 b.chamfer((0,-.48,.459),(.754,.382,.199),'SeaBlue',.088,.021)
 b.disc((.195,-.571,.559),.063,.056,'PierRed',UP)
 b.rod2((-.196,-.584,.544),(-.196,-.584,.707),.019,'Brass')
 b.peb((-.196,-.584,.713),.061,'HoneyGold')
 b.plate((0,-.472,.212),(.365,.044,.158),'Midnight',.048,.007)
 b.plate((0,-.501,.238),(.33,.022,.079),'Brass',.03,.006)
 y=-.094
 b.disc((0,y,.611),.175,.041,'SeatHide',UP)
 b.loop((0,y,.627),.096,.016,'Gold',UP)
 for k in SIDES:b.rod2((-.538,y+.107*k,1.821),(.534,y+.107*k,1.821),.024,'Nickel')
 x=lambda t:.195-.195*pulse(t,.019,.158,.809,.987)
 lift=lambda t:seqkey(t,(0,.392),(.138,.392),(.291,0),(.363,0),(.495,.281),(.557,.281),(.687,0),(.756,0),(.891,.392),(1,.392))
 close=lambda t:pulse(t,.276,.358,.688,.765)
 with active(b,'Gantry',(0,y,1.815),move=lambda t:(x(t),0,0)):
  b.chamfer((0,y,1.806),(.229,.28,.126),'PierRed',.059,.013)
  b.disc((0,y,1.73),.067,.067,'Brass',UP)
  p=(0,y,1.036)
  with reach(b,'HoistLine',lambda t:(0,y,1.051+lift(t)),(0,y,1.72))as d:b.disc((0,0,d*.5),.014,d,'Carbon',UP)
  with active(b,'LowerClaw',p,move=lambda t:(0,0,lift(t))):
   b.lathe(p,[(-.051,.111),(.012,.115),(.041,.087),(.061,.029)],['Brass','SunCream','Gold'])
   for j in range(3):
    with b.local(p,yaw=j*120-30):
     b.disc((.089,0,-.029),.032,.062,'Midnight',Y)
     with active(b,'Hook'+str(j+1),(.089,0,-.029),lambda t:-34*(1-close(t)),Y):
      b.bend([(.089,0,-.029),(.135,0,-.083),(.153,0,-.252),(.131,0,-.322),(.074,0,-.36)],.015,'Nickel')
      b.peb((.074,0,-.36),.022,'HoneyGold')
 with active(b,'Prize',(0,y,.751),move=lambda t:(0,0,lift(t)*close(t))):
  b.oval((0,y,.751),.125,'HoneyGold')
  b.star((0,y-.11,.757),.093,.039,'SunCream')
def legs(b,w,d,h,m='SeaBlue'):
 for j in SIDES:
  for k in SIDES:
   x=.39*w*j;y=.398*d*k
   b.disc((x,y,.037),.064,.074,'Midnight',UP)
   b.rod2((x,y,.047),(x*.859,y*.87,h+.022),.044,m)
   b.disc((x*.866,y*.873,h-.049),.067,.088,'Brass',UP)
def pinball(b):
 legs(b,.996,1.492,.672)
 b.chamfer((0,0,.762),(.988,1.524,.211),'PierRed',.137,.025)
 b.chamfer((0,0,.873),(.952,1.452,.043),'Pond',.092,.014)
 for k in SIDES:
  b.block((k*.455,0,.909),(.058,1.399,.127),'Honey',.012)
  b.disc((k*.501,-.432,.794),.039,.061,'Gold',X)
  b.block((0,k*.701,.914),(.898,.061,.113),'Gold')
  b.rod2(( .385*k,-.272,.898),(.326*k,-.407,.899),.034,'SunCream')
  b.rod2((.385*k,.429,.9),(.234*k,.633,.904),.041,'SunCream')
 b.plate((0,.732,1.128),(.937,.132,.661),'Midnight',.103,.017)
 b.plate((0,.649,1.19),(.846,.057,.423),'SeaBlue',.073,.011)
 # The lighthouse and its two round score counters sit behind a raised brass rim.
 b.lathe((0,.536,.889),[(0,.141),(.071,.149),(.091,.103),(.205,.084),(.297,.068),(.323,.091),(.409,.085),(.42,.103),(.486,.021)],['Night','Gold','SunCream','PierRed','Midnight','LightBulb','Midnight','PierRed'])
 b.peb((0,.536,1.384),.026,'Gold')
 for k in SIDES:
  stud(b,(.256*k,.604,1.237),.104,'HoneyGold')
  b.star((.256*k,.549,1.234),.069,.024,'PierRed')
  p=(k*.248,-.481,.949)
  b.disc(p,.061,.138,'Brass',UP)
  with active(b,'Flipper'+str(k),p,lambda t,k=k:k*(29-54*((peak(min(t,1-t),0,.063) if k<0 else peak(t,.91666667,.058))+peak(t,.46,.044))),UP):
   b.chamfer((k*.154,-.481,.941),(.283,.071,.065),'SunCream',.032,.011)
   b.disc((.252*k,-.481,.978),.038,.023,'PierRed',UP)
 for i,(x,y)in enumerate([(-.235,.241),(.217,.163),(-.042,-.063)]):
  b.disc((x,y,.911),.091,.055,'Midnight',UP)
  b.disc((x,y,.939),.03,.067,'Nickel',UP)
  with active(b,'Bumper'+str(i),(x,y,.922),move=lambda t,i=i:(0,0,.033*peak(t,[.243,.676,.853][i],.109))):
   b.disc((x,y,.949),.073,.072,'Gold',UP)
   b.disc((x,y,.986),.053,.024,'PierRed' if i!=2 else 'HoneyGold',UP)
 # A closed lane between the flippers and the fixed score wheels.
 path=[(t,(x,y,.938))for t,x,y in [(0,-.139,-.344),(.109,-.262,-.146),(.169,-.289,.039),(.245,-.097,.168),(.342,.031,.309),(.432,.237,.386),(.553,.368,.252),(.676,.353,.082),(.78,.186,-.124),(.854,.084,-.136),(.91666667,.139,-.344),(.95833333,.0,-.308),(1,-.139,-.344)]]
 with active(b,'SteelBall',Z,move=lambda t:interval(t,path)):b.oval(Z,.044,'Nickel')
def striker(b):
 platform(b,1.373,1.914,.166,'PierRed','SunCream','Honey')
 b.plate((0,.557,1.697),(.493,.306,3.113),'Pond',.088,.016)
 b.plate((0,.401,1.76),(.341,.049,2.704),'Midnight',.042,.008)
 b.disc((0,.264,1.698),.031,2.699,'Nickel',UP)
 for z in [.428,3.004]:b.chamfer((0,.344,z),(.171,.226,.123),'Brass',.053,.014)
 for i in range(12):
  for k in SIDES:
   b.plate((k*.166,.375,.57+.197*i),(.087 if i%3==0 else .054,.036,.026),'SunCream',.008,.003)
 for k in SIDES:b.rod2((.539*k,.028,.14),(.195*k,.507,1.11),.054,'SeaBlue')
 b.disc((0,.321,3.276),.326,.189,'PierRed',Y,bev=.027)
 b.disc((0,.191,3.276),.241,.093,'Gold',Y,bev=.031)
 b.star((0,.131,3.279),.169,.053,'SunCream')
 # A crank drives the wooden hammer on a captive wrist.
 b.chamfer((0,-.538,.249),(.544,.319,.19),'SeaBlue',.058,.017)
 for k in SIDES:b.plate((k*.168,-.559,.352),(.078,.148,.393),'PierRed',.034,.009)
 b.disc((0,-.56,.473),.065,.521,'Brass',X)
 b.disc((0,-.012,.249),.156,.176,'Midnight',UP)
 with active(b,'Mallet',(0,-.56,.473),lambda t:61-61*pulse(t,.089,.216,.254,.47)-61*pulse(t,.541,.635,.667,.891),X):
  b.rod2((0,-.584,.473),(0,-.012,.473),.043,'Honey')
  b.disc((0,-.012,.463),.126,.322,'PierRed',X,bev=.031)
  for k in SIDES:b.disc((k*.157,-.012,.463),.132,.052,'Gold',X)
 def bounce(t):return peak(t,.356,.15)*1.445+peak(t,.79,.164)*2.322
 with active(b,'Puck',(0,.264,.555),move=lambda t:(0,0,bounce(t))):
  b.sleeve((0,.264,.555),.0308,.087,.131,'PierRed',bead=.011)
  b.disc((0,.185,.552),.063,.071,'Gold',Y)
def roll(b):
 platform(b,.989,1.991,.193,'SeaBlue','Gold','Chestnut')
 # The upper lane ends at the open shelf, exposing the lower return channel.
 b.chamfer((0,0,.369),(.969,1.903,.389),'Pond',.087,.014)
 b.chamfer((0,.008,.568),(.93,1.867,.039),'Honey',.064,.008)
 for k in SIDES:
  b.block((k*.443,0,.632),(.048,1.812,.143),'PierRed',.013)
  b.block((0,k*.887,.647),(.897,.055,.169),'Gold',.012)
 b.plate((0,.913,.833),(.95,.146,.784),'SeaBlue',.084,.019)
 b.plate((0,.836,1.055),(.812,.049,.235),'SunCream',.052,.014)
 for i in [-1,0,1]:stud(b,(i*.213,.807,1.055),.058,['Lagoon','PierRed','Gold'][i+1])
 # Three tapered guide rails and a tilted jump. The ball returns to the front corner.
 b.block((.19,-.051,.631),(.035,1.221,.121),'Brass')
 with b.local((-.105,.325,.653),tip=18):
  b.chamfer(Z,(.531,.596,.033),'Teak',.024,.008)
  for k in SIDES:b.block((k*.254,0,.035),(.032,.584,.087),'SunCream')
 hoop(b,(-.122,.663,.644),.126,.155,.121,'PierRed')
 b.rod2((-.344,.71,.628),(-.326,.774,.613),.053,'Brass')
 for i in range(3):
  b.disc((-.314+i*.192,-.102,.588),.021,.009,'SunCream',UP,bev=.001)
 path=[(t,(x,y,z))for t,x,y,z in [(0,-.128,-.682,.649),(.167,-.119,.073,.652),(.193,-.119,.136,.678),(.314,-.12,.447,.778),(.37,-.12,.601,.838),(.409,-.12,.663,.65),(.48,-.12,.672,.65),(.563,-.049,.7,.824),(.674,.31,.678,.649),(.858,.301,-.705,.649),(.919,.153,-.785,.649),(1,-.128,-.682,.649)]]
 with active(b,'ReturnBall',Z,move=lambda t:interval(t,path)):
  b.oval(Z,.062,'PearlPaint')
def fortune(b):
 gearcase(b,1.077,.811,.704,'VioletInk')
 for k in SIDES:
  b.disc((k*.417,.052,1.138),.052,.881,'CherryPaint',UP)
  b.chamfer((k*.417,.047,1.542),(.163,.19,.151),'Gold',.044,.011)
  b.chamfer((k*.417,.047,.775),(.158,.161,.109),'Gold',.041,.011)
 b.plate((0,.223,1.129),(.869,.189,.838),'Midnight',.086,.021)
 b.chamfer((0,.029,1.612),(.998,.754,.141),'HoneyGold',.089,.031)
 token(b,(0,-.36,1.645),.174)
 b.disc((0,-.058,.775),.234,.102,'SeatHide',UP)
 b.oval((0,-.067,1.001),(.249,.212,.236),'Honey')
 b.oval((0,-.183,.954),(.188,.145,.167),'SunCream')
 for k in SIDES:
  b.peb((.081*k,-.156,.814),(.07,.093,.041),'HoneyGold')
  p=(.17*k,-.191,1.125)
  with active(b,'Wing'+str(k),p,lambda t,k=k:-k*63*rise(t),Y):
   with b.local((.226*k,-.234,1.017),roll=-k*22):
    b.oval(Z,(.09,.061,.185),'Copper')
    for a in [-1,0,1]:b.oval((a*.041,-.028,-.092),(.029,.027,.095),'Honey')
 with active(b,'Seer',(0,-.092,1.157),lambda t:19*beat(t)*rise(t),UP):
  b.oval((0,-.104,1.294),(.267,.192,.178),'Honey')
  for k in SIDES:
   b.oval((.172*k,-.077,1.407),(.069,.078,.106),'Copper')
   stud(b,(.121*k,-.257,1.302),.100,'SunCream')
   b.peb((.113*k,-.311,1.295),.052,'Midnight')
   b.peb((.105*k,-.36,1.312),.013,'PearlPaint')
  b.oval((0,-.29,1.236),(.046,.053,.068),'HoneyGold')
 b.plate((0,-.355,.442),(.484,.048,.125),'Gold',.04,.01)
 b.plate((0,-.385,.441),(.437,.027,.077),'Midnight',.03,.008)
 with active(b,'FortuneCard',(0,-.387,.447),move=lambda t:(0,-.288*pulse(t,.329,.511,.668,.845),0)):
  b.chamfer((0,-.213,.443),(.333,.382,.026),'SunCream',.036,.005)
  with b.local((0,-.288,.457),tip=-90):b.star(Z,.072,.016,'PierRed')

