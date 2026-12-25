def parcel(b,p):
 with b.local(p):
  b.chamfer((0,0,.027),(.246,.164,.054),'Chestnut',.018,.005)
  b.chamfer((0,0,.055),(.253,.17,.016),'BambooTip',.017,.003)
  b.chamfer((0,0,.033),(.089,.172,.067),'VermilionCloth',.012,.004)
  b.chamfer((0,0,.033),(.257,.017,.069),'Cream',.007,.002)
  b.peb((0,0,.072),.012,'Gold')
  for k in SIDES:
   with b.local((k*.024,0,.076),roll=-k*18,s=(1,.54,1)):
    b.loop(Z,.024,.004,'VermilionCloth',UP)
def lift(b):
 seat(b,.56,.396,h=.051)
 for k in SIDES:
  x=.201*k
  b.plate((x,.106,.462),(.041,.074,.839),'JadePan',.019,.006)
  b.disc((x,.043,.446),.013,.796,'Brass',UP)
  for z in (.077,.833):b.plate((x,.071,z),(.062,.123,.047),'Teak',.016,.003)
 b.chamfer((0,.116,.877),(.492,.084,.047),'JadePan',.023,.005)
 b.plate((0,.116,.451),(.343,.031,.78),'Teak',.012,.004)
 for z in (.197,.437,.678):
  b.plate((0,.093,z),(.318,.023,.224),'Chestnut',.016,.004)
  b.plate((0,.082,z),(.297,.011,.209),'Teak',.013,.003)
 distance=lambda t:.528*glide(t)
 with mover(b,'ServiceLift',(0,0,.114),move=lambda t:(0,0,distance(t))):
  b.chamfer((0,-.047,.128),(.373,.214,.041),'VermilionPan',.021,.004)
  for k in SIDES:
   b.sleeve((k*.201,.043,.143),.0134,.023,.072,'Brass',bead=.003)
   b.block((k*.176,-.034,.149),(.019,.18,.041),'Chestnut',.006)
  parcel(b,(0,-.057,.147))
  b.block((0,.041,.154),(.094,.023,.034),'Gold',.004)
 b.rod2((.121,.111,.877),(.121,.111,1.109),.014,'Teak')
 b.disc((.121,.073,1.089),.014,.094,'IronPan',Y)
 with mover(b,'ChainWheel',(.121,.056,1.089),lambda t:distance(t)/.15/DEG,Y):
  with b.local((.121,.056,1.089)):
   b.loop(Z,.15,.012,'Brass',Y)
   b.disc(Z,.032,.033,'Chestnut',Y)
   for i in range(5):
    v=(cos(i*TAU/5),0,sin(i*TAU/5));b.rod2(scale(v,.023),scale(v,.15),.007,'Gold')
 # Separate hoist and return segments are cut at the wheel's tangent points.
 with b.group('LoadEye',(0,.0,.148),parent='ServiceLift'):
  b.bend([(0,.047,.154),(-.025,.054,.156),(-.029,.056,.174)],.008,'Brass')
 with mover(b,'ReturnMass',(.271,.056,.665),move=lambda t:(0,0,-distance(t))):
  b.disc((.271,.056,.665),.021,.094,'IronPan',UP)
  b.disc((.271,.056,.678),.023,.022,'Brass',UP)
 for k in SIDES:
  start=lambda t,k=k:(.121+k*.15,.056,.709-distance(t) if k>0 else .173+distance(t))
  with reach(b,'LiftRope'+str(k),start,(.121+k*.15,.056,1.089))as length:b.rod2(Z,(0,0,length),.0043,'Hemp')
def hatchway(b):
 w=1.112
 b.chamfer((0,-.082,.042),(w+.104,.467,.084),'Teak',.039,.007)
 b.block((0,.089,.353),(w,.046,.572),'Chestnut')
 b.plate((0,.061,.358),(w-.048,.021,.516),'BambooTip',.019,.004)
 b.plate((0,.044,.428),(.526,.025,.315),'JadePan',.018,.004)
 b.disc((0,.027,.416),.121,.026,'PlumPot')
 b.disc((0,.009,.416),.108,.019,'VermilionPan')
 crest(b,(0,-.002,.418),.077)
 for k in SIDES:
  b.block((k*.549,0,.385),(.068,.261,.644),'Chestnut')
  b.block((k*.284,.023,.374),(.04,.114,.609),'Teak')
  b.plate((k*.384,-.044,.379),(.211,.043,.59),'CobaltBowl',.009,.004)
  b.block((k*.465,-.076,.399),(.042,.037,.565),'Teak')
  for z in [.213,.406,.599]:b.block((k*.381,-.069,z),(.209,.038,.024),'Teak')
 for z in [.093,.63]:
  b.block((0,-.126,z),(w,.083,.039),'Chestnut')
  b.rod2((-.563,-.143,z),(.563,-.143,z),.011,'Brass')
 b.chamfer((0,-.022,.686),(1.221,.371,.088),'JadePan',.049,.015)
 b.block((0,-.206,.674),(1.144,.022,.027),'Gold')
 for k in SIDES:
  with mover(b,'Panel'+str(k),(k*.129,-.142,.36),move=lambda t,k=k:(k*.247*pulse(t,.027,.293,.755,.984),0,0)):
   for i in SIDES:
    b.disc((k*.129+i*.082,-.141,.61),.0102,.021,'Brass',Y,bev=.001)
   b.plate((k*.129,-.142,.371),(.251,.039,.474),'Teak',.012,.004)
   b.plate((k*.129,-.164,.361),(.219,.011,.447),'Chestnut',.007,.002)
   for j in range(8):
    b.plate((k*.129,-.17,.181+j*.052),(.199,.012,.046),'Teak',.005,.002)
   b.disc((k*.042,-.182,.343),.024,.027,'Gold')
 for k in SIDES:b.chamfer((k*.124,-.133,.104),(.029,.356,.043),'Steel',.009,.003)
 with mover(b,'SupperSlide',(0,0,.149),move=lambda t:(0,-.229*pulse(t,.307,.471,.595,.744),0)):
  b.chamfer((0,-.036,.14),(.343,.168,.033),'PlumPot',.024,.006)
  parcel(b,(0,-.036,.156))


from crockery import *
def hatch(b,j):[signal,tram,curtain,lift,hatchway][j](b)
def crest(b,p,r,m='Pearl'):
 with b.local(p,s=r):
  b.bend([(-.83,0,-.134),(-.54,0,-.59),(0,0,-.731),(.54,0,-.59),(.83,0,-.134)],.097,m)
  b.rod2((-.93,0,-.077),(.93,0,-.077),.094,m)
  for k in [-1,0,1]:
   with b.local((k*.497,0,.268)):
    b.bend([(-.06,0,0),(.049,0,.183),(-.082,0,.43)],.069,m)
def signal(b):
 seat(b,.462,.218,'Chestnut','Brass',.045)
 x=.108;y=-.016
 b.lathe((x,y,.043),[(0,.081),(.015,.092),(.028,.092),(.037,.081),(.047,.073)],['IronPan','Brass','JadePan','IronPan'])
 b.rod2((x,y,.082),(x,y,.168),.005,'Steel')
 b.bell((x,y,.089),.077,.07,'Brass')
 with mover(b,'Plunger',(x,y,.164),move=lambda t:(0,0,-.016*(peak(t,.192,.091)+peak(t,.344,.072)))):
  b.rod2((x,y,.145),(x,y,.187),.007,'Steel')
  b.disc((x,y,.186),.02,.009,'VermilionPan',UP)
 x=-.087
 b.plate((x,.052,.176),(.204,.084,.277),'JadePan',.034,.008)
 b.plate((x,.012,.191),(.166,.019,.166),'Brass',.027,.003)
 b.disc((x,-.007,.195),.07,.032,'CoalPan',Y)
 b.disc((x,-.028,.195),.061,.017,'VermilionPan',Y)
 crest(b,(x,-.037,.195),.044)
 for k in SIDES:
  q=(x+.071*k,-.051,.195)
  b.disc(q,.008,.168,'Gold',UP)
  for z in [.118,.272]:b.rod2((q[0],-.056,z),(q[0],.034,z),.008,'Gold')
  with mover(b,'TokenDoor'+str(k),q,lambda t,k=k:k*96*pulse(t,.166,.263,.782,.943),UP):
   b.plate((x+.035*k,-.051,.195),(.067,.008,.136),'CobaltBowl',.014,.002)
   b.disc((x+.012*k,-.057,.195),.008,.01,'Pearl',Y)
 b.plate((x,-.002,.076),(.124,.029,.044),'IronPan',.014,.004)
 b.block((x,-.017,.077),(.102,.007,.011),'Pitch',.002)
 with mover(b,'Chit',(x,-.016,.077),size=lambda t:(1,.144+.856*pulse(t,.312,.513,.708,.901),1)):
  b.chamfer((x,-.055,.077),(.086,.081,.004),'Pearl',.007,.001)
  for j in range(4):b.block((x,-.061-j*.008,.079),(.043+.014*(j%2),.003,.0026),'Indigo',.0006)
def sushi(b,p,j=0):
 with b.local(p):
  b.oval((0,0,.012),(.042,.023,.016),'Pearl')
  b.oval((0,0,.028),(.048,.026,.01),['Prawn','Yolk','ShellPink'][j])
  if j==1:b.chamfer((0,0,.029),(.016,.053,.021),'Nori',.005,.003)
  else:
   for i in [-1,0,1]:
    with b.local((i*.017,0,.036),yaw=13):b.oval(Z,(.002,.019,.002),'Fat')
def tram(b):
 b.chamfer((0,0,.023),(1.239,.273,.046),'JadePan',.065,.007)
 for j in range(17):b.block(((j-8)*.071,0,.048),(.039,.185,.018),'Teak' if j%2 else 'Oak',.004)
 for k in SIDES:
  b.block((0,k*.059,.062),(1.171,.014,.013),'Steel',.002)
  b.chamfer((k*.582,0,.086),(.039,.141,.069),'VermilionPan',.014,.005)
  for a in SIDES:b.disc((k*.558,a*.059,.093),.018,.017,'CoalPan',X)
 f=lambda t:.334*beat(t,1,-.25)
 with mover(b,'TableTram',(0,0,.086),move=lambda t:(f(t),0,0)):
  for k in SIDES:
   x=k*.137;p=(x,0,.1)
   b.disc(p,.009,.176,'IronPan',Y)
   with mover(b,'Wheel'+str(k),p,lambda t:f(t)*180/pi/.032,Y):
    for j in SIDES:
     b.disc((x,.059*j,.1),.032,.03,'CoalPan',Y,n=b.lod(28,18,14))
     b.disc((x,.076*j,.1),.023,.006,'Brass',Y,bev=.001)
     b.disc((x-.012,.08*j,.1),.006,.007,'VermilionPan',Y,bev=.001)
   b.block((x,0,.118),(.049,.07,.048),'Chestnut',.007)
  b.chamfer((0,0,.1565),(.397,.189,.044),'VermilionPan',.023,.006)
  b.chamfer((0,0,.18),(.411,.206,.018),'Teak',.019,.006)
  for k in SIDES:
   b.disc((k*.2,0,.155),.018,.014,'LightBulb',X)
   z=saucer(b,(k*.101,0,.188),.083,'Pearl','BlueTile')
   for j in SIDES:sushi(b,(k*.101,j*.032,z-.001),(k+j+2)//2)
def curtain(b):
 for k in SIDES:
  x=k*.469
  b.chamfer((x,0,.026),(.118,.286,.052),'Chestnut',.018,.006)
  b.block((x,0,.354),(.057,.063,.626),'Teak')
  b.block((x,0,.111),(.072,.079,.141),'JadePan')
  b.disc((x,0,.133),.044,.015,'Brass',UP)
 b.rod2((-.54,0,.616),(.54,0,.616),.016,'BambooEdge')
 for k in SIDES:b.peb((k*.544,0,.616),.026,'Brass')
 b.block((0,0,.687),(1.095,.116,.063),'CobaltBowl',.016)
 b.block((0,-.058,.689),(1.116,.024,.023),'Gold',.005)
 b.disc((0,-.062,.689),.071,.038,'VermilionPan',Y);crest(b,(0,-.082,.689),.05)
 for j in range(4):
  x=(j-1.5)*.216;pt=(x,0,.612)
  f=lambda t,j=j:-(4+[14,71,63,14][j]*pulse(t,.083+.041*j,.318+.04*j,.521+.026*j,.858+.033*j))
  with mover(b,'Drape'+str(j),pt,f,X):
   for k in SIDES:b.sleeve((x+k*.067,0,.616),.015,.027,.041,'DinerApron',X,bead=.001)
   m='DinerApron' if j in(0,3)else 'VermilionCloth'
   b.plate((x,-.016,.449),(.207,.014,.311),m,.013,.002)
   for k in SIDES:b.plate((x+k*.094,-.023,.451),(.006,.004,.288),'Cream',.002,.0004)
   b.plate((x,-.022,.314),(.2,.008,.012),'Cream',.005,.001)
   if j in (0,3):
    for a in [-1,0,1]:b.disc((x,-.026,.449+.052*a),.013,.008,'Wheat',Y,bev=.002)
   else:crest(b,(x,-.024,.438),.075)
 b.rod2((.351,-.045,.66),(.351,-.139,.652),.009,'Brass')
 with mover(b,'WelcomeBell',(.351,-.137,.652),lambda t:34*beat(t,4)*pulse(t,.094,.419,.74,.956),Y):
  b.rod2((.351,-.137,.65),(.351,-.137,.567),.004,'Hemp')
  b.bell((.351,-.137,.514),.043,.056,'Pearl')
  b.peb((.351,-.137,.509),.012,'Brass')

