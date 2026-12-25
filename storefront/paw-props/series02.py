"""Chase and pounce. Toys on rails, pinned wings and hand-turned floats."""
from nature import *
def mouse(l=False):
 b=Kit('MouseRun',l)
 with fix(b,'MouseHouse'):
  footing(b,.771,1.721,.065,paint='Teak2')
  archhouse(b,(0,.467,.057),.604,.713,.448)
  for x in (-.145,.145):
   box(b,(x,0,.071),.095,1.616,.021,'Dull',.005)
  for x in (-.309,.309):
   box(b,(x,-.392,.091),.063,.787,.077,'Paint',.008)
   b.screw((x,-.725,.131),.012,UP)
  ship(b,'Nook',(0,.433,.082),'Parking bay inside the house')
 with b.part('Mouse',(0,.378,.164),note='Run down the rails. Both axles and the mouse share one parent.'):
  oval(b,(0,.384,.209),(.119,.178,.113),'Pebble')
  oval(b,(0,.242,.202),(.103,.109,.092),'Fog')
  oval(b,(0,.14,.184),(.035,.024,.023),'Jam')
  for s in SIDES:
   oval(b,(s*.082,.302,.289),(.051,.019,.052),'Smoke')
   oval(b,(s*.082,.289,.289),(.036,.012,.038),'Petal')
   eye(b,(s*.061,.166,.224),.0135)
   for j in (0,1,2):
    b.rope([(s*.043,.158,.185),(s*.091,.144,.178+j*.009),(s*.131,.149,.165+j*.02)],.0023,'Cream',5,guide=UP)
  b.rope([(0,.524,.207),(.031,.592,.225),(.092,.651,.203),(.129,.701,.177),(.127,.738,.182),(.083,.754,.212)],.009,'Tangerine',7,guide=UP)
  box(b,(0,.374,.154),.185,.28,.041,'Chestnut',.006)
  for j in (-1,1):b.dowel((0,.372+j*.101,.142),.012,.31,'Iron',X,n=10)
  ship(b,'Nose',(0,.118,.184),'Catch the red nose.')
 for j,n in ((-1,'FrontRoll'),(1,'RearRoll')):
  y=.372+j*.101
  with b.part(n,(0,y,.142),'Mouse','Axle centre. Wheels share the rolling distance.'):
   for s in SIDES:
    b.mount((s*.145,y,.142),.015,.059,.035,'Red' if j<0 else'Paint',X,n=14)
    disk(b,(s*.145,y,.142),.027,.045,'Brass',X,12)
    button(b,(s*.166,y,.174),scale(X,s),.009)
 return b
register('MouseRun',mouse)
schedule('MouseRun',dict(Dash=(0,.909,'Wheel travel in metres.')),[
 ('Mouse','position.z','Dash'),('FrontRoll','rotation.x','Dash',1/.0605),('RearRoll','rotation.x','Dash',1/.0605)],lambda t:dict(Dash=.909*cliptime(t,.089,.345,.631,.867)),(6.,-9.5,5.8),.467,3.5)
def crab(l=False):
 b=Kit('CrabScuttle',l)
 with fix(b,'SandTable'):
  footing(b,1.59,.641,.071,paint='Sand')
  box(b,(0,.055,.079),1.404,.053,.024,'Teak',.01)
  for s in SIDES:
   for i in range(4):
    x=s*(.669+.058*(i%2));y=-.14+.086*i
    oval(b,(x,y,.079),(.048,.043,.021+.005*i),'Pebble'if i%2 else 'Balsa',n=10)
   for k in range(2):box(b,(s*.636,.048,.115+k*.017),.048+k*.003,.133-k*.004,.02,'Rim' if k else'Fir',.003)
 with b.part('Crab',(0,.049,.185),note='Sideways along the sand bar.'):
  box(b,(0,.052,.119),.191,.142,.054,'Cork',.008)
  oval(b,(0,.032,.188),(.183,.123,.082),'Terra')
  oval(b,(0,.028,.205),(.182,.121,.087),'Tangerine')
  for s in SIDES:
   for i in range(3):
    y=-.005+.071*i;a=.18+.027*sin(i*pi*.58)
    b.rope([(.092*s,y,.19),(s*a,y+.005,.181),(s*(a+.05),y+.014,.114)],.018,'Flag',7,guide=Y)
   cable(b,(s*.069,-.033,.245),(s*.069,-.055,.31),.012,'Terra')
   oval(b,(s*.069,-.056,.31),.033,'Cream')
   eye(b,(s*.069,-.086,.317),.013)
   b.rope([(s*.137,-.007,.193),(s*.223,-.057,.218),(s*.246,-.109,.26)],.025,'Flag',8,guide=Y)
   oval(b,(s*.246,-.121,.265),(.067,.043,.046),'Red')
   oval(b,(s*.284,-.132,.307),(.025,.031,.063),'Tangerine')
   b.dowel((s*.231,-.155,.272),.014,.043,'Brass',SOUTH,n=9)
 for s,n in ((-1,'WestClaw'),(1,'EastClaw')):
  with b.part(n,(s*.231,-.166,.272),'Crab','Hinged inner nipper.'):
   oval(b,(s*.224,-.171,.311),(.025,.018,.053),'Flag')
   button(b,(s*.231,-.187,.274),SOUTH,.01)
   ship(b,n+'Tip',(s*.224,-.179,.361),'Moving pincer')
 return b
register('CrabScuttle',crab)
schedule('CrabScuttle',dict(Sidle=(-.305,.305,'Track offset in metres.'),Pinch=(0,1,'Close both brass-pinned claws.')),[
 ('Crab','position.x','Sidle'),('WestClaw','rotation.z','Pinch',.295),('EastClaw','rotation.z','Pinch',-.295)],lambda t:dict(Sidle=.305*sin(TAU*t),Pinch=sin(3*TAU*t)**4),(4,-10,5.9),.424,4.)
def butterfly(l=False):
 b=Kit('Flutter',l)
 with fix(b,'SeedPot'):
  pot(b,0,0,0,.184,.254,'Sea')
  sprout(b,(0,0,.198),.27,.21,9)
  b.dowel((0,0,.241),.038,.076,'Rim',n=12)
 with b.part('Stalk',(0,0,.265),note='The butterfly follows this spring joint.'):
  b.rope([(0,0,.252),(.016,.031,.43),(-.047,.018,.562),(-.019,-.017,.74),(.018,0,.856)],.009,'Stem',8,guide=Y)
  leaf(b,(-.038,.017,.565),(-.208,.052,.665),.041)
  leaf(b,(-.022,.025,.518),(.176,.068,.655),.058,'NewLeaf','Cypress',.045)
  oval(b,(.018,0,.874),(.028,.102,.031),'Pitch')
  oval(b,(.018,-.091,.889),.032,'Ink')
  for s in SIDES:
   b.rope([(.018,-.102,.892),(.018+s*.031,-.136,.94),(.018+s*.043,-.146,.962)],.003,'Chestnut',6,guide=Y)
   oval(b,(.018+s*.043,-.146,.962),.008,'Gold',n=8)
  ship(b,'Thorax',(.018,0,.875),'Body between the beating wings')
 for s,n in ((-1,'LeftWing'),(1,'RightWing')):
  x=.018+s*.025
  with b.part(n,(x,0,.877),'Stalk','Wing root along the body.'):
   for i in range(2):
    with b.at((x,(-.033,.049)[i],.877),rot=s*(-.34 if not i else .46)):
     a=(.127 if not i else .098)
     oval(b,(s*a*.84,0,0),(a,.084 if not i else .072,.013),'Ink')
     oval(b,(s*a*.857,0,.004),(a*.861,.067 if not i else .055,.012),'Tangerine' if not i else 'Star')
     for j in range(3):oval(b,(s*a*(1.42-j*.199),.023*(j-1),.013),(.011,.008,.005),'Cream',n=8,low=1)
 return b
register('Flutter',butterfly)
schedule('Flutter',dict(Wave=(-.21,.21,'Stem deflection.'),Beat=(0,1,'Wing stroke.')),[
 ('Stalk','rotation.z','Wave'),('LeftWing','rotation.z','Beat',-1.05),('RightWing','rotation.z','Beat',1.05)],
 lambda t:dict(Wave=.19*sin(TAU*t),Beat=.46*(1-cos(TAU*t*5))),(4.6,-10.,7.5),.224,3.)
def lure(l=False):
 b=Kit('ReedWand',l)
 with fix(b,'DockBase'):
  footing(b,.496,.539,.063,(-.331,0))
  for s in SIDES:
   box(b,(-.331,s*.067,.137),.098,.045,.178,'Fir',.009)
   button(b,(-.331,s*.091,.202),scale(Y,s),.023)
  b.dowel((-.331,0,.202),.013,.185,'Iron',Y,n=10)
 with b.part('Wand',(-.331,0,.202),note='Pivot the cane at the two brass cheeks.'):
  b.mount((-.331,0,.202),.015,.038,.073,'Brass',Y,n=11)
  pts=[(-.331,0,.228),(-.259,0,.495),(-.129,0,.774),(.045,0,.967),(.241,0,1.058),(.452,0,1.061),(.627,0,1.009)]
  b.rope(pts,[.023,.018,.015,.014,.012,.011,.009],'Teak2',9,guide=Y)
  for a,c,d in [(.11,.28,'Chestnut'),(.26,.318,'Brass')]:
   cable(b,lerpv(pts[0],pts[1],a),lerpv(pts[0],pts[1],c),.030 if d=='Brass'else .028,d)
  b.dowel((.627,0,1.009),.019,.042,'Dull',Y,n=12)
 with b.part('Feathers',(.627,0,1.009),'Wand','Let the pendant trail the rising rod.'):
  cable(b,(.627,0,1.),(.627,0,.646),.005,'Manila')
  bead(b,(.627,0,.652),.044,'Marker')
  disk(b,(.627,0,.601),.026,.054,'Brass')
  for i,c in enumerate(['Sage','Tangerine','Cream','Water','Flag']):
   a=TAU*i/5
   leaf(b,(.627,0,.582),(.627+.11*cos(a),.089*sin(a),.363+.034*sin(2*a)),.033,c,'Cream',.011,.006,axis=Y)
  ship(b,'Plume',(.627,0,.447),'Feather bundle centre')
 return b
register('ReedWand',lure)
schedule('ReedWand',dict(Bend=(0,1,'Dip the cane.'),Lag=(-.24,.24,'Follow-through of the pendant.')),[
 ('Wand','rotation.z','Bend',-.287),('Feathers','rotation.z','Lag')],lambda t:dict(Bend=.5-.5*cos(2*TAU*t),Lag=.236*sin(2*TAU*t-.74)),(3.86,-10,4.),.073,4.)
def orbit(l=False):
 b=Kit('OrbitTrack',l)
 with fix(b,'Race'):
  b.dowel((0,0,.028),.451,.056,'Walnut',UP,.008,n=24 if l else 40)
  b.dowel((0,0,.068),.438,.035,'Teak2',UP,.006,n=24 if l else 40)
  for r in (.193,.398):
   b.mount((0,0,.122),r,r+.031,.091,'Sea',UP,n=24 if l else 40)
   b.mount((0,0,.165),r+.004,r+.027,.013,'Brass',UP,n=24 if l else 40)
  b.dowel((0,0,.113),.189,.064,'Paint',n=18)
  b.mark((0,0,.146),UP,.111)
  for i in range(5):
   a=TAU*i/5
   with b.at(rot=a):
    b.rod((.207,0,.256),(.419,0,.256),.048,.027,'Teak',ref=UP,bevel=.004)
    for x in (.212,.414):
     box(b,(x,0,.206),.021,.042,.102,'Teak',.003)
     b.screw((x,0,.269),.009,UP)
 b.add('Orbit',(0,0,.1621),note='Race axis. Rotate about local Y.')
 with b.part('Marble',(.304,0,.1621),'Orbit','The marble rolls through four full turns in one lap.'):
  bead(b,(.304,0,.1621),.076,'Red','Cream')
  ship(b,'GrabSpot',(.304,0,.1621),'Moving ball')
 return b
register('OrbitTrack',orbit)
schedule('OrbitTrack',dict(Phase=(0,1,'One complete circuit.')),[
 ('Orbit','rotation.y','Phase',TAU),('Marble','rotation.x','Phase',-TAU*4)],lambda t:dict(Phase=t),(5.4,-8.6,8.41),.644,3.5)
def penguin(l=False):
 b=Kit('PenguinFloat',l)
 with fix(b,'FloatStand'):
  footing(b,.641,.607,.067)
  for s in SIDES:
   box(b,(0,s*.225,.17),.081,.076,.228,'Teak',.008)
   b.dowel((0,s*.225,.272),.056,.093,'Sea',Y,.005)
   button(b,(0,s*.277,.272),scale(Y,s),.044)
  b.dowel((0,0,.272),.017,.541,'Iron',Y,n=12)
 with b.part('Penguin',(0,0,.272),note='Tips about the installed pin. The heavy lower half rights the toy.'):
  b.turned([(.103,.044),(.134,.094),(.197,.145),(.265,.164),(.298,.157),(.369,.127),(.481,.109),(.526,.034)],
    ['Oxide','Brass','Dull','Flag','Ink','Deep','Ink'],b.n,smooth=True)
  oval(b,(0,-.087,.385),(.098,.055,.128),'Porcelain')
  oval(b,(0,0,.515),.114,'Ink')
  for s in SIDES:
   oval(b,(s*.042,-.082,.512),(.052,.038,.062),'White')
   eye(b,(s*.043,-.119,.523),.011)
   disk(b,(s*.119,0,.438),.021,.037,'Brass',X,12)
  b.bar((0,-.099,.48),(0,-.164,.48),.029,'Tangerine',9,.006)
  b.dowel((0,0,.417),.127,.041,'Flag',UP,.006)
  b.dowel((0,0,.417),.129,.009,'Canvas')
  ship(b,'Beak',(0,-.164,.48),'Bop the beak to tip the toy.')
 for s,n in ((-1,'FinA'),(1,'FinB')):
  with b.part(n,(s*.119,0,.438),'Penguin','Flipper swings on the shoulder.'):
   with b.at((s*.124,0,.435),axes=side_frame(unit((s*.56,-.12,-1)))):
    oval(b,(0,0,.076),(.044,.023,.098),'Tide')
 return b
register('PenguinFloat',penguin)
schedule('PenguinFloat',dict(Tip=(-.55,.55,'Body tilt about the horizontal pin.'),Wave=(0,1,'Raise both flippers.')),[
 ('Penguin','rotation.z','Tip'),('FinA','rotation.z','Wave',-.56),('FinB','rotation.z','Wave',.56)],
 lambda t:dict(Tip=.548*sin(3*TAU*t)*(1-t)**1.23,Wave=.85*sin(TAU*2*t)**2*(1-t)),(5.4,-10.,4.52),.114,3.5)
def bird(l=False):
 b=Kit('HideBird',l)
 with fix(b,'HollowLog'):
  disk(b,(0,0,.034),.331,.068,'Rim',n=18)
  b.mount((0,0,.251),.187,.269,.393,'Chestnut',n=14)
  b.mount((0,0,.45),.181,.283,.043,'Teak2',n=14)
  b.mount((0,0,.443),.274,.289,.014,'Cork',n=14)
  for j in range(14):
   a=j*TAU/14
   with b.at(rot=a):box(b,(0,-.269,.249+.012*sin(2*a)),.094,.024,.344+.014*cos(3*a),OAK[j%4],.008)
  b.dowel((0,0,.089),.111,.058,'Fir',UP,.007)
  for s in SIDES:leaf(b,(.192*s,-.208,.174),(.297*s,-.202,.386),.061,'Cypress','NewLeaf',.02,.012,axis=SOUTH)
 with b.part('LiftRod',(0,0,.104),note='Telescoping steel under the spring perch.'):
  b.dowel((0,0,.125),.027,.042,'Blue',n=12)
 with b.part('Plunger',(0,0,.193),note='Lift from inside the hollow log.'):
  disk(b,(0,0,.182),.102,.047,'Rim')
  disk(b,(0,0,.15),.043,.045,'Dull')
  ship(b,'BirdFoot',(0,0,.209),'Rocking perch')
 with b.part('Finch',(0,-.004,.206),'Plunger','Bow towards the player while fully raised.'):
  finch(b,(0,-.009,.275),.79)
  for s in SIDES:oval(b,(s*.034,-.026,.211),(.022,.042,.015),'Gold',low=1)
  ship(b,'Bill',(0,-.14,.337),'Tap the wooden bill.')
 return b
register('HideBird',bird)
schedule('HideBird',dict(Up=(0,1,'Slide clear of the bark.'),Peck=(0,1,'Pivot around the feet.')),[
 ('Plunger','position.y','Up',.339),('LiftRod','scale.y','Up',.339/.042),('Finch','rotation.x','Peck',.41)],
 lambda t:dict(Up=cliptime(t,.055,.36,.71,.943),Peck=cliptime(t,.374,.429,.44,.5)+cliptime(t,.522,.589,.602,.674)),(4.72,-10.,5.91),.466,4.)
def sardine(l=False):
 b=Kit('FlopFish',l)
 with fix(b,'Sardine'):
  squircle(b,(0,0,.019),1.067,.523,.038,'GreenCord',.092,.008)
  squircle(b,(0,0,.041),1.026,.49,.024,'Canvas',.081,.006)
  oval(b,(-.161,0,.155),(.271,.128,.105),'ReefBlue')
  oval(b,(-.176,-.022,.122),(.239,.121,.071),'Cream')
  oval(b,(-.323,-.007,.164),(.135,.106,.096),'Sea')
  for s in SIDES:
   eye(b,(-.366,.096*s-.007,.18),.02,scale(Y,s))
   convex(b,(-.181,.105*s,.171),[(-.067,0),(.058,.058),(.031,-.021)],.04,'Tangerine')
  convex(b,(-.129,0,.238),[(-.098,-.032),(-.041,.041),(.059,.071),(.034,-.021)],.043,'Tide')
  b.dowel((.035,0,.159),.02,.216,'Gold',Y,n=10)
  for x in (-.237,-.168,-.099):
   for q in SIDES:oval(b,(x,.119*q,.165),(.013,.012,.019),'Tape',low=1)
 with b.part('Haunch',(.035,0,.159),note='Rounded cloth body flexes upward.'):
  oval(b,(.133,0,.159),(.142,.089,.066),'ReefBlue')
  disk(b,(.229,0,.165),.015,.115,'Brass',Y,10)
 with b.part('Fluke',(.229,0,.165),'Haunch','Fish tail trails the larger bend.'):
  for s in SIDES:
   with b.at((.233,.004*s,.165),axes=side_frame((1,.48*s,.02))):
    oval(b,(0,0,.108),(.052,.028,.14),'Flag'if s<0 else'Tangerine')
  ship(b,'TailTip',(.443,.108,.169),'Tip of the soft tail')
 return b
register('FlopFish',sardine)
schedule('FlopFish',dict(Flex=(0,1,'Lift the rear section.'),Flick=(-.16,.68,'Follow through at the tail.')),[
 ('Haunch','rotation.z','Flex',.45),('Fluke','rotation.z','Flick')],
 lambda t:dict(Flex=sin(3*pi*t)**4,Flick=.59*sin(3*pi*t-.61)**4-.119),(4.6,-9.,7.18),.227,3.)
def bell(l=False):
 b=Kit('BellPull',l)
 with fix(b,'Belfry'):
  footing(b,.707,.624,.054,paint='Chestnut',wood='Paint')
  for s in SIDES:
   box(b,(0,s*.231,.391),.085,.064,.69,'Sea',.007)
   box(b,(0,s*.231,.107),.113,.086,.111,'Teak2',.008)
   button(b,(0,.267*s,.616),scale(Y,s),.026)
   b.rod((-.244,.231*s,.056),(0,.231*s,.218),.041,.051,'Teak',ref=Y,bevel=.004)
  # Crossarms carry the headstock over the front edge, away from the pillars.
  box(b,(.114,0,.752),.326,.54,.06,'Teak',.008)
  b.dowel((.196,0,.606),.012,.464,'Iron',Y,n=12)
  for s in SIDES:
   box(b,(.196,.216*s,.658),.042,.043,.161,'Brass',.005)
   button(b,(.196,.239*s,.606),scale(Y,s),.015)
 with b.part('Bell',(.196,0,.606),note='Pull the tied hoop on the long arm.'):
  box(b,(.266,0,.606),.288,.068,.037,'Paint',.007)
  b.dowel((.196,0,.554),.032,.081,'Oxide',UP,.004)
  b.turned([(.337,.148),(.359,.148),(.387,.111),(.486,.086),(.532,.058),(.537,.016),(.511,.014),(.492,.056),(.406,.08),(.353,.115),(.339,.128)],['Brass','Gold','Brass','Gold','Matte','Dull','Oxide','Oxide','Dull','Oxide','Brass'],22 if not l else 12,(.196,0),seal=False)
  cable(b,(.394,0,.6),(.394,0,.267),.009,'Manila')
  b.ring((.394,0,.217),.051,.011,'Flag',axis=Y)
  ship(b,'Ring',(.394,0,.165),'Tug the red hoop.')
 with b.part('Clapper',(.196,0,.506),'Bell','The clapper trails the outer bell.'):
  cable(b,(.196,0,.522),(.196,0,.331),.009,'Iron')
  oval(b,(.196,0,.323),.031,'Dull')
 return b
register('BellPull',bell)
schedule('BellPull',dict(Pull=(-.42,.31,'Bell angle in radians.'),Strike=(-.572,.572,'Clapper angle relative to the bell.')),[
 ('Bell','rotation.z','Pull'),('Clapper','rotation.z','Strike')],lambda t:dict(Pull=-.42*sin(3*TAU*t)*(1-t)**1.25,Strike=.572*sin(4*TAU*t)*(1-smooth((t-.22)/.78))),(6.1,-10.,4.54),.13,3.)
def dragon(l=False):
 b=Kit('WindSock',l)
 with fix(b,'VanePost'):
  disk(b,(0,0,.037),.231,.074,'Paint',n=16)
  disk(b,(0,0,.093),.139,.057,'Teak')
  stake(b,(0,0,.109),.564,.039,'Teak2')
  for z in (.127,.592,.655):disk(b,(0,0,z),.048,.021,'Brass')
  disk(b,(0,0,.703),.019,.092,'Iron')
 with b.part('Dragonfly',(0,0,.704),note='Weather vane turns around the vertical pin.'):
  b.mount((0,0,.704),.021,.034,.058,'Brass',n=12)
  oval(b,(0,-.032,.751),(.061,.121,.052),'Sea')
  b.bar((0,.034,.754),(0,.403,.779),.04,'Rim',10,.014)
  for j in range(4):disk(b,(0,.136+j*.068,.762+.004*j),.037-j*.0042,.026,'Gold'if j%2 else'Flag',Y,10)
  oval(b,(0,-.153,.75),(.08,.062,.059),'Fir')
  for s in SIDES:oval(b,(s*.05,-.188,.768),.031,'Star');eye(b,(s*.051,-.215,.77),.011)
  ship(b,'TailSpot',(0,.402,.778),'Bright end of the vane')
 for s in SIDES:
  for i in range(2):
   x=s*.041;y=-.081+i*.108
   n=('L'if s<0 else'R')+('Aft' if i else'Fore')
   with b.part(n,(x,y,.766),'Dragonfly','Paired flapping wing.'):
    leaf(b,(x,y,.766),(s*(.445-i*.066),y+(-.152 if not i else .154),.793),.082,'Mist' if i else'FoamBlue','Rim',.017,.012,th=.006)
    b.dowel((x,y,.767),.017,.036,'Brass',Y,n=8)
 return b
register('WindSock',dragon)
schedule('WindSock',dict(Yaw=(-1.28,1.28,'Vane heading.'),Front=(-.22,.56,'Forward pair.'),Rear=(-.22,.56,'Rear pair.')),
 [('Dragonfly','rotation.y','Yaw')]+[(s+n,'rotation.z',key,f)for s,f in [('L',-1),('R',1)]for n,key in [('Fore','Front'),('Aft','Rear')]],
 lambda t:dict(Yaw=1.195*sin(TAU*t),Front=.17+.38*sin(TAU*6*t),Rear=.17+.38*sin(TAU*6*t-.92)),(6.,-8.,7.23),.489,4.)
