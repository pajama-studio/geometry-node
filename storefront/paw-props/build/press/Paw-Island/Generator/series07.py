"""Kennels, carts and crossings. Keep the transport separate from its landing."""
from series06 import *
def crate(l=False):
 b=Kit('TravelCrate',l)
 with fix(b,'Carrier'):
  footing(b,.956,1.282,.114,paint='Paint',wood='Rim',r=.117)
  padded(b,(0,0,.188),.807,1.034,.163,'Quilt','Pillow',.46)
  for s in SIDES:
   x=.43*s
   box(b,(x,0,.196),.059,1.156,.21,'Sea',.007)
   for j in SIDES:box(b,(x,j*.548,.509),.069,.073,.788,'Teak',.008)
   box(b,(x,0,.83),.063,1.148,.141,'Paint',.007)
   for i in range(7):
    box(b,(x,(i-3)*.147,.516),.03,.062,.482,'Teak2',.006)
   box(b,(x,0,.295),.068,1.131,.038,'Brass',.004)
   for q in SIDES:button(b,(x,q*.586,.82),scale(Y,q),.019)
  planks(b,(0,.548,.502),.844,.054,.808,7,True)
  squircle(b,(0,0,.918),.981,1.251,.077,'Sea',.083,.006)
  squircle(b,(0,0,.966),.934,1.201,.035,'Teak2',.062)
  for s in SIDES:
   disk(b,(s*.213,0,1.015),.056,.081,'Rim',X)
   disk(b,(s*.171,0,1.015),.017,.143,'Brass',X)
  disk(b,(-.41,-.598,.501),.019,.826,'Brass')
  for h in [.141,.852]:disk(b,(-.41,-.598,h),.046,.079,'Teak',n=12)
  ship(b,'Bedding',(0,0,.249),'Rest point inside carrier')
 with b.part('CarryHandle',(0,0,1.015),note='Raise the folding bail.'):
  for s in SIDES:
   x=s*.139
   disk(b,(x,0,1.015),.029,.052,'Brass',X)
   cable(b,(x,0,1.015),(x,-.204,1.015),.014,'Brass')
  disk(b,(0,-.204,1.015),.029,.316,'Chestnut',X)
  ship(b,'Grip',(0,-.204,1.015),'Top grip when upright')
 with b.part('Wicket',(-.41,-.598,.501),note='Swing the bars out of the opening.'):
  disk(b,(-.41,-.598,.497),.036,.615,'Paint')
  for h in [.21,.793]:
   box(b,(.003,-.598,h),.837,.043,.067,'Sea',.007)
  for i in range(8):disk(b,((i-3.5)*.089,-.599,.501),.013,.558,'Brass',n=10)
  box(b,(.394,-.599,.505),.045,.048,.617,'Sea',.004)
  plate(b,(.366,-.62,.493),.125,.219,.032,'Teak2',.021)
  b.mark((.364,-.637,.532),SOUTH,.041)
  grab(b,(.367,-.64,.432),.084,.049,'Quilt',.012)
  ship(b,'GripDoor',(.367,-.693,.429),'Gate catch')
 return b
register('TravelCrate',crate)
schedule('TravelCrate',dict(Open=(0,1,'Raise the carrying handle and open the gate.')),[
 ('CarryHandle','rotation.x','Open',-pi/2,[0,.354]),('Wicket','rotation.y','Open',-1.875,[.354,1])],
 lambda t:dict(Open=cliptime(t)),(6.9,-10.,5.19),.366,4.)
def hamper(b,c,w,d,h,fillet=.78,base='Teak2'):
 x,y,z=c
 n=20 if b.lite else 36
 def sample(u,t,extra=0):
  u1=1-(1-t)*(1-fillet)
  return (x+(w*.5*u1+extra)*sgnpow(cos(u),.724),y+(d*.5*u1+extra)*sgnpow(sin(u),.724),z+t*h)
 def rim(t,width,mat,extra=0):
  b.rope([sample(i*TAU/n,t,extra)for i in range(n)],width,mat,5 if b.lite else 7,True,guide=UP)
 profile=[(.031,-.005),(.083,.003),(.953,.003),(.977,-.02),(.161,-.024)]
 b.loft([[sample(j*TAU/n,t,r)for j in range(n)]for t,r in profile],['Teak','Cane','Pillow','Cane','Teak2'],True,False)
 b.loft([[sample(j*TAU/n,t,r)for j in range(n)]for t,r in [(0,-.018),(.112,-.006)]],base)
 for j in range(14 if b.lite else 24):
  a=j*TAU/(14 if b.lite else 24)
  cable(b,sample(a,.059,.004),sample(a,.974,.004),.011,'Hemp',6)
 k=5 if b.lite else 9
 for i in range(k):
  t=(i+.5)/k*.84+.082
  if not b.lite:
   b.rope([sample(a,t,.008+.006*cos(12*a+pi*i))for a in graded(0,TAU,72)[:-1]],min(.016,h*.045),'Reed'if i%3 else 'Cane',5,True,guide=UP)
  else:rim(t,.014,'Reed',.008)
 rim(.072,.023,'Teak2');rim(.983,.026,'Teak2');rim(.928,.016,'Cream',.004)
def cycle(l=False):
 b=Kit('BikeBasket',l)
 with fix(b,'Basket'):
  hamper(b,Z,.974,.782,.477)
  padded(b,(0,0,.12),.741,.562,.16,'Felt','Pillow',.694)
  for s in SIDES:
   x=.211*s
   b.rod((x,.319,.079),(x,.403,.468),.068,.073,'Paint',X,.007)
   b.rope([(x,.422,.374),(x,.431,.429),(x,.499,.458),(x,.566,.43),(x,.566,.367)],.024,'Brass',8,guide=X)
   button(b,(x,.405,.321),N,.021)
   disk(b,(.093*s,.371,.507),.047,.071,'Rim',X,n=12)
   disk(b,(.09*s,-.391,.387),.045,.059,'Rim',X,n=12)
  disk(b,(0,.371,.507),.017,.28,'Brass',X)
  disk(b,(0,-.391,.387),.015,.249,'Brass',X)
  ship(b,'Cushion',(0,0,.182),'Basket liner')
 with b.part('Guard',(0,.371,.507),note='The whole wire dome lifts at the mounting side.'):
  disk(b,(0,.371,.507),.033,.101,'Brass',X)
  def dome(a,v):return (.489*cos(a)*cos(v),.378*sin(a)*cos(v),.518+.395*sin(v))
  m=18 if l else 32
  for a in [0,.48,.938]:b.rope([dome(TAU*i/m,a)for i in range(m)],.015 if a else .024,'Brass'if a else'Paint',6,True,guide=UP)
  for i in range(12):
   a=i*TAU/12
   b.rope([dome(a,t)for t in graded(0,1.475,6 if l else 10)],.012,'Paint',6,guide=(-sin(a),cos(a),0))
  disk(b,(0,0,.906),.071,.034,'Teak2')
  button(b,(0,0,.928),UP,.029)
 with b.part('Clasp',(0,-.391,.387),note='Unhook before lifting the guard.'):
  disk(b,(0,-.391,.387),.029,.107,'Flag',X)
  box(b,(0,-.428,.459),.096,.046,.184,'Quilt',.006)
  box(b,(0,-.396,.561),.093,.109,.028,'Brass',.005)
  button(b,(0,-.457,.474),SOUTH,.024)
 return b
register('BikeBasket',cycle)
schedule('BikeBasket',dict(Open=(0,1,'Release the latch, then pivot the wire dome.')),[
 ('Clasp','rotation.x','Open',1.94,[0,.237]),('Guard','rotation.x','Open',-1.397,[.237,1])],
 lambda t:dict(Open=cliptime(t)),(5.46,-11.23,5.71),.376,4.)
def pram(l=False):
 b=Kit('Pram',l)
 with fix(b,'Carriage'):
  for i in SIDES:
   x=i*.456
   disk(b,(x,0,.173),.019,.866,'Brass',Y)
   for q in SIDES:
    y=q*.397
    wheel(b,(x,y,.173),.173,.054,scale(Y,q),'Rim','Brass',7)
    b.rod((x,q*.307,.173),(-x*.722,q*.307,.451),.05,.033+.004*i,'Paint',Y,.004)
  disk(b,(0,0,.3345),.017,.682,'Brass',Y)
  for q in SIDES:button(b,(0,q*.344,.3345),scale(Y,q),.026)
  for i in SIDES:
   y=i*.294
   box(b,(0,y,.438),1.163,.071,.059,'Teak2',.006)
   b.rod((-.391,y,.429),(-.868,y,1.077),.035,.029,'Brass',Y,.004)
  disk(b,(-.868,0,1.077),.032,.664,'Chestnut',Y,10)
  chamber(b,0,0,.454,1.209,.634,.267,'Teak2',.091)
  padded(b,(0,0,.557),1.119,.577,.184,'Pillow','Quilt',.539)
  for s in SIDES:
   plate(b,(0,.311*s,.625),1.128,.201,.035,'Harbour',.043,scale(Y,s))
   plate(b,(.046,s*.319,.711),.117,.175,.049,'Rim',.033,scale(Y,s))
   disk(b,(.046,s*.361,.762),.024,.149,'Brass',Y,n=12)
   disk(b,(.046,s*.438,.762),.063,.038,'Tide',Y)
   button(b,(.046,s*.464,.762),scale(Y,s),.031)
  ship(b,'Bunk',(-.145,0,.634),'Perch in the buggy')
 for i in range(5):
  x=.046;a=(i+1)*.367;r=.46+.023*i
  with b.part('Rib'+str(i+1),(x,0,.762),note='Nested rib on the common side pin.'):
   def hood(u,v,q):
    t=a-.374*(1-u)
    return (x+(r-.01*q)*cos(t),-.343+.686*v,.762+(r-.01*q)*sin(t))
   weave(b,hood,4 if l else 8,3,'Quilt' if i%2 else 'Pillow','Oat',flip=True)
   for s in SIDES:
    y=s*(.346+.016*i)
    tip=x+r*cos(a),y,.762+r*sin(a)
    cable(b,(x,y,.762),tip,.007,'Brass',7)
   disk(b,(x+r*cos(a),0,.762+r*sin(a)),.01,2*(.351+.016*i),'Teak2',Y,9)
 return b
register('Pram',pram)
schedule('Pram',dict(Fold=(0,1,'Fan the individual nested canopy ribs.')),
 [('Rib'+str(i+1),'rotation.z','Fold',-.323*i)for i in range(1,5)],lambda t:dict(Fold=cliptime(t)),(5.49,-10.76,5.26),.123,4.)
def mine(l=False):
 b=Kit('RailCar',l); x=-.645;z=.241
 with fix(b,'Track'):
  for i in range(9):
   u=(i-4)*.368
   box(b,(u,0,.035),.167,.976,.07,'Teak' if i%3 else 'Chestnut',.01)
   for s in SIDES:button(b,(u,s*.403,.072),UP,.014,'Iron','Brass')
  for s in SIDES:
   y=s*.323
   for j in SIDES:
    box(b,(j*.783,y,.081),1.558,.078,.039,'Blue',.003)
    box(b,(j*.7795,y,.108),1.554,.062,.026,'Iron',.004)
   box(b,(0,y,.077),.166,.098,.024,'Brass',.004)
   box(b,(1.496,y,.236),.098,.117,.311,'Teak2',.008)
  box(b,(1.523,0,.368),.116,.89,.128,'Quilt',.008)
  for s in SIDES:button(b,(1.463,s*.315,.368),WEST,.021,'Brass')
  box(b,(-1.49,0,.169),.107,.887,.104,'Teak2',.006)
  ship(b,'Impact',(1.465,0,.368),'Fixed stop face')
 with b.part('Wagon',(x,0,z),note='Move on both axles until the sprung nose reaches the stop.'):
  for s in SIDES:
   disk(b,(x+.397*s,0,z),.024,.739,'Brass',Y)
   for q in SIDES:
    box(b,(x+.397*s,.221*q,.305),.113,.061,.204,'Iron',.007)
   box(b,(x,s*.215,.367),1.124,.067,.076,'Tide',.004)
  chamber(b,x,0,.391,1.184,.834,.442,'Teak2')
  padded(b,(x,0,.485),1.024,.713,.168,'Oat','Harbour',.535)
  for s in SIDES:
   y=s*.414
   for i in range(3):
    box(b,(x,y,.504+i*.116),1.117,.042,.109,'Paint'if i!=1 else 'Sea',.005)
   for q in SIDES:
    box(b,(x+.481*q,y+s*.028,.619),.057,.039,.394,'Brass',.004)
    for h in [.484,.759]:button(b,(x+.481*q,y+s*.052,h),scale(Y,s),.017,'Iron')
   b.mark((x,y+s*.022,.622),scale(Y,s),.106)
  box(b,(x+.529,0,.366),.118,.503,.093,'Teak',.008)
  for s in SIDES:disk(b,(x+.575,s*.126,.367),.053,.069,'Brass',X)
  ship(b,'Seat',(x,0,.545),'Bedding inside the moving wagon')
 for s,n in zip(SIDES,('Trailing','Leading')):
  u=x+.397*s
  with b.part(n,(u,0,z),'Wagon','Turn the flanged wheels with the car.'):
   for q in SIDES:
    wheel(b,(u,.323*q,z),.122,.065,scale(Y,q),'Tar','Brass',roundel=True)
    disk(b,(u,.277*q,z),.134,.018,'Blue',Y,n=20)
 with b.part('Buffer',(x+.812,0,.368),'Wagon','Retract the plunger at the end of the track.'):
  box(b,(x+.786,0,.368),.04,.472,.109,'Rubber',.016)
  for s in SIDES:disk(b,(x+.804,s*.124,.368),.033,.018,'Rubber',X,n=10)
  for s in SIDES:disk(b,(x+.627,s*.126,.367),.023,.304,'Iron',X)
  ship(b,'Nose',(x+.812,0,.368),'Tip stops against the crossbar')
 with b.part('Springs',(x+.599,0,.367),'Wagon','Compress the bellows by the same distance.'):
  for s in SIDES:
   with b.at((x+.688,.126*s,.367),axes=side_frame(X)):
    b.wind(Z,.041,.178,.026,'Brass','Oxide')
 return b
register('RailCar',mine)
schedule('RailCar',dict(Travel=(0,1.408,'Metres along the track. The buffer compensates after contact.')),[
 ('Wagon','position.x','Travel'),('Trailing','rotation.z','Travel',-1/.122),('Leading','rotation.z','Travel',-1/.122),('Buffer','position.x','Travel',-.11,[1.298,1.408]),('Springs','scale.x','Travel',-.11/.178,[1.298,1.408])],
 lambda t:dict(Travel=1.408*cliptime(t)),(6.13,-11.22,5.06),.461,5.)
def bollard(b,p,r=.036,h=.146):
 x,y,z=p
 disk(b,(x,y,z+.023),r*1.313,.048,'Teak')
 disk(b,(x,y,z+h*.5),r,h,'Iron',n=10)
 disk(b,(x,y,z+h),r*1.203,.032,'Brass',n=12)
def winch(b,p,r,d,axis=Y):
 x,y,z=p
 with b.at(p,axes=side_frame(axis)):
  b.wind(Z,r,d,.022,'Manila','LightSisal')
  for s in SIDES:
   disk(b,(0,0,s*d*.5),r+.032,.027,'Teak2',n=16)
   disk(b,(0,0,s*(d*.5+.012)),r*.55,.025,'Brass',n=14)
   button(b,(r*.772,0,s*(d*.5+.015)),scale(UP,s),.015,'Red')
def ferry(l=False):
 b=Kit('RopeFerry',l);h=.612
 with fix(b,'Banks'):
  squircle(b,(0,0,.049),4.379,1.315,.098,'Tide',.107)
  squircle(b,(0,0,.104),4.234,1.219,.08,'Lake',.103)
  for s in SIDES:
   x=1.84*s
   for q in SIDES:
    for i in SIDES:disk(b,(x+.235*i,q*.477,.153),.059,.269,'Chestnut',n=10)
    box(b,(x,.207*q,.404),.084,.067,.328,'Paint',.009)
    button(b,(x,q*.246,.517),scale(Y,q),.033)
    bollard(b,(x+.208*s,q*.443,.293))
   planks(b,(x,0,.269),.67,1.183,.057,5,True)
   disk(b,(x,0,.515),.024,.593,'Brass',Y)
   ship(b,'SheaveLeft' if s<0 else 'SheaveRight',(x,0,h),'Fixed tangent point')
 for s,n in zip(SIDES,('DrumLeft','DrumRight')):
  with b.part(n,(1.84*s,0,.515),note='Turn on the winding axle.'):
   winch(b,(1.84*s,0,.515),.098,.267)
   box(b,(1.84*s+.069,-.281,.515),.198,.033,.041,'Brass',.006)
   disk(b,(1.84*s+.151,-.32,.515),.025,.118,'Chestnut',Y)
 x=-.817
 with b.part('Raft',(x,0,.231),note='Cable raft slides horizontally between jetties.'):
  for j in [-1,0,1]:
   disk(b,(x+j*.348,0,.196),.093,1.043,'Teak',Y,n=12)
  planks(b,(x,0,.279),1.035,1.059,.052,7)
  for s in SIDES:
   u=x+s*.439
   box(b,(u,0,.457),.077,.073,.369,'Teak2',.006)
   box(b,(u,0,.61),.103,.109,.113,'Rim',.012)
   button(b,(u,-.057,.612),SOUTH,.019)
   for q in SIDES:
    disk(b,(u,q*.444,.428),.029,.283,'Teak')
    disk(b,(u,q*.241,.538),.029,.459,'Teak2',Y)
   ship(b,'RaftLeft'if s<0 else 'RaftRight',(u,0,h),'Moving tow eye')
  box(b,(x,0,.316),.671,.74,.032,'Harbour',.013)
  ship(b,'Deck',(x,0,.332),'Ride here')
 for s,n in zip(SIDES,('Left','Right')):
  a=(s*1.84,0,h);q=(x+s*.439,0,h)
  with b.part(n+'Line',a,note='Replace just this line when applying external dynamics.'):
   cable(b,a,q,.011,'Hemp',8)
  spans(b,(n+'Line','Sheave'+n,'Raft'+n,'Raft',.011,'telescoping'))
 return b
register('RopeFerry',ferry)
schedule('RopeFerry',dict(Cross=(0,1.634,'Pull the raft across in metres.')),[
 ('Raft','position.x','Cross'),('DrumLeft','rotation.z','Cross',-1/.097),('DrumRight','rotation.z','Cross',-1/.097),
 ('LeftLine','scale.x','Cross',1/.584),('RightLine','scale.x','Cross',-1/2.218)],
 lambda t:dict(Cross=1.634*cliptime(t)),(4.52,-10.67,6.58),.279,6.)
def well(l=False):
 b=Kit('BasketLift',l);h=2.037
 with fix(b,'Wellhead'):
  disk(b,(0,0,.056),.761,.112,'Rim',n=24)
  disk(b,(0,0,.112),.657,.038,'Teak2',n=24)
  for i in range(3):
   for j in range(12):
    a=(j+.5*(i%2))*pi/6
    curved(b,Z,.57,.707,.098+i*.107,.208+i*.107,a+.006,a+pi/6-.006,('Teak','Teak2','Teak3','Chestnut')[(i*3+j)%4],8)
  b.mount((0,0,.443),.542,.741,.091,'Teak2',n=24)
  b.mount((0,0,.453),.72,.751,.036,'Brass',n=24)
  for s in SIDES:
   x=.671*s
   box(b,(x,.102,1.326),.112,.122,1.811,'Paint',.009)
   for i in SIDES:b.rod((x,i*.251+.101,.454),(x,.102,.859),.077,.069+.004*i,'Teak2',X,.007)
   box(b,(x,.102,h),.139,.231,.214,'Teak2',.009)
   disk(b,(x,.102,h),.076,.169,'Brass',X)
  box(b,(0,.102,2.243),1.471,.157,.096,'Sea',.009)
  disk(b,(0,.102,h),.028,1.581,'Blue',X)
  ship(b,'WindlassTop',(0,0,h),'Fixed line tangent on front of spool')
 with b.part('Windlass',(0,.102,h),note='Reel from the forward tangent of the winding barrel.'):
  winch(b,(0,.102,h),.102,.543,X)
  box(b,(.78,.102,h-.149),.043,.047,.382,'Brass',.007)
  disk(b,(.877,.102,h-.317),.032,.227,'Teak',X)
  disk(b,(.979,.102,h-.317),.042,.042,'Flag',X)
  ship(b,'Crank',(.904,.102,h-.317),'Turning handle')
 with b.part('Creel',(0,0,.137),note='Wicker carrier travels through the open well.'):
  hamper(b,(0,0,.137),.819,.619,.342,.785)
  padded(b,(0,0,.224),.599,.455,.114,'Pillow','Quilt',.657)
  b.ring((0,0,.85),.046,.012,'Brass',18,6,SOUTH)
  ship(b,'Yoke',(0,0,.893),'Load-line end on brass ring')
  ship(b,'Floor',(0,0,.269),'Basket lining')
  for q in SIDES:
   for i in SIDES:
    a=('East'if q>0 else'West')+('Back'if i>0 else'Front')
    p=(q*.285,i*.25,.486)
    disk(b,(p[0],p[1],.461),.033,.065,'Red',n=10)
    ship(b,a+'Eye',p,'Basket corner lashing')
    ship(b,a+'Ring',(q*.026,i*.006,.815),'Bridle end at ring')
 for q in SIDES:
  for i in SIDES:
   a=('East'if q>0 else'West')+('Back'if i>0 else'Front')
   p=(q*.285,i*.25,.486);u=(q*.026,i*.006,.815)
   with b.part(a+'Stay',p,'Creel','Individual bridle.'):
    cable(b,p,u,.009,'Hemp',8)
   spans(b,(a+'Stay',a+'Eye',a+'Ring','Creel',.009,'bridle'))
 with b.part('Hoist',(0,0,h),note='Load line. Independent of drum and basket.'):
  cable(b,(0,0,h),(0,0,.893),.014,'Sisal',9)
 spans(b,('Hoist','WindlassTop','Yoke','Creel',.014,'telescoping'))
 return b
register('BasketLift',well)
schedule('BasketLift',dict(Lift=(0,.924,'Raise the basket in metres.')),[
 ('Creel','position.y','Lift'),('Windlass','rotation.x','Lift',-1/.102),('Hoist','scale.y','Lift',-1/1.144)],
 lambda t:dict(Lift=.924*cliptime(t)),(5.43,-10.89,4.41),.383,5.)
def gondola(l=False):
 b=Kit('CableCabin',l)
 with fix(b,'Gantry'):
  for s in SIDES:
   x=s*1.626;z=1.906+.25*x
   footing(b,.513,1.091,.121,(x,0),paint='Teak2')
   for j in SIDES:
    y=j*.369
    box(b,(x,y,z*.5+.084),.108,.106,z+.008,'Sea',.008)
    box(b,(x,y,.229),.147,.154,.292,'Tide',.01)
    b.rod((x,y,.625),(x,-y,.25),.047,.067+.004*j,'Teak',X,.004)
    b.rod((x,j*.167,.096),(x,y,.485),.058,.046,'Teak2',X,.005)
    button(b,(x,y+j*.059,z),scale(Y,j),.029)
   box(b,(x,0,z),.158,1.049,.126,'Teak2',.009)
   disk(b,(x,0,z),.106,.21,'Brass',Y,12)
   ship(b,'Summit'if s>0 else 'Valley',(x,0,z),'Track rope fixing')
  for j in SIDES:
   box(b,(0,j*.369,.051),3.15,.126,.072,'Teak',.006)
 with b.part('TrackRope',(-1.626,0,1.4995),note='Fixed inclined support cable. Ride sockets follow its slope.'):
  cable(b,(-1.626,0,1.4995),(1.626,0,2.3125),.019,'Tar',10)
 u=-.898;z=1.906+.25*u
 b.add('Across',(u,0,z),note='Horizontal part of travel. Combine with Cabin rise.')
 with b.part('Cabin',(u,0,z),'Across','Vertical part of travel. The cabin remains level.'):
  p=z-1.342
  squircle(b,(u,0,p),1.016,.768,.106,'Teak2',.089)
  padded(b,(u,0,p+.109),.939,.645,.122,'Pillow','Fawn',.585)
  for s in SIDES:
   for j in SIDES:
    box(b,(u+s*.419,j*.31,p+.448),.061,.058,.879,'Paint',.006)
   box(b,(u+.429*s,0,p+.247),.054,.644,.424,'Quilt',.005)
   box(b,(u+.429*s,0,p+.46),.078,.706,.042,'Teak2',.005)
   plate(b,(u,.32*s,p+.167),.871,.259,.053,'Quilt',.051,scale(Y,s))
   b.mark((u,.349*s,p+.171),scale(Y,s),.073)
   box(b,(u,s*.323,p+.307),.868,.062,.046,'Teak2',.007)
   for q in SIDES:
    disk(b,(u+s*.437,.113*q,p+.658),.014,.399,'Brass')
  squircle(b,(u,0,p+.901),1.078,.839,.096,'Sea',.085,.008)
  squircle(b,(u,0,p+.958),.999,.782,.047,'Tide',.075)
  for s in SIDES:
   y=.118*s
   disk(b,(u,y,z-.334),.068,.113,'Brass')
   box(b,(u,y,z-.127),.067,.052,.457,'Paint',.007)
   b.rod((u-.262,y,z+.0445),(u+.262,y,z+.1755),.066,.057,'Teak2',Y,.004)
  for s in SIDES:
   dx=s*.197
   disk(b,(u+dx,0,z+.11+.25*dx),.016,.34,'Brass',Y)
   ship(b,'WheelA'if s<0 else'WheelB',(u+dx,0,z+.11+.25*dx),'Wheel centre')
  ship(b,'Seat',(u,0,p+.155),'Ride point in suspended cabin')
 for s,n in zip(SIDES,('LowerRoller','UpperRoller')):
  dx=s*.197;p=(u+dx,0,z+.11+.25*dx)
  with b.part(n,p,'Cabin','Suspension roller following the rope.'):
   wheel(b,p,.089,.069,Y,'Tide','Gold',5,True)
   for j in SIDES:
    disk(b,plus(p,(0,j*.042,0)),.098,.016,'Rim',Y,16)
    button(b,plus(p,(.049,j*.055,0)),scale(Y,j),.02)
 spans(b,('TrackRope','Valley','Summit','Cabin',.019,'track'))
 return b
register('CableCabin',gondola)
schedule('CableCabin',dict(Travel=(0,1.796,'Horizontal travel. The rig adds 0.25 m of rise per metre.')),[
 ('Across','position.x','Travel'),('Cabin','position.y','Travel',.25),('LowerRoller','rotation.z','Travel',-sqrt(1.0625)/.089),('UpperRoller','rotation.z','Travel',-sqrt(1.0625)/.089)],
 lambda t:dict(Travel=1.796*cliptime(t)),(4.14,-12.37,4.5),.295,6.)
def ski(b,c,length,width):
 x,y,z=c
 sections=[]
 for i,h in [(-.49,.043),(-.473,.009),(-.36,0),(.261,0),(.392,.016),(.49,.086),(.513,.119)]:
  u=width*.5*(.71 if i>.41 else 1)
  sections.append([(x+i*length,y+v,z+h+k)for v,k in [(-u,0),(u,0),(u,.038),(-u,.038)]])
 b.loft(sections,'Tide')
 for s in SIDES:
  b.rope([plus(row[3 if s<0 else 2],(0,0,-.003))for row in sections],.006,'Brass',6,guide=Y)
def sled(l=False):
 b=Kit('SnowSled',l)
 with fix(b,'Snow'):
  squircle(b,(0,0,.043),3.176,1.347,.086,'MistGreen',.172,.012)
  squircle(b,(0,0,.091),3.119,1.309,.063,'Porcelain',.141,.01)
  for s in SIDES:
   for j in range(6):
    x=(j-2.5)*.523
    oval(b,(x,s*(.547+.032*cos(j)),.122),(.179,.062,.027+.014*sin(2*j)),'Pillow',n=10,low=1)
   for x in (-1.33,1.33):
    disk(b,(x,s*.562,.211),.036,.216,'Quilt',n=10)
    disk(b,(x,s*.562,.289),.039,.029,'Pillow',n=10)
  ship(b,'SnowLine',(0,0,.1225),'Surface of the track')
 x=-.711
 with b.part('Sled',(x,0,.1225),note='Slide along the snow. The front skis have a separate steering post.'):
  for s in SIDES:
   y=s*.255
   ski(b,(x-.247,y,.122),.741,.111)
   for q in SIDES:box(b,(x-.25+.195*q,y,.226),.055,.069,.15,'Teak',.004)
   box(b,(x,y,.312),1.138,.067,.076,'Teak2',.006)
   b.rod((x-.481,y,.327),(x-.331,y,.596),.045,.033,'Brass',Y,.004)
  disk(b,(x-.331,0,.596),.02,.607,'Teak',Y)
  for y in (-.114,.114):plate(b,(x-.332,y,.551),.193,.106,.035,'Fawn')
  planks(b,(x-.121,0,.379),.887,.631,.074,5)
  padded(b,(x-.084,0,.471),.672,.531,.144,'Quilt','Oat',.657)
  box(b,(x+.433,0,.335),.121,.562,.047,'Teak',.004)
  disk(b,(x+.433,0,.349),.067,.076,'Rim')
  ship(b,'Seat',(x-.07,0,.521),'Padded sled deck')
 x+=.433
 with b.part('Steer',(x,0,.232),'Sled','Yaw both front skis about the kingpin.'):
  disk(b,(x,0,.337),.018,.283,'Brass')
  disk(b,(x,0,.481),.022,.371,'Chestnut',Y)
  box(b,(x,0,.206),.062,.659,.069,'Paint',.006)
  for s in SIDES:
   box(b,(x,.226*s,.183),.065,.067,.081,'Teak2',.005)
   ski(b,(x,.226*s,.122),.511,.119)
   disk(b,(x,.166*s,.481),.026,.096,'Quilt',Y)
 return b
register('SnowSled',sled)
schedule('SnowSled',dict(Slide=(0,1.422,'Sled excursion in metres.'),Steer=(-.31,.31,'Front steering angle in radians.')),[
 ('Sled','position.x','Slide'),('Steer','rotation.y','Steer')],lambda t:dict(Slide=1.422*cliptime(t),Steer=.287*sin(3*TAU*t)*sin(pi*t)),(5.39,-11.42,4.92),.274,5.)
def sidecar(l=False):
 b=Kit('Sidecar',l)
 with fix(b,'Car'):
  # A small garage stand replaces the host motorcycle.
  squircle(b,(.278,.137,.031),.237,.749,.062,'Teak',.056)
  for s in SIDES:
   box(b,(.278,.29+.152*s,.137),.08,.083,.173,'Blue',.009)
   box(b,(0,.29+.152*s,.212),.757,.111,.077,'Iron',.009)
  disk(b,(0,.137,.25),.026,1.163,'Brass',X)
  wheel(b,(-.514,.137,.25),.25,.098,WEST,'Tar','Brass',7)
  with b.at((-.512,.137,.25),axes=side_frame(X)):
   curved(b,Z,.269,.301,-.089,.089,-.198,pi+.198,'Quilt',26)
  for s in SIDES:
   b.rod((-.428,.137,.243),(-.471,.137+s*.202,.445),.024,.021,'Brass',X,.002)
   if s==1:disk(b,(.537,.137,.25),.044,.129,'Blue',X)
   disk(b,(.473,.137+.067*s,.389),.021,.271,'Brass',UP)
   b.ring((.473,.137+.067*s,.546),.031,.011,'Brass',14,6,X)
   box(b,(.421,.137+.067*s,.434),.126,.044,.043,'Iron',.004)
  squircle(b,(0,0,.299),.833,1.399,.105,'Quilt',.242,.011)
  padded(b,(0,.119,.426),.721,.978,.188,'Felt','Pillow',.546)
  plate(b,(0,.568,.607),.763,.556,.133,'Tide',.092)
  for s in SIDES:
   box(b,(s*.373,.063,.461),.071,1.018,.293,'Quilt',.009)
   box(b,(s*.373,.078,.622),.089,.922,.053,'Teak2',.009)
   box(b,(s*.367,-.362,.647),.074,.103,.205,'Tide',.011)
   disk(b,(s*.37,-.368,.729),.052,.097,'Brass',X)
  squircle(b,(0,-.485,.459),.796,.462,.376,'Quilt',.197,.021)
  squircle(b,(0,-.494,.635),.753,.406,.069,'ClayRed',.178)
  disk(b,(0,-.708,.499),.086,.057,'Brass',Y)
  disk(b,(0,-.741,.499),.063,.021,'Pillow',Y)
  disk(b,(0,-.368,.729),.021,.855,'Brass',X)
  for q in SIDES:
   box(b,(.311,-.296+q*.139,.2175),.246,.059,.063,'Teak',.006)
  ship(b,'Saddle',(0,.063,.497),'Perch behind the windscreen')
 with b.part('Screen',(0,-.368,.729),note='Tilt the transparent screen into riding position.'):
  squircle(b,(0,-.544,.729),.617,.347,.012,'Glazing',.052,.002)
  for s in SIDES:box(b,(s*.304,-.542,.729),.029,.374,.041,'Brass',.005)
  disk(b,(0,-.711,.729),.021,.635,'Teak',X)
  disk(b,(0,-.368,.729),.031,.641,'Paint',X)
 with b.part('RunningBoard',(.169,-.296,.164),note='Extend on the two underbody guides.'):
  squircle(b,(.169,-.296,.147),.451,.453,.064,'Teak2',.054)
  for i in range(4):
   box(b,(.032+i*.1,-.296,.175),.036,.341,.016,'Rim',.004)
  for s in SIDES:box(b,(.052,-.296+s*.139,.175),.522,.031,.029,'Brass',.003)
  ship(b,'Step',(.221,-.296,.188),'Entry step')
 return b
register('Sidecar',sidecar)
schedule('Sidecar',dict(Board=(0,1,'Raise the windscreen and slide out the step.')),[
 ('Screen','rotation.x','Board',-1.697,[0,.78]),('RunningBoard','position.x','Board',.424,[.29,1])],
 lambda t:dict(Board=cliptime(t)),(-7.02,-9.23,5.51),.428,4.)
def trunk(l=False):
 b=Kit('TrunkRamp',l)
 with fix(b,'Trunk'):
  footing(b,1.252,1.039,.138,paint='Teak',wood='Chestnut')
  box(b,(0,0,.196),1.144,.886,.177,'Harbour',.014)
  for s in SIDES:
   x=.538*s
   box(b,(x,0,.603),.086,.904,.679,'Paint',.009)
   box(b,(x,-.434,.62),.104,.055,.639,'Teak2',.007)
   for h in [.379,.851]:button(b,(x,-.467,h),SOUTH,.027)
   disk(b,(x,-.483,.315),.044,.102,'Brass',X)
   disk(b,(x,.409,.975),.043,.09,'Brass',X)
  planks(b,(0,.417,.596),1.024,.057,.676,6,True)
  padded(b,(0,-.004,.373),.928,.683,.199,'Pillow','Quilt')
  disk(b,(0,.409,.975),.018,1.203,'Brass',X)
  disk(b,(0,-.483,.315),.016,1.173,'Brass',X)
  ship(b,'Bed',(0,0,.456),'At the head of the ramp')
 with b.part('CaseLid',(0,.409,.975),note='Tip the lid back before deploying the paired leaves.'):
  squircle(b,(0,-.041,1.006),1.199,.993,.087,'Tide',.057,.007)
  for s in SIDES:box(b,(.391*s,-.041,1.041),.073,.961,.031,'Fawn',.005)
  disk(b,(0,.409,.975),.034,.923,'Teak',X)
 with b.part('FirstLeaf',(0,-.483,.315),note='Lower the straightened ramp onto the ground.'):
  plate(b,(0,-.483,.604),.876,.572,.042,'Teak2',.026)
  disk(b,(0,-.483,.315),.032,.886,'Rim',X)
  for i in range(5):box(b,(0,-.456,.381+i*.111),.755,.019,.043,'Pillow',.004)
  for s in SIDES:disk(b,(s*.315,-.515,.893),.037,.133,'Teak',X)
  disk(b,(0,-.515,.893),.014,.901,'Brass',X)
 with b.part('Toe',(0,-.515,.893),'FirstLeaf','Swing out before lowering the first leaf.'):
  plate(b,(0,-.547,.605),.872,.575,.041,'Paint',.024)
  disk(b,(0,-.515,.893),.034,.462,'Teak2',X)
  for i in range(5):box(b,(0,-.573,.383+i*.11),.749,.02,.041,'Pillow',.005)
  # Compensate for the decagonal tyre profile at the lowered angle.
  disk(b,(0,-.547,.32),.0309 if l else .031,.89,'Rubber',X)
  ship(b,'Foot',(0,-.547,.32),'Toe roller centre')
 return b
register('TrunkRamp',trunk)
schedule('TrunkRamp',dict(Load=(0,1,'Open lid, unfold toe, lower ramp. Reverse to stow.')),[
 ('CaseLid','rotation.x','Load',-1.719,[0,.28]),('Toe','rotation.x','Load',-pi,[.28,.59]),('FirstLeaf','rotation.x','Load',acos((.0315-.315)/1.151),[.59,1])],
 lambda t:dict(Load=cliptime(t,.014,.463,.596,.975)),(7.27,-10.51,5.36),.493,6.)
