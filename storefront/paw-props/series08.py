"""The shortcut yard. Walk-through openings, captured hinges and floor-contact paths."""
from series07 import *
def portal(l=False):
 b=Kit('RoundFlap',l);h=.677
 with fix(b,'Porthole'):
  footing(b,1.69,.743,.109,paint='Rim',wood='Teak2')
  b.mount((0,0,h),.481,.606,.211,'Paint',Y,n=32)
  for s in SIDES:
   b.mount((0,s*.109,h),.482,.575,.043,'Teak2',Y,n=32)
   b.ring((0,s*.132,h),.501,.014,'Brass',32,6,Y)
   for i in range(12):
    a=TAU*(i+.5)/12
    button(b,(.548*cos(a),s*.134,h+.548*sin(a)),scale(Y,s),.023)
   box(b,(s*.686,0,.456),.086,.084,.722,'Teak',.009)
   box(b,(s*.624,0,.68),.112,.094,.09,'Brass',.009)
   b.rod((s*.282,0,.106),(s*.461,0,.406),.111,.161,'Sea',Y,.007)
  disk(b,(0,0,1.015),.017,.81,'Brass',X,n=12)
  ship(b,'Centre',(0,0,h),'Clear aperture centre')
 with b.part('PetDoor',(0,0,1.015),note='The flap can swing through the frame in either direction.'):
  disk(b,(0,0,h),.413,.024,'Glazing',Y,n=28)
  b.mount((0,0,h),.378,.417,.052,'Tide',Y,n=28)
  disk(b,(0,0,1.015),.032,.278,'Brass',X,n=12)
  for s in SIDES:b.mark((0,s*.014,h-.18),scale(Y,s),.066)
  plate(b,(0,0,h-.379),.189,.094,.061,'Quilt',.024)
  ship(b,'Tab',(0,0,h-.391),'Soft bottom edge')
 return b
register('RoundFlap',portal)
one('RoundFlap','Swing','PetDoor','rotation.x',1.174,'Push the door from either side.',curve=lambda t:sin(TAU*t)*(1-.17*sin(pi*t)),minimum=-1,eye=(6.44,-9.67,3.7),t=.721,span=3.5)
def pocket(l=False):
 b=Kit('PocketDoor',l)
 with fix(b,'Pocket'):
  footing(b,2.243,.652,.099,wood='Teak',paint='Cork')
  for x in (-1.037,1.037):
   box(b,(x,0,.718),.093,.299,1.259,'Rim',.008)
   for z in (.246,1.247):button(b,(x,-.154,z),SOUTH,.021)
  for s in SIDES:
   planks(b,(.516,.111*s,.702),1.024,.049,1.214,6,True,palette=['Sea','Paint','Sea','Sea','Paint','Sea'])
   for z in (.17,1.247):box(b,(.519,.141*s,z),1.078,.043,.091,'Teak2',.007)
   box(b,(.031,s*.119,.706),.069,.092,1.226,'Teak',.007)
   b.mark((.536,.137*s,.84),scale(Y,s),.127)
   for j in range(4):box(b,(.52,s*.14,.379+j*.055),.552,.032,.028,'Rim',.004)
  box(b,(0,0,1.331),2.264,.353,.099,'Teak2',.009)
  disk(b,(0,0,1.236),.014,2.041,'Brass',X)
  box(b,(0,0,.103),2.002,.066,.021,'Brass',.005)
  ship(b,'Passage',(-.527,0,.114),'Opening at the sill')
 with b.part('Door',(-.504,0,.11),note='Slide into the centre of the twin walls.'):
  planks(b,(-.504,0,.658),.961,.043,1.083,6,True)
  for z in [.202,1.13]:box(b,(-.504,-.029,z),.963,.033,.104,'Tide',.006)
  for s in SIDES:
   x=-.504+s*.31
   box(b,(x,0,1.19),.073,.045,.111,'Iron',.004)
   disk(b,(x,0,1.236),.031,.108,'Brass',X)
  plate(b,(-.893,-.021,.696),.103,.251,.028,'Brass')
  plate(b,(-.893,-.04,.696),.047,.169,.018,'Tide')
  ship(b,'Recess',(-.893,-.049,.696),'Recessed handle')
 return b
register('PocketDoor',pocket)
one('PocketDoor','Open','Door','position.x',.959,'Slide the panel into the pocket.',eye=(5.36,-11.61,4.89),t=.254)
def folding(l=False):
 b=Kit('FanGate',l);x=-.799;w=.3995
 with fix(b,'Posts'):
  for q in SIDES:
   a=x*q
   squircle(b,(a-.063*q,0,.038),.194,.704,.076,'Teak2',.027)
   box(b,(a-.103*q,0,.409),.079,.088,.733,'Sea',.009)
   disk(b,(a-.105*q,0,.775),.062,.047,'Teak2')
   for z in (.118,.696):box(b,(a-.076*q,0,z),.161 if q>0 else .056,.072,.068,'Brass',.006)
  disk(b,(x,0,.409),.021,.669,'Brass')
  squircle(b,(0,0,.046),1.603,.165,.05,'Teak',.025)
  box(b,(0,0,.073),1.612,.048,.019,'Brass',.003)
  ship(b,'Path',(0,0,.083),'Threshold centre')
 last=None
 for i in range(4):
  start=x+i*w;name='Panel'+str(i+1)
  with b.part(name,(start,0,.403),last,'A linked barrier leaf.'):
   mid=start+w*.5
   for j in [0,1]:
    h=.202+.373*j
    box(b,(mid,0,h),.259,.035,.063,'Teak',.006)
    for s in SIDES:
     u=start if s<0 else start+w
     z=h+s*.019
     box(b,(u-.047*s,0,z),.093,.021,.023,'Brass',.003)
     disk(b,(u,0,z),.026,.026,'Rim')
   for j in range(4):
    u=mid+(j-1.5)*.061
    box(b,(u,0,.386),.034,.026,.344,'Sea'if i%2 else 'Teak2',.006)
   if i!=3:
    disk(b,(start+w,0,.388),.012,.533,'Brass')
    for h in [.144,.648]:disk(b,(start+w,0,h),.024,.029,'Brass')
  last=name
 with b.part('Runner',(x+4*w,0,.403),last,'The end frame tracks the centre of the brass slide.'):
  disk(b,(x+4*w,0,.408),.013,.613,'Teak')
  box(b,(x+4*w,0,.118),.075,.081,.073,'Rim',.005)
  oval(b,(x+4*w,0,.704),.041,'Quilt')
  ship(b,'Knob',(x+4*w,0,.704),'Latch knob on the sliding post')
 return b
register('FanGate',folding)
schedule('FanGate',dict(Fold=(0,1,'The four linked panels fold onto one side.')),
 [('Panel'+str(i+1),'rotation.y','Fold',v*1.332)for i,v in enumerate((1,-2,2,-2))]+[('Runner','rotation.y','Fold',1.332)],lambda t:dict(Fold=cliptime(t)),(5.5,-10.27,6.77),.305,4.)
def hayloft(l=False):
 b=Kit('Hayloft',l)
 y=-.218;z=1.371;L=.853
 with fix(b,'Loft'):
  for s in SIDES:
   x=.499*s
   for q in SIDES:
    u=.278+.412*q
    squircle(b,(x,u,.041),.184,.189,.082,'Rim')
    box(b,(x,u,.763),.092,.092,1.397,'Teak',.011)
    b.rod((x,u,1.079),(x,.279+.098*q,1.417),.066,.052,'Teak2',X,.005)
   box(b,(x,.273,1.449),.107,.984,.086,'Paint',.006)
   box(b,(s*.452,-.184,1.401),.134,.155,.136,'Sea',.008)
   disk(b,(x,y,z),.047,.113,'Brass',X)
   button(b,(s*.567,y,z),scale(X,s),.04)
   b.rod((x,.69,.257),(-x,.69,1.277),.064,.041+.004*s,'Teak',Y,.005)
  planks(b,(0,.245,1.515),1.17,1.047,.08,7)
  for j in range(4):
   disk(b,((j-1.5)*.314,.708,1.659),.026,.263,'Paint',n=10)
  disk(b,(0,.708,1.77),.03,1.066,'Teak2',X)
  disk(b,(0,y,z),.019,1.127,'Brass',X)
  ship(b,'Landing',(0,.004,1.555),'Front edge of hayloft')
 with b.part('Upper',(0,y,z),note='Lower the paired rails together, then unfold the foot.'):
  disk(b,(0,y,z),.037,.792,'Tide',X)
  for s in SIDES:
   box(b,(s*.343,y+L*.5,z),.056,L,.068,'Paint',.005)
   disk(b,(s*.343,y+L,z-.046),.056,.062,'Teak',X)
   button(b,(s*.38,y+L,z-.046),scale(X,s),.026)
  for j in range(4):box(b,(0,y+(j+.58)*L/4,z),.681,.103,.041,'Teak2',.005)
  disk(b,(0,y+L,z-.046),.017,.778,'Brass',X)
 with b.part('Lower',(0,y+L,z-.046),'Upper','Lower half opens about its side knuckles.'):
  for s in SIDES:
   box(b,(s*.278,y+L*.5,z-.092),.056,L,.064,'Sea',.006)
   disk(b,(s*.278,y+L,z-.046),.052,.053,'Brass',X)
   disk(b,(s*.278,y,z-.092),.041,.098,'Rubber',X,n=22)
  for j in range(4):
   box(b,(0,y+(j+.51)*L/4,z-.092),.563,.105,.042,'Teak2',.008)
   for s in SIDES:b.screw((s*.206,y+(j+.51)*L/4,z-.114),.012,(0,0,-1))
  ship(b,'Toe',(0,y,z-.092),'Bottom roller axis')
 return b
register('Hayloft',hayloft)
schedule('Hayloft',dict(Lower=(0,1,'Lower the upper half and reverse the toe section.')),[
 ('Upper','rotation.x','Lower',-pi+asin((1.371-.04146)/1.706),[0,.551]),
 ('Lower','rotation.x','Lower',pi,[.551,1])],lambda t:dict(Lower=cliptime(t,.025,.443,.607,.98)),(7.9,-11.25,5.58),.484,6.)
def spiral(l=False):
 b=Kit('SpiralStair',l)
 with fix(b,'Mast'):
  disk(b,(0,0,.059),.581,.118,'Teak2',n=28)
  disk(b,(0,0,.133),.482,.059,'Rim',n=24)
  disk(b,(0,0,1.141),.078,2.163,'Teak',n=14)
  for j in range(7):
   z=.262+.282*j
   disk(b,(0,0,z-.059),.125,.048,'Brass',n=14)
  disk(b,(0,0,2.224),.423,.072,'Tide',n=24)
  padded(b,(0,0,2.312),.871,.876,.125,'Pillow','Quilt',.968)
  ship(b,'HighPerch',(0,0,2.364),'Top platform')
 for j in range(7):
  z=.262+.282*j
  with b.part('Tread'+str(j+1),(0,0,z),note='Rotate around centre spindle.'):
   disk(b,(0,0,z),.146,.119,'Paint',n=16)
   squircle(b,(0,-.413,z),.424,.675,.068,'Teak2',.111,.006)
   squircle(b,(0,-.464,z+.046),.39,.542,.036,('Fern','Fawn','Harbour','Quilt','Harbour','Oat','Felt')[j],.089)
   for s in SIDES:b.screw((s*.127,-.689,z+.065),.01,UP)
   ship(b,'Paw'+str(j+1),(0,-.518,z+.064),'Tread centre')
 return b
register('SpiralStair',spiral)
schedule('SpiralStair',dict(Fan=(0,1,'Fan seven steps around a spindle.')),
 [('Tread'+str(i+1),'rotation.y','Fan',(.773*i+.121),[.054*(6-i),1-.042*i])for i in range(7)],
 lambda t:dict(Fan=cliptime(t,.018,.488,.707,.989)),(5.72,-10.54,6.491),.52,6.)
def treadmill(l=False):
 b=Kit('ClimbWheel',l)
 r=.802;roller=.121;gap=.397;h=.233+sqrt((r+roller-.002)**2-gap**2)
 with fix(b,'Stand'):
  footing(b,1.579,.871,.098,paint='Teak',wood='Chestnut',r=.085)
  for q in SIDES:
   y=.258*q
   for s in SIDES:
    box(b,(s*gap,y,.191),.162,.077,.217,'Sea',.021)
    disk(b,(s*gap,y,.233),.085,.096,'Rim',Y,n=14)
    button(b,(s*gap,y+.052*q,.233),scale(Y,q),.029)
   box(b,(0,y,.137),1.246,.081,.094,'Teak2',.006)
  for s in SIDES:disk(b,(s*gap,0,.233),.024,.617,'Brass',Y)
  ship(b,'Stride',(0,0,h-.696),'Paw surface at the bottom of the wheel')
 with b.part('Run',(0,0,h),note='Exercise surface rotates on the two low rollers.'):
  n=40 if l else 64
  b.mount((0,0,h),.735,r,.473,'Teak2',Y,n=n)
  for s in SIDES:
   b.mount((0,.231*s,h),.706,.832,.05,'Sea',Y,n=n)
   b.ring((0,.26*s,h),.77,.012,'Pillow',n,5,Y)
   for i in range(8):
    if i==2:continue
    a=TAU*i/8
    button(b,(.769*cos(a),.264*s,h+.769*sin(a)),scale(Y,s),.023,'Gold')
   b.mark((0,.263*s,h+.7645),scale(Y,s),.048,'Quilt')
  with b.at((0,0,h),axes=side_frame(SOUTH)):
   for i in range(24):
    a=TAU*i/24
    curved(b,Z,.695,.748,-.215,.215,a+.005,a+pi/12-.005,'ClayRed'if i in (0,1)else ('Oat'if i%2 else 'Pillow'),4)
  ship(b,'Marker',(0,-.279,h+.765),'Moving lap marker')
 for s,n in zip(SIDES,('FrontRoll','RearRoll')):
  with b.part(n,(s*gap,0,.233),note='Counter-rotate with the wheel at its contact radius.'):
   disk(b,(s*gap,0,.233),roller,.389,'Rubber',Y,n=16 if l else 24)
   for j in SIDES:disk(b,(s*gap,.173*j,.233),.123,.017,'Brass',Y,n=16)
   for j in range(3):
    a=j*TAU/3
    disk(b,(s*gap+.117*cos(a),0,.233+.117*sin(a)),.008,.244,'Teak2',Y,8)
 return b
register('ClimbWheel',treadmill)
schedule('ClimbWheel',dict(Turn=(0,1,'One wheel revolution. Supporting drums follow the running surface.')),
 [('Run','rotation.z','Turn',TAU),('FrontRoll','rotation.z','Turn',-TAU*.802/.121),('RearRoll','rotation.z','Turn',-TAU*.802/.121)],
 lambda t:dict(Turn=.6*cliptime(t,.02,.442,.497,.984)),(6.89,-10.46,3.723),.236,5.5)
def pass_bridge(l=False):
 b=Kit('WindowBridge',l);x=-1.48
 with fix(b,'Ledges'):
  for s in SIDES:
   u=1.48*s;h=1.045 if s<0 else .7365
   footing(b,1.104,1.14,.103,(u,0),paint='Teak2')
   for q in SIDES:
    y=.486*q
    for k in SIDES:box(b,(u+k*.388,y,h*.5+.046),.098,.093,h-.056,'Paint',.008)
    b.rod((u-.4,y,.097),(u+.4,y,h-.047),.071,.064,'Teak2',Y,.006)
    box(b,(u+s*.071,y,h+.378),.124,.103,.822,'Paint',.011)
    button(b,(u+s*.071,y+.057*q,h+.722),scale(Y,q),.026)
   squircle(b,(u,0,h),1.077,1.104,.075,'Teak2',.076)
   box(b,(u+s*.071,0,h+.795),.146,1.016,.112,'Teak',.007)
   box(b,(u+s*.071,0,h+.87),.231,1.197,.051,'Quilt',.008)
   for i in SIDES:
    box(b,(u+s*.071,i*.396,h+.671),.083,.125,.174,'Sea',.005)
   ship(b,'Far'if s>0 else 'Near',(u,0,h+.0375),'Landing')
  for s in SIDES:
   box(b,(x,s*.423,.963),.963,.06,.092,'Tide',.005)
   box(b,(x,s*.41,.9195),.936,.06,.025,'Brass',.004)
 parent=None
 for i,node in enumerate(['Sleeve','Intermediate','Tip']):
  h=.963-i*.079;w=.779-i*.119
  with b.part(node,(x,0,h),parent,'Slide within the preceding stage.'):
   squircle(b,(x,0,h),.977,w,.061,'Teak'if i==1 else 'Teak2',.018)
   for j in range(6):box(b,(x+(j-2.5)*.157,0,h+.032),.106,w-.084,.013,'Cream' if i==2 else 'Harbour',.003)
   if i<2:
    for s in SIDES:
     box(b,(x,s*(w*.5-.028),h-.065),.958,.03,.098,'Rim',.003)
     box(b,(x,s*(w*.5-.028),h-.1225),.947,.082,.025,'Brass',.003)
   ship(b,node+'Pad',(x,0,h+.038),'Midpoint on the sliding bridge')
  parent=node
 return b
register('WindowBridge',pass_bridge)
schedule('WindowBridge',dict(Span=(0,1,'Extend three overlapping deck stages.')),
 [(n,'position.x','Span',.696,[.267*i,.466+.267*i])for i,n in enumerate(('Sleeve','Intermediate','Tip'))],
 lambda t:dict(Span=cliptime(t)),(5.47,-11.66,5.55),.432,5.)
def catio(l=False):
 b=Kit('BalconyCage',l)
 with fix(b,'Veranda'):
  footing(b,1.789,1.124,.144,paint='Teak2',wood='Rim')
  planks(b,(0,0,.168),1.639,1.021,.063,6)
  for s in SIDES:
   x=.81*s
   for q in SIDES:
    box(b,(x,q*.492,.788),.067,.076,1.311,'Paint',.009)
    button(b,(x,q*.535,1.318),scale(Y,q),.02)
   box(b,(x,0,.825),.053,1.016,.032,'Tide',.003)
   box(b,(x,0,1.353),.059,1.062,.18,'Teak',.005)
   for i in range(7):disk(b,(x,(i-3)*.127,.74),.009,1.119,'Brass',n=8)
   box(b,(0,s*.494,1.395),1.722,.088,.129,'Sea',.006)
   for i in range(3):
    disk(b,(0,s*.442,1.324+i*.064),.012,1.619,'Brass',X)
  for i in range(13):disk(b,((i-6)*.121,.491,.776),.008,1.132,'Brass',n=8)
  for s in SIDES:
   box(b,(s*.364,-.49,.716),.062,.06,1.111,'Teak2',.005)
   for j in range(3):
    disk(b,((.47+.122*j)*s,-.494,.733),.012,1.123,'Brass',n=8)
  box(b,(0,-.493,1.274),1.59,.073,.136,'Tide',.006)
  b.mark((0,-.532,1.274),SOUTH,.054)
  box(b,(-.6,.12,.426),.114,.373,.501,'Teak',.006)
  squircle(b,(-.508,.071,.681),.493,.717,.078,'Teak2')
  padded(b,(-.513,.074,.766),.443,.658,.135,'Pillow','Fawn',.531)
  padded(b,(.352,.117,.281),.731,.618,.176,'Felt','Pillow')
  ship(b,'UpperRest',(-.513,.074,.812),'Sun ledge')
  ship(b,'Porch',(0,-.308,.2),'Front entry')
 for i in range(3):
  x=.507*(i-1);z=1.324+.064*i
  with b.part('Shade'+str(i+1),(x,0,z),note='Slide on the separate upper rails.'):
   for j in range(4):
    box(b,(x+(j-1.5)*.133,0,z),.131,.842,.027,'Quilt'if j%2==0 else 'Pillow',.003)
   for s in SIDES:
    box(b,(x,s*.416,z),.535,.051,.039,'Teak',.004)
    for q in SIDES:disk(b,(x+q*.191,s*.442,z),.024,.092,'Rim',X)
   if not i:grab(b,(x,-.431,z-.012),.155,.097,'Brass')
 return b
register('BalconyCage',catio)
schedule('BalconyCage',dict(Sun=(0,1,'The leading panel gathers the middle panel under the canopy.')),
 [('Shade1','position.x','Sun',1.014),('Shade2','position.x','Sun',.507,[.5,1])],
 lambda t:dict(Sun=cliptime(t)),(6.127,-10.46,7.287),.338,4.)
def corner(l=False):
 b=Kit('ShelfSwing',l)
 with fix(b,'Wall'):
  # Freestanding return walls leave an unobstructed exterior quarter-turn.
  for i in range(2):
   with b.at(rot=-i*pi/2):
    squircle(b,(-.596,.137,.056),1.041,.393,.112,'Chestnut',.053)
    for j in range(6):box(b,(-.182-j*.155,.132,.714),.152,.112,1.262,'Paint'if (i+j)%3 else'Sea',.006)
    for z in [.204,.763,1.335]:box(b,(-.561,.124,z),1.013,.144,.073,'Teak2',.007)
  box(b,(0,.151,.714),.241,.082,1.232,'Teak',.006)
  for h in [.205,.761,1.337]:box(b,(0,.16,h),.231,.073,.053,'Teak',.004)
  disk(b,(0,0,.076),.188,.14,'Teak',n=16)
  disk(b,(0,0,.813),.051,1.349,'Brass')
  for h in (.282,.813,1.314):
   disk(b,(0,0,h),.112,.095,'Rim')
   for s in SIDES:
    x,y=(-.181,.083) if s<0 else (.085,.181)
    b.rod((0,0,h),(x,y,h),.043,.081+.005*s,'Tide',UP,.005)
  disk(b,(0,0,1.492),.083,.062,'Teak2',n=12)
  ship(b,'Pin',(0,0,.621),'Corner spindle')
 with b.part('Ledge',(0,0,.683),note='The bracket rotates under the deck.'):
  disk(b,(0,0,.55),.082,.415,'Brass',n=16)
  box(b,(.402,0,.654),.783,.062,.079,'Tide',.016)
  b.rod((0,0,.361),(.685,0,.649),.063,.07,'Teak2',Y,.006)
  disk(b,(.639,0,.721),.427,.079,'Teak',n=24)
  padded(b,(.639,0,.828),.82,.82,.173,'Quilt','Pillow',.903)
  ship(b,'Step',(.639,0,.895),'Centre of corner landing')
 return b
register('ShelfSwing',corner)
one('ShelfSwing','Turn','Ledge','rotation.y',-pi/2,'Turn to the other side of the corner.',eye=(6.53,-11.24,6.62),t=.286)
def net(l=False):
 b=Kit('RopeNet',l)
 a=.731;p=(0,.236,1.568)
 def pt(x,d):return(x,p[1]-d*sin(a),p[2]-d*cos(a))
 with fix(b,'NetFrame'):
  for s in SIDES:
   x=.594*s
   squircle(b,(x,-.141,.046),.149,1.518,.092,'Teak',.038)
   box(b,(x,.236,.826),.074,.086,1.496,'Paint',.006)
   b.rod((x,-.729,.072),(x,.236,1.294),.065,.062,'Teak2',X,.006)
   box(b,(x,.305,.178),.081,.185,.167,'Rim',.007)
   box(b,(x,.329,1.577),.095,.219,.068,'Rim',.008)
   disk(b,(x,.236,1.568),.084,.093,'Sea',X)
   button(b,(x+s*.056,.236,1.568),scale(X,s),.041)
  box(b,(0,.391,.203),1.246,.169,.29,'Teak',.007)
  disk(b,p,.024,1.298,'Brass',X)
  box(b,(0,.436,1.602),1.247,.264,.091,'Teak2',.006)
  ship(b,'Landing',(0,.436,1.648),'Top platform')
 with b.part('Net',p,note='Tip the rigid frame and its lashing sockets.'):
  for s in SIDES:
   x=.489*s
   b.rod(pt(x,0),pt(x,1.323),.061,.074,'Teak',X,.005)
  disk(b,p,.056,1.036,'Rim',X)
  disk(b,pt(0,1.313),.045,1.038,'Tide',X)
  for j in range(1,6):
   d=1.313*j/6
   with b.at(pt(0,d),tilt=-a):
    box(b,(0,0,0),1.014,.067,.039,'Teak2',.005)
    for s in SIDES:button(b,(.489*s,-.0335,0),SOUTH,.018)
   ship(b,'Rung'+str(j),pt(0,d),'Rung midpoint')
  lines=[]
  for k in range(5):
   x=(k-2)*.171
   lines.append(('Warp'+str(k+1),pt(x,0),pt(x,1.313),.014))
  for k in range(6):
   d=(k+.5)*1.313/6
   lines.append(('Weft'+str(k+1),pt(-.491,d),pt(.491,d),.009))
  for n,start,end,r in lines:
   ship(b,n+'A',start,'First end of lashing')
   ship(b,n+'B',end,'Far end of lashing')
 for i,(n,start,end,r) in enumerate(lines):
  with b.part(n,start,'Net','Rope mesh only. Endpoints remain attached to the frame.'):
   if i<5:
    cable(b,start,end,r,'Hemp',8)
    if not l:
     for j in range(1,6):
      with b.at(lerpv(start,end,j/6),tilt=-a):
       b.wind(Z,.022,.087,.018,'Vermilion' if i==2 and j==5 else 'LightSisal','Manila',8)
   else:
    b.rope([plus(lerpv(start,end,u),(0,.015*cos(u*pi*6),-.006*sin(pi*u)))if 0<u<1 else lerpv(start,end,u) for u in graded(0,1,8 if l else 22)],r,'Sisal',6)
  spans(b,(n,n+'A',n+'B','Net',r,'stay'))
 return b
register('RopeNet',net)
one('RopeNet','Pitch','Net','rotation.x',.731,'Tilt from climbing angle to vertical.',eye=(7.04,-10.56,4.31),t=.102,span=4.5)
