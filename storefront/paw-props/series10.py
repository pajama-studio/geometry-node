"""Quayside toys. Timed catches, a little tidal mill and the harbour clock."""
from series09 import *
FIBRE.add('Calico')
P.update(Koi='E66A39',Fin='B74329',Shoal='559C98',Shallow='76B9AE',Azalea='DA776C',Comet='EFAA4D',Calico='FFF0D3',ReedGreen='6D924F',Tarn='387474',Driftwood='BD8F67')
def lily(b,p,r,z=0.,angle=0.,flower=False):
 x,y,h=p
 with b.at(p,angle):
  # The radial cut fits a real stem. Separate flanks, curved rim.
  curved(b,(0,0,z),r*.064,r,-r*.076,r*.067,.19,TAU-.15,'ReedGreen',25)
  disk(b,(0,0,z+.002*r),r*.113,r*.138,'Moss')
  for i in range(8 if not b.lite else 4):
   a=.44+(i+.1)*5.54/(8 if not b.lite else 4)
   cable(b,xy(.11*r,a+pi/2,z+r*.069),xy(.874*r,a+pi/2,z+r*.065),r*.018,'NewLeaf',6)
  if flower:
   for i in range(10 if not b.lite else 6):
    a=i*2.4
    leaf(b,(0,0,z+r*.065),xy((.355+.12*(i%2))*r,a,z+r*(.42 if i%2 else .535)),r*.134,'Petal'if i%2 else'Calico',None,r*.013,r*.019,th=r*.042)
   oval(b,(0,0,z+r*.225),(r*.19,r*.19,r*.203),'Gold')
def pond(l=False):
 b=Kit('FishPond',l);n=24 if l else 40
 with fix(b,'Pool'):
  disk(b,(0,0,.039),.895,.078,'Chestnut',n=n)
  b.mount((0,0,.137),.787,.871,.151,'Tide',n=n)
  b.mount((0,0,.216),.769,.892,.048,'Teak',n=n)
  b.mount((0,0,.131),.859,.878,.018,'Brass',n=n)
  disk(b,(0,0,.124),.793,.107,'Shoal',n=n)
  for i in range(8):
   a=i*pi/4+.101;button(b,xy(.837,a,.24),UP,.018)
  for p,r,a,f in [((.076,-.071,.181),.155,.26,True),((-.145,.021,.18),.097,-1.6,False),((.012,.166,.181),.084,.894,False)]:lily(b,p,r,0,a,f)
  for r in [.302,.737]:b.ring((0,0,.177),r,.0036,'Shallow',n,5)
  ship(b,'Circulation',(0,0,.1775),'Centre of the water line')
 with b.part('Koi',(0,0,.1775),note='Clockwise chase path, nose follows the tangent.'):
  p=(0,-.481,.197)
  with b.at(p):
   rows=[(-.249,.019,.016),(-.23,.067,.052),(-.179,.1,.082),(-.123,.11,.093),(-.088,.109,.096),(-.052,.102,.092),(.022,.089,.079),(.088,.056,.053),(.144,.036,.032)]
   b.loft([[(u,w*a,h*c)for a,c in circ(10 if l else 18)]for u,w,h in rows],['Koi','Koi','Koi','Calico','Fin','Koi','Calico','Comet'],True)
   disk(b,(.143,0,.005),.031,.093,'Brass')
   button(b,(.143,0,.053),UP,.019)
   for q in SIDES:
    oval(b,(-.173,.086*q,.035),(.021,.018,.023),'Coal',n=10)
    if not l:oval(b,(-.18,.097*q,.047),.007,'Cream',n=8,low=1)
    convex(b,(0,0,.006),[(u,v*q)for u,v in [(-.091,.062),(-.011,.076),(.071,.156),(.044,.167),(-.061,.14)]],.026,'Comet',UP)
    arc(b,(.025,0,-.02),.215,.004,.473*q,1.514*q,'FoamBlue',n=14)
   convex(b,(0,.002,0),[(-.074,.063),(.012,.122),(.11,.084),(.088,.032)],.019,'Fin')
  ship(b,'Nose',(-.237,-.481,.205),'Paw target at the bow wave')
 with b.part('Fan',(.143,-.481,.197),'Koi','Hinged tail at the brass peg.'):
  with b.at((.143,-.481,.197)):
   for q in SIDES:
    convex(b,Z,[(x,y*q)for x,y in [(-.006,.002),(.199,.051),(.195,.129),(.161,.119),(.055,.089),(.004,.018)]],.032,'Koi'if q<0 else'Fin',UP)
    if not l:cable(b,(.02,.011*q,.016),(.163,.087*q,.015),.003,'Petal',6)
 return b
register('FishPond',pond)
schedule('FishPond',dict(Lap=(0,1,'Clockwise lap around the pool.'),Wag=(-.54,.54,'Tail angle in radians.')),[
 ('Koi','rotation.y','Lap',-TAU),('Fan','rotation.y','Wag')],lambda t:dict(Lap=t+.017*sin(TAU*3*t),Wag=.53*sin(7*TAU*t)),(4.71,-10.2,10.98),.944,5.5)
def paddle_mill(l=False):
 b=Kit('WaterWheel',l);h=.628
 with fix(b,'Millrace'):
  footing(b,1.968,1.668,.092,paint='Tarn')
  squircle(b,(.417,0,.151),.749,1.491,.158,'Shallow',.046)
  for x in (.067,.817):
   box(b,(x,0,.215),.069,1.577,.255,'Teak',.007)
   box(b,(x,0,.341),.092,1.622,.044,'Paint',.006)
  for q in SIDES:
   box(b,(.437,q*.763,.195),.734,.072,.208,'Chestnut',.006)
   for i in range(3):squircle(b,(.416+.074*(i%2),q*(.564+.059*i),.2285),.331-.063*i,.017,.011,'FoamBlue',.008,.001)
  # Paw running wheel, central bearing and outer cheek share one horizontal axle.
  for i,x in enumerate([-.859,.032,.884]):
   box(b,(x,0,.379),.075,.148,.598,'Sea',.006)
   for q in SIDES:
    b.rod((x,q*.407,.089),(x,0,.589),.066,.082+.004*q,'Teak2',X,.005)
    box(b,(x,q*.39,.137),.118,.169,.096,'Paint',.006)
   box(b,(x,0,h),.104,.178,.174,'Tide',.009)
   disk(b,(x,0,h),.066,.126,'Brass',X)
   if i!=1:button(b,(x+(.069 if i else -.069),0,h),X if i else WEST,.037)
  squircle(b,(-.429,-.617,.156),.782,.378,.131,'Teak',.034)
  plate(b,(-.429,-.636,.222),.634,.236,.019,'Rim',.044,UP)
  ship(b,'Entry',(-.429,-.636,.2315),'Ground step on the dry bank')
 with b.part('Tread',(-.422,0,h),note='Footboard and common axle.'):
  disk(b,(0,0,h),.031,1.865,'Iron',X)
  for q in SIDES:wheel(b,(-.421+q*.311,0,h),.306,.045,X,'Rim','Gold',6)
  for i in range(16):
   with b.at((-.421,0,h),tilt=i*TAU/16):
    box(b,(0,0,.311),.674,.113,.041,'Teak' if i%4 else 'Flag',.006)
    if not l:box(b,(0,0,.332),.493,.021,.009,'Grain',.003)
  ship(b,'Footboard',(-.421,0,h+.3315),'One marked tread')
 with b.part('Dippers',(.431,0,h),'Tread','Eight open scoops fixed to the drive spindle.'):
  for q in SIDES:
   wheel(b,(.432+.212*q,0,h),.368,.041,X,'Teal','Brass',8)
  for i in range(8):
   with b.at((.432,0,h),tilt=i*TAU/8):
    box(b,(0,.013,.393),.472,.047,.167,'Teak2',.006)
    box(b,(0,-.059,.463),.447,.148,.036,'Flag'if not i else 'Gold',.005)
    for q in SIDES:box(b,(q*.216,-.046,.407),.031,.141,.132,'Paint',.006)
  ship(b,'Bucket',(.432,-.099,h+.454),'Rim of the first scoop')
 return b
register('WaterWheel',paddle_mill)
one('WaterWheel','Turns','Tread','rotation.x',TAU,'Spin the coupled tread and scoop wheel together.',lambda t:t+.023*sin(TAU*2*t),span=4.5,eye=(7.113,-11.73,6.81),t=.173)
def steps(l=False):
 b=Kit('LilyPads',l)
 positions=[(-1.147,-.175,.478,.457,.495),(.013,.133,.582,.454,2.013),(1.14,-.114,.524,.465,-1.246)]
 with fix(b,'SpringPond'):
  squircle(b,(0,0,.056),3.794,1.673,.112,'Rim',.493,.008)
  squircle(b,(0,0,.121),3.694,1.579,.082,'Shoal',.47,.008)
  for i,(x,y,z,r,a) in enumerate(positions):
   disk(b,(x,y,.171),.158,.093,'Tarn')
   b.mount((x,y,.217),.068,.104,.121,'Brass',n=16)
   b.ring((x,y,.162),r*1.112,.007,'Shallow',24 if l else 32,6)
  for x,y,a,r in [(-1.446,.428,.521,.174),(-1.172,.513,-.93,.119),(.597,-.392,.13,.135),(1.498,.357,-1.,.144)]:
   lily(b,(x,y,.168),r,0,a,r>.143)
  for x,y in [(-1.72,.115),(-.644,.429),(.679,.505),(1.736,-.183)]:
   oval(b,(x,y,.157),(.11,.083,.046),'Teak2'if x<0 else 'Pebble',n=10,low=1)
 for i,(x,y,z,r,a) in enumerate(positions):
  arm='ABC'[i]
  with b.part('Leaf'+arm,(x,y,z),note='Leaf on a sliding stem. Push down, then release.'):
   # The telescoping stem is cone-seated just above the spring housing.
   disk(b,(x,y,z-.063),.073,.052,'Stem')
   disk(b,(x,y,z-.054),.178,.059,'Cypress')
   lily(b,(x,y,z),r,0.,a,False)
   disk(b,(x,y,z+.041),.112,.025,'Cypress')
   b.mark((x,y,z+.055),UP,.076,'Flour')
   ship(b,'Step'+arm,(x,y,z+.067*r),'Top of leaf away from centre fastener')
   with b.at((x,y,z),a):
    for s in SIDES:oval(b,(-.278,s*.139,.032),(.026,.022,.011),'Mist',n=8,low=1)
  with b.part('Stem'+arm,(x,y,.157),note='Nested piston follows the leaf into its socket.'):
   disk(b,(x,y,(z+.113)*.5),.062,z-.201,'Stem')
 return b
register('LilyPads',steps)
schedule('LilyPads',{k:(0,d,'Press leaf '+k+' down in metres.')for k,d in zip('ABC',(.098,.191,.142))},
 [('Leaf'+k,'position.y',k,-1) for k in 'ABC']+[('Stem'+k,'scale.y',k,-1/(z-.201)) for k,z in zip('ABC',(.478,.582,.524))],
 lambda t:{k:d*cliptime(t,a,a+.094,a+.211,a+.375) for k,d,a in zip('ABC',(.098,.191,.142),(.04,.29,.54))},(3.84,-12.42,8.593),.446,4.5)
def cargo(b,p,w,d,h,m,tinted=False):
 x,y,z=p
 squircle(b,(x,y,z+.041),w,d,.082,'Chestnut',.024)
 for q in SIDES:
  for s in SIDES:
   box(b,(x+q*(w*.5-.054),y+s*(d*.5-.049),z+h*.5),.073,.061,h-.014,'Ginger',.005)
  box(b,(x+q*(w*.5-.028),y,z+h*.514),.046,d-.044,h-.151,m,.005)
  for j in range(4):
   box(b,(x,y+q*(d*.5-.022),z+.069+(j+.5)*(h-.137)/4),w-.051,.045,(h-.137)/4-.004,m if j!=2 else ('Paint'if tinted else 'Ginger'),.004)
  b.rod((x-w*.42,y+q*(d*.5+.014),z+.076),(x+w*.42,y+q*(d*.5+.014),z+h-.076),.058,.042,'Teak'if tinted else'Walnut',Y,.004)
  for s in SIDES:button(b,(x+s*w*.359,y+q*(d*.5+.036),z+h*.5+s*(h*.5-.106)),scale(Y,q),.013)
 planks(b,(x,y,z+h-.038),w+.016,d+.012,.076,5,True,('Paint','Sea')if tinted else OAK)
 for q in SIDES:box(b,(x+q*w*.337,y,z+h-.006),.043,d+.024,.034,'Brass',.004)
 if tinted:
  plate(b,(x,y,z+h),w*.481,d*.464,.028,'Pillow',.024,UP)
  fish(b,(x,y,z+h+.017),w*.412,'Tide','Quilt',UP)
 else:b.mark((x,y,z+h+.001),UP,.108)
def crates(l=False):
 b=Kit('CratePuzzle',l);x=.519
 with fix(b,'Quay'):
  footing(b,2.376,1.44,.089,paint='Tide')
  for q in SIDES:
   for i in [-1.062,-.034,1.062]:
    box(b,(i,q*.503,.543),.111,.114,.936,'Teak2',.008)
    box(b,(i,q*.504,.155),.153,.167,.133,'Rim',.009)
    box(b,(i,q*.521,.923),.145,.134,.133,'Sea',.006)
    button(b,(i,q*.591,.923),scale(Y,q),.029)
   box(b,(0,q*.498,.969),2.242,.126,.097,'Paint',.008)
   box(b,(0,q*.474,1.026),2.246,.048,.023,'Brass',.004)
   box(b,(0,q*.508,.253),2.121,.069,.108,'Old',.007)
   for s in SIDES:box(b,(s*1.048,q*.474,1.056),.065,.11,.093,'Chestnut',.007)
   box(b,(-.527,q*.284,.774),.897,.064,.102,'Chestnut',.007)
   b.rod((-1.045,q*.57,.293),(-.056,q*.57,.865),.071,.047,'Tide',Y,.006)
  planks(b,(-.534,0,.887),.944,.928,.127,5,True)
  for q in SIDES:
   planks(b,(-.513,.208*q,.781),.937,.118,.366,5,True,('Rim','Paint'))
   box(b,(-.507,.19*q,.532),.927,.091,.151,'Tide',.006)
  box(b,(x,0,.162),.678,.637,.156,'Rim',.01)
  # Rising table clears both rails by more than 60 mm per side.
  for s in SIDES:
   for q in SIDES:b.mount((x+s*.232,q*.204,.249),.043,.074,.19,'Iron',n=12)
  ship(b,'Hatch',(x,0,1.0375),'Centreline of the unobstructed lift')
 with b.part('Boxcar',(x,0,1.037),note='Lid crate slides left on the brass rails.'):
  cargo(b,(x,0,1.037),.856,.989,.568,'Teak2')
  ship(b,'CargoTop',(x,0,1.605),'Centre of the runner lid')
 with b.part('Catch',(x,0,.39),note='Small fish shipment in the lift.'):
  squircle(b,(x,0,.374),.817,.736,.067,'Rim',.033)
  cargo(b,(x,0,.406),.743,.694,.521,'Sea',True)
  ship(b,'CatchTop',(x,0,.949),'Catch emblem')
 with b.part('Jacks',(x,0,.227),note='Hydraulic piston extension.'):
  for s in SIDES:
   for q in SIDES:disk(b,(x+s*.232,q*.204,.291),.04,.157,'Brass',n=10)
 return b
register('CratePuzzle',crates)
schedule('CratePuzzle',dict(Switch=(0,1,'Slide the large crate fully clear before engaging the lift.')),[
 ('Boxcar','position.x','Switch',-1.052,[0,.426]),('Catch','position.y','Switch',.646,[.457,1]),('Jacks','scale.y','Switch',.646/.1425,[.457,1])],
 lambda t:dict(Switch=cliptime(t,.021,.45,.6,.979)),(5.182,-10.541,6.717),.422,6.)
def scallop(b,p,size=.231):
 # Fan shell loft with radiating scallops. The hinge is the narrow end.
 x,y,z=p;n=7 if b.lite else 11
 with b.at(p,rot=-.395):
  for i in range(n):
   a=(i/(n-1)-.5)*1.78
   with b.at(rot=a):
    l=size*(1.66-.391*abs(a)**1.7)
    rows=[]
    for v in graded(.06,1.,5 if b.lite else 8):
     w=(.294/(n-1)+.002)*(.136+.972*v)
     rows.append([(w*a,l*v,.001+size*(.365*sin(v*pi*.76)+.11*v)-w*.755*c)for a,c in circ(6 if b.lite else 10)])
    b.loft(rows,'Petal'if i%2 else 'Calico',True)
  oval(b,(0,size*.644,.011),(size*.534,size*.672,size*.245),'Terra',n=12)
  disk(b,(0,.011,.012),.038,.026,'Peach')
def dig(l=False):
 b=Kit('SandDig',l)
 with fix(b,'Shore'):
  footing(b,1.497,1.301,.102,paint='Teal',r=.185)
  squircle(b,(0,0,.142),1.379,1.212,.107,'Straw',.159)
  for q in SIDES:
   plate(b,(q*.374,.189,.259),.251,.235,.086,'Rim',.043,X)
   disk(b,(q*.374,.189,.311),.046,.127,'Brass',X)
   button(b,(q*.442,.189,.311),scale(X,q),.028)
   for j in range(3):
    oval(b,(q*(.51+j*.032),-.338+j*.141,.194),(.073-j*.009,.084-j*.018,.032+.012*j),'Balsa'if j==1 else'Pebble',n=10,low=1)
   for j in range(2):
    with b.at((q*(.416+j*.097),.362-.036*j,.195)):
     for i in range(4):
      leaf(b,(0,0,-.006),(.04*(i-1.2),.155-.016*i,.228-.047*i),.021,'Moss','NewLeaf',.029,.004)
  disk(b,(0,.189,.311),.025,.829,'Brass',X)
  scallop(b,(-.062,-.339,.192),.195)
  for k in range(7):
   a=k*2.4;r=.011+.011*(k%3)
   oval(b,(-.239+.061*cos(a),-.223+.116*sin(a),.193),(r,r,r*.475),'Shell'if k%2 else'Cream',n=8,low=1)
  ship(b,'Prize',(.008,-.173,.254),'Shell visible after the scoop lifts')
 with b.part('Scoop',(0,.189,.311),note='Pry up the scoop from the forward edge.'):
  disk(b,(0,.189,.311),.054,.617,'Tide',X)
  # Inverted bucket shields the prize without sweeping through it.
  for q in SIDES:
   convex(b,(.289*q,0,0),[(-.474,.207),(-.467,.352),(-.361,.42),(.088,.418),(.205,.334),(.187,.232),(-.367,.198)],.037,'Terra',X)
   disk(b,(.288*q,.188,.311),.067,.063,'Brass',X)
  squircle(b,(0,-.16,.41),.584,.532,.037,'Quilt',.063)
  box(b,(0,-.456,.283),.583,.038,.168,'Terra',.009)
  box(b,(0,.118,.361),.588,.078,.108,'Quilt',.009)
  b.rod((0,-.45,.297),(0,-.609,.342),.054,.074,'Teak',X,.006)
  disk(b,(0,-.596,.338),.049,.293,'Tide',X)
  b.mark((0,-.163,.43),UP,.088,'Calico')
  ship(b,'Lip',(0,-.596,.338),'Hook a paw under the padded grip')
 return b
register('SandDig',dig)
one('SandDig','Dig','Scoop','rotation.x',-1.304,'Lift the red blade to reveal the scallop.',span=4.,eye=(6.832,-11.24,8.623),t=.43)
def beacon(l=False):
 b=Kit('LureLighthouse',l);n=20 if l else 36
 with fix(b,'Headland'):
  disk(b,(0,0,.049),.938,.098,'Rim',n=n)
  b.mount((0,0,.114),.89,.951,.047,'Teak',n=n)
  disk(b,(0,0,.105),.902,.037,'Tarn',n=n)
  for i in range(10):
   a=i*TAU/10
   arc(b,(0,0,.122),.813,.004,a,a+.283,'Shallow',n=8)
   button(b,xy(.92,a,.137),UP,.013)
  disk(b,(0,0,.153),.425,.072,'Teak2',n=n)
  disk(b,(0,0,.206),.376,.061,'Rim',n=n)
  b.turned([(.227,.322),(.383,.303),(.527,.286),(.679,.267),(.827,.248),(.987,.231),(1.124,.215)],['Terra','Calico','Quilt','Calico','Quilt','Calico'],16)
  plate(b,(0,-.298,.404),.212,.339,.06,'Teak',.071)
  plate(b,(0,-.331,.398),.167,.314,.031,'Tide',.057)
  b.mark((0,-.348,.463),SOUTH,.042,'Pillow')
  button(b,(.052,-.348,.351),SOUTH,.013)
  for i in range(3):
   with b.at(rot=1.029*(i+1)-2.114):
    z=.682+.137*i;y=-.336+.12*(z-.227)
    disk(b,(0,y+.024,z),.062,.055,'Brass',SOUTH)
    disk(b,(0,y-.006,z),.046,.011,'Deep',SOUTH)
    disk(b,(0,y-.012,z),.029,.005,'Sunlight',SOUTH)
  disk(b,(0,0,1.121),.324,.068,'Paint',n=n)
  disk(b,(0,0,1.164),.312,.039,'Teak',n=n)
  for i in range(6):
   p=xy(.263,TAU*(i+.5)/6,1.358)
   disk(b,p,.017,.387,'Rim',n=10)
   disk(b,(p[0],p[1],1.209),.027,.056,'Brass',n=10)
  b.ring((0,0,1.257),.264,.009,'Brass',n,7)
  disk(b,(0,0,1.547),.32,.067,'Rim',n=n)
  b.turned([(1.567,.323),(1.601,.343),(1.64,.271),(1.772,.052)],['Terra','Quilt','Quilt'],n)
  disk(b,(0,0,1.8),.027,.132,'Gold',n=10)
  oval(b,(0,0,1.882),.047,'Gold')
  disk(b,(0,0,1.291),.026,.259,'Brass')
  ship(b,'Lens',(0,0,1.361),'Centre of the rotating reflector')
 with b.part('Reflector',(0,0,1.361),note='Reflector turns inside the lantern room.'):
  disk(b,(0,0,1.282),.096,.169,'Brass')
  disk(b,(0,.09,1.261),.034,.159,'Oxide',Y,n=10)
  curved(b,Z,.135,.18,1.236,1.476,.034,pi-.034,'Gold',18)
  oval(b,(0,-.04,1.372),(.121,.115,.124),'Sunlight')
  disk(b,(0,-.141,1.374),.088,.032,'Milk',SOUTH)
 with b.part('Spot',Z,note='Painted chase target on the water, no engine lights.'):
  oval(b,(0,-.634,.124),(.113,.133,.016),'Comet',n=16)
  oval(b,(0,-.628,.134),(.082,.099,.011),'Sunlight',n=16)
  for q in SIDES:
   with b.at((.114*q,-.62,0),rot=.28*q):
    squircle(b,(q*.054,0,.124),.074,.017,.011,'Gold',.008,.001)
  ship(b,'CatchLight',(0,-.634,.145),'Animated target on the circular track')
 return b
P['Sunlight']='FFE58D'
register('LureLighthouse',beacon)
schedule('LureLighthouse',dict(Sweep=(0,1,'A full turn around the lantern.')),[
 ('Reflector','rotation.y','Sweep',TAU),('Spot','rotation.y','Sweep',TAU)],
 lambda t:dict(Sweep=t+.023*sin(3*TAU*t)),(5.456,-11.079,6.813),.031,4.5)
def crane(l=False):
 b=Kit('HarbourCrane',l)
 x=-.695;y=-.606;u=.634;top=2.037;z=.2364
 with fix(b,'FishPier'):
  footing(b,2.529,2.412,.096,paint='Tarn',r=.153)
  for i,(a,c) in enumerate(((x,y),(u,y),(x,y+u-x))):
   for q in SIDES:
    box(b,(a,c+.311*q,.131),1.048,.093,.102,'Rim',.009)
    for j in SIDES:disk(b,(a+.408*j,c+.357*q,.149),.061,.136,'Chestnut',n=10)
   planks(b,(a,c,.205),1.063,.942,.066,6,True)
   if i:
    for q in SIDES:plate(b,(a+.405*q,c,.239),.036,.513,.009,'Gold',.01,UP)
    ship(b,'LoadingPad'if i==1 else'DropPad',(a,c,.238),'Centre of the basket landing')
  for i in SIDES:
   box(b,(x+.217*i,y+.67,.143),.096,.689,.101,'Teak2',.006)
   box(b,(x+.671,y+.243*i,.152),.734,.092,.102,'Teak',.006)
  disk(b,(x,y,.286),.402,.115,'Paint')
  disk(b,(x,y,.363),.302,.061,'Brass')
  disk(b,(x,y,.529),.106,.352,'Iron')
  for q in SIDES:bollard(b,(q*.909,1.037,.094),.054,.226)
  for i in range(3):arc(b,(x,y,.095),1.425+.071*i,.006,.47,.971-.055*i,'Shallow')
  ship(b,'Pivot',(x,y,.392),'Base slew pivot')
 with b.part('Jib',(x,y,.392),note='Quarter turn from pick-up to landing after clearing the pier.'):
  disk(b,(x,y,.438),.269,.098,'Tide')
  box(b,(x,y,1.219),.202,.266,1.512,'Sea',.014)
  for h in [.572,1.041,1.822]:box(b,(x,y,h),.24,.29,.091,'Teak2',.007)
  for q in SIDES:
   v=y+.119*q
   b.rod((x,v,.528),(x+.854,v,1.847),.091,.072+.003*q,'Teak',Y,.005)
   b.rod((x-.224,v,1.668),(u+.021,v,2.039),.112,.087+.005*q,'Paint',Y,.007)
   b.rod((x+.022,v,1.353),(x+.88,v,1.869),.076,.049+.007*q,'Teak2',Y,.005)
   disk(b,(u-.096,v,top),.099,.084,'Rim',Y)
   button(b,(u-.096,v+.048*q,top),scale(Y,q),.044)
   for i in [.018,.742]:button(b,(x+i,v+q*.043,1.727+.257*i),scale(Y,q),.026)
  disk(b,(u-.096,y,top),.026,.301,'Brass',Y)
  disk(b,(x,y,2.008),.163,.075,'Teak2')
  disk(b,(x,y,2.138),.021,.249,'Brass')
  convex(b,(x-.035,y,2.194),[(-.251,-.011),(.041,-.059),(.044,.078)],.018,'Quilt')
  box(b,(x-.205,y,1.618),.16,.383,.359,'Blue',.015)
  for h in [1.521,1.725]:box(b,(x-.204,y,h),.175,.397,.04,'Brass',.007)
  b.mark((x,y-.135,1.394),SOUTH,.076)
  ship(b,'Lead',(u,y,top),'Delivery tangent on the outer winding drum')
 with b.part('Reel',(u-.096,y,top),'Jib','Wind the tensile span at the hoist end.'):
  winch(b,(u-.096,y,top),.096,.128)
 with b.part('Catch',(u,y,z),'Jib','Open fish basket, lifting bow and curved hook.'):
  hamper(b,(u,y,z),.693,.526,.314,.827)
  for i in range(3):
   with b.at((u-.032+i*.026,y+(i-1)*.116,z+.166+.035*(i%2)),rot=.119*(i-1)):
    oval(b,Z,(.218,.064,.112),'Tarn'if i!=1 else 'Teal',n=12)
    convex(b,(.186,0,.039),[(-.038,.021),(.089,.097),(.063,.019),(.083,-.042),(-.041,-.026)],.037,'Gold')
    oval(b,(-.131,-.021,.087),.023,'Ink',n=8)
  for q in SIDES:
   button(b,(u+q*.35,y,z+.278),scale(X,q),.027)
   cable(b,(u+q*.349,y,z+.258),(u+q*.347,y,z+.302),.018,'Brass')
  arc(b,(u,y,z+.2913),.347,.018,0,pi,'Brass',SOUTH,22)
  # Real hook throat and fixed eye below the line.
  b.rope([(u,y,.941),(u,y-.052,.925),(u,y-.057,.871),(u,y-.031,.847),(u,y+.019,.849),(u,y+.041,.872),(u,y+.041,.917)],.013,'Iron',8,guide=X)
  disk(b,(u,y,.997),.021,.129,'Iron',n=12)
  disk(b,(u,y,1.054),.031,.052,'Brass',n=10)
  ship(b,'Swivel',(u,y,1.073),'Line socket above the hook')
  ship(b,'RimCentre',(u,y,z+.314),'Catch tray centre')
 with b.part('Hawser',(u,y,top),'Jib','Replace only this span to use the real-time rope.'):
  cable(b,(u,y,top),(u,y,1.073),.012,'Sisal',9)
 spans(b,('Hawser','Lead','Swivel','Catch',.012,'telescoping'))
 return b
register('HarbourCrane',crane)
def move_creel(t):
 # Ensure a full vertical lift before the landing change.
 return dict(Raise=.657*(cliptime(t,.014,.17,.339,.477)+cliptime(t,.524,.668,.839,.979)),Transit=cliptime(t,.174,.335,.672,.832))
schedule('HarbourCrane',dict(Raise=(0,.657,'Hoist in metres. Lift before changing landings.'),Transit=(0,1,'Turn the jib ninety degrees. Raise the basket first.')),[
 ('Jib','rotation.y','Transit',pi/2),('Catch','position.y','Raise'),('Hawser','scale.y','Raise',-1/.964),('Reel','rotation.z','Raise',1/.096)],
 move_creel,(5.903,-11.331,6.48),.207,8.)
def carousel(l=False):
 b=Kit('Carousel',l);n=24 if l else 36
 with fix(b,'Bandstand'):
  disk(b,(0,0,.058),1.181,.116,'Chestnut',n=n)
  disk(b,(0,0,.145),1.139,.078,'Tide',n=n)
  b.mount((0,0,.145),1.129,1.155,.026,'Brass',n=n)
  disk(b,(0,0,.295),.116,.361,'Iron')
  for i in range(12):button(b,xy(1.101,i*pi/6,.184),UP,.021)
  ship(b,'Centre',(0,0,.184),'Centre of the lower bearing')
 with b.part('Roundabout',(0,0,.184),note='Rotating deck, canopy and pillars as a single cast frame.'):
  disk(b,(0,0,.252),1.065,.128,'Teak',n=n)
  b.mount((0,0,.309),.974,1.071,.052,'Sea',n=n)
  disk(b,(0,0,.304),.991,.045,'Driftwood',n=n)
  for j in range(12):
   a=TAU*j/12
   with b.at(rot=a):
    box(b,(0,-.635,.327),.008,.652,.005,'Teak2',.001)
   button(b,xy(1.018,a,.335),UP,.018)
  disk(b,(0,0,.39),.341,.141,'Rim')
  b.wind((0,0,1.106),.139,1.382,.068,'Quilt','Calico',n=16)
  for h in [.495,1.745]:disk(b,(0,0,h),.186,.115,'Brass')
  for q in SIDES:
   disk(b,(q*.676,0,1.073),.028,1.529,'Brass',n=12)
   for z in [.369,1.735]:disk(b,(q*.676,0,z),.057,.11,'Teak2',n=12)
  # Continuous striped tent. The crown and zips sit on a real lower hoop.
  b.mount((0,0,1.776),.977,1.123,.114,'Sea',n=24)
  disks=24
  stripe=['Quilt','Quilt','Flour','Flour']*6
  b.turned([(1.804,1.109),(1.852,1.127),(1.922,.761),(2.077,.311),(2.21,.072)],['Balsa',stripe,stripe,stripe],disks)
  disk(b,(0,0,2.223),.067,.114,'Rim')
  oval(b,(0,0,2.318),.089,'Gold',n=14)
  for i in range(12):
   a=i*pi/6-pi/24
   disk(b,xy(1.046,a,1.718),.055,.059,'Calico',n=10)
   p=xy(1.117,a,1.775);button(b,p,xy(1,a),.031)
 for i,q in enumerate(SIDES):
  n1=('MoonFish','SunFish')[i]
  h=.717+.091*q
  x=.676*q
  with b.part(n1,(x,0,h),'Roundabout','Saddle rides up along its brass guide.'):
   with b.at((x,0,h),rot=pi/2*q):
    m,det=('Teal','Sunlight')if q<0 else ('Koi','Calico')
    rings=[(-.491,.057,.081),(-.448,.152,.162),(-.317,.216,.224),(-.219,.228,.231),(-.149,.234,.225),(.075,.198,.183),(.229,.123,.112),(.31,.063,.069)]
    b.loft([[(u,w*v,d*s)for v,s in circ(10 if l else 18)]for u,w,d in rings],[m,m,det,m,m,det,m],True)
    for s in SIDES:
     oval(b,(-.381,s*.186,.042),(.038,.021,.046),'Ink',n=10)
     if not l:oval(b,(-.397,s*.201,.054),.011,'White',n=8,low=1)
     convex(b,(.018,0,0),[(u,v*s) for u,v in [(.226,.022),(.512,.211),(.547,.166),(.498,.027),(.242,.011)]],.092,m)
     oval(b,(-.078,s*.179,-.021),(.153,.088,.071),det,n=10)
    disk(b,(0,0,.001),.049,.522,'Brass')
    padded(b,(-.005,0,.205),.552,.41,.108,'Tide'if q>0 else 'Quilt','Pillow',.542)
    b.rod((-.331,0,.155),(-.371,0,.35),.053,.056,'Teak2',Y,.004)
    disk(b,(-.372,0,.337),.028,.396,'Chestnut',Y)
    for s in SIDES:disk(b,(-.372,.192*s,.337),.036,.041,'Gold',Y)
   ship(b,n1+'Seat',(x,q*.122,h+.259),'Back half of the padded fish saddle')
 return b
register('Carousel',carousel)
schedule('Carousel',dict(Turn=(0,1,'One deck revolution.'),Bob=(0,.182,'Saddle travel in metres. The other seat counters.')),[
 ('Roundabout','rotation.y','Turn',-TAU),('MoonFish','position.y','Bob'),('SunFish','position.y','Bob',-1)],
 lambda t:dict(Turn=t,Bob=.091*(1-cos(3*TAU*t))), (5.149,-10.061,4.23),.014,7.)

def kite(l=False):
 b=Kit('KiteWinch',l);origin=(-.231,0,.711);f=-.231;h=2.029;z=h+.18
 with fix(b,'KitePost'):
  footing(b,1.084,1.064,.091,(-.078,0),'Rim','Teak2',.141)
  box(b,(-.079,0,.136),.786,.773,.092,'Teak',.015)
  for q in SIDES:
   box(b,(f+.126,.322*q,.315),.152,.088,.369,'Paint',.009)
   disk(b,(f+.126,.322*q,.411),.084,.105,'Sea',Y)
   b.rod((f+.126,.33*q,.386),(f,.128*q,.711),.041,.069,'Teak',Y,.005)
   button(b,(f,.151*q,.711),scale(Y,q),.029)
   bollard(b,(.235,q*.267,.181),.033,.13)
  disk(b,(f+.126,0,.411),.028,.887,'Brass',Y)
  disk(b,origin,.049,.288,'Rim',Y)
  b.ring(origin,.043,.009,'Brass',16,6,SOUTH)
  ship(b,'Feed',(f,0,.411),'Fixed tangent on reel')
  ship(b,'Intake',(f,0,.684),'Lower socket of the guide')
  ship(b,'Guide',origin,'Fairlead above the reel')
 with b.part('Reel',(f+.126,0,.411),note='Payout length divided by the drum radius.'):
  winch(b,(f+.126,0,.411),.126,.306,Y)
  disk(b,(f+.126,-.441,.411),.053,.056,'Teak2',Y)
  box(b,(f+.225,-.441,.411),.244,.033,.041,'Brass',.004)
  disk(b,(f+.323,-.492,.411),.034,.145,'Quilt',Y)
  ship(b,'Grip',(f+.323,-.529,.411),'Crank handle')
 with b.part('PilotLine',(f,0,.411),note='Fixed length from reel up to fairlead.'):
  cable(b,(f,0,.411),(f,0,.684),.011,'Hemp')
 b.add('Wind',origin,None,'Line angle about the fixed brass fairlead.')
 with b.part('FlyLine',origin,'Wind','Independently replaceable flight line.'):
  cable(b,origin,(f,0,h),.0093,'Hemp',8)
 with b.part('Kite',(f,0,h),'Wind','Bowed kite, tow point and spars.'):
  disk(b,(f,0,h),.022,.058,'Gold',Y)
  ship(b,'Tow',(f,0,h),'Junction of the bridle legs')
  with b.at((f,.37,z)):
   # Convex silk panels meet under the spars. Camber comes from the dihedral.
   for s in SIDES:
    with b.at(rot=s*.158):
     convex(b,Z,[(.005*s,.004),(.562*s,.004),(.005*s,.413)],.016,'Quilt' if s>0 else 'Sunlight')
     convex(b,Z,[(.005*s,-.004),(.562*s,-.004),(.005*s,-.708)],.015,'Tide' if s>0 else 'Teal')
     for v in (.424,-.718):
      cable(b,(.565*s,0,0),(0,0,v),.012,'Calico')
     cable(b,Z,(s*.572,0,0),.014,'Chestnut')
     disk(b,(.556*s,0,0),.027,.044,'Gold',Y)
     oval(b,(.224*s,-.011,-.137),(.099,.01,.088),'Pillow',n=12,low=1)
     oval(b,(.242*s,-.021,-.137),(.032,.012,.048),'Coal',n=10,low=1)
    # Fixed knots at the four bridle terminals, independent of any replacement rope.
    for end in [.249,-.526]:disk(b,(0,0,end),.024,.052,'Gold',SOUTH) if s>0 else None
   cable(b,(0,0,-.734),(0,0,.444),.016,'Brass',9)
   convex(b,(0,-.024,-.248),[(-.059,0),(.055,0),(0,-.062)],.024,'Petal')
   disk(b,(0,0,-.717),.036,.053,'Quilt',Y)
  for a,u in [('High',.249),('Low',-.526)]:ship(b,a+'Knot',(f,.36,z+u),'Knot on the main spar')
  ship(b,'TailKnot',(f,.37,z-.717),'Free tail attachment')
 for a,u in [('High',.249),('Low',-.526)]:
  with b.part(a+'Stay',(f,0,h),'Kite','Kite bridle.'):
   cable(b,(f,0,h),(f,.36,z+u),.006,'Hemp')
  spans(b,(a+'Stay','Tow',a+'Knot','Kite',.006,'bridle'))
 spans(b,('PilotLine','Feed','Intake','Reel',.011,'fixed'),('FlyLine','Guide','Tow','Kite',.0093,'telescoping'))
 for i,k in enumerate(['A','B','C']):
  p=(f,.37,z-.717-.204*i);q=plus(p,(0,0,-.204))
  b.add('Tail'+k,p,['Kite','TailA','TailB'][i],'Pivot of a short pendulum segment.')
  with b.part('Bow'+k,q,'Tail'+k,'Tied ribbon at line joint.'):
   for s in SIDES:
    convex(b,q,[(s*.006,.015),(s*.092,.071),(s*.134,.049),(s*.109,-.021),(s*.078,-.04),(s*.004,-.014)],.024,['Quilt','Sunlight','Teal'][i])
   oval(b,q,.027,'Teak',n=10)
   ship(b,'End'+k,plus(q,(0,0,.011)),'Tie on the top of the ribbon')
   ship(b,'Loop'+k,q,'Tail pivot inside the ribbon')
  with b.part('TailCord'+k,p,'Tail'+k,'Independent streamer cord.'):
   cable(b,p,plus(q,(0,0,.011)),.007,'Hemp')
  spans(b,('TailCord'+k,['TailKnot','LoopA','LoopB'][i],'End'+k,'Bow'+k,.007,'pendulum'))
 return b
register('KiteWinch',kite)
def breeze(t):
 pay=cliptime(t,.033,.39,.644,.967)
 return dict(Pay=1.294*pay,Bank=.137*sin(2*TAU*t)+.29*pay,Flutter=.351*sin(4*TAU*t),Flick=.271*sin(5*TAU*t),Tip=-.324*sin(6*TAU*t))
schedule('KiteWinch',dict(Pay=(0,1.294,'Let out line in metres.'),Bank=(-.184,.447,'Angle to the right in radians.'),Flutter=(-.36,.36,'First section of tail.'),Flick=(-.28,.28,'Middle tail swing.'),Tip=(-.33,.33,'Last streamer joint.')),[
 ('Reel','rotation.z','Pay',-1/.126),('Wind','rotation.z','Bank',-1),('FlyLine','scale.y','Pay',1/1.318),('Kite','position.y','Pay'),('TailA','rotation.z','Flutter'),('TailB','rotation.z','Flick'),('TailC','rotation.z','Tip')],
 breeze,(3.39,-11.852,3.644),.362,6.)
def welcome(l=False):
 b=Kit('WelcomeBell',l);h=.804;z=1.438
 with fix(b,'Clockhouse'):
  footing(b,1.692,1.202,.105,paint='Tide',r=.142)
  squircle(b,(0,0,.156),1.381,.952,.115,'Teak',.071)
  squircle(b,(0,0,.262),1.253,.837,.144,'Paint',.043)
  squircle(b,(0,0,.821),1.114,.704,1.053,'Sea',.045)
  squircle(b,(0,0,1.308),1.414,.969,.083,'Teak2',.064)
  squircle(b,(0,0,1.357),1.344,.911,.043,'Rim',.058)
  # Rear winding door with toggle and louvres.
  plate(b,(0,.358,.756),.816,.788,.069,'Teak2',.082,N)
  for i in range(5):box(b,(0,.397,.742+.073*i),.556-.021*i,.045,.039,'Rim',.005)
  plate(b,(0,.399,.529),.209,.086,.027,'Brass',.022,N)
  button(b,(0,.418,.529),N,.041,'Iron')
  for s in SIDES:
   x=s*.556
   for q in SIDES:
    box(b,(s*.504,q*.326,.8),.093,.099,.98,'Teak',.006)
    box(b,(x,q*.323,1.718),.086,.087,.732,'Paint',.008)
    for t in [1.421,2.012]:box(b,(x,q*.323,t),.114,.108,.073,'Balsa',.006)
    button(b,(x,q*.379,1.422),scale(Y,q),.02)
   disk(b,(x,0,.817),.19,.056,'Teak2',scale(X,s),n=18)
   disk(b,(x+s*.036,0,.817),.145,.037,'Tide',scale(X,s),n=18)
   b.mark((x+s*.055,0,.817),scale(X,s),.096,'Flour')
   for q in SIDES:
    box(b,(s*.425,q*.098,1.399),.099,.078,.051,'Paint',.006)
    disk(b,(s*.425,q*.098,z),.057,.069,'Teak2',Y,n=12)
   disk(b,(s*.425,0,z),.022,.292,'Brass',Y)
   button(b,(s*.425,-.151,z),SOUTH,.029)
   b.rod((0,0,2.34),(s*.771,0,2.022),.078,1.081+s*.004,'Quilt',Y,.008)
   b.rod((0,-.53,2.332),(s*.772,-.53,2.008),.074,.073+s*.003,'Terra',Y,.007)
   box(b,(s*.521,0,2.067),.162,.909,.118,'Teak2',.009)
  box(b,(0,0,2.082),1.236,.83,.086,'Paint',.007)
  box(b,(0,0,2.342),.147,1.174,.089,'Rim',.01)
  convex(b,(0,0,2.109),[(-.588,-.015),(.583,-.015),(0,.237)],.807,'Calico')
  disk(b,(0,0,1.984),.039,.207,'Brass',n=12)
  disk(b,(0,0,1.914),.101,.042,'Brass',n=14)
  b.turned([(1.565,.234),(1.609,.234),(1.64,.199),(1.809,.155),(1.899,.096),(1.913,.038),(1.881,.029),(1.864,.07),(1.798,.128),(1.636,.174),(1.57,.209)],'Gold',24,seal=False)
  b.mount((0,0,1.633),.202,.219,.018,'Brass',n=24)
  disk(b,(0,0,1.731),.013,.361,'Iron',n=10)
  oval(b,(0,0,1.548),.043,'Oxide')
  disk(b,(0,0,2.57),.034,.441,'Brass',n=12)
  oval(b,(0,0,2.819),.068,'Gold')
  # Twelve outer dial detents. The small offset dial counts the escapement.
  disk(b,(0,-.374,h),.458,.108,'Rim',SOUTH,n=36)
  disk(b,(0,-.427,h),.418,.041,'Calico',SOUTH,n=36)
  b.mount((0,-.442,h),.407,.442,.025,'Brass',SOUTH,n=36)
  for i in range(12):
   a=i*pi/6
   with b.at((0,-.451,h),axes=side_frame(SOUTH)):
    with b.at(rot=a):
     box(b,(0,.348,0),.032 if i%3==0 else .019,.072 if i%3==0 else .047,.012,'Quilt'if i%3==0 else 'Tide',.003)
  disk(b,(0,-.466,h),.021,.102,'Brass',SOUTH,n=10)
  disk(b,(0,-.451,h-.195),.093,.017,'Sea',SOUTH)
  disk(b,(0,-.459,h-.195),.014,.031,'Gold',SOUTH,n=12)
  b.mark((0,-.45,h+.181),SOUTH,.068,'Gold')
  ship(b,'StrikeWest',(-.234,0,1.601),'Strike point on the western rim')
  ship(b,'StrikeEast',(.234,0,1.601),'Strike point on the eastern rim')
  ship(b,'ClockCentre',(0,-.516,h),'Main dial centre')
 with b.part('Pointer',(0,-.487,h),note='Indexed large hand. One full turn through twelve detents.'):
  plate(b,(0,-.487,h+.088),.032,.405,.02,'Tide',.014)
  convex(b,(0,-.488,h+.296),[(-.055,-.042),(.054,-.042),(0,.033)],.023,'Tide')
  button(b,(0,-.504,h),SOUTH,.055,'Quilt','Gold')
  ship(b,'Tip',(0,-.488,h+.329),'Indexed end of the hand')
 with b.part('Tick',(0,-.467,h-.195),note='Short escapement hand on the inset dial.'):
  plate(b,(0,-.467,h-.169),.015,.087,.012,'Pillow',.006)
 for s,k in zip(SIDES,['West','East']):
  x=s*.425
  with b.part(k+'Hammer',(x,0,z),note='Pivot to the lip then recoil.'):
   disk(b,(x,0,z),.047,.098,'Rim',Y)
   disk(b,(x,0,z+.106),.019,.217,'Walnut')
   oval(b,(x,0,z+.208),.062,'Quilt',n=12)
   disk(b,(x,0,z+.149),.026,.037,'Brass')
   ship(b,k+'Head',(x,0,z+.208),'Hammer head centre')
 with b.part('Pennant',(.018,0,2.577),note='Folded fabric fans out along the flagstaff crossarm.'):
  rows=[]
  for t in graded(0,1,12 if l else 22):
   x=.018+.119*t;v=.024*sin(t*TAU);d=.137-.094*t
   rows.append([(x,v+s*.011,2.577+q*d-.022*sin(t*pi))for s,q in [(-1,-1),(1,-1),(1,1),(-1,1)]])
  b.loft(rows,['Quilt'if j<(len(rows)-1)*.78 else 'Calico'for j in range(len(rows)-1)],True)
  ship(b,'FlagTip',(.137,0,2.577),'Free edge of the pennant')
 return b
register('WelcomeBell',welcome)
def ring_clock(t):
 lap=min(11.9999999,t*12);phase=lap-int(lap)
 ring=lambda offset:sum(cliptime(t,s+offset,s+offset+.056,s+offset+.067,s+offset+.107)for s in [.173,.443,.712])
 return dict(Advance=(int(lap)+smooth((phase-.12)/.676))/12,Seconds=t,Left=ring(0),Right=ring(.123),Welcome=cliptime(t,.183,.427,.784,.961))
schedule('WelcomeBell',dict(Advance=(0,1,'One lap of the twelve index marks.'),Seconds=(0,1,'Drive the small hand.'),Left=(0,1,'Left striker to the bell mouth.'),Right=(0,1,'Right striker to the bell mouth.'),Welcome=(0,1,'Unfurl the striped pennant.')),[
 ('Pointer','rotation.z','Advance',-TAU),('Tick','rotation.z','Seconds',-TAU*4),('WestHammer','rotation.z','Left',-.677),('EastHammer','rotation.z','Right',.677),('Pennant','scale.x','Welcome',5.23)],
 ring_clock,(2.1,-11.81,4.42),.39,8.)
