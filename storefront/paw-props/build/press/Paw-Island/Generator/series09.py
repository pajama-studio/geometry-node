"""Postal shift. Short, paw-height levers, marked envelopes and a birdhouse escapement."""
from series08 import *
P.update(Letter='FFF1D2',Fold='D6B483',Wax='B5412C',PostBlue='326771',Seal='CC5440')
def letter(b,p,w=.405,d=.247,face=False,stamp=True,clear=False):
 x,y,z=p
 squircle(b,(x,y,z),w,d,.018,'Letter',.018,.002)
 if face:
  if stamp:
   squircle(b,(x+w*.32,y+d*.233,z+.01),w*.158,d*.303,.004,'PostBlue',.005,.0006)
   oval(b,(x+w*.32,y+d*.233,z+.012),(w*.038,d*.085,.0025),'Pillow',n=9,low=1)
  for q in range(3):box(b,(x-w*.056,y-d*((.221 if clear else .008)+.112*q),z+.0095),w*(.461-.038*q),.006,.0025,'Fold',.0007)
 else:
  for s in SIDES:
   cable(b,(x+s*w*.448,y+d*.44,z+.009),(x+s*.012,y-d*.094,z+.008),.00265,'Fold',6)
   cable(b,(x+s*w*.464,y-d*.427,z+.009),(x+s*w*.122,y+.021*d,z+.009),.0025,'Fold',6)
  disk(b,(x,y-d*.123,z+.012),.074*w,.01,'Wax',n=12)
  if not b.lite:button(b,(x,y-d*.124,z+.016),UP,.032*w,'Brass','Cream')
def package(b,p,w,d,h,m='KraftLight',cord='Quilt'):
 x,y,z=p
 squircle(b,(x,y,z+h*.5),w,d,h,m,.023,.007)
 box(b,(x,y,z+h*.5),w+.012,.036,h+.013,cord,.003)
 box(b,(x,y,z+h*.5),.047,d+.013,h+.018,cord,.004)
 for s in SIDES:
  b.rope([(x+s*(.055+.051*u),y+.011*v,z+h+.034+.021*v)for u,v in circ(14 if b.lite else 22)],.0067,cord,7,True,guide=Y)
 oval(b,(x,y,z+h+.018),.019,'Flag')
 squircle(b,(x+.236*w,y-.241*d,z+h),w*.269,d*.237,.005,'Letter',.008,.001)
def postslot(l=False):
 b=Kit('MailSlot',l)
 with fix(b,'SortBox'):
  footing(b,.998,1.389,.095,(0,-.076),paint='Teak2')
  for s in SIDES:
   x=.386*s
   box(b,(x,.03,.61),.071,.812,1.062,'Tide',.008)
   box(b,(x,-.369,.592),.094,.068,1.03,'Teak',.008)
   for h in (.211,.839):button(b,(x,-.408,h),SOUTH,.024)
   box(b,(x*.835,-.451,.617),.039,.436,.08,'Blue',.005)
   b.rod((x*.835,-.602,.604),(x*.835,-.313,.316),.034,.04,'Brass',X,.004)
  box(b,(0,.411,.624),.755,.052,1.066,'Paint',.006)
  chamber(b,0,.103,.181,.73,.628,.137,'Teak',.023)
  box(b,(0,.083,.138),.661,.49,.104,'Sea',.007)
  plate(b,(0,-.22,.256),.24,.078,.023,'Brass')
  box(b,(0,-.156,.589),.773,.093,.178,'Sea',.008)
  box(b,(0,-.238,1.02),.744,.231,.243,'Sea',.008)
  squircle(b,(0,.047,1.141),.97,.99,.081,'Teak2',.039)
  squircle(b,(0,-.482,.6734),.756,.544,.046,'Paint',.027)
  for x in [-.282,.282]:box(b,(x,-.513,.698),.023,.445,.021,'Brass',.004)
  disk(b,(0,-.136,.867),.013,.766,'Brass',X)
  plate(b,(0,-.357,1.001),.361,.123,.026,'Pillow',.031)
  fish(b,(0,-.371,1.),.224,'Rim','Quilt')
  ship(b,'PawShelf',(0,-.54,.697),'Feed a letter here')
  ship(b,'Bin',(0,.12,.206),'Receiving tray')
 with b.part('Flap',(0,-.136,.867),note='Inward push flap on a brass hinge.'):
  plate(b,(0,-.136,.782),.657,.181,.022,'Fawn')
  disk(b,(0,-.136,.867),.021,.661,'Teak2',X)
  b.mark((0,-.149,.791),SOUTH,.036)
 b.add('Feed',(0,-.569,.706),note='Carry a letter through the slot.')
 with b.part('Envelope',(0,-.569,.706),'Feed','The return stroke resets the demonstration.'):
  letter(b,(0,-.569,.706),.431,.256)
  ship(b,'Seal',(0,-.601,.723),'Wax impression on the moving letter')
 return b
register('MailSlot',postslot)
def mailtime(t):
 u=cliptime(t,.014,.456,.619,.981)
 return dict(Feed=min(1,u/.654),Clear=cliptime(u,.214,.428,.608,.775),Fall=clamp((u-.654)/.346)**2)
schedule('MailSlot',dict(Feed=(0,1,'Forward feed.'),Clear=(0,1,'Lift the flap while the letter passes it.'),Fall=(0,1,'Release into lower tray.')),[
 ('Feed','position.z','Feed',-.744),('Flap','rotation.x','Clear',1.216),('Envelope','position.y','Fall',-.493)],
 mailtime,(4.69,-11.62,4.91),.181,4.5)
def stamp(l=False):
 b=Kit('StampPress',l)
 with fix(b,'Press'):
  footing(b,1.079,1.032,.104,(0,-.139),wood='Teak',paint='Teak2')
  squircle(b,(0,-.17,.126),.769,.896,.052,'Tide',.038)
  for s in SIDES:
   x=.316*s
   box(b,(x,-.213,.151),.032,.784,.037,'Brass',.006)
   box(b,(-.409,.05+s*.112,.427),.081,.077,.671,'Paint',.007)
   disk(b,(-.409,.05+s*.112,.747),.059,.083,'Sea',Y)
   button(b,(-.409,.05+s*.163,.747),scale(Y,s),.026)
   box(b,(-.196,.05+s*.061,.53),.522,.044,.094,'Teak2',.006)
  disk(b,(-.409,.05,.747),.018,.361,'Brass',Y)
  b.mount((0,.05,.533),.047,.091,.158,'Brass',n=14)
  ship(b,'Anvil',(0,.05,.152),'Bottom of the stamp bed')
 with b.part('Lever',(-.409,.05,.747),note='Press the long handle onto the plunger.'):
  b.rod((-.482,.05,.719),(.426,.05,1.071),.06,.083,'Paint',Y,.006)
  disk(b,(.426,.05,1.072),.041,.353,'Teak',Y)
  for s in SIDES:disk(b,(.426,.05+.159*s,1.072),.048,.042,'Quilt',Y)
  disk(b,(-.409,.05,.747),.044,.137,'Teak',Y)
  ship(b,'PawHandle',(.426,.05,1.072),'Lever end')
 with b.part('Plunger',(0,.05,.861),note='Stamp the letter while it is on the bed.'):
  disk(b,(0,.05,.638),.039,.449,'Iron')
  disk(b,(0,.05,.863),.054,.044,'Teak2')
  disk(b,(0,.05,.401),.105,.063,'Teak',n=16)
  disk(b,(0,.05,.3637),.093,.036,'Seal',n=16)
  ship(b,'Die',(0,.05,.3457),'Die face')
 with b.part('Postcard',(0,.024,.16),note='Slide the stamped card towards the waiting courier.'):
  letter(b,(0,.024,.16),.558,.359,True,clear=True)
  ship(b,'Address',(0,.024,.17),'Recipient side')
 with b.part('Postmark',(0,.05,.159),'Postcard','The impression appears below the lowered die.'):
  # A tilted wax stamp clears the lettering and meets the die on its high edge.
  with b.at((0,.05,.1589),tilt=.010):
   b.mark(Z,UP,.077,'Pillow')
 return b
register('StampPress',stamp)
schedule('StampPress',dict(Press=(0,1,'Lower the handle.'),Ink=(0,1,'Reveal the impression.'),Send=(0,1,'Slide out the letter.')),[
 ('Lever','rotation.z','Press',-.413),('Plunger','position.y','Press',-.169),('Postmark','position.y','Ink',.011),('Postcard','position.z','Send',.466)],
 lambda t:dict(Press=cliptime(t,.03,.209,.31,.436),Ink=cliptime(t,.198,.215,.872,.928),Send=cliptime(t,.42,.596,.701,.883)),(5.79,-11.39,6.315),.63,4.)
def postal_balance(l=False):
 b=Kit('ParcelScale',l)
 with fix(b,'Frame'):
  footing(b,1.123,.959,.081,paint='Paint')
  for s in SIDES:
   box(b,(s*.421,.304,.818),.079,.084,1.516,'Teak',.007)
   b.rod((s*.421,-.219,.06),(s*.421,.305,.596),.059,.069,'Sea',X,.006)
   box(b,(s*.421,.167,1.531),.074,.413,.075,'Teak2',.009)
  box(b,(0,-.008,1.557),.984,.123,.091,'Paint',.006)
  disk(b,(0,0,1.507),.093,.053,'Brass')
  plate(b,(.379,-.012,1.078),.139,.854,.059,'Pillow')
  for j in range(11):
   box(b,(.338+(j%3)*.009,-.044,.849+.028*j),.046 if j%3==0 else .027,.008,.009,'Quilt' if j<3 else 'Tide',.002)
  ship(b,'Mount',(0,0,1.496),'Top of the coil')
 with b.part('Spring',(0,0,1.497),note='The hanging spring elongates with the pan.'):
  b.rope([(.063*cos(t*TAU*6),.063*sin(t*TAU*6),1.497-.388*t)for t in graded(0,1,54 if l else 102)],.011,'Brass',7,guide=UP)
 with b.part('Pan',(0,0,1.109),note='Tray, parcel and indicator move as one.'):
  disk(b,(0,0,1.103),.086,.055,'Rim')
  disk(b,(0,0,1.079),.043,.074,'Brass')
  box(b,(.179,-.067,1.1),.341,.024,.027,'Quilt',.005)
  convex(b,(.342,-.067,1.1),[(-.026,-.046),(.068,0),(-.026,.046)],.022,'Flag')
  disk(b,(0,0,.448),.323,.052,'Teak',n=20)
  b.mount((0,0,.479),.29,.333,.055,'Brass',n=20)
  package(b,(0,0,.471),.302,.218,.19,'KraftLight','Quilt')
  for i in range(3):
   a=(i+.75)*TAU/3
   u=(.314*cos(a),.314*sin(a),.486);v=(.029*cos(a),.029*sin(a),1.058)
   ship(b,'Clip'+str(i+1),u,'Pan lip')
   ship(b,'Yoke'+str(i+1),v,'Attachment under spring')
  ship(b,'Payload',(0,0,.474),'Support point at pan centre')
 for i in range(3):
  n=str(i+1);a='Clip'+n;d='Yoke'+n
  u,v=b.origins[a],b.origins[d]
  with b.part('Sling'+n,u,'Pan','A single line of the three-point suspension.'):
   cable(b,u,v,.008,'Manila',8)
  spans(b,('Sling'+n,a,d,'Pan',.008,'bridle'))
 return b
register('ParcelScale',postal_balance)
schedule('ParcelScale',dict(Load=(0,.235,'Spring extension in metres.')),[
 ('Pan','position.y','Load',-1),('Spring','scale.y','Load',1/.388)],lambda t:dict(Load=.231*cliptime(t)),(5.65,-10.12,4.52),.307,4.5)
def sorter(l=False):
 b=Kit('SortingChute',l);h=.93;a=.571
 with fix(b,'Depot'):
  footing(b,2.166,.929,.095,paint='Paint')
  for s in SIDES:
   x=s*.669
   box(b,(x,0,.273),.147,.344,.382,'Teak2',.013)
   b.rod((x,0,.287),(x*.596,0,.645),.094,.174,'Teak',Y,.006)
   box(b,(0,s*.357,.506),.114,.088,.826,'Paint',.008)
   disk(b,(0,s*.357,h),.106,.109,'Teak',Y)
   button(b,(0,s*.418,h),scale(Y,s),.038)
   with b.at((0,0,h),axes=side_frame(SOUTH)):
    with b.at(rot=-s*a):
     box(b,(.721*s,0,0),.733,.063,.559,'Teak2',.005)
     for t in SIDES:
      box(b,(s*.721,.048,t*.267),.732,.101,.036,'Quilt'if s<0 else'Sea',.005)
     box(b,(1.058*s,.077,0),.055,.171,.588,'Teak',.008)
     for i in range(2):
      box(b,(s*(.384+i*.26),.03,0),.012,.005,.474,'Brass',.002)
   ship(b,'East'if s>0 else'West',(s*.841*cos(a),0,h-.841*sin(a)),'Stationary receiving lane')
  disk(b,(0,0,h),.022,.858,'Brass',Y)
 b.add('TiltLeft',(0,0,h),note='Left half of the diverter control.')
 with b.part('Diverter',(0,0,h),'TiltLeft','Match the slope of the chosen delivery lane.'):
  box(b,(0,0,h),.696,.559,.061,'Pillow',.005)
  for s in SIDES:box(b,(0,.261*s,h+.044),.679,.043,.094,'Teak',.004)
  disk(b,(0,0,h),.028,.581,'Rim',Y)
  box(b,(.082,-.449,h),.24,.037,.039,'Brass',.004)
  disk(b,(.196,-.473,h),.041,.09,'Quilt',Y,n=12)
  ship(b,'Handle',(.196,-.507,h),'Routing crank')
 b.add('ToLeft',(0,0,h+.0387),'Diverter','Travel only after the route is aligned.')
 with b.part('Post',(0,0,h+.0387),'ToLeft','Translate along the tilted local X axis.'):
  letter(b,(0,0,h+.0387),.341,.321)
  ship(b,'Letter',(0,0,h+.0497),'Letter centre')
 return b
register('SortingChute',sorter)
def route(t):
 return dict(Delivery=.45*(cliptime(t,0,.143,.362,.491)-cliptime(t,.5,.641,.862,.99))+.55*(cliptime(t,.149,.266,.287,.358)-cliptime(t,.649,.766,.787,.858)))
schedule('SortingChute',dict(Delivery=(-1,1,'Positive for right, negative for left. The guide locks before the letter travels.')),
 [('TiltLeft','rotation.z','Delivery',.571,[0,-.45]),('Diverter','rotation.z','Delivery',-.571,[0,.45]),('ToLeft','position.x','Delivery',-.85,[-.45,-1]),('Post','position.x','Delivery',.85,[.45,1])],route,(4.56,-10.78,6.97),.265,5.75)
def mailbox(l=False):
 b=Kit('FlagBox',l)
 with fix(b,'Post'):
  footing(b,.881,.842,.104,wood='Teak2',paint='Teak')
  box(b,(0,0,.379),.165,.175,.624,'Paint',.011)
  for s in SIDES:b.rod((0,0,.279),(0,s*.322,.626),.065,.061+.003*s,'Teak2',X,.006)
  squircle(b,(0,0,.638),.721,.993,.095,'Teak',.042,.006)
  for s in SIDES:box(b,(s*.304,0,.883),.052,.905,.43,'Sea',.007)
  plate(b,(0,.433,.882),.621,.401,.043,'Rim')
  with b.at((0,0,1.086),axes=side_frame(SOUTH)):
   curved(b,Z,.279,.33,-.454,.454,-.011,pi+.011,'Sea',24)
   for q in SIDES:curved(b,Z,.282,.346,q*.433-.028,q*.433+.028,0,pi,'Teak2',24)
  disk(b,(0,.429,1.083),.287,.036,'Rim',Y,n=22)
  disk(b,(0,-.479,.691),.022,.718,'Brass',X)
  for s in SIDES:disk(b,(s*.292,-.479,.691),.044,.092,'Teak2',X)
  for i in range(3):
   with b.at((0,-.129-.024*i,.693+.017*i),rot=.108*sin(i*2.71)):letter(b,Z,.444,.361,i!=2,False)
  disk(b,(.343,-.206,.946),.063,.096,'Gold',X)
  button(b,(.401,-.206,.946),X,.038)
  ship(b,'Mail',(0,-.152,.763),'Letters inside the box')
 with b.part('Flag',(.376,-.206,.946),note='Raise the signal above the curved roof.'):
  box(b,(.371,.092,.946),.03,.677,.051,'Flag',.006)
  plate(b,(.376,.337,1.027),.183,.209,.042,'Quilt',.028,X)
  b.mark((.398,.341,1.067),X,.039)
 with b.part('Door',(0,-.479,.691),note='Fold the front down to reveal the letters.'):
  plate(b,(0,-.479,.877),.549,.407,.039,'Quilt',.026)
  disk(b,(0,-.482,1.078),.272,.037,'Quilt',Y,n=24)
  disk(b,(0,-.479,.691),.027,.441,'Brass',X,n=12)
  grab(b,(0,-.507,1.239),.144,.069,'Teak2')
  plate(b,(0,-.508,1.007),.327,.171,.031,'Pillow')
  fish(b,(0,-.526,1.012),.246,'Tide','Flag')
  ship(b,'Pull',(0,-.578,1.231),'Front loop')
 return b
register('FlagBox',mailbox)
schedule('FlagBox',dict(Collect=(0,1,'Raise the flag, then open the hinged face.')),[
 ('Flag','rotation.x','Collect',pi/2,[0,.433]),('Door','rotation.x','Collect',1.678,[.43,1])],lambda t:dict(Collect=cliptime(t)),(6.64,-11.08,4.52),.374,4.)
def satchel(l=False):
 b=Kit('Satchel',l)
 def keeper(y,z,w,h,d,r,m,g=.061,f=.169):
  # The upright catch retracts through a series of aligned oval keyways.
  def contour(u,v,a,o,t):
   return [((u*.5-a)*j+a*cos(s),o+(v*.5-a)*k+a*sin(s),t)
    for i,(j,k) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1)))
    for s in graded(i*pi*.5,(i+1)*pi*.5,2 if l else 5)]
  with b.at((0,y,.332),axes=side_frame(SOUTH)):
   t=d*.5;edge=min(.002,d*.15)
   outer=lambda h1,e=0:contour(w-e*2,h-e*2,r-e,z-.332,h1)
   inner=lambda h1,e=0:contour(g+2*e,f+2*e,g*.475+e,0,h1)
   loops=([outer(-t),outer(t),inner(t),inner(-t)]if l else[
    outer(-t,edge),outer(-t+edge),outer(t-edge),outer(t,edge),
    inner(t,edge),inner(t-edge),inner(-t+edge),inner(-t,edge)])
   b.loft(loops,m,False,False)
 with fix(b,'Bag'):
  squircle(b,(0,0,.061),.888,.426,.122,'Leather',.089,.012)
  for s in SIDES:
   x=s*.397
   box(b,(x,0,.321),.068,.321,.521,'Fawn',.014)
   disk(b,(x,0,.573),.051,.093,'Brass',X)
   if s<0:keeper(-.169,.344,.836,.54,.062,.053,'Harbour',.066,.174)
   else:plate(b,(0,.169,.344),.836,.54,.062,'Harbour',.053)
   box(b,(s*.279,-.199,.298),.057,.032,.498,'Chestnut',.008)
   button(b,(s*.279,-.216,.128),SOUTH,.016)
   b.ring((s*.446,0,.608),.055,.013,'Brass',16,6,Y)
   ship(b,'WestLoop'if s<0 else'EastLoop',(s*.446,0,.657),'End of courier strap')
  for s in SIDES:
   box(b,(0,.175*s,.622),.836,.066,.053,'Teak',.009)
   box(b,(s*.382,0,.607),.062,.33,.05,'Teak',.007)
  squircle(b,(0,0,.311),.751,.294,.054,'Chestnut',.023)
  for i in range(3):
   with b.at((.047*(i-1),-.044+.043*i,.527),tilt=pi/2):
    letter(b,Z,.536,.39,.0 if i==0 else True)
  disk(b,(0,-.218,.625),.016,.828,'Brass',X)
  keeper(-.209,.332,.291,.224,.044,.053,'Chestnut',.064,.172)
  keeper(-.229,.332,.112,.19,.039,.051,'Brass')
  plate(b,(0,-.122,.332),.113,.191,.034,'Iron',.033)
  ship(b,'BagTop',(0,.004,.663),'Top seam')
 with b.part('Strap',(-.446,0,.657),note='Separate strap for replacement in a game.'):
  def strapfun(u,v,q):
   a=u*pi
   return(-(.446+.016*q)*cos(a),.091*(v-.5)+.121*sin(a)**2,.657+(.367+.016*q)*sin(a))
  weave(b,strapfun,12 if l else 23,5,lambda u,v:'Oat'if v<.18 or v>.82 else 'Chestnut','Fawn',flip=True)
  for s in SIDES:box(b,(s*.454,0,.656),.037,.104,.058,'Leather',.006)
 spans(b,('Strap','WestLoop','EastLoop','Bag',.012,'strap'))
 with b.part('Buckle',(0,-.272,.332),note='Align the oval catch, then retract into its brass socket.'):
  disk(b,(0,-.265,.332),.023,.083,'Iron',Y)
  plate(b,(0,-.301,.332),.151,.049,.026,'Brass',.023)
  button(b,(0,-.316,.332),SOUTH,.016)
 with b.part('TopFlap',(0,-.218,.625),note='Pivot the stitched pouch cover clear of the catch.'):
  plate(b,(0,-.244,.535),.829,.222,.035,'Tide',.057)
  disk(b,(0,-.218,.625),.027,.775,'Rim',X)
  keeper(-.257,.341,.258,.233,.031,.051,'Fawn',.063,.171)
  keeper(-.274,.332,.11,.19,.016,.048,'Oxide')
  b.mark((0,-.263,.527),SOUTH,.064,'Pillow')
  for s in SIDES:
   for i in range(6):
    x=s*(.148+.039*i)
    box(b,(x,-.262,.474),.023,.005,.007,'Pillow',.001)
  ship(b,'FlapGrip',(0,-.273,.281),'Lift after the catch withdraws')
 return b
register('Satchel',satchel)
schedule('Satchel',dict(Deliver=(0,1,'Turn, retract, then lift the stitched cover.')),[
 ('Buckle','rotation.z','Deliver',pi/2,[0,.205]),('Buckle','position.z','Deliver',-.095,[.205,.341]),('TopFlap','rotation.x','Deliver',-2.323,[.341,1])],
 lambda t:dict(Deliver=cliptime(t)),(4.41,-11.,4.67),.282,4.)
def wrapping(l=False):
 b=Kit('ParcelWrap',l)
 with fix(b,'Carton'):
  footing(b,1.394,1.108,.087,paint='Paint',wood='Teak')
  chamber(b,0,0,.083,.937,.704,.395,'KraftLight',.021)
  for s in SIDES:
   box(b,(s*.468,0,.288),.019,.663,.382,'Kraft',.002)
   box(b,(0,s*.347,.295),.894,.024,.42,'KraftLight',.004)
  squircle(b,(0,0,.174),.83,.582,.138,'Oat',.065,.009)
  oval(b,(-.162,0,.328),(.189,.219,.123),'Quilt')
  fish(b,(-.159,0,.443),.254,'Pillow','Brass',UP)
  bead(b,(.213,-.066,.342),.102,'Sea','Pillow')
  bead(b,(.126,.127,.315),.079,'Fawn','Pillow')
  disk(b,(0,-.358,.321),.066,.006,'Wax',Y,n=16)
  b.mark((0,-.364,.321),SOUTH,.052,'Pillow')
  ship(b,'Contents',(0,0,.247),'Top of the tissue')
 for s,n in zip(SIDES,('West','East')):
  x=.461*s
  with b.part(n,(x,0,.479),note='Fold the end flaps first.'):
   box(b,(x,0,.661),.019,.629,.373,'KraftLight',.005)
   disk(b,(x,0,.479),.012,.653,'Kraft',Y,10)
   box(b,(x+s*.01,0,.837),.005,.578,.011,'Corrugation',.001)
 for s,n in zip(SIDES,('Near','Far')):
  y=.343*s
  with b.part(n,(0,y,.509),note='Close the long seam above the first two folds.'):
   box(b,(0,y,.676),.871,.02,.34,'KraftLight',.005)
   disk(b,(0,y,.509),.014,.881,'Kraft',X,10)
   box(b,(0,y+s*.011,.794),.854,.005,.044,'Tape',.002)
   if s<0:
    plate(b,(.191,y-.01,.662),.29,.124,.012,'Pillow')
    for i in range(3):box(b,(.178,y-.018,.694-i*.029),.19-i*.031,.005,.008,'Leather',.001)
 return b
register('ParcelWrap',wrapping)
schedule('ParcelWrap',dict(Fold=(0,1,'Close the four flaps in order.')),[
 ('West','rotation.z','Fold',-pi/2,[0,.259]),('East','rotation.z','Fold',pi/2,[.161,.417]),
 ('Far','rotation.x','Fold',pi/2,[.434,.742]),('Near','rotation.x','Fold',-pi/2,[.707,1])],
 lambda t:dict(Fold=cliptime(t,.016,.503,.674,.989)),(5.43,-9.67,11.42),.134,5.5)
def direction(l=False):
 b=Kit('RouteDrum',l)
 with fix(b,'RoutePost'):
  footing(b,1.184,1.136,.079,(0,-.081),paint='Teak2')
  for s in SIDES:
   x=s*.433
   box(b,(x,0,.638),.071,.092,1.209,'Tide',.007)
   box(b,(x,0,.166),.129,.166,.195,'Paint',.009)
   for h in [.182,1.187]:button(b,(x,-.09 if h<.2 else -.051,h),SOUTH,.026)
  for h in [.537,1.21]:box(b,(0,0,h),.929,.122,.082,'Teak',.008)
  squircle(b,(0,0,1.277),1.047,.366,.089,'Sea',.044)
  disk(b,(0,0,.863),.03,.711,'Brass')
  box(b,(0,0,.278),.151,.121,.409,'Paint',.007)
  box(b,(0,-.162,.224),.104,.303,.061,'Teak',.006)
  disk(b,(0,-.307,.234),.022,.476,'Brass',X)
  ship(b,'Reading',(0,-.179,.863),'Face at rest')
 with b.part('Prism',(0,0,.874),note='Index one third turn per paw tap.'):
  b.cyl((0,0,.874),.182,.437,'Teak2',3,b=.006,smooth=False)
  for z in [.652,1.095]:b.cyl((0,0,z),.191,.033,'Brass',3,b=.005,smooth=False)
  for i in range(3):
   with b.at(rot=-i*TAU/3):
    plate(b,(0,-.186,.872),.544,.352,.024,('Tide','Quilt','Fern')[i],.036)
    if i==0:fish(b,(0,-.201,.872),.46,'Pillow','Petal')
    if i==1:b.mark((0,-.2,.872),SOUTH,.132,'Letter')
    if i==2:
     with b.at((0,-.205,.871),tilt=pi/2):letter(b,Z,.371,.235)
  for i in range(3):
   with b.at(rot=i*TAU/3):
    disk(b,(0,-.072,.613),.027,.075,'Brass',n=10)
 with b.part('Tap',(0,-.307,.234),note='Tip the treadle to index the drum.'):
  disk(b,(0,-.307,.234),.039,.391,'Rim',X)
  plate(b,(0,-.427,.23),.324,.268,.039,'Quilt',.031,UP)
  b.mark((0,-.451,.251),UP,.068)
  ship(b,'Pad',(0,-.504,.251),'Press near the free edge')
 return b
register('RouteDrum',direction)
def index_turn(t):
 x=min(2.999999999,3*t);i=int(x);u=x-i
 return dict(Index=(i+smooth((u-.15)/.5))/3,Tap=cliptime(u,.026,.178,.339,.575))
schedule('RouteDrum',dict(Index=(0,1,'Stop at thirds for a full sign.'),Tap=(0,1,'Index paw pad.')),[
 ('Prism','rotation.y','Index',TAU),('Tap','rotation.x','Tap',.43)],index_turn,(4.94,-10.02,4.89),.624,6.)
def tag(b,x,y,z,r=.137):
 # Eccentric hole actually passes through the plate.
 n=18 if b.lite else 32; loops=[]
 for a,h,u in [(0,-.013,r),(0,.013,r),(.084,.013,.023),(.084,-.013,.023)]:
  loops.append([(x+v*u,y+w*u+a,z+h)for v,w in circ(n)])
 b.loft(loops,['Brass','Gold','Oxide','Brass'],False,False)
 b.mark((x,y-.033,z+.015),UP,.062,'Letter')
def punch(l=False):
 b=Kit('TagPunch',l)
 with fix(b,'Arbor'):
  footing(b,.886,1.125,.083,(0,-.075),paint='Tide')
  box(b,(0,.259,.475),.247,.217,.818,'Paint',.022)
  box(b,(0,.131,.838),.294,.551,.168,'Tide',.018)
  squircle(b,(0,-.167,.148),.517,.819,.141,'Teak',.026)
  for s in SIDES:box(b,(s*.099,-.249,.2214),.047,.622,.0125,'Tide',.002)
  b.mount((0,-.034,.2155),.0244,.07,.024,'Blue',n=16)
  for s in SIDES:
   box(b,(s*.187,-.173,.241),.025,.766,.061,'Brass',.004)
   plate(b,(s*.142,-.121,.824),.159,.132,.051,'Brass',.019,X)
  b.mount((0,-.034,.693),.027,.079,.193,'Brass',n=16)
  disk(b,(.134,-.052,.825),.022,.221,'Brass',X)
  box(b,(-.32,.318,.124),.158,.204,.081,'Teak2',.006)
  for i in range(3):b.mount((-.315,.319, .169+i*.019),.018+i*.00065,.061+.001*i,.0205,'Gold'if i%2 else 'Blue',n=16)
  ship(b,'PunchCentre',(0,-.034,.229),'Centreline through the die')
 with b.part('Rack',(0,-.034,.448),note='Descend along the vertical arbor guide.'):
  disk(b,(0,-.034,.813),.029,.649,'Iron',n=10)
  disk(b,(0,-.034,1.137),.042,.035,'Quilt')
  disk(b,(0,-.034,.472),.057,.066,'Teak2')
  disk(b,(0,-.034,.417),.019,.086,'Blue',n=12)
 with b.part('Lever',(.217,-.052,.825),note='Turn the arbor lever around the right-hand bearing.'):
  disk(b,(.217,-.052,.825),.07,.061,'Teak2',X,n=12)
  b.rod((.217,-.052,.825),(.217,-.351,1.089),.034,.039,'Brass',X,.005)
  oval(b,(.217,-.351,1.089),.065,'Flag')
  ship(b,'Hold',(.217,-.351,1.089),'Red knob')
 with b.part('Blank',(0,-.432,.241),note='Feed a tag with a real through-hole into the die.'):
  tag(b,0,-.432,.241)
  ship(b,'Hole',(0,-.348,.241),'The punch passes inside the hole')
 return b
register('TagPunch',punch)
schedule('TagPunch',dict(Make=(0,1,'Align the collar tag and press. Reverse for ejection.')),[
 ('Blank','position.z','Make',-.314,[0,.529]),('Lever','rotation.x','Make',1.205,[.542,1]),('Rack','position.y','Make',-.148,[.542,1])],
 lambda t:dict(Make=cliptime(t,.027,.42,.51,.919)),(7.89,-12.87,6.85),.239,4.5)
def pigeon(l=False):
 b=Kit('PigeonLoft',l)
 with fix(b,'House'):
  footing(b,1.119,1.224,.094,(0,-.186),paint='Teak2')
  planks(b,(0,-.294,.143),.898,.974,.104,5)
  for s in SIDES:
   x=s*.444
   box(b,(x,.027,.558),.083,.766,.872,'Tide',.011)
   box(b,(s*.383,-.357,.58),.069,.081,.813,'Teak',.007)
   disk(b,(s*.341,-.395,.553),.018,.774,'Brass')
   for h in [.224,.871]:disk(b,(s*.341,-.395,h),.031,.046,'Gold')
   b.rod((0,.044,1.328),(s*.584,.044,.963),.073,.986+.007*s,'Quilt'if s<0 else 'Terra',Y,.007)
   b.rod((0,-.441,1.331),(s*.581,-.441,.963),.061,.047+.002*s,'Pillow',Y,.004)
   box(b,(s*.141,-.193,.204),.028,1.061,.033,'Brass',.004)
  box(b,(0,.358,.581),.855,.065,.895,'Sea',.008)
  box(b,(0,-.365,.949),.871,.088,.123,'Paint',.009)
  for y in [-.354,.373]:convex(b,(0,y,.954),[(-.49,0),(.49,0),(0,.329)],.054,'Paint')
  disk(b,(0,.028,1.33),.046,1.036,'Teak2',Y)
  disk(b,(0,-.397,1.081),.117,.043,'Brass',Y)
  disk(b,(0,-.424,1.081),.092,.022,'Pillow',Y)
  b.mark((0,-.436,1.081),SOUTH,.059)
 with b.part('Roost',(0,-.041,.241),note='The messenger slides along the brass strips.'):
  squircle(b,(0,-.041,.248),.432,.451,.057,'Sea')
  for s in SIDES:oval(b,(s*.062,-.102,.299),(.036,.079,.032),'Gold')
  oval(b,(0,-.046,.437),(.147,.173,.154),'Felt')
  oval(b,(0,-.128,.488),(.126,.117,.134),'MistGreen')
  oval(b,(0,-.133,.608),.107,'Harbour')
  for s in SIDES:eye(b,(s*.061,-.218,.625),.012)
  with b.at((0,-.242,.587),axes=side_frame(SOUTH)):b.cyl(Z,.033,.079,'Gold',8,.009,b=.002)
  for i in [-1,0,1]:
   b.rod((0,.082,.423),(i*.048,.229,.495),.058,.047+.004*i,'Felt',UP,.008)
  # Rolled dispatch carried at the neck.
  disk(b,(0,-.279,.55),.031,.192,'Letter',X,12)
  disk(b,(0,-.279,.55),.035,.046,'Quilt',X)
  ship(b,'Dispatch',(0,-.279,.55),'Delivery note under the beak')
 for s,n in zip(SIDES,['West','East']):
  x=.341*s
  with b.part(n+'Door',(x,-.395,.556),note='Outward swinging panel.'):
   plate(b,(s*.172,-.395,.565),.326,.601,.037,'Paint',.019)
   for j in range(4):
    box(b,((.059+.076*j)*s,-.415,.566),.073,.022,.568,'Sea'if j%2 else'Tide',.005)
   disk(b,(x,-.395,.548),.035,.566,'Teak2',n=12)
   button(b,(s*.054,-.431,.576),SOUTH,.026)
  with b.part(n+'Wing',(s*.112,-.02,.492),'Roost','Flap only once clear of case.'):
   oval(b,(s*.163,.004,.478),(.091,.128,.046),'Cobalt')
   for i in range(4):
    x1=s*(.216+.019*i)
    b.rod((s*.146,.018-i*.035,.479),(x1,.154-i*.073,.444),.042,.029,'Felt'if i%2 else 'MistGreen',UP,.004)
 return b
register('PigeonLoft',pigeon)
schedule('PigeonLoft',dict(Send=(0,1,'Open the doors before extending the messenger.'),Flap=(-1,1,'Wing beat amplitude.')),[
 ('WestDoor','rotation.y','Send',-1.714,[0,.399]),('EastDoor','rotation.y','Send',1.714,[0,.399]),('Roost','position.z','Send',.564,[.411,1]),
 ('WestWing','rotation.z','Flap',-1.053),('EastWing','rotation.z','Flap',1.053)],
 lambda t:dict(Send=cliptime(t,.019,.343,.702,.97),Flap=sin(3*TAU*(t-.332)/.381)*cliptime(t,.312,.365,.653,.737)),(4.77,-11.56,4.627),.49,6.)
