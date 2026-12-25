"""Shop counter and schoolroom tools. Dimensions in metres."""
from mending import *
def assemble(b,j):globals()['ink globe stapler stamp easel chalk press tray pencil cutter'.split()[j]](b)
def ink(b):
 b.plinth(.365,.207,.033,'Varnish',.042)
 b.chamfer((0,-.069,.035),(.288,.039,.008),'Snuff',.018,.003)
 b.dowel((0,-.069,.045),.007,.226,'Carbon',X,.004)
 b.rod2((.113,-.069,.045),(.141,-.069,.045),.007,'Gold',.001)
 for k in SIDES:
  p=(k*.092,.027,.035)
  b.dowel(p,.07,.018,'Brass',UP,.005)
  with b.split(hand(k)+'Inkwell',p,(.073*k,0,.09),27*k if k>0 else 0,Y,(0,0,.004)if k>0 else Z,.11 if k>0 else .69):
   b.chamfer((k*.092,.027,.068),(.095,.095,.063),'Indigo'if k>0 else 'Cherry',.021,.009)
   b.dowel((k*.092,.027,.101),.037,.026,'Tarnish',UP,.003)
   b.dowel((k*.092,.027,.115),.042,.019,'Crown',UP,.005)
   b.knob((k*.092,.027,.124),.014)
   b.plate((k*.092,-.021,.068),(.054,.004,.03),'PaperLeaf'if k>0 else 'Ermine',.011,.001)
   b.plate((k*.092,-.023,.068),(.04,.002,.005),'Tarnish',.002,.0006)
def patch(b,x,y,rx,ry,rot,nudge=0,c='Celery'):
 # Organic seas cut across short geodetic patches. Follow the globe at every vertex.
 with b.local(Z,tip=-y,yaw=x):
  rim=[]
  for t in graded(0,TAU,b.lod(28,17,11))[:-1]:
   f=1+.132*cos(t*4+.21+rot)+.082*sin(7*t-rot)+.1*sin(3*t+1.12)
   u=rx*cos(t)*f;v=ry*sin(t)*f
   rim.append((u*cos(rot)-v*sin(rot),u*sin(rot)+v*cos(rot)))
  def sea(r,f):
   return [scale(unit((a*f,-1,h*f)),r+nudge)for a,h in rim]
  steps=[sea(.121,.956),sea(.134,1.)]+[sea(.135,q)for q in ([.752,.501,.249]if b.detail else [.57,.28])]
  # Star fans permit concave coastlines without a hidden cap fold.
  n=len(rim);t=len(steps);vs=sum(steps,[])+[vy(-.117),vy(-.135-nudge)];fs=[]
  for j in range(n):
   k=(j+1)%n
   fs.extend([(t*n,k,j),(t*n+1,(t-1)*n+j,(t-1)*n+k)])
   for i in range(0,(t-1)*n,n):fs.append((i+j,i+k,i+k+n,i+j+n))
  b.raw(vs,fs,c,True)
def globe(b):
 b.lathe(Z,[(0,.105),(.014,.105),(.019,.098),(.034,.082),(.04,.056),(.051,.031),(.062,.021),(.101,.021),(.106,.03),(.119,.026)],['Walnut','Brass','Walnut','Varnish','Varnish','Crown','Tarnish','Brass','Tarnish'])
 b.dowel(vz(.118),.014,.043,'Cast',UP,.004)
 with b.split('Meridian',vz(.118),(-.041,.018,.135),-23,Y,(-.005,0,0),.15):
  with b.local(vz(.275),roll=18):
   b.loop(Z,.157,.008,'Brass',Y,68 if b.detail else 34)
   b.dowel(Z,.005,.337,'Tarnish',UP,.002)
   for k in SIDES:b.oval(vz(.164*k),.011,'Brass')
   with b.split('TerrestrialSphere',Z,(.129,-.201,.021),order=.55,axis=UP,twist=59):
    b.oval(Z,.131,'LakeBlue',n=b.lod(56,32,16),l=b.lod(30,19,11))
    for i,(x,y,u,v,a) in enumerate([(-16,26,.44,.291,.41),(-9,-15,.178,.322,.35),(48,32,.494,.25,-.13),(38,3,.226,.329,-.38),(78,-25,.242,.156,-.05),(27,28,.121,.191,.45),(4,45,.129,.102,-.29),(129,8,.35,.299,.18),(172,-22,.17,.265,.4),(-89,-18,.287,.356,-.62),(-115,31,.431,.238,.032)]):
     patch(b,x,y,u,v,a,(i%4)*.00052,['PaperLeaf','Celery','Sprout','Linden'][i%4])
    for a,h in [(8,-34),(27,-29),(87,5),(96,22),(-72,-38),(147,26)]:
     with b.local(Z,tip=-h,yaw=a):b.oval(vy(-.13),(.01,.006,.008),'Celery')
    b.loop(Z,.1318,.0019,'Ermine',UP)
def stapler(b):
 b.plinth(.276,.061,.019,'Cast',.022)
 b.chamfer((.081,0,.022),(.068,.048,.01),'Blade',.016,.003)
 for j in SIDES:
  b.plate((-.103,j*.023,.04),(.049,.012,.068),'EnamelBlue',.021,.003)
  b.dowel((.084,.007*j,.028),.002,.029,'HalfTone',X,.001)
 p=(-.104,0,.055)
 b.dowel(p,.01,.066,'Brass',Y,.003)
 with b.split('Magazine',p,(.037,-.057,.067),order=.6):
  with b.local(p,roll=-3):
   b.chamfer(vx(.108),(.232,.036,.021),'Blade',.009,.003)
   b.chamfer((.192,0,.001),(.026,.04,.026),'Steel',.006,.002)
   for i in range(5):b.plate(( .042+.023*i,-.018,.0),(.012,.0034,.005),'HalfTone',.002,.0005)
 with b.split('TopLever',p,(.004,0,.116),-21,Y,(0,-.004,.002),order=.2):
  with b.local(p,roll=-5):
   b.chamfer((.098,0,.023),(.25,.056,.038),'Whistle',.025,.009)
   b.chamfer((.138,0,.04),(.117,.049,.016),'SealRed',.023,.005)
   b.plate((.009,0,.002),(.051,.031,.037),'Tarnish',.012,.004)
def stamp(b):
 b.plinth(.161,.101,.025,'EnamelBlue',.016)
 b.chamfer(vz(.029),(.141,.088,.013),'Carbon',.013,.004)
 with b.split('LetterWheels',vz(.036),(.063,-.044,.087),order=.7):
  b.chamfer(vz(.04),(.111,.068,.019),'Whistle',.007,.003)
  b.dowel(vz(.061),.007,.109,'CopperLeaf',X,.002)
  for i in range(5):
   x=(i-2)*.019
   b.dowel((x,0,.061),.022,.015,'Cast',X,.002)
   for j in range(8):
    with b.local((x,0,.061),tip=j*45):b.chamfer(vz(.022),(.009,.008,.002),'Ermine',.002,.0006)
  for x in [-.054,.054]:b.plate((x,0,.069),(.01,.048,.061),'Brass',.005,.002)
  b.chamfer(vz(.096),(.121,.053,.014),'CopperLeaf',.01,.003)
  with b.split('Grip',vz(.103),(-.051,0,.103),-34,Y,(-.006,0,-.001),.26):
   b.lathe(vz(.097),[(0,.026),(.011,.029),(.02,.019),(.041,.015),(.06,.02),(.081,.034),(.095,.036),(.106,.032),(.114,.018)],['Brass','Brass','Walnut','Walnut','Varnish','Varnish','Varnish','Cherry'])
   b.dowel(vz(.213),.017,.006,'Ermine',UP,.002)
def easel(b):
 for k in SIDES:
  b.rod2((k*.181,-.07,.012),(k*.079,.046,.633),.018,'Beech',.014)
  b.chamfer((k*.181,-.07,.011),(.049,.05,.022),'Varnish',.011,.004)
 b.rod2((0,.235,.012),(0,.037,.579),.014,'Walnut')
 b.dowel((0,.234,.01),.021,.02,'Varnish',UP,.003)
 b.dowel((0,.035,.574),.017,.203,'Crown',X,.004)
 b.dowel((0,-.033,.214),.012,.343,'Varnish',X,.004)
 with b.split('Canvas',vz(.307),(-.056,-.181,.104),order=.73):
  with b.local((0,-.027,.383),tip=-10.5):
   b.plate(Z,(.372,.031,.332),'Linden',.01,.003)
   b.plate(vy(-.018),(.352,.011,.311),'Ermine',.005,.002)
   # Inlaid harbour study, no texture or borrowed illustration.
   b.disc((.079,-.024,.067),.047,.006,'Topaz',Y,bev=.002)
   for k in range(3):
    b.plate((.0,-.024-.0001*k,-.021-k*.048),(.316-k*.009,.005,.044),'DoveBlue'if k==0 else 'LakeBlue'if k==1 else 'EnamelBlue',.013,.001)
   b.plate((-.061,-.029,-.032),(.139,.007,.033),'Varnish',.016,.002)
   b.rod2((-.065,-.0265,-.028),(-.065,-.0265,.129),.004,'Tarnish')
   with b.local((-.066,-.025,.003),tip=90):
    b.fan([(-.07,0),(-.005,0),(-.005,.113)],-.002,.005,'Fox')
    b.fan([(.007,.01),(.058,.01),(.007,.087)],-.002,.005,'Celery')
 with b.split('Ledge',(.139,-.04,.217),(.073,-.134,-.087),-16,Y,(0,-.012,0),.15):
  b.chamfer((0,-.068,.214),(.446,.109,.023),'Cherry',.009,.004)
  b.plate((0,-.119,.221),(.442,.014,.039),'Crown',.009,.003)
  for k in SIDES:b.pin((k*.15,-.127,.222),.008)

def chalk(b):
 b.plinth(.523,.129,.034,'Walnut',.016)
 for k in SIDES:
  b.plate((.219*k,.018,.178),(.038,.042,.343),'Varnish',.009,.003)
  b.pin((.218*k,-.005,.068),.008,'CopperLeaf')
 with b.split('Slate',(.0,.013,.196),(0,-.147,.076),order=.76):
  b.plate((0,.014,.18),(.419,.027,.284),'Cast',.01,.004)
  # Schoolroom geometry. The markings stay pinned to the slate.
  b.loop((.089,.0001,.196),.071,.0038,'Ermine',Y)
  pts=[(-.153,0,.125),(-.029,0,.125),(-.048,0,.253)]
  for j,p in enumerate(pts):b.rod2(plus(p,vy(j*.0006)),plus(pts[j-1],vy(j*.0006)),.003,'DoveBlue')
  b.rod2((.021,-.0016,.196),(.159,-.0016,.196),.0028,'Celluloid')
 b.chamfer((0,-.02,.047),(.432,.082,.028),'Beech',.013,.005)
 b.dowel((-.122,-.04,.067),.007,.093,'Ermine',X,.002)
 b.plate((.069,-.032,.075),(.132,.047,.031),'Linden',.01,.003)
 b.plate((.069,-.032,.062),(.134,.049,.011),'Tarnish',.005,.002)
 with b.split('TopRail',(.218,.019,.33),(0,0,.131),-13,Y,(0,-.009,.004),.15):
  b.chamfer((0,.016,.336),(.482,.051,.038),'Linden',.015,.003)
  b.pads(.216,-.011,.335,.008)
def press(b):
 b.plinth(.408,.257,.042,'Cast',.019)
 for k in SIDES:
  x=k*.168
  b.lathe(vx(x),[(.037,.034),(.049,.036),(.063,.022),(.243,.019),(.257,.028),(.274,.025)],['Crown','CopperLeaf','EnamelBlue','Crown','CopperLeaf'])
  b.dowel((x,0,.299),.016,.049,'Tarnish',UP,.004)
 b.plate(vz(.28),(.396,.066,.046),'Cast',.016,.004)
 b.dowel(vz(.283),.041,.078,'Brass',UP,.005)
 b.dowel(vz(.251),.016,.249,'Blade',UP,.003)
 b.ridges(vz(.2123),.021,.015,'Tarnish',UP,10)
 b.chamfer(vz(.056),(.261,.202,.03),'Cherry',.018,.006)
 b.chamfer((.003,-.003,.082),(.245,.193,.028),'Ermine',.007,.002)
 b.chamfer(vz(.096),(.264,.201,.013),'Whistle',.006,.002)
 with b.split('Clamp',vz(.119),(0,-.195,.04),order=.78):
  b.chamfer(vz(.115),(.287,.22,.028),'EnamelBlue',.024,.004)
  b.dowel(vz(.137),.051,.032,'Tarnish',UP,.005)
 with b.split('PressHandle',vz(.378),(.0,.018,.127),-16,Y,(.053,0,0),.16):
  b.dowel(vz(.373),.011,.332,'Walnut',X,.003)
  b.dowel(vz(.371),.027,.052,'CopperLeaf',UP,.008)
  for k in SIDES:b.oval((k*.164,0,.373),.024,'Brass')
def tray(b):
 b.plinth(.338,.273,.029,'Varnish',.025)
 for k in SIDES:
  for j in SIDES:
   b.dowel((.143*k,.093*j,.119),.009,.218,'Brass',UP,.002)
   b.knob((.143*k,.093*j,.222),.014)
 for j in range(3):
  z=.036+.085*j
  def drawer():
   b.chamfer(vz(z),(.31,.247,.018),'Beech',.017,.004)
   b.plate((0,.114,z+.027),(.304,.017,.052),'Varnish',.01,.003)
   for k in SIDES:b.chamfer((.149*k,0,z+.026),(.017,.233,.049),'Walnut',.008,.003)
   b.plate((0,-.122,z+.009),(.154,.012,.031),'Tarnish',.006,.002)
   b.plate((0,-.129,z+.009),(.129,.004,.019),'Ermine',.006,.001)
   for s in range(j+1):
    with b.local((.011*(j-s),-.001,z+.012+.005*s),yaw=(j-s)*4):
     b.chamfer(Z,(.214,.156,.006),'PaperLeaf'if s==1 else 'Marble',.008,.001)
     if s==j:
      b.chamfer((.071,.05,.003),(.028,.034,.0016),'Fox'if j==2 else 'TeaGreen',.003,.0006)
  if j==0:drawer()
  else:
   with b.split(('MiddleTier'if j==1 else 'TopTier'),(-.143,0,z),(0,-.245,.012)if j==1 else (.07,0,.135),4.6 if j==2 else 0,shift=(0,-.013,.004)if j==2 else Z,order=.24 if j==2 else .73):drawer()
def pencil(b):
 b.plinth(.141,.103,.015,'Cast',.023)
 b.plate((.026,0,.089),(.084,.094,.155),'LakePaint',.023,.005)
 b.dowel(vz(.122),.046,.147,'TeaGreen',X,.006)
 b.dowel((-.075,0,.122),.04,.018,'Brass',X,.004)
 b.dowel((-.084,0,.122),.018,.01,'Carbon',X,.002)
 for i in range(7):
  y=.029*cos(i*TAU/7);z=.122+.029*sin(i*TAU/7)
  b.dowel((-.085,y,z),.004,.003,'Cast',X,.0007)
 with b.split('Drawer',(-.034,0,.046),(-.107,-.054,.019),order=.67):
  b.plate((-.036,0,.044),(.069,.089,.059),'Whistle',.012,.005)
  b.plate((-.036,-.043,.047),(.044,.004,.019),'Cherry',.006,.002)
  b.knob((-.071,0,.042),.011,'Crown',(-1,0,0))
 b.dowel((.079,0,.122),.009,.059,'Blade',X,.002)
 with b.split('Crank',(.096,0,.122),(.094,0,.036),-28,Y,(.004,-.005,0),.18):
  b.dowel((.094,0,.122),.021,.026,'CopperLeaf',X,.004)
  b.rod2((.094,0,.122),(.094,-.043,.046),.009,'Brass')
  b.dowel((.121,-.043,.046),.013,.063,'Cherry',X,.005)
def cutter(b):
 b.plinth(.367,.296,.029,'TeaGreen',.019)
 b.chamfer((-.013,0,.032),(.314,.271,.009),'Linden',.007,.002)
 b.plate((-.011,.114,.044),(.316,.018,.021),'Varnish',.005,.002)
 for i in range(14):b.chamfer((-.144+i*.021,.112,.054),(.002,.016 if i%5==0 else .009,.002),'Ermine',.0007,.00025)
 for k in range(3):b.chamfer((-.076+.082*k,-.101,.037),(.003,.055,.002),'Tarnish',.001,.0005)
 b.chamfer((.156,0,.035),(.019,.284,.021),'Blade',.008,.002)
 p=(.175,.129,.055)
 b.dowel(p,.019,.064,'Brass',X,.004)
 with b.split('Guard',(.113,0,.043),(-.124,0,.086),order=.64):
  b.chamfer((.112,0,.043),(.047,.236,.017),'EnamelBlue',.01,.003)
  for k in SIDES:b.dowel((.113,k*.089,.053),.009,.014,'Brass',UP,.003)
 with b.split('CutterArm',p,(.141,0,.093),-18,UP,(.004,.003,.007),.13):
  with b.local(p,tip=-16):
   b.chamfer((.002,-.134,0),(.017,.279,.029),'Cast',.007,.005)
   b.chamfer((.001,-.137,-.015),(.011,.26,.013),'Blade',.005,.002)
   b.dowel((.002,-.309,0),.022,.113,'Fire',Y,.009)

