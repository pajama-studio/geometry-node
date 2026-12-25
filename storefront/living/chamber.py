"""Silent instrument miniatures for the loft. No playing data or audio."""
from mending import *
def assemble(b,j):globals()['victrola piano drum box bars accordion pendulum microphone cymbal amplifier'.split()[j]](b)
def victrola(b):
 b.footed(.172,.139,.039,.024,'Cherry')
 b.chamfer(vz(.048),(.428,.366,.042),'Walnut',.017,.006)
 b.chamfer(vz(.103),(.401,.342,.109),'Varnish',.013,.005)
 b.chamfer(vz(.161),(.427,.366,.028),'Beech',.013,.004)
 b.plate((0,-.173,.104),(.281,.011,.078),'Walnut',.016,.004)
 for j in range(7):b.plate((.036*(j-3),-.18,.104),(.013,.008,.051),'CopperLeaf',.006,.002)
 b.dowel((.231,.028,.108),.008,.083,'Brass',X,.002)
 b.rod2((.266,.028,.108),(.266,-.038,.074),.008,'CopperLeaf')
 b.dowel((.301,-.038,.074),.014,.077,'Walnut',X,.004)
 p=(-.037,-.004,.186)
 b.dowel(p,.147,.024,'Brass',UP,.004)
 b.dowel(zoff(p,.013),.142,.01,'LakePaint',UP,.003)
 b.dowel(zoff(p,.012),.007,.051,'Tarnish',UP,.002)
 with b.split('Record',p,(-.186,-.127,.129),order=.71):
  b.sleeve(zoff(p,.021),.006,.138,.008,'CoalBlack',UP,.002)
  for r in [.059,.089,.109,.126]:b.loop(zoff(p,.025),r,.0011,'HalfTone',UP)
  b.dowel(zoff(p,.027),.046,.011,'Fire',UP,.002)
 b.dowel((.139,.104,.221),.028,.122,'Tarnish',UP,.004)
 b.rodcurve([(.14,.104,.221),(.168,.047,.294),(.089,-.06,.251),(.054,-.072,.221)],.011,'Brass',14)
 b.disc((.055,-.07,.228),.022,.02,'Tarnish',Y,bev=.004)
 b.rodcurve([(.139,.104,.241),(.14,.1,.318),(.213,.154,.316),(.173,.12,.386)],(.018,.03),'CopperLeaf',16)
 with b.split('MorningGlory',(.175,.121,.376),(-.116,.103,.266),29,X,(.009,-.017,-.006),.19):
  with b.at((.18,.124,.371),axes=side_frame((-.37,-.72,.594))):
   # Double wall with a rolled lip. Eight shallow lobes and beaded ribs follow the flare.
   p=[(0,.028,0),(.067,.03,0),(.127,.049,.022),(.168,.078,.043),(.203,.128,.059),(.221,.189,.081),(.222,.202,.081),(.229,.199,.081),(.229,.185,.081),(.208,.12,.059),(.174,.071,.04),(.129,.041,.017),(.071,.022,.0),(0,.019,.0)]
   def pt(z,r,f,a):return (cos(a)*r*(1+f*cos(8*a)),sin(a)*r*(1+f*cos(8*a)),z+f*r*.39*cos(8*a))
   n=b.lod(80,48,24);rows=[[pt(*q,a)for a in graded(0,TAU,n)[:-1]]for q in p]
   b.loft(rows,['Tarnish','CopperLeaf','CopperLeaf','CopperLeaf','Crown','Brass','Gold','Brass','Crown','Crown','Crown','Tarnish','Tarnish','Tarnish'],soft=True,seal=False)
   b.rope(rows[6],.004,'Gold',closed=True)
   for i in range(8):b.rope([pt(*q,i*pi/4)for q in reversed(p[8:12])],.0025,'CopperLeaf')
def piano(b):
 b.footed(.208,.089,.094,.022,'Walnut')
 b.chamfer(vz(.115),(.473,.208,.061),'Cherry',.016,.006)
 b.plate((0,.032,.251),(.46,.134,.264),'Varnish',.019,.005)
 b.plate((0,-.036,.3),(.41,.014,.106),'Linden',.018,.003)
 b.plate((0,-.046,.3),(.364,.011,.068),'Cherry',.015,.003)
 for i in range(7):b.plate(((i-3)*.041,-.051,.298),(.012,.008,.043-.008*abs(i-3)),'Tarnish',.006,.002)
 for k in SIDES:
  b.chamfer((k*.217,-.082,.209),(.035,.169,.081),'Cherry',.008,.004)
  b.rod2((.183*k,-.023,.108),(.214*k,-.144,.188),.016,'Crown')
 with b.split('Keybed',(.0,-.082,.187),(.0,-.201,.057),5,UP,(.056,-.033,.0),.21):
  b.chamfer((0,-.089,.182),(.394,.166,.039),'Walnut',.01,.004)
  for i in range(15):
   x=(i-7)*.026
   b.chamfer((x,-.098,.211),(.024,.119,.022),'Ermine',.004,.002)
   if i%7 not in (2,6) and i!=14:b.chamfer((x+.013,-.074,.229),(.014,.074,.017),'Carbon',.004,.002)
 with b.split('PianoLid',vz(.387),(-.046,0,.127),order=.73):
  b.chamfer((0,.027,.388),(.489,.176,.033),'Walnut',.021,.005)
  b.plate((0,-.06,.386),(.291,.009,.01),'Crown',.004,.001)
def drum(b):
 b.dowel(vz(.099),.135,.179,'SealRed',UP,.007)
 b.sleeve(vz(.016),.117,.147,.032,'Tarnish',UP,.004)
 for i in range(12):
  a=i*TAU/12-pi*.5;z=.157 if i%2 else .029
  p=(cos(a)*.145,sin(a)*.145,z)
  q=(cos(a+TAU/12)*.145,sin(a+TAU/12)*.145,.186-z)
  b.rod2(p,q,.006,'Linden')
  b.oval(p,.012,'Brass')
 with b.split('Counterhoop',vz(.171),(.02,-.036,.171),13,Y,(.011,0,-.002),.21):
  b.sleeve(vz(.179),.131,.148,.033,'Crown',UP,.004)
  b.loop(vz(.19),.147,.004,'Tarnish',UP)
 with b.split('Drumhead',vz(.188),(0,0,.081),order=.7):
  b.dowel(vz(.185),.136,.014,'Ermine',UP,.003)
  b.loop(vz(.192),.105,.0015,'Linden',UP)
def box(b):
 b.plinth(.32,.236,.051,'Varnish',.019)
 b.chamfer(vz(.051),(.298,.212,.014),'LakePaint',.013,.003)
 b.plate((0,-.118,.031),(.084,.008,.032),'Brass',.008,.002)
 b.knob((0,-.122,.032),.011,'Tarnish',(0,-1,0))
 for k in SIDES:
  b.plate((k*.108,.019,.087),(.022,.121,.075),'Tarnish',.009,.003)
  b.dowel((.108*k,.019,.122),.021,.03,'Cast',X,.003)
 b.dowel((.0,.019,.121),.009,.295,'Brass',X,.002)
 with b.split('Barrel',(0,.019,.121),(-.061,.024,.113),order=.71):
  b.dowel((.0,.019,.121),.051,.183,'Crown',X,.004)
  for k in SIDES:b.dowel((.091*k,.019,.121),.056,.011,'Brass',X,.003)
  for j in range(14):
   with b.local((-.079+j*.012,.019,.121),tip=(j*6%7)*40):b.dowel(vz(.052),.004,.009,'CopperLeaf',UP,.001)
 with b.split('Comb',(-.082,-.067,.067),(.078,-.087,.071),-12,Y,(.003,.004,.006),.18):
  b.chamfer((0,-.071,.078),(.201,.039,.046),'Brass',.007,.004)
  for i in range(13):
   with b.local((-.073+i*.012,-.067,.099),tip=11):b.chamfer(vy(.017),(.009,.048,.006),'Blade',.002,.001)
  b.pads(.088,-.091,.077,.006)
 for k in SIDES:
  b.dowel((.121*k,.102,.066),.01,.066,'Brass',X,.003)
 with b.local((0,.102,.061),tip=-9):
  b.plate(vz(.108),(.316,.024,.214),'Walnut',.019,.005)
  b.plate((0,-.013,.109),(.278,.009,.173),'EnamelBlue',.014,.003)
  b.star((0,-.018,.108),.06,.007,'Celluloid',6)
  for k in SIDES:b.disc((.093*k,-.017,.111),.009,.005,'Brass',Y,bev=.001)
def bars(b):
 for k in SIDES:
  x=.184*k
  b.plate((x,0,.027),(.03,.154-.042*k,.054),'Walnut',.008,.003)
  b.rod2((-.205,.078*k,.048),(.205,.045*k,.048),.013,'Beech')
  b.rod2((-.203,.078*k,.06),(.202,.045*k,.06),.006,'Tarnish')
 for i in range(8):
  x=(i-3.5)*.051
  def bar():
   b.chamfer((x,0,.074),(.045,.225-.014*i,.024),['SealRed','Fox','Crown','Celluloid','Celery','TeaGreen','LakeBlue','EnamelBlue'][i],.012,.004)
   for k in SIDES:b.dowel((x,(.075-.004*i)*k,.087),.006,.01,'Brass',UP,.002)
  if i in (0,5):
   with b.split('LongBar'if i==0 else 'LooseBar',(x,.054,.074),(-.069,0,.087)if i==0 else(.065,-.072,.136),23 if i==5 else 0,UP,(.006,.004,.0195)if i==5 else Z,.21 if i==5 else .73):bar()
  else:bar()

def accordion(b):
 b.footed(.103,.041,.041,.016,'Walnut')
 b.plate(vz(.145),(.342,.13,.227),'Walnut',.016,.004)
 for i in range(13):
  b.chamfer(((i-6)*.021,0,.145),(.012,.153,.248),'Cherry',.005,.004)
  b.plate(((i-6)*.021,-.077,.145),(.008,.004,.218),'CopperLeaf',.003,.001)
 for k in SIDES:
  x=.182*k;p=(x,.016,.138)
  with b.split('Keys'if k>0 else 'BassButtons',p,(.134*k,0,.018),18 if k<0 else 0,Y,(-.016,0,.015)if k<0 else Z,.16 if k<0 else .66):
   b.plate((x,0,.149),(.101,.161,.245),'Whistle',.023,.008)
   b.plate((x,-.079,.149),(.081,.015,.211),'Cast',.013,.004)
   if k>0:
    for j in range(10):
     z=.062+.019*j
     b.plate((x,-.088,z),(.071,.012,.017),'Ermine',.004,.002)
     if j%7 in [0,1,3,4,5]and j<9:b.plate((x-.016,-.095,z+.009),(.044,.011,.009),'CoalBlack',.003,.002)
   else:
    for j in range(14):b.disc((x-.016+.03*(j%2),-.091,.061+j*.013),.008,.015,'Linden',Y,bev=.003)
    b.rodcurve([(-.217,.02,.07),(-.302,.021,.038),(-.304,.021,.26),(-.217,.02,.235)],.011,'Walnut',16)
def pendulum(b):
 b.plinth(.176,.12,.035,'Walnut',.014)
 # Narrow upright cabinet with the scale on its raked face.
 rows=[]
 for z,x,y in [(.028,.084,.056),(.044,.087,.055),(.288,.032,.031),(.301,.027,.029)]:
  rows.append([(u*x,v*y,z)for u,v in [(1,.91),(.95,1),(-.95,1),(-1,.91),(-1,-.91),(-.95,-1),(.95,-1),(1,-.91)]])
 b.loft(rows,'Varnish',soft=False)
 with b.local((0,-.043,.172),tip=-5.5):
  b.plate(Z,(.061,.013,.217),'Linden',.009,.003)
  for j in range(13):b.plate((0,-.007,-.081+.014*j),(.031 if j%3 else .048,.003,.003),'Tarnish',.001,.0005)
 b.dowel((0,-.058,.092),.023,.049,'Tarnish',Y,.005)
 with b.split('Pendulum',(0,-.079,.094),(-.03,-.096,.022),31,Y,(.005,0,.0),.2):
  b.plate((0,-.076,.174),(.011,.007,.211),'Brass',.004,.002)
  b.disc((0,-.081,.094),.016,.019,'Crown',Y,bev=.004)
  b.pin((0,-.091,.094),.009)
  with b.split('Weight',(0,-.08,.161),(.099,-.031,.022),-12,Y,(0,0,-.032),.69):
   b.plate((0,-.077,.161),(.052,.028,.031),'Cast',.005,.003)
   b.disc((0,-.091,.161),.011,.008,'Brass',Y,bev=.002)
def microphone(b):
 b.lathe(Z,[(0,.109),(.016,.117),(.029,.107),(.044,.051),(.05,.029),(.068,.024),(.385,.016),(.416,.024),(.438,.024)],['Cast','Hull','Cast','Cast','Tarnish','Blade','Tarnish','Brass'])
 b.arc(vz(.551),X,UP,.12,.121,.012,'CopperLeaf',169,371,b.lod(31,17,12))
 for k in SIDES:
  b.dowel((.106*k,0,.569),.014,.068,'Tarnish',X,.003)
  b.dowel((.127*k,0,.569),.024,.016,'Brass',X,.004)
 with b.split('Capsule',vz(.568),(0,-.005,.258),37,X,(0,.003,-.027),.12):
  b.plate(vz(.579),(.16,.122,.226),'Blade',.073,.014)
  b.plate((0,-.058,.586),(.142,.031,.187),'Hull',.059,.011)
  for j in range(8):
   z=.593+(j-3.5)*.02
   b.plate((0,-.074,z),(.154-.0036*(j-3.5)**2,.014,.009),'Blade',.004,.002)
  with b.split('Badge',(0,-.086,.579),(.056,-.094,-.014),order=.68):
   b.plate((0,-.083,.581),(.019,.012,.171),'Brass',.007,.002)
   b.disc((0,-.091,.57),.023,.017,'Whistle',Y,bev=.004)
   b.star((0,-.1,.57),.016,.004,'Crown')
def cymbal(b):
 for u,v in circ(3,pi/2):
  b.dowel((u*.181,v*.181,.014),.019,.028,'Carbon',UP,.005)
  b.rod2((u*.18,v*.18,.021),vz(.184),.009,'Blade')
  b.rod2((u*.092,v*.092,.098),vz(.058),.006,'Tarnish')
 b.lathe(vz(.034),[(0,.025),(.022,.024),(.031,.015),(.165,.015),(.177,.022),(.194,.022),(.201,.011),(.464,.011),(.491,.017)],['Cast','Tarnish','Steel','Blade','Cast','Tarnish','Blade','Cast'])
 b.dowel(vz(.524),.005,.113,'Brass',UP,.001)
 b.dowel(vz(.525),.02,.014,'Cast',UP,.005)
 with b.split('Cymbal',vz(.529),(.032,0,.161),17,Y,(.002,0,-.003),.23):
  b.lathe(vz(.504),[(.024,.006),(.023,.027),(.021,.039),(.013,.052),(.005,.063),(.002,.083),(-.004,.156),(-.01,.21),(-.009,.216),(-.005,.215),(.002,.156),(.009,.082),(.013,.061),(.026,.045),(.03,.028),(.031,.006)],['Tarnish']*8+['Gold','Brass','Brass','Brass','Crown','Crown','Gold','Tarnish'],seal=False)
  for r,z in [(.144,.507),(.151,.506),(.2,.501)]:b.loop(vz(z),r,.0012,'Crown',UP)
 with b.split('WingNut',vz(.549),(-.014,0,.219),order=.11):
  b.dowel(vz(.545),.019,.019,'Walnut',UP,.006)
  b.dowel(vz(.558),.009,.029,'Brass',UP,.003)
  for k in SIDES:b.rod2(vz(.556),(.026*k,0,.569),.005,'Tarnish',.008)
def amplifier(b):
 b.footed(.173,.079,.03,.018,'Cast')
 b.plate(vz(.221),(.47,.241,.4),'Hull',.039,.013)
 b.plate((0,-.12,.19),(.411,.018,.282),'Carbon',.018,.005)
 b.disc((0,-.133,.189),.121,.021,'HalfTone',Y,bev=.005)
 b.disc((0,-.145,.189),.047,.009,'CopperLeaf',Y,bev=.002)
 b.plate((0,-.122,.368),(.407,.024,.052),'Tarnish',.011,.004)
 for j in range(4):
  b.disc((-.159+.059*j,-.144,.368),.017,.026,'Ermine',Y,bev=.004)
  b.rod2((-.159+.059*j,-.157,.368),(-.168+.059*j,-.158,.379),.002,'Cast')
 b.disc((.153,-.132,.372),.011,.021,'Fire',Y,bev=.004)
 with b.split('DustScreen',(-.182,-.142,.313),(0,-.166,.036),7,Y,(0,-.012,-.003),.22):
  for k in SIDES:
   b.plate((.195*k,-.14,.19),(.024,.034,.278),'Varnish',.009,.004)
   b.plate((0,-.141,.19+.13*k),(.39,.033,.018),'Beech',.007,.002)
   for j in SIDES:b.pin((.195*k,-.157,.19+.124*j),.007)
  for i in range(19):b.dowel((-.176+.0195*i,-.15,.19),.005,.251,'Linden',UP,.001)
  for i in range(11):b.dowel((0,-.155,.08+.022*i),.003,.374,'CopperLeaf',X,.001)
 with b.split('Bail',vz(.413),(.046,.003,.117),order=.71):
  b.rodcurve([(-.111,0,.421),(-.109,0,.504),(.109,0,.504),(.111,0,.421)],.014,'Walnut',16)
  for k in SIDES:b.chamfer((.112*k,0,.421),(.058,.056,.023),'Tarnish',.008,.003)

