"""Broth, noodles, a press and a folding iron. Table-top scale."""
from crockery import *
def noodle(b,j):[ramen,rollers,dip,broth,press][j](b)
def ramen(b):
 top=pressed(b,.459,.448,.048,'JadePan','Brass')
 # Behind the bowl the chopstick bar rides on two brass posts and a rack.
 y=.169
 b.chamfer((0,y,.062),(.239,.071,.036),'MintPot',.021,.006)
 for k in SIDES:
  x=.071*k
  b.mount2((x,y,.068),(x,y,.504),.008,'Brass','Gold',.041)
  b.disc((x,y,.47),.012,.019,'Oxide',UP)
  b.peb((x,y,.519),.016,'Brass')
 b.plate((0,y,.49),(.187,.036,.039),'JadePan',.019,.004)
 b.block((0,y+.04,.282),(.028,.012,.428),'Oxide',.002)
 for z1 in [.083,.491]:b.block((0,.191,z1),(.032,.051,.016),'Brass',.003)
 if b.detail:
  for j in range(23):
   b.block((0,y+.032,.126+.015*j),(.026,.009,.0041),'Gold',.001)
 b.disc((0,.145,.491),.034,.014,'HouseGold')
 b.disc((0,.136,.491),.028,.01,'VermilionPan')
 # Inlaid bowl and chopsticks mark, no writing.
 with b.local((0,.132,.489)):
  b.bend([(-.014,0,0),(-.009,0,-.008),(0,0,-.011),(.009,0,-.008),(.014,0,0)],.002,'Pearl')
  b.rod2((-.016,0,.002),(.016,0,.002),.002,'Pearl')
  for k in SIDES:b.rod2((-.003*k-.001,0,.0),(-.003*k+.01,0,.017),.0015,'Pearl')
 z=pot(b,(0,-.037,top-.0012),.171,.134,'CobaltBowl','Gold','Pearl','Stock')
 # Three arcs of noodles drawn on the surface of the stock.
 for i in range(4 if b.detail else 3):
  with b.local((-.015,-.037,z+.0003*i)):
   b.arc(Z,X,Y,.066+.009*i,.082+.008*i,.004,'Noodle',-155,138,b.lod(29,16,10))
 egg(b,(.094,-.084,z+.018),23,28,1.029)
 roll(b,(-.111,-.044,z+.009),.044,17,48)
 roll(b,(-.081,-.108,z+.005),.042,21,35)
 for j in range(2):
  with b.local((.02+.041*j,.066,z+.025),tip=-26,yaw=-16*j,roll=-11+22*j):
   b.plate(Z,(.068,.005,.109),'Nori',.006,.001)
   if b.detail:
    for k in [-1,0,1]:
     b.plate((.02*k,-.0024,.016),(.002,.0018,.063),'Pine',.0008,.0003)
 for i,(x,y1)in enumerate([(.012,-.161),(-.003,-.127),(.026,-.142),(-.025,-.143),(.126,-.046),(.097,.008),(.114,-.012),(-.068,.043)]):
  onion(b,(x,y1,z+.002),.013+(i%3)*.002,(i-2)*9,'Leaf'if i%2 else 'GreenHeart')
 # Never lift the lower tips clear of the soup. The upper loops stay around the chopsticks.
 rest=z+.087;lift=lambda t:.169*glide(t)+.008*beat(t,3)*glide(t)
 with mover(b,'ChopstickSlide',(0,.17,rest),move=lambda t:(0,0,lift(t))):
  b.chamfer((0,y,rest),(.197,.045,.033),'JadePan',.02,.006)
  b.disc((0,.19,rest),.009,.032,'Brass',X)
  for k in SIDES:
   b.sleeve((k*.071,y,rest),.0083,.014,.054,'Brass',bead=.001)
   b.disc((k*.019,.14,rest),.012,.029,'Brass',Y)
   b.rod2((k*.019,.156,rest),(k*.019,-.132,rest),.0081,'Chestnut',.0046)
   for a in range(3):b.disc((k*.019,.113-.009*a,rest),.0087,.0039,'HouseGold',Y,bev=.0006)
  for i in range(5):
   v=-.078+i*.0137
   b.bend([(-.027,v,rest-.004),(-.026,v,rest+.007),(0,v+.002,rest+.011),(.025,v+.002,rest+.007),(.027,v+.002,rest-.004)],.0041,'Noodle')
 with mover(b,'PullNoodles',(0,0,z),size=lambda t:(1,1,1+lift(t)/.087)):
  for i in range(5):
   for k in SIDES:
    v=-.078+i*.0137+(.002 if k>0 else 0)
    points=[]
    for j in range(b.lod(15,9,5)+1):
     t=j/b.lod(15,9,5)
     points.append((k*(.027+.009*(1-t)+.006*sin(4*pi*t+1.1*i)*(1-t)),v+.003*sin(2*pi*t),z-.002+.087*t))
    b.bend(points,.0043,'Noodle',b.lod(8,6,4))
def rollers(b):
 top=seat(b,.499,.535,'Chestnut','Brass',.033)
 b.chamfer((0,.038,.043),(.438,.342,.036),'VermilionPan',.036,.006)
 for k in SIDES:
  x=k*.174
  with b.local((x,.04,.19),yaw=90):
   b.plate(Z,(.243,.051,.287),'JadePan',.056,.009)
   b.plate((0,-.025*k,0),(.211,.009,.258),'MintPot',.05,.003)
  for j in SIDES:
   b.disc((k*.193,.037,.182+j*.052),.034,.034,'Brass',X)
   if k<0 or j<0:b.disc((k*.213,.037,.182+j*.052),.021,.018,'IronPan',X)
 for k in SIDES:
  p=(0,.037,.182+k*.052)
  with mover(b,'UpperRoll'if k>0 else 'LowerRoll',p,lambda t,k=k:k*(73-146*glide(t)),X):
   b.disc(p,.047,.39,'Nickel',X,n=b.lod(28,18,14))
   for j in SIDES:
    b.disc(plus(p,(j*.133,0,0)),.0487,.016,'IronPan',X,n=b.lod(24,14,11))
    if b.detail:
     for a in range(8):
      b.disc((j*.124,.037+.038*sin(a*pi/4),p[2]+.038*cos(a*pi/4)),.0031,.004,'Brass',X,bev=.0003)
   if k==1:
    b.disc((.221,.037,p[2]),.011,.068,'Gold',X)
    wheel(b,(.249,.037,p[2]),.105,X,'VermilionPan',3)
 # One continuous sheet. A 60 mm half stroke rolls about 73 degrees on a 47 mm drum.
 with mover(b,'Sheet',(0,.037,.182),move=lambda t:(0,.06-.12*glide(t),0)):
  b.chamfer((0,.026,.182),(.21,.448,.0109),'Dough',.016,.002)
  if b.detail:
   for j in range(3):
    b.oval((.069-.031*j,-.161+.008*sin(j),.187),(.009,.004,.0017),'Pearl')
 for side in SIDES:
  b.plate((.116*side,-.179,.097),(.039,.039,.133),'Teak',.014,.004)
 b.disc((0,-.179,.145),.032,.286,'Honey',X)
def dip(b):
 hot(b,Z,.152,.107,'JadePan')
 cylinders(b,(0,0,.105),.143,.222,'Nickel','IronPan')
 b.disc((0,0,.286),.134,.015,'Stock',UP)
 for k in SIDES:
  with b.local((k*.136,0,.272),roll=90*k):grab(b,Z,.052,Y,'Chestnut')
 b.chamfer((0,.156,.042),(.176,.152,.06),'JadePan',.026,.006)
 for k in SIDES:
  b.mount2((k*.046,.196,.057),(k*.046,.196,.637),.009,'Brass','Gold',.816)
 b.plate((0,.196,.595),(.133,.042,.026),'IronPan',.018,.005)
 def lift(t):return seqkey(t,(0,.021),(.15,.188),(.261,.04),(.369,.144),(.482,.025),(.711,.211),(.813,.191),(1,.021))
 with mover(b,'Blanch',(0,.196,.349),move=lambda t:(0,0,lift(t))):
  b.chamfer((0,.189,.349),(.127,.059,.041),'JadePan',.01,.005)
  b.disc((0,.134,.346),.0073,.129,'IronPan')
  b.disc((0,.135,.349),.014,.069,'Chestnut')
  for z,r in [(.192,.051),(.263,.066),(.345,.081)]:b.loop((0,0,z),r,.0041,'Brass',UP)
  b.disc((0,0,.193),.053,.008,'IronPan',UP)
  for i,(x,y,_)in enumerate(around(b.lod(16,10,6),1)):
   b.rod2((x*.05,y*.05,.193),(x*.081,y*.081,.3503),.0022,'Nickel')
  for j in range(6 if b.detail else 4):
   z=.203+.018*j
   b.loop((0,0,z),.044+.003*j,.011,'Noodle',UP)
   if j%2==1:b.disc((0,0,z),.049,.025,'Noodle',UP)
 with mover(b,'Counterweight',(0,.279,.494),move=lambda t:(0,0,-lift(t))):
  b.disc((0,.279,.478),.042,.097,'IronPan',UP)
  b.disc((0,.279,.474),.045,.028,'Brass',UP)
  b.disc((0,.279,.571),.007,.104,'Brass',UP)
 # A continuous return line connects the two offsets on the block.
 for k in SIDES:
  b.rod2((k*.046,.196,.625),(k*.046,.223,.673),.009,'IronPan')
 b.disc((0,.223,.673),.009,.118,'Gold',X)
 with mover(b,'ReturnWheel',(0,.223,.673),lambda t:-lift(t)*180/pi/.056,X):
  b.disc((0,.223,.673),.056,.041,'Teak',X)
  b.disc((0,.223,.673),.059,.032,'Brass',X)
  for j in range(4):
   for k in SIDES:b.disc((.019*k,.223+.032*cos(j*pi/2),.673+.032*sin(j*pi/2)),.009,.01,'CoalPan',X,bev=.0017)
 for k in SIDES:
  with reach(b,'Hoist'+str(k),lambda t,k=k:(0,.223+k*.056,.619-lift(t)if k>0 else .356+lift(t)),(0,.223+k*.056,.677))as d:b.rod2(Z,(0,0,d),.0035,'Hemp')
def broth(b):
 pressed(b,.497,.337,.054,'CobaltBowl')
 b.disc((-.082,.023,.138),.129,.174,'CoalPan',UP,bev=.016)
 cylinders(b,(-.082,.023,.21),.136,.278,'VermilionPan','IronPan','Gold')
 b.disc((-.082,.023,.486),.142,.021,'IronPan',UP)
 finial(b,(-.082,.023,.494),.027,'Honey')
 # Swinging tap has a fixed mouth over a shallow earthenware beaker.
 b.bend([(.039,.023,.274),(.121,.023,.274),(.146,.023,.262),(.146,.023,.232)],.014,'Brass')
 b.disc((.146,.023,.238),.019,.019,'Gold',UP)
 b.disc((.094,.023,.289),.013,.051,'Oxide',UP)
 with mover(b,'OpenTap',(.094,.023,.31),lambda t:-80*glide(t),UP):
  b.disc((.094,.023,.314),.017,.026,'Gold',UP);b.disc((.094,.048,.316),.011,.104,'Chestnut',Y)
 b.lathe((.146,.023,.052),[(0,.05),(.012,.055),(.092,.063),(.099,.063),(.101,.056),(.021,.048)],['CobaltBowl','Pearl','CobaltBowl','Pearl','Pearl'])
 with mover(b,'CupLevel',(.146,.023,.077),size=lambda t:(1,1,.221+.79*pulse(t,.178,.579,.711,.982))):
  b.disc((.146,.023,.109),.053,.071,'Stock',UP)
 with mover(b,'Pour',(.146,.023,.232),size=lambda t:(.341+.659*glide(t),.341+.659*glide(t),.079+.91*pulse(t,.142,.28,.614,.736))):
  b.disc((.146,.023,.153),.007,.17,'Stock',UP)
 for k in SIDES:
  with b.local((-.082,.133*k+.023,.418),tip=-90*k):grab(b,Z,.047)
 b.disc((-.082,-.115,.374),.043,.015,'Brass')
 b.disc((-.082,-.126,.374),.036,.013,'Pearl')
 b.arc((-.082,-.133,.374),X,UP,.027,.027,.002,'GingerPickle',18,161)
 with mover(b,'Gauge',(-.082,-.134,.374),lambda t:-47+96*glide(t),Y):b.rod2((-.082,-.134,.374),(-.082,-.134,.404),.0025,'CoalPan')
def press(b):
 seat(b,.384,.346,'Teak','Chestnut',.041)
 z=.093
 b.disc((0,0,.061),.153,.046,'Oxide',UP)
 b.disc((0,0,.083),.148,.014,'Gold',UP)
 b.disc((0,0,.092),.129,.012,'Dough',UP)
 b.oval((0,-.047,.102),(.082,.041,.026),'Mochi')
 for i in range(13):
  a=(i+.5)*pi/13
  b.oval((.112*cos(a),-.112*sin(a),.10),(.014,.014,.014),'Pearl')
 # Rounded half-moon upper die pivots on the diameter.
 hinge(b,(0,0,.132),.349,.009,X)
 for k in SIDES:
  b.block((k*.158,0,.084),(.019,.041,.112),'Oxide')
 with mover(b,'Crimp',(0,0,.132),lambda t:5+174*glide(t),X):
  pts=[(.143*x,.143*y)for x,y in [(cos(t),sin(t))for t in graded(0,pi,b.lod(36,21,14))]]
  b.fan(pts,.125,.016,'Brass')
  for i in range(14):
   a=(i+.5)*pi/14
   with b.local((.12*cos(a),.12*sin(a),.143),yaw=a/DEG):
    b.chamfer(Z,(.035,.013,.011),'Gold',.005,.002)
  b.rod2((0,.096,.133),(0,.218,.133),.011,'Brass')
  b.disc((0,.233,.133),.021,.099,'Chestnut',Y)

