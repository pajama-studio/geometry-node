"""Supper time. Axle-fed food, bobbing leaves and deck hardware."""
from series03 import *
def basin(b,p,r,h,m='Porcelain',fill=None,depth=.79):
 x,y,z=p
 prof=[(0,.705),(.075,.813),(.73,.976),(.881,1.),(1.,.972),(1.,.889),(.874,.868),(.233,.686),(.163,.593),(.125,.482)]
 b.turned([(z+a*h,r*k)for a,k in prof],[m,m,m,m,'Cream',m,m,m,m,m],b.n,(x,y),seal=False)
 disk(b,(x,y,z+.125*h),r*.698,h*.205,m,n=b.n)
 if fill:disk(b,(x,y,z+h*depth),r*(.63+.29*depth),.019,fill,n=b.n)
def nuggets(b,p,r,n=9):
 x,y,z=p
 for i in range(n):
  a=i*2.4;rad=r*.84*sqrt((i+1.6)/(n+1.6))
  b.dowel((x+cos(a)*rad,y+sin(a)*rad,z+r*.016*sin(i*1.23)),r*.152,.0275,('Honey','Chestnut','Teak')[i%3],bevel=.004,n=7)
def supper(l=False):
 b=Kit('BowlSlide',l)
 with fix(b,'Pantry'):
  footing(b,1.184,.734,.064)
  for s in SIDES:
   box(b,(s*.539,0,.238),.066,.653,.359,'Sea',.008)
   box(b,(s*.541,-.323,.29),.078,.036,.137,'Teak',.004)
   for q in SIDES:button(b,(s*.541,-.342,.29+q*.042),SOUTH,.011)
   box(b,(s*.391,-.039,.077),.034,.581,.041,'Brass',.003)
  box(b,(0,.302,.236),1.026,.045,.338,'Rim',.004)
  squircle(b,(0,0,.415),1.226,.731,.069,'Chestnut')
  planks(b,(0,0,.466),1.187,.705,.038,4)
  for x in (-.375,0,.375):
   disk(b,(x,.142,.531),.097,.101,'Sea' if not x else 'Cream',n=12)
   disk(b,(x,.142,.599),.102,.037,'Teak',n=12)
   disk(b,(x,.142,.616),.038,.027,'Brass',n=10)
 with b.part('ServingTray',(0,-.013,.113),note='Glide the cabinet shelf toward the cat.'):
  squircle(b,(0,-.013,.127),.984,.537,.061,'Teak2')
  plate(b,(0,-.29,.224),.975,.248,.05,'Paint',.025)
  grab(b,(0,-.317,.211),.226,.041)
  for s in SIDES:
   x=s*.242
   basin(b,(x,-.015,.154),.197,.135,'Porcelain','Lake'if s>0 else'Cork')
   b.mount((x,-.015,.214),.163,.184,.033,'Rim',n=b.n)
   if s<0:nuggets(b,(x,-.015,.271),.142,11)
   ship(b,'Water'if s>0 else 'Dinner',(x,-.015,.278),'Bowl centre')
 return b
register('BowlSlide',supper)
one('BowlSlide','Serve','ServingTray','position.z',.459,'Extend the two bowls under the cupboard.',eye=(6.4,-10.4,8.48))
def mill(l=False):
 b=Kit('KibbleMill',l)
 with fix(b,'Mill'):
  footing(b,.716,.927,.132,wood='Chestnut')
  box(b,(0,.192,.451),.451,.361,.709,'Sea',.012)
  box(b,(0,.145,.682),.488,.427,.283,'Paint',.011)
  box(b,(0,-.084,.705),.371,.134,.215,'Teak2',.015)
  disk(b,(0,-.108,.558),.066,.078,'Brass',n=14)
  b.dowel((0,.012,.689),.026,.395,'Iron',Y,n=10)
  b.turned([(.792,.157),(.859,.178),(1.148,.269),(1.175,.274),(1.19,.236),(1.151,.223),(.861,.145)],['Teak','Teak2','Rim','Teak','Old','Teak','Brass'],b.n,(0,.13),seal=False)
  disk(b,(0,.13,1.123),.228,.035,'Walnut')
  nuggets(b,(0,.13,1.1464),.192,12)
  basin(b,(0,-.206,.127),.198,.139,'Porcelain','Teak')
  nuggets(b,(0,-.221,.2515),.139,8)
  ship(b,'Outlet',(0,-.108,.519),'Drop point below the brass nozzle')
 with b.part('Rotor',(0,.13,1.157),note='Metering vanes share the crank through an enclosed reduction gear.'):
  disk(b,(0,.13,1.165),.033,.077,'Brass',n=12)
  for i in range(3):
   with b.at((0,.13,1.189),rot=TAU*i/3):
    box(b,(.099,0,0),.166,.024,.039,'Teak2',.004)
 with b.part('Crank',(0,-.213,.689),note='Turn crank and impeller together around +Z.'):
  wheel(b,(0,-.213,.689),.159,.043,SOUTH,'Rim','Gold',5)
  box(b,(.112,-.246,.689),.275,.033,.035,'Brass',.004)
  disk(b,(.234,-.293,.689),.025,.131,'Chestnut',Y,10)
  disk(b,(.234,-.352,.689),.031,.039,'Flag',Y,12)
  ship(b,'CrankGrip',(.234,-.321,.689),'Red handle')
 b.add('ReturnPath',(0,-.108,.57),note='Hide the return in the cabinet behind the visible bowl.')
 with b.part('Portion',(0,-.108,.57),'ReturnPath','A fresh portion drops into a filled bowl. Hidden return travels inside the case.'):
  for s in SIDES:disk(b,(s*.02,-.108+s*.012,.57),.021,.026,'Balsa' if s>0 else 'Cherry',n=8)
 return b
def feed(t):
 u=(t*2)%1
 return dict(Turn=t,Drop=clamp((u-.146)/.228)**2-smooth((u-.509)/.221),Hide=cliptime(u,.39,.492,.765,.953))
register('KibbleMill',mill)
schedule('KibbleMill',dict(Turn=(0,1,'Crank turns twice.'),Drop=(0,1,'Downstroke into the dish.'),Hide=(0,1,'Move a hidden pellet back inside the mill.')),
 [('Crank','rotation.z','Turn',-2*TAU),('Portion','position.y','Drop',-.354),('ReturnPath','position.z','Hide',-.266),('Rotor','rotation.y','Turn',TAU)],feed,(5.8,-9.27,4.25),.163,4.)
def pump(l=False):
 b=Kit('WaterPump',l)
 with fix(b,'Well'):
  footing(b,1.082,.558,.076,(-.019,0))
  disk(b,(-.287,0,.118),.189,.095,'Teak')
  disk(b,(-.287,0,.381),.107,.426,'Paint')
  for z in (.191,.575):disk(b,(-.287,0,z),.137,.058,'Brass')
  disk(b,(-.287,0,.641),.096,.153,'Sea')
  b.rope([(-.241,0,.548),(-.154,0,.599),(.102,0,.599),(.202,0,.546),(.202,0,.496)],.049,'Sea',10,guide=Y)
  disk(b,(.202,0,.495),.058,.051,'Brass')
  for y in (-.067,.067):
   box(b,(-.412,y,.678),.064,.043,.364,'Teak2',.006)
   box(b,(-.362,y,.584),.15,.055,.063,'Teak',.004)
   button(b,(-.412,y*1.4,.817),Y if y>0 else SOUTH,.024)
  disk(b,(-.412,0,.817),.016,.188,'Iron',Y,n=12)
  basin(b,(.202,0,.073),.226,.166,'Terra','Lake')
  ship(b,'Pond',(.202,0,.207),'Surface of the basin')
 with b.part('Handle',(-.412,0,.817),note='Pump the bar down about Z.'):
  b.rod((-.439,0,.817),(.029,0,.938),.045,.066,'Chestnut',ref=Y,bevel=.005)
  disk(b,(.029,0,.939),.038,.226,'Flag',Y,12)
  button(b,(-.286,-.037,.854),SOUTH,.02)
 with b.part('Piston',(-.287,0,.703),note='Piston follows the slotted lever.'):
  disk(b,(-.287,0,.633),.027,.407,'Blue',n=12)
  disk(b,(-.287,0,.826),.045,.022,'Brass',n=12)
 with b.part('Flow',(.202,0,.51),note='Stream extends from inside the nozzle to the basin.'):
  disk(b,(.202,0,.492),.015,.036,'Lake',n=9)
 return b
register('WaterPump',pump)
schedule('WaterPump',dict(Press=(0,1,'Lever and piston travel.'),Flow=(0,1,'Water stroke.')),[
 ('Handle','rotation.z','Press',-.46),('Piston','position.y','Press',-.058),('Flow','scale.y','Flow',7.6)],
 lambda t:dict(Press=sin(3*pi*t)**2,Flow=cliptime((t*3)%1,.263,.437,.676,.96)),(5.73,-10.,5.86),.147,4.)
def lotus(l=False):
 b=Kit('PetFountain',l)
 with fix(b,'LilyPool'):
  basin(b,(0,0,0),.462,.254,'Sea')
  disk(b,(0,0,.063),.413,.08,'Rim',n=20)
  disk(b,(0,0,.187),.072,.229,'Teak',n=14)
  disk(b,(0,0,.299),.091,.043,'Brass')
  for i in range(8):
   a=i*pi/4
   leaf(b,(.055*cos(a),.055*sin(a),.286),(.172*cos(a),.172*sin(a),.344),.057,'Cream'if i%2 else'Peach','Petal',.006,.016)
 with b.part('Pool',(0,0,.156),note='The floating leaves follow the waterline.'):
  disk(b,(0,0,.14),.382,.052,'Lake',n=32 if not l else 16)
  for i in range(3):
   a=TAU*i/3
   with b.at(rot=a):
    curved(b,(0,-.245,0),.003,.096,.16,.179,-1.27,4.38,'NewLeaf'if i==1 else'Cypress',22)
    disk(b,(0,-.245,.179),.019,.015,'Stem')
  ship(b,'Waterline',(0,-.195,.166),'Moving water surface')
 with b.part('Jet',(0,0,.312),note='Pulse the centre jet.'):
  b.turned([(.305,.024),(.326,.013),(.378,.008),(.397,.014),(.406,.007)],'Lake',10,smooth=True)
 with b.part('Droplet',(0,0,.407),note='Pearled tip of the jet.'):
  oval(b,(0,0,.407),.022,'FoamBlue')
 return b
register('PetFountain',lotus)
schedule('PetFountain',dict(Flow=(0,1,'Pulse the water jet.'),Level=(0,1,'Lift the leaves with the surface.')),[
 ('Jet','scale.y','Flow',2.46),('Droplet','position.y','Flow',.23124),('Pool','position.y','Level',.042)],
 lambda t:dict(Flow=sin(3*pi*t)**2,Level=sin(pi*t)**2),(4.7,-9.,6.7),.489,4.)
def milk(l=False):
 b=Kit('MilkBottle',l)
 with fix(b,'BottleStand'):
  footing(b,1.179,.605,.069)
  for s in SIDES:
   x=-.245;y=.193*s
   box(b,(x,y,.266),.091,.061,.414,'Sea',.006)
   box(b,(x,y,.11),.127,.09,.125,'Rim',.009)
   disk(b,(x,y,.452),.067,.071,'Paint',Y,14)
   button(b,(x,.234*s,.452),scale(Y,s),.031)
  disk(b,(-.245,0,.452),.017,.462,'Brass',Y)
  basin(b,(.222,0,.066),.237,.113,'Cobalt','Cream')
 with b.part('MilkJug',(-.245,0,.452),note='Tilt the porcelain bottle towards the blue dish.'):
  b.turned([(.211,.107),(.236,.126),(.543,.126),(.606,.119),(.703,.064),(.799,.061),(.82,.069),(.845,.069),(.845,.049),(.746,.044),(.73,.004)],
   ['Porcelain','Porcelain','Porcelain','Porcelain','Cream','Brass','Flag','Cream','Smoke','Porcelain'],b.n,(-.245,0),smooth=True)
  disk(b,(-.245,0,.452),.132,.111,'Tide',n=16)
  disk(b,(-.245,0,.449),.136,.038,'Sail',n=16)
  for s in SIDES:
   disk(b,(-.245,.121*s,.452),.042,.058,'Brass',Y)
  ship(b,'Mouth',(-.245,0,.845),'Pouring lip for an optional fluid effect.')
 return b
register('MilkBottle',milk)
one('MilkBottle','Pour','MilkJug','rotation.z',-1.9,'Rotate from upright to serving position.',curve=lambda t:cliptime(t,.068,.456,.62,.948),eye=(3.05,-10.,5.28),t=.286,span=4.)
PETALS=('Apricot','Daisy','BayLeaf','Buttercup')
def petal_feeder(l=False):
 b=Kit('SlowFeeder',l)
 with fix(b,'Dish'):
  disk(b,(0,0,.043),.407,.086,'Terra',n=28)
  disk(b,(0,0,.095),.393,.036,'Flour',n=28)
  b.mount((0,0,.138),.361,.387,.076,'Peach',n=28)
  for i in range(4):
   with b.at(rot=pi*i/2):
    with b.at(rot=pi/4):box(b,(0,-.197,.134),.032,.336,.056,'Cream',.009)
    disk(b,(0,-.198,.111),.119,.016,'KraftLight',n=14)
    for v in [-1,0,1]:
     biscuit(b,(.058*v,-.216+.054*abs(v),.117),.032,('Ginger','Chestnut','Teak2')[v+1])
    for s in SIDES:
     box(b,(s*.125,-.338,.16),.033,.057,.097,'Cypress',.007)
     button(b,(s*.142,-.336,.194),scale(X,s),.016)
    disk(b,(0,-.336,.194),.009,.279,'Brass',X)
  disk(b,(0,0,.156),.054,.103,'Teak',n=10)
  oval(b,(0,0,.211),(.068,.068,.052),'Star')
  ship(b,'Rosette',(0,0,.263),'Centre of the flower')
 for i,node in enumerate(PETALS):
  a=i*pi/2
  with b.part(node,(.336*sin(a),-.336*cos(a),.194),note='Shutter opens upwards about its outer pin.'):
   with b.at(rot=a):
    convex(b,(0,0,.194),[(-.047,-.35),(.047,-.35),(.129,-.284),(.141,-.209),(.112,-.146),(.04,-.087),(-.04,-.087),(-.112,-.146),(-.141,-.209),(-.129,-.284)],.033,('Petal','Porcelain','SeaGlass','Moon')[i],UP)
    disk(b,(0,-.336,.194),.025,.124,'Brass',X)
    oval(b,(0,-.153,.219),(.038,.056,.024),'Teak2')
    if not l:
     for q in SIDES:leaf(b,(q*.015,-.189,.209),(q*.052,-.282,.209),.017,'Sail',None,.003,.002)
 return b
register('SlowFeeder',petal_feeder)
schedule('SlowFeeder',dict(Bloom=(0,1,'Open the petals in sequence.')),
 [(n,'rotation.'+'xzxz'[i],'Bloom',1.868*(1,-1,-1,1)[i],[.21*i,.37+.21*i])for i,n in enumerate(PETALS)],lambda t:dict(Bloom=cliptime(t,.021,.52,.654,.985)),(5.4,-9.7,9.6),.288,5.)
def pantry(l=False):
 b=Kit('PantryTin',l)
 with fix(b,'Tin'):
  disk(b,(0,0,.025),.312,.05,'Blue',n=28)
  b.mount((0,0,.139),.286,.306,.232,'Sea',n=28)
  b.mount((0,0,.142),.303,.31,.145,'Flag',n=28)
  for h in (.052,.236):b.ring((0,0,h),.303,.012,'Brass',28)
  disk(b,(0,0,.103),.29,.131,'Peach',n=28)
  for i in [-1,0,1]:
   x=i*.141
   with b.at((x,0,.165),rot=pi/2+pi*i):
    oval(b,(0,0,0),(.139-.016*abs(i),.05,.029),'Tide'if i else 'ReefBlue')
    fish(b,(0,0,.0263),.416-.092*abs(i),'SeaGlass','Tide',UP)
  for s in SIDES:
   disk(b,(s*.075,.295,.267),.026,.061,'Gold',X)
  disk(b,(0,.295,.267),.011,.231,'Iron',X)
  plate(b,(0,-.306,.138),.18,.097,.023,'Cream',.031)
  fish(b,(0,-.317,.138),.149,'Rim','Teal')
 with b.part('Lid',(0,.295,.267),note='Lift about the attached rear hinge.'):
  disk(b,(0,0,.269),.296,.022,'Blue',n=28)
  disk(b,(0,0,.281),.266,.008,'Mist',n=28)
  b.ring((0,0,.282),.227,.007,'Porcelain',28)
  disk(b,(0,.295,.267),.022,.08,'Brass',X)
  disk(b,(0,-.066,.303),.016,.128,'Teak',X)
  disk(b,(0,-.066,.287),.04,.021,'Brass')
 with b.part('Tab',(0,-.066,.303),'Lid','Pull tab up before lifting the lid.'):
  b.ring((0,-.134,.303),.068,.014,'Gold',20)
  disk(b,(0,-.066,.303),.022,.061,'Brass',X)
  ship(b,'PullHere',(0,-.202,.303),'Front of tab')
 return b
register('PantryTin',pantry)
schedule('PantryTin',dict(Open=(0,1,'Lift the ring and turn the cover back.')),[
 ('Tab','rotation.x','Open',-1.127,[0,.29]),('Lid','rotation.x','Open',-1.948,[.29,1])],lambda t:dict(Open=cliptime(t)),(4.3,-9.,8.49),.42,4.)
def grass(l=False):
 b=Kit('GrassTray',l)
 with fix(b,'Nursery'):
  chamber(b,0,0,0,1.06,.596,.227,'Teak2',.03)
  squircle(b,(0,0,.114),1.019,.562,.176,'Pitch')
  for s in SIDES:
   x=s*.492
   box(b,(x,.251,.524),.047,.055,1.017,'Sea',.006)
   box(b,(x,-.022,1.003),.057,.628,.037,'Teak',.005)
   b.rod((x,.246,.788),(x,.039,1.01),.032,.027,'Paint',ref=X,bevel=.004)
   box(b,(s*.438,-.301,.11),.049,.017,.192,'Brass',.003)
   button(b,(s*.438,-.312,.151),SOUTH,.011)
  disk(b,(0,.236,.944),.055,1.059,'Cream',X)
  plate(b,(0,-.297,.122),.272,.122,.025,'Rim')
  for i in range(3):
   u=(i-1)*.068
   leaf(b,(u,-.311,.082),(u+.039,-.312,.16),.022,'NewLeaf','Cypress',.009,.004,SOUTH)
  ship(b,'Soil',(0,0,.202),'Top of soil')
 with b.part('Sprouts',(0,0,.188),note='New blades rise out of the soil.'):
  for i in range(5):
   for j in range(3):
    u=(i-2)*.184;v=(j-1)*.16
    for k in range(4 if l else 7):
     a=k*2.4+.17*i+.43*j
     leaf(b,(u+.018*cos(a),v+.018*sin(a),.178),(u+.09*cos(a),v+.088*sin(a),.481+.097*cos(2.7*k+i*1.2+j*.887)),.019,('Cypress','NewLeaf','Turf','Moss','Stem')[(i+j+k)%5],None,.045,.003)
 with b.part('Awning',(0,.249,.942),note='Canvas unfurls along the two projecting rails.'):
  for j in range(9):
   box(b,((j-4)*.099,.201,.943),.0987,.096,.018,'Tangerine' if j%2 else 'Sail',.001)
 with b.part('Valance',(0,.153,.943),note='Travel to the end of the wooden rails.'):
  disk(b,(0,.153,.948),.02,1.043,'Brass',X)
  for s in SIDES:disk(b,(s*.493,.153,.966),.034,.045,'Rim',X)
  for j in range(9):
   plate(b,((j-4)*.099,.15,.921),.098,.079,.018,'Flag'if j%2 else 'Sail',.033)
 return b
register('GrassTray',grass)
schedule('GrassTray',dict(Grow=(0,1,'Grow grass around its root.'),Shade=(0,1,'Extend the canvas from the roller.')),[
 ('Sprouts','scale.y','Grow',.77),('Awning','scale.z','Shade',4.661),('Valance','position.z','Shade',.447456)],
 lambda t:dict(Grow=cliptime(t,.01,.431,.753,.976),Shade=cliptime(t,.281,.589,.69,.92)),(4.85,-9.46,4.61),.41,5.)
def teapot(b,x,y,z):
 def pt(u,v,w):return(x+u,y+v,z+w)
 b.turned([(z,.082),(z+.022,.11),(z+.083,.129),(z+.159,.108),(z+.178,.071)],'Sea',b.n,(x,y),smooth=True)
 b.turned([(z+.166,.075),(z+.18,.083),(z+.203,.056),(z+.209,.01)],'Cream',b.n,(x,y),smooth=True)
 oval(b,pt(0,0,.222),.019,'Brass')
 b.rope([pt(.084,0,.043),pt(.143,0,.064),pt(.163,0,.142),pt(.202,0,.186)],[.037,.032,.025,.022],'Sea',10,guide=Y)
 b.rope([pt(-.074,0,.151),pt(-.145,0,.177),pt(-.184,0,.122),pt(-.161,0,.055),pt(-.094,0,.032)],.014,'Teak2',8,guide=Y)
def trolley(l=False):
 b=Kit('TeaTrolley',l)
 x=-.512;r=.113
 with fix(b,'ServiceTrack'):
  for i in range(8):
   u=(i-3.5)*.286
   squircle(b,(u,0,.023),.137,.842,.046,'Teak'if i%3 else 'Teak3',.017)
   for s in SIDES:b.screw((u,s*.363,.046),.012,UP)
  for s in SIDES:
   box(b,(0,s*.286,.061),2.221,.095,.039,'Paint',.007)
   for q in SIDES:box(b,(q*1.071,s*.286,.101),.071,.121,.086,'Chestnut',.01)
 with b.part('Cart',(x,0,.193),note='Roll in +X along the parallel tracks.'):
  squircle(b,(x,0,.231),.78,.464,.072,'Tide')
  chamber(b,x,0,.259,.749,.459,.073,'Teak2')
  for s in SIDES:
   u=x+s*.276
   disk(b,(u,0,.193),.024,.607,'Brass',Y)
   for q in SIDES:
    v=q*.19
    disk(b,(u,v,.461),.019,.427,'Teak',n=10)
    disk(b,(u,v,.365),.026,.064,'Gold',n=10)
  for i in range(3):
   u=x+(i-1)*.201
   disk(b,(u,0,.352),.081,.144,'Cream',n=14)
   disk(b,(u,0,.434),.087,.024,'Flag'if i!=1 else 'Paint',n=14)
   disk(b,(u,0,.449),.027,.023,'Brass',n=10)
  squircle(b,(x,0,.641),.849,.547,.054,'Paint')
  squircle(b,(x,0,.669),.811,.528,.023,'Teak2')
  teapot(b,x-.142,.034,.679)
  basin(b,(x+.207,-.093,.678),.133,.077,'Cream','Chestnut')
  disk(b,(x+.206,.121,.691),.112,.025,'Porcelain',n=14)
  for j in range(3):biscuit(b,(x+.204+.047*cos(j*TAU/3),.121+.047*sin(j*TAU/3),.701),.037)
  for s in SIDES:
   b.rod((x-.349,s*.209,.646),(x-.504,s*.209,.795),.032,.023,'Brass',ref=Y,bevel=.003)
  disk(b,(x-.504,0,.793),.023,.462,'Chestnut',Y,12)
  ship(b,'Serve',(x+.207,-.093,.748),'Cat dish')
  ship(b,'PushBar',(x-.504,0,.793),'Cart handle')
 for q,n in zip(SIDES,['RearAxle','FrontAxle']):
  u=x+q*.276
  with b.part(n,(u,0,.193),'Cart','Synchronized running wheels.'):
   for s in SIDES:wheel(b,(u,s*.286,.193),r,.041,scale(Y,s),'Rim','Gold',6)
 return b
register('TeaTrolley',trolley)
schedule('TeaTrolley',dict(Travel=(0,1.024,'Along the service rail in metres.')),[
 ('Cart','position.x','Travel'),('RearAxle','rotation.z','Travel',-1/.113),('FrontAxle','rotation.z','Travel',-1/.113)],
 lambda t:dict(Travel=1.024*cliptime(t)),(5.88,-10.4,5.8),.278,4.5)
def dumbwaiter(l=False):
 b=Kit('SupperLift',l)
 with fix(b,'Frame'):
  footing(b,.953,.68,.103,paint='Teak2',wood='Chestnut')
  planks(b,(0,.261,.819),.776,.055,1.467,5,True)
  for s in SIDES:
   box(b,(s*.404,0,.82),.071,.586,1.499,'Rim',.007)
   box(b,(s*.368,-.261,.814),.032,.037,1.449,'Brass',.005)
   box(b,(s*.413,-.305,.822),.09,.054,1.496,'Teak2',.006)
   box(b,(s*.329,.163,.817),.029,.048,1.45,'Brass',.004)
   box(b,(s*.339,.161,1.096),.097,.041,.07,'Brass',.005)
   for h in (.171,.876,1.519):button(b,(s*.414,-.334,h),SOUTH,.016)
  squircle(b,(0,0,1.579),.947,.672,.078,'Sea')
  squircle(b,(0,0,1.626),.879,.598,.028,'Teak')
  box(b,(0,-.325,1.418),.767,.054,.28,'Sea',.006)
  plate(b,(0,-.355,1.419),.383,.165,.022,'Cream',.034)
  fish(b,(0,-.368,1.419),.292,'ReefBlue','Brass')
  box(b,(0,-.333,.736),.792,.052,.093,'Teak',.008)
  for z in (.176,.868):
   for s in SIDES:box(b,(s*.385,-.357,z-.038),.096,.194,.049,'Chestnut',.003)
   squircle(b,(0,-.429,z),.739,.217,.047,'Paint',.019)
  disk(b,(0,.039,1.516),.046,.801,'Brass',X)
  ship(b,'HeaderEye',(0,.039,1.517),'Top fixing of the load line.')
 with b.part('Shutter',(0,-.246,.19),note='The slats gather behind the sign before the lift rises.'):
  plate(b,(0,-.261,.446),.723,.511,.032,'Teak2',.016)
  for i in range(7):plate(b,(0,-.278,.445+(i-3)*.069),.706,.065,.018,'Tide' if i in (0,6) else 'Sea',.004)
  b.mark((0,-.288,.287),SOUTH,.038)
 with b.part('Car',(0,0,.169),note='Climb the back two brass runners.'):
  chamber(b,0,-.022,.145,.596,.381,.089,'Teak')
  basin(b,(0,-.036,.166),.16,.119,'Porcelain','Cork')
  nuggets(b,(0,-.036,.271),.118,9)
  biscuit(b,(0,-.039,.282),.065,'Balsa')
  for s in SIDES:
   box(b,(s*.276,.061,.378),.033,.035,.445,'Sea',.004)
   b.rod((s*.274,.01,.189),(s*.309,.165,.335),.024,.034,'Teak2',X,.003)
   box(b,(s*.305,.164,.327),.058,.067,.082,'Blue',.005)
  box(b,(0,.061,.586),.591,.057,.037,'Teak2',.005)
  ship(b,'Eye',(0,.039,.581),'Attach hoist line here.')
  ship(b,'Bowl',(0,-.036,.295),'Meal surface')
 with b.part('Suspension',(0,.039,1.517),note='Shorten as the car rises.'):
  disk(b,(0,.039,1.049),.011,.936,'Hemp',UP,9)
 from rigging import spans
 spans(b,('Suspension','HeaderEye','Eye','Car',.011,'telescoping'))
 return b
register('SupperLift',dumbwaiter)
schedule('SupperLift',dict(Serve=(0,1,'Raise the shutter, then lift the tray.')),[
 ('Shutter','position.y','Serve',1.093,[0,.34]),('Shutter','scale.y','Serve',-.565,[0,.34]),('Car','position.y','Serve',.692,[.34,1]),('Suspension','scale.y','Serve',-.692/.936,[.34,1])],
 lambda t:dict(Serve=cliptime(t,.034,.479,.64,.985)),(4.24,-10.12,3.15),.52,5.)
