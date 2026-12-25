"""The toy hospital. Small turned figures, cotton hoods and lacquered beech."""
from mending import *
def assemble(b,j):globals()['rocking duck train rocket clown pram racer gate tin door'.split()[j]](b)
def rocking(b):
 # Separate each of the two bowed skids at the low crosspieces.
 for k in SIDES:
  y=.097*k
  for t in SIDES:
   p=(.156*t,y,.038)
   b.rod2((.073*t,.042*k,.218),p,.028,'Beech',.018)
   b.plate(p,(.066,.043,.053),'Cherry',.013,.003)
  with b.split(hand(k)+'Rocker',(0,y,.023),(0,.155*k,0),11 if k<0 else 0,UP,order=.18):
   rails=[(u,y,.018+.068*(u/.333)**2)for u in graded(-.333,.333,b.lod(26,14,8))]
   b.rope(rails,.018,'LakePaint')
   for p in rails[::len(rails)-1]:b.oval(p,.023,'Crown')
  b.rod2((.156*k,-.101,.043),(.156*k,.101,.043),.014,'CopperLeaf')
 b.oval(vz(.226),(.184,.087,.096),'Linden')
 b.oval((.115,0,.304),(.086,.064,.126),'Beech')
 b.oval((.161,0,.395),(.093,.068,.075),'Linden')
 b.oval((.229,0,.367),(.065,.056,.048),'Ermine')
 for k in SIDES:
  b.oval((.197,.058*k,.413),(.012,.008,.013),'Carbon')
  b.oval((.122,.037*k,.463),(.022,.019,.051),'Beech')
  b.oval((.265,k*.041,.371),(.008,.006,.007),'Snuff')
 b.rodcurve([(.09,0,.433),(.056,0,.406),(.046,0,.358),(.031,0,.289)],(.032,.024),'Cherry',11)
 b.rodcurve([(-.132,0,.247),(-.236,0,.281),(-.18,0,.142),(-.274,0,.144)],(.018,.024),'Varnish',12)
 b.dowel((.118,0,.344),.013,.272,'TeaGreen',Y,.007)
 with b.split('Saddle',(-.034,0,.287),(-.084,-.153,.147),order=.75):
  b.oval((-.046,0,.289),(.114,.114,.041),'SealRed')
  b.rod2((-.132,-.079,.314),(-.132,.079,.314),.025,'Cherry')
  for s in SIDES:b.oval((-.043,.098*s,.26),(.055,.016,.05),'SealRed')
def wheels(b,sx,sy,r,dy,zipID=-1):
 for k in SIDES:
  p=(k*sx,0,r)
  b.dowel(p,.012,2*sy+dy*.67,'Cast',Y,.003)
  for j in SIDES:
   idx=int(k>0)+2*int(j>0)
   def tire():b.wheel((k*sx,j*sy,r),r,Y,'Fire','Linden',dy)
   if idx==zipID:
    with b.split('LooseWheel',(k*sx,j*sy,r),(0,-.123,.018),14,UP,(.006,-.009,0)):tire()
   else:tire()
def duck(b):
 wheels(b,.081,.077,.043,.023)
 b.chamfer(vz(.068),(.231,.134,.049),'LakePaint',.033,.01)
 b.oval(vz(.135),(.143,.09,.089),'Celluloid')
 b.oval((.078,0,.234),.082,'Celluloid')
 for j in SIDES:
  b.oval((.116,.067*j,.249),(.011,.008,.012),'Carbon')
  with b.local((-.043,.078*j,.143),roll=11):
   b.oval(Z,(.089,.018,.05),'Topaz')
   b.oval((-.012,j*.014,.001),(.051,.005,.025),'Linden')
 b.rod2((-.115,0,.149),(-.169,0,.212),.025,'Celluloid',.009)
 with b.split('Bill',(.139,0,.218),(.113,0,0),34,Y,order=.11):
  b.oval((.168,0,.218),(.054,.053,.02),'Fox')
  b.oval((.168,0,.207),(.048,.05,.012),'Whistle')
  for j in SIDES:b.oval((.17,.016*j,.237),(.005,.004,.003),'Tarnish')
 with b.split('SpringKey',(-.062,0,.21),(0,0,.124),-14,Y,order=.77):
  b.dowel((-.062,0,.24),.007,.076,'Tarnish',UP)
  for x in [-.084,-.04]:b.loop((x,0,.279),.018,.005,'Brass')
def train(b):
 wheels(b,.123,.108,.062,.034)
 b.chamfer(vz(.087),(.424,.187,.056),'LakePaint',.014,.006)
 b.dowel((.059,0,.177),.076,.227,'EnamelBlue',X,.008)
 for x in [.031,.102,.157]:b.dowel((x,0,.177),.079,.012,'Brass',X,.003)
 b.dowel((.173,0,.177),.062,.019,'Cast',X,.004)
 b.dowel((.185,0,.177),.027,.013,'Ermine',X,.003)
 b.plate((-.121,0,.15),(.161,.167,.083),'Whistle',.014,.004)
 for x in [-.187,-.061]:
  for y in [-.071,.071]:b.dowel((x,y,.234),.014,.133,'Fox',UP,.003)
 for x in [-.203,.206]:
  b.plate((x,0,.087),(.035,.216,.044),'Fire',.009,.003)
 b.loop((.228,0,.086),.019,.005,'Brass',UP)
 with b.split('Stack',(.095,0,.241),(.053,0,.1),18,Y,(.004,0,.001),.16):
  b.lathe((.095,0,.226),[(0,.027),(.044,.027),(.084,.051),(.094,.051),(.094,.033),(.08,.028),(.035,.015),(.0,.015)],['Cast','Cast','Brass','Brass','Cast','Carbon','Carbon','Cast'],seal=False)
 with b.split('CabRoof',(-.116,0,.295),(-.045,0,.115),order=.6):
  b.plate((-.121,0,.298),(.208,.214,.035),'Fire',.017,.005)
  b.plate((-.121,0,.316),(.157,.171,.019),'SealRed',.009,.004)
def rocket(b):
 # A tabletop tin space rocket on a bell-shaped motor. Round the ogive in profile.
 b.lathe(Z,[(0,.061),(.009,.061),(.037,.038),(.063,.028),(.075,.063)],['Cast','Blade','Blade','CopperLeaf'])
 b.lathe(vz(.057),[(0,.046),(.034,.068),(.114,.092),(.168,.098),(.219,.092),(.244,.082)],['LakePaint','Ermine','Ermine','Ermine','TeaGreen'])
 b.disc((0,-.093,.22),.051,.024,'Brass',Y,bev=.005)
 b.disc((0,-.111,.22),.041,.013,'Hull',Y,bev=.004)
 b.oval((0,-.118,.22),(.036,.012,.036),'LakeBlue')
 b.oval((.014,-.129,.232),(.01,.003,.006),'Ermine')
 for k in range(3):
  def fin():
   with b.local(vz(.047),yaw=k*120-27):
    with b.local((.089,0,.064),roll=27):b.plate(Z,(.054,.027,.16),'Fire',.026,.006)
    b.oval((.121,0,.058),(.022,.016,.036),'Fox')
  if k==0:
   with b.split('StarboardFin',(.067,-.036,.141),(.141,-.047,.038),-24,Y,(.006,0,.013),.16):fin()
  else:fin()
 with b.split('NoseCap',vz(.301),(0,0,.126),order=.75):
  b.lathe(vz(.292),[(0,.083),(.009,.083),(.023,.079),(.046,.069),(.073,.051),(.098,.028),(.112,.011),(.116,.004)],['Crown']+['Fire']*6)
  b.oval(vz(.404),.011,'Brass')
def clown(b):
 b.lathe(Z,[(0,.071),(.012,.084),(.035,.094),(.06,.091),(.089,.079),(.121,.066),(.15,.049),(.163,.052)],['Cast','LakePaint','LakePaint','EnamelBlue','EnamelBlue','EnamelBlue','Fire'])
 for z,y in [(.061,-.093),(.097,-.075),(.128,-.062)]:b.oval((0,y,z),.009,'Celluloid')
 b.dowel(vz(.158),.066,.019,'Ermine',UP,.006)
 b.oval(vz(.226),.076,'Marble')
 for k in SIDES:
  b.oval((k*.073,.008,.224),(.023,.038,.043),'Whistle')
  b.oval((k*.028,-.068,.24),(.006,.006,.011),'CoalBlack')
  b.oval((k*.044,-.059,.216),(.012,.004,.01),'Tulip')
  b.rod2((k*.043,0,.122),(k*.103,-.019,.084),.024,'LakePaint',.013)
  b.oval((k*.108,-.019,.078),.022,'Linden')
 b.arc((0,-.068,.212),X,UP,.023,.019,.003,'BerryPaint',208,332,10)
 with b.split('RoundNose',(0,-.077,.221),(0,-.101,.006),shift=(.005,0,-.009)):
  b.oval((0,-.077,.221),.018,'Fire')
 with b.split('PartyHat',vz(.277),(.041,.005,.116),37,Y,(.027,0,-.006),.7):
  b.lathe(vz(.271),[(0,.071),(.009,.073),(.013,.059),(.049,.038),(.062,.033),(.108,.007)],['Crown','Crown','Fire','Ermine','Fire'])
  b.oval(vz(.381),.019,'Celluloid')

def pram(b):
 wheels(b,.112,.105,.072,.027)
 for k in SIDES:
  for s in SIDES:b.rod2((s*.116,.067*k,.071),(-s*.149,.067*k,.179),.009,'Brass')
  b.rod2((-.16,k*.088,.179),(-.284,k*.088,.328),.009,'CopperLeaf')
 b.dowel((-.284,0,.328),.017,.217,'Walnut',Y,.004)
 b.plate(vz(.189),(.413,.196,.097),'LakeBlue',.045,.006)
 b.chamfer(vz(.237),(.423,.209,.029),'Crown',.042,.007)
 with b.split('Quilt',vz(.251),(0,-.157,.056),order=.59):b.oval(vz(.247),(.186,.094,.031),'BoneWhite')
 with b.split('FoldingHood',(.049,0,.236),(.059,.007,.17),-29,Y,order=.29):
  p=(.049,0,.236)
  # Narrow upholstered edges, fabric ribs and real end cheeks.
  for k in SIDES:
   b.disc((.049,k*.112,.236),.023,.025,'Brass',Y,bev=.003)
   b.pin((.049,k*.125,.236),.011,'Tarnish')
   with b.local((.049,k*.099,.236),tip=90):
    edge=[(0,0)]+[(.152*cos(a),.157*sin(a))for a in graded(.035,1.61,b.lod(19,10,6))]
    b.fan(edge,-.005,.01,'EnamelBlue')
  for i in range(3):
   a=i*.548;rows=[]
   for t in graded(a+.009,a+.541,b.lod(9,5,3)):
    r0=.1465;r1=.157+.003*sin((t-a)*pi/.548)
    rows.append([(.049+r*cos(t),y,.236+r*sin(t))for r,y in [(r0,-.096),(r1,-.096),(r1,.096),(r0,.096)]])
   b.loft(rows,'TeaGreen'if i==1 else 'LakePaint',soft=True)
   b.dowel((.049+.154*cos(a+.548),0,.236+.154*sin(a+.548)),.0099,.215,'Linden',Y,.004)
def racer(b):
 # Red wooden speedster with deep leather cockpit and a warmed brass grille.
 b.chamfer(vz(.069),(.396,.109,.032),'Cast',.011,.005)
 b.oval(vz(.111),(.24,.088,.071),'Fire')
 b.oval((-.065,0,.163),(.078,.061,.029),'Cherry')
 b.oval((-.056,0,.177),(.067,.052,.021),'Snuff')
 b.plate((-.108,0,.177),(.039,.115,.086),'Varnish',.017,.004)
 b.rod2((.04,0,.148),(.009,0,.204),.008,'Brass')
 b.loop((.009,0,.204),.034,.006,'CoalBlack',(.55,0,-1))
 b.rod2((.009,-.034,.204),(.009,.034,.204),.004,'Brass')
 for k in SIDES:
  b.dowel((.147*k,0,.065),.014,.292,'Blade',Y,.004)
  for j in SIDES:
   p=(.147*k,j*.114,.065)
   def roll():
    b.wheel(p,.065,Y,'Carbon','Crown',.046)
    b.disc((p[0],.139*j,p[2]),.026,.009,'Fox',Y,bev=.002)
   if j<0 and k>0:
    with b.split('SteeringWheel',p,(.017,-.137,.014),-24,UP,(.006,-.009,0),.18):roll()
   else:roll()
  b.disc((-.009,k*.086,.118),.035,.011,'Ermine',Y,bev=.004)
  with b.local((-.009,k*.091,.118),roll=11):
   b.plate(Z,(.008,.007,.046),'Cast',.004,.001)
  b.rod2((.107,k*.079,.126),(.214,k*.056,.126),.006,'Beech')
  b.oval((.213,k*.056,.128),.015,'Celluloid')
 with b.split('Grille',(.225,0,.107),(.125,0,.043),order=.7):
  with b.local((.221,0,.107),yaw=90):
   b.plate(Z,(.106,.034,.092),'CopperLeaf',.038,.006)
   for j in range(-2,3):b.plate((j*.015,-.016,0),(.008,.007,.058-.009*abs(j)),'Cast',.003,.002)
def gate(b):
 b.plinth(.506,.309,.028,'LakePaint',.017)
 for k in SIDES:
  b.plate((k*.117,.051,.127),(.095,.127,.209),'Beech',.01,.006)
  b.dowel((k*.185,0,.175),.064,.299,'Linden',UP,.007)
  b.dowel((k*.185,0,.309),.073,.037,'Crown',UP,.004)
  for i in range(6):
   with b.local((k*.185,0,.335),yaw=60*i):b.chamfer(vx(.055),(.034,.034,.034),'Linden',.008,.003)
  b.plate((k*.185,-.063,.243),(.022,.007,.066),'Walnut',.01,.002)
  b.dowel((k*.072,-.018,.051),.014,.037,'Tarnish',X,.003)
 b.plate((0,.049,.202),(.299,.129,.078),'Beech',.02,.005)
 b.dowel((0,-.019,.05),.009,.173,'Brass',X,.002)
 with b.split('Drawbridge',(0,-.019,.05),(0,-.151,.044),18,Y,(.003,-.004,.022),.21):
  with b.local((0,-.019,.05),tip=25):
   for i in range(-2,3):b.plate((i*.025,0,.073),(.023,.018,.158),'LakePaint',.005,.003)
   for z in [.013,.128]:
    b.plate((0,-.01,z),(.131,.009,.014),'CopperLeaf',.006,.002)
    for s in SIDES:b.pin((.049*s,-.015,z),.006)
 with b.split('Pennant',(.0,.036,.239),(.074,.001,.146),order=.83):
  b.dowel((0,.036,.313),.007,.169,'Tarnish',UP,.001)
  b.plate((.046,.035,.367),(.091,.008,.043),'Fire',.007,.003)
  b.oval((0,.036,.401),.012,'Gold')
def tin(b):
 for k in SIDES:
  b.chamfer((k*.049,-.018,.027),(.084,.127,.054),'Cast',.026,.008)
  b.dowel((k*.049,0,.089),.029,.091,'Blade',UP,.004)
  b.ridges((.049*k,0,.092),.031,.022,'Tarnish',UP,3)
 b.plate(vz(.189),(.192,.117,.15),'LakePaint',.029,.009)
 b.plate((0,-.059,.191),(.14,.019,.087),'Ermine',.015,.005)
 for i,m in enumerate(['Fire','Celluloid','Cerulean']):b.disc((-.041+.041*i,-.072,.19),.015,.014,m,Y)
 b.dowel(vz(.271),.037,.046,'Brass',UP,.007)
 with b.split('Helmet',vz(.287),(0,.01,.161),order=.76):
  b.plate(vz(.34),(.161,.127,.119),'EnamelBlue',.022,.009)
  b.plate((0,-.062,.312),(.076,.008,.015),'Hull',.006,.002)
  for k in SIDES:
   b.disc((.036*k,-.067,.351),.027,.019,'Crown',Y,bev=.005)
   b.disc((.036*k,-.079,.351),.016,.011,'Carbon',Y)
   b.oval((.039*k,-.086,.357),.005,'BoneWhite')
   b.disc((.081*k,0,.339),.031,.024,'Fox',X)
  b.rod2(vz(.38),(.012,0,.454),.006,'Blade')
  b.oval((.012,0,.454),.019,'Whistle')
 for k in SIDES:
  p=(.095*k,0,.231)
  b.dowel(p,.012,.054,'Brass',X,.004)
  def arm():
   with b.local(p,roll=-36*k):
    b.dowel((.019*k,0,0),.034,.052,'Fire',X,.008)
    b.dowel((.021*k,0,-.079),.021,.114,'Blade',UP,.006)
    b.dowel((.021*k,0,-.12),.025,.036,'Tarnish',UP,.003)
    b.arc((.021*k,0,-.158),X,UP,.027,.027,.01,'Cast',-47,227,20)
  if k==1:
   with b.split('LooseSocket',p,(.127,0,.023),30,Y,(.006,0,-.008),.15):arm()
  else:arm()
def door(b):
 b.footed(.131,.057,.046,.023,'Walnut')
 b.chamfer(vz(.058),(.337,.17,.048),'Varnish',.023,.007)
 b.chamfer(vz(.425),(.354,.19,.039),'Beech',.019,.007)
 b.plate((0,.067,.24),(.312,.023,.347),'Beech',.01,.004)
 b.chamfer(vz(.209),(.299,.133,.02),'Crown',.007,.002)
 for k in SIDES:
  b.chamfer((.147*k,0,.244),(.021,.151,.349),'Varnish',.009,.004)
  for h in [.113,.374]:b.dowel((k*.138,-.073,h),.009,.029,'Brass',UP,.003)
  with b.split(hand(k)+'Shutter',(.139*k,-.076,.112),(.097*k,-.103,.056),-13 if k<0 else 0,Y,(0,-.012,.001)if k<0 else Z,order=.31,twist=k*7):
   b.plate((.069*k,-.074,.244),(.136,.023,.318),'TeaGreen',.012,.004)
   b.plate((.069*k,-.086,.286),(.101,.009,.187),'Celery',.021,.004)
   b.plate((.069*k,-.086,.14),(.101,.008,.081),'LakePaint',.01,.003)
   b.knob((.028*k,-.089,.242),.012,'Brass',(0,-1,0))
   b.star((.072*k,-.092,.331),.026,.004,'Ermine')

