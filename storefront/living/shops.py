"""Last customers and illuminated shop displays."""
from reading import *
def towels(b):
 for j in range(3):
  b.chamfer((0,0,.042+j*.084),(.476-.038*j,.264,.084),'Cream'if j!=1 else 'Teal',.038,.016)
  b.block((.106,-.132,.042+.084*j),(.041,.009,.069),'Rose'if j!=1 else 'Milk',.003)
def barber(b):
 sk,m=standing(b,'barber',lambda t:13-10*pulse(t,.317,.45,.571,.87))
 lift=lambda t:-9*pulse(t,.044,.213,.403,.598)
 tray(b,sk,m,lift,towels,'Honey')
 x=-.701
 b.dowel((x,0,.073),.138,.146,'Gold')
 b.dowel((x,0,.232),.024,.223,'Brass')
 b.disc((x,0,.388),.021,.077,'Brass')
 # Fold-over brass sign. A scissor emblem on the front, a little crescent on the back.
 with b.moving('Sign',(x,-.025,.394),lambda t:180*pulse(t,.261,.414,.721,.868),UP):
  b.plate((x,-.025,.388),(.411,.063,.236),'Lagoon',.052)
  for s in SIDES:
   b.loop((x+s*.089,-.061,.426),.03,.009,'Gold')
   b.rod2((x+s*.068,-.064,.4),(x-s*.104,-.064,.344),.008,'Milk')
  b.star((x,.008,.39),.093,.017,'Wheat')
 x=.669
 b.lathe((x,0,0),[(0,.102),(.066,.128),(.132,.081),(.228,.066),(.278,.102)],'Sea')
 b.oval((x,0,.365),(.123,.114,.154),'Linen')
def till(b):
 stand(b,0,0,1.107,.621,'Old',.091)
 # Unobstructed pocket under the keybed.
 for s in SIDES:b.block((.457*s,.021,.282),(.085,.435,.394),'Teal')
 b.block((0,-.034,.114),(.867,.527,.025),'Teak')
 b.block((0,.016,.603),(.978,.426,.281),'Sea')
 b.block((0,.092,.796),(.786,.278,.13),'Gold')
 b.plate((0,-.208,.592),(.797,.036,.187),'Ink')
 for j in range(8):
  x=(j-3.5)*.091
  b.disc((x,-.251,.557),.036,.113,'Gold')
  b.disc((x,-.317,.556),.031,.023,'Milk')
 with b.moving('Sale',(0,.084,.767),move=lambda t:(0,0,.21*pulse(t,.135,.262,.764,.91))):
  b.rod2((0,.082,.475),(0,.082,.739),.014,'Gold')
  b.plate((0,.078,.759),(.406,.074,.192),'Wheat')
  b.star((0,.03,.764),.08,.022,'Brick')
 with b.moving('Drawer',(0,-.194,.201),move=lambda t:(0,-.244*pulse(t,.261,.422,.651,.835),0)):
  b.block((0,-.194,.237),(.856,.077,.226),'Teak2')
  b.block((0,.011,.145),(.813,.422,.059),'Teak')
  b.disc((0,-.243,.231),.043,.058,'Gold')
  for k in range(4):
   for j in range(k+1):b.dowel((-.293+.198*k,-.048,.189+.029*j),.069,.029,'Nickel'if k%2 else 'Gold',n=12)
 berryjar(b,(.76,.036,0),.897)
def balance(b):
 stand(b,0,.062,.867,.471,'Rim',.119)
 b.dowel((0,.086,.513),.046,.883,'Brass')
 b.oval((0,.086,.949),.061,'Gold')
 b.disc((0,-.011,.818),.039,.23,'Brass')
 with b.moving('Beam',(0,-.029,.819),lambda t:13*beat(t,3)*(1-.78*t)*pulse(t,.005,.136,.89,.996)):
  b.block((0,-.036,.819),(1.091,.061,.052),'Teak')
  b.rod2((0,-.037,.843),(0,-.037,1.054),.023,'Gold',.006)
 for s in SIDES:
  x=s*.498
  with b.moving('Pan'+str(s),(x,-.029,.819),lambda t:-13*beat(t,3)*(1-.78*t)*pulse(t,.005,.136,.89,.996),par='Beam'):
   for i in range(3):b.rod2((x,-.035,.815),circlepoint(x,-.034,.193,i*TAU/3,.354),.008,'Brass')
   b.lathe((x,-.034,.304),[(0,.112),(.046,.202),(.059,.211),(.071,.203),(.028,.091)],'Gold')
   if s==1:
    b.lathe((x,-.034,.329),[(0,.098),(.048,.094),(.119,.052),(.154,.05),(.17,.072),(.193,.065)],'Iron')
   else:
    b.oval((x,-.026,.429),.106,'Poppy')
    b.rod2((x,-.023,.501),(x+.016,-.027,.59),.009,'Old')
    b.leaf((x,-.022,.531),(x+.09,-.038,.586),.039,'Ivy')
def tickets(b):
 stand(b,-.081,0,.897,.532,'Harbour')
 b.plate((-.081,.046,.538),(.779,.333,.948),'Vermilion',.13,.032)
 b.plate((-.081,-.121,.66),(.552,.048,.46),'Cream')
 b.disc((-.081,-.159,.661),.17,.048,'Brick',n=20)
 b.star((-.081,-.19,.661),.128,.03,'Amber')
 b.plate((-.081,-.127,.332),(.501,.046,.073),'Coal')
 b.dowel((.318,.018,.594),.041,.206,'Brass',X)
 with b.moving('Lever',(.369,.0,.592),lambda t:79*pulse(t,.12,.276,.389,.515),X):
  b.dowel((.369,0,.754),.021,.337,'Gold')
  b.oval((.369,0,.92),.061,'Rim')
 with b.moving('Stub',(-.081,-.112,.332),move=lambda t:(0,-.313*pulse(t,.297,.459,.727,.94),0)):
  b.block((-.081,.026,.334),(.294,.343,.019),'Milk')
  for i in range(3):
   b.block((-.081,-.064+.038*i,.345),(.163,.017,.009),'Red')
 mug(b,(.714,.047,0),'Amber',1.116)
def hat(b):
 x=-.146
 stand(b,x,.042,.879,.372,'Teal')
 b.dowel((x,.066,.484),.037,.827,'Gold')
 b.oval((x,.062,.735),(.166,.143,.156),'Teak')
 with b.moving('Hat',(x,.052,.785),lambda t:-13*beat(t)*pulse(t),axis=Y):
  with b.local((x,.025,.785),roll=-5):
   b.dowel(Z,.422,.041,'Wheat',UP,.005,n=26)
   b.lathe(Z,[(0,.223),(.036,.215),(.157,.199),(.202,.178),(.211,.141)],'Straw')
   b.dowel((0,0,.072),.218,.073,'Sea',n=22)
   b.leaf((.111,-.191,.06),(.278,-.182,.284),.041,'Wedge')
   blossom(b,(.137,-.201,.07),.079,'Poppy')
 vessel(b,(.572,.021,0),'Peach',1.184)
def musicbox(b):
 # Mechanical decorative box, no audio asset.
 stand(b,0,.02,.927,.576,'Wine',.051)
 for s in SIDES:
  b.block((s*.429,.015,.137),(.067,.547,.18),'Wine')
  b.block((0,.018+s*.257,.138),(.901,.053,.18),'Wine')
 b.plate((0,-.269,.11),(.381,.02,.101),'Gold')
 with b.moving('Lid',(0,.28,.226),lambda t:-98*pulse(t,.015,.24,.77,.984),X):
  b.block((0,.027,.269),(.933,.534,.098),'Rose',.019)
  b.oval((0,.029,.219),(.267,.201,.018),'Nickel')
 b.mount((0,0,.189),.173,.218,.053,'Gold')
 with b.moving('Pedestal',(0,0,.116),lambda t:360*smooth(t/.75),UP,move=lambda t:(0,0,.274*pulse(t,.207,.336,.651,.77)),size=lambda t:.35+.65*pulse(t,.201,.38,.672,.787)):
  b.dowel((0,0,.063), .046,.348,'Brass')
  b.dowel((0,0,.071),.151,.03,'Sea')
  b.rod2((0,0,.061),(0,0,.249),.017,'Steel')
  b.star((0,0,.224),.142,.036,'Amber')
  b.disc((0,0,.221),.054,.063,'Gold')
 # A small key is visible as the box winds.
 b.dowel((0,0,.094),.038,.171,'Steel')
 b.dowel((.487,0,.144),.018,.151,'Gold',X)
 with b.moving('Key',(.54,0,.144),lambda t:720*smooth(t/.204),X):
  b.rod2((.544,-.069,.144),(.544,.069,.144),.009,'Gold')
  for s in SIDES:b.loop((.544,.073*s,.144),.059,.012,'Brass',X)
def gown(b):
 x=-.114
 b.dowel((x,0,.049),.207,.098,'Teak2')
 b.dowel((x,0,.383),.029,.607,'Gold')
 with b.moving('Dress',(x,0,.469),lambda t:78*beat(t),UP):
  b.lathe((x,0,.219),[(0,.297),(.037,.284),(.39,.123),(.543,.161),(.653,.219),(.691,.116),(.726,.078)],['Cream','Rose','Petal','Rose','Petal','Cream'],n=18)
  b.dowel((x,0,.975),.048,.166,'Teak2')
  b.oval((x,0,1.056),.059,'Honey')
  b.dowel((x,0,.635),.144,.071,'Wine')
  for j in range(3):b.peb((x,-.154-j*.022,.716+j*.059),.016,'Gold')
  for i in range(9):
   with b.local((x,0,.249),yaw=i*40):b.rod2((0,-.28,0),(0,-.117,.355),.015,'Rose')
 spool(b,(.609,.09,.152),1,'Wine')
 jar(b,(-.723),.042,'Sea',.91)
def cones(b):
 stand(b,0,.034,.999,.546,'Rose',.226)
 b.block((0,.156,.513),(.806,.235,.753),'Cream',.038)
 b.plate((0,.03,.777),(.772,.033,.116),'Petal')
 for i in [-1,0,1]:
  x=i*.242
  b.dowel((x,-.129,.337),.041,.226,'Honey',UP)
  b.cyl((x,-.129,.441),.027,.293,'Cork',n=12,r2=.111)
  b.oval((x,-.129,.608),(.11,.108,.112),pick(['Cream','Berry','Pistachio'if 'Pistachio'in P else 'Flake'],i))
  with b.moving('Cherry'+str(i),(x,-.129,.799),move=lambda t,i=i:(0,0,-.046*pulse(t,.118*(i+1),.239+.108*(i+1),.679,.892))):
   b.rod2((x,-.128,.811),(x,-.174,.973),.009,'Ivy')
   b.peb((x,-.129,.799),.049,'Poppy')
   b.rod2((x,-.129,.84),(x+.024,-.114,.909),.009,'Ivy',.006)
 b.block((0,-.179,.937),(.841,.051,.071),'Rose')
 for s in SIDES:b.rod2((s*.372,.153,.855),(s*.372,-.16,.931),.019,'Brass')
def optician(b):
 stand(b,0,.013,.811,.453,'Wedge')
 b.dowel((0,.114,.392),.029,.653,'Gold')
 b.disc((0,0,.654),.061,.241,'Gold')
 b.rod2((-.279,-.035,.678),(.279,-.035,.678),.019,'Gold')
 for s in SIDES:
  x=s*.313
  b.loop((x,0,.557),.232,.029,'Coffee',Y,n=24)
  b.disc((x,0,.557),.217,.019,'Glazing',Y,n=24)
  b.rod2((x,0,.768),(x,-.01,.939),.022,'Gold')
  b.disc((x,-.038,.915),.036,.17,'Brass')
  with b.moving('Filter'+str(s),(x,-.114,.917),lambda t,s=s:-s*63*pulse(t,.061+.05*s,.302,.622+.097*s,.952)):
   b.rod2((x,-.114,.923),(x,-.11,.727),.018,'Gold')
   b.loop((x,-.11,.551),.209,.018,'Gold',Y,n=20)
   b.disc((x,-.113,.551),.199,.029,'WaterTint',Y,n=20)
def bonbons(b):
 stand(b,.0,.01,.811,.477,'Brick',.083)
 b.lathe(Z,[(.081,.218),(.181,.223),(.296,.154),(.358,.248),(.39,.245)],'Red')
 b.disc((0,-.205,.183),.086,.074,'Gold')
 with b.moving('Coin',(0,-.248,.182),lambda t:180*pulse(t,.123,.373,.558,.691),Y):
  b.block((0,-.245,.182),(.122,.038,.033),'Old')
 b.oval((0,0,.651),(.338,.296,.319),'Glazing')
 b.dowel((0,0,.951),.198,.053,'Brick')
 b.oval((0,0,1.016),.057,'Gold')
 for i in range(3):
  for j in range(7):
   p=circlepoint(0,0,.174,i*.418+j*TAU/7,.474+i*.113)
   b.oval(p,.079,pick(['Rose','Amber','Wedge','Cream','Ivy'],2*i+j),n=9,l=5)
 b.block((.326,-.014,.168),(.251,.118,.099),'Gold')
 b.block((.463,-.038,.089),(.234,.199,.032),'Teak')
 with b.moving('Sweet',(.153,-.01,.141),move=lambda t:(.325*pulse(t,.29,.512,.72,.968),0,0)):
  b.peb((.149,-.011,.164),.061,'Amber')
STORIES=[
 ('Closing time','The barber carries the folded towels as the sign turns over.',barber),
 ('Last sale','An indicator pops up, then the till opens.',till),
 ('By the ounce','Two hanging pans settle with an apple and a weight.',balance),
 ('Night ticket','A brass lever feeds a printed ticket forward.',tickets),
 ('Hat shop','A feathered hat tips on its display stand.',hat),
 ('A small surprise','A gilded star rises from a winding box. Silent animation.',musicbox),
 ('Final fitting','A ribboned dress form turns to show the seams.',gown),
 ('Cherry on top','An ice cream display lowers three cherries in order.',cones),
 ('The optician','Two trial lenses swing over a pair of frames.',optician),
 ('Sweet tooth','A turn of the coin wheel sends a sweet into the tray.',bonbons)]
