"""Grooming tools. The moving surfaces are visible from a cat's height."""
from series05 import *
def brush(b,a,c,r,L,mat,n=7):
 with b.at(c,axes=side_frame(a)):
  b.cyl((0,0,L*.5),r,L,mat,n,r*.62,b=r*.24 if not b.lite else 0,smooth=True)
def comb_arch(l=False):
 b=Kit('BrushArch',l)
 with fix(b,'Arch'):
  footing(b,1.386,.71,.066,paint='Cork',wood='Teak')
  with b.at((0,0,.647),axes=side_frame(SOUTH)):
   curved(b,Z,.465,.563,-.091,.091,0,pi,'Paint',32)
   curved(b,Z,.514,.531,-.095,.095,.096,pi-.096,'Pillow',32)
  for q in SIDES:
   x=q*.488
   disk(b,(x,0,.374),.034,.642,'Brass')
   for h in [.098,.639]:
    disk(b,(x,0,h),.113,.071,'Teak2')
    disk(b,(x,0,h+.012),.118,.022,'Tide',n=14)
   box(b,(q*.621,.192,.365),.062,.062,.568,'Teak',.006)
   for j in (.104,.632):box(b,(q*.565,.125,j),.176,.201,.049,'Teak2',.004)
  b.mark((0,-.092,1.163),SOUTH,.042)
  ship(b,'Passage',(0,0,.066),'Centre of the runway')
 for q,name in zip(SIDES,('LeftBrush','RightBrush')):
  x=.488*q
  with b.part(name,(x,0,.376),note='Rotating brush turns against the passing cat.'):
   disk(b,(x,0,.371),.074,.448,'RedShade',n=16)
   for j in range(6):
    z=.186+j*.074
    for i in range(6 if l else 11):
     a=i*TAU/(6 if l else 11)+.262*j
     brush(b,(cos(a),sin(a),.06*sin(j*1.86)),(x+.062*cos(a),.062*sin(a),z),.024,.102,'Oat'if j!=4 else 'Pillow',6)
   for h in [.153,.586]:disk(b,(x,0,h),.094,.024,'Brass',n=12)
 return b
register('BrushArch',comb_arch)
schedule('BrushArch',dict(Pass=(0,1,'Brush drive in both directions.')),[
 ('LeftBrush','rotation.y','Pass',TAU),('RightBrush','rotation.y','Pass',-TAU)],lambda t:dict(Pass=cliptime(t)),(5.77,-10.42,4.36),.319,4.)
def cheek(l=False):
 b=Kit('FaceComb',l)
 with fix(b,'Corner'):
  footing(b,.907,.677,.059,paint='Teak2')
  planks(b,(0,.241,.519),.782,.08,.933,5,True)
  for i in range(3):box(b,(-.36,.161-.172*i,.517),.081,.167,.941,'Tide'if i==1 else 'Sea',.008)
  box(b,(0,.246,1.008),.867,.131,.069,'Tide',.008)
  box(b,(-.363,-.034,1.01),.115,.477,.058,'Teak2',.006)
  for s in SIDES:
   x=.044+s*.232
   box(b,(x,.108,.464),.04,.219,.078,'Paint',.006)
   disk(b,(x,.01,.458),.056,.048,'Teak2',X)
   button(b,(x+.029*s,.01,.458),scale(X,s),.021)
  disk(b,(.044,.01,.458),.019,.517,'Brass',X)
  plate(b,(.033,.191,.778),.287,.137,.038,'Paint')
  fish(b,(.033,.17,.778),.218,'Brass','Petal')
  box(b,(.044,.152,.649),.116,.104,.047,'Brass',.006)
 with b.part('Comb',(.044,.01,.458),note='Drop the curved comb to raise the return arm.'):
  disk(b,(.044,.01,.458),.044,.395,'Rim',X)
  for s in SIDES:
   u=.044+.151*s
   b.rod((u,.021,.46),(u,-.18,.51),.039,.032,'Teak2',X,.004)
  with b.at((.044,-.167,.689),axes=side_frame(SOUTH)):
   curved(b,Z,.206,.251,-.057,.057,-pi*.803,-pi*.197,'Tide',28)
  for i in range(9 if l else 13):
   a=lerp(-pi*.776,-pi*.224,i/(8 if l else 12))
   for y in [-.197,-.14]:
    brush(b,(-cos(a),0,-sin(a)),(.044+.212*cos(a),y,.689+.212*sin(a)),.013,.056,'Cream'if i%3 else 'Oat')
  b.rod((.044,.008,.458),(.044,.155,.465),.039,.063,'Teak',X,.004)
  disk(b,(.044,.152,.469),.027,.084,'Brass',X)
  ship(b,'Chin',(.044,-.167,.535),'Lowest row of teeth')
 with b.part('Return',(.044,.15,.639),note='Return cushion compresses when the aft lever rises.'):
  b.wind((.044,.15,.562),.037,.151,.026,'Brass','Oxide',10)
 return b
register('FaceComb',cheek)
schedule('FaceComb',dict(Rub=(0,1,'Press with the chin and release.')),[
 ('Comb','rotation.x','Rub',.465),('Return','scale.y','Rub',-.46)],
 lambda t:dict(Rub=sin(2*pi*t)**2), (6.46,-9.32,5.93),.13,3.5)
def roller(l=False):
 b=Kit('LintRoller',l)
 x=-.439
 with fix(b,'Rug'):
  squircle(b,(0,0,.017),1.502,.95,.034,'Harbour',.146)
  squircle(b,(0,0,.04),1.426,.865,.035,'Oat',.118)
  for i in range(5):
   box(b,((i-2)*.121,-.362,.057),.048,.014,.004,'Teak2',.002)
  for s in SIDES:
   for i in range(10):
    u=(i-4.5)*.12
    b.rope([(u,.412*s,.026),(u+.009,.467*s,.017),(u-.013,.526*s,.0115)],.01,'Pillow'if i%3 else 'Quilt',6)
   b.mark((s*.619,0,.059),UP,.059)
  ship(b,'CleaningPass',(0,0,.058),'Centre of lint strip')
 with b.part('Grip',(x,0,.183),note='Draw the handle across the grooming mat.'):
  disk(b,(x,0,.183),.021,.753,'Brass',Y)
  for s in SIDES:
   b.rod((x,s*.348,.183),(x-.208,s*.31,.494),.034,.046,'Tide',Y,.006)
   button(b,(x,s*.379,.183),scale(Y,s),.024)
  disk(b,(x-.208,0,.494),.041,.659,'Teak',Y)
  with b.at((x-.208,0,.494),axes=side_frame(Y)):
   b.wind(Z,.049,.362,.029,'Vermilion','Quilt')
  ship(b,'Hold',(x-.208,0,.494),'Centre of grip')
 with b.part('Roll',(x,0,.183),'Grip','Lint sleeve at effective radius 0.126 m.'):
  disk(b,(x,0,.183),.126,.497,'Pillow',Y,n=24 if not l else 16)
  for s in SIDES:
   disk(b,(x,.267*s,.183),.113,.045,'Sea',Y,n=16)
   disk(b,(x,.294*s,.183),.043,.038,'Brass',Y,n=12)
   button(b,(x+.07,.291*s,.183),scale(Y,s),.017,'Red')
  for j in range(4):
   a=j*pi/2
   with b.at((x,0,.183),axes=side_frame(Y)):
    with b.at(rot=a):box(b,(.124,0,0),.0045,.016,.456,'Oat',.001)
 return b
register('LintRoller',roller)
schedule('LintRoller',dict(RollOut=(0,.878,'Move the handle in metres.')),[
 ('Grip','position.x','RollOut'),('Roll','rotation.z','RollOut',-1/.126)],lambda t:dict(RollOut=.878*cliptime(t)),(5.81,-10.,6.1),.294,3.5)
def bath(l=False):
 b=Kit('WashTub',l)
 with fix(b,'Bath'):
  footing(b,1.354,1.004,.105,paint='Cream',wood='Rim',r=.087)
  for i in SIDES:
   box(b,(i*.59,0,.411),.09,.933,.654,'Sea',.028)
   box(b,(i*.442,-.418,.409),.302,.081,.657,'Sea',.013)
   squircle(b,(i*.59,0,.733),.11,.971,.058,'Teak2',.034)
   box(b,(i*.44,-.422,.739),.311,.106,.052,'Teak',.013)
   box(b,(i*.301,-.465,.481),.044,.06,.565,'Brass',.006)
   disk(b,(i*.341,-.487,.224),.051,.076,'Gold',X)
   button(b,(i*.383,-.487,.224),scale(X,i),.028,'Rim','Gold')
  box(b,(0,.426,.409),1.136,.091,.635,'Sea',.013)
  squircle(b,(0,.423,.741),1.167,.128,.057,'Teak2')
  box(b,(0,-.421,.155),.661,.076,.135,'Sea',.01)
  disk(b,(0,-.487,.224),.019,.752,'Iron',X,12)
  b.rope([(-.389,.419,.739),(-.389,.419,1.013),(-.389,.389,1.102),(-.389,.316,1.132),(-.389,.162,1.132),(-.389,.094,1.06)],.034,'Brass',10,guide=X)
  disk(b,(-.389,.094,1.047),.093,.052,'Paint')
  disk(b,(-.389,.094,1.017),.077,.017,'Cream')
  for j in SIDES:
   disk(b,(-.389+j*.126,.408,.798),.022,.092,'Teak',n=12)
   disk(b,(-.389+j*.126,.408,.843),.047,.038,'Quilt'if j<0 else 'Tide',n=10)
  for j in range(2):
   x=.234+.151*j
   disk(b,(x,.409,.874),.059,.219,'Pillow'if not j else 'SeaGlass',n=12)
   disk(b,(x,.409,.988),.027,.055,'Teak',n=12)
   box(b,(x,.387,1.023),.03,.101,.031,'Flag',.006)
  ship(b,'Threshold',(0,-.435,.224),'Lower sill of the bath')
 with b.part('Step',(0,-.487,.224),note='Lower after draining. Ribbed inner face becomes a step.'):
  plate(b,(0,-.487,.48),.545,.536,.064,'Teak2',.043)
  disk(b,(0,-.487,.224),.041,.563,'Tide',X)
  for i in range(5):
   box(b,(0,-.452,.289+i*.096),.462,.022,.031,'Cream',.006)
  fish(b,(0,-.52,.475),.333,'Rim','Quilt')
  shoe_y=-.487+(.029-.224-.492*cos(1.901))/sin(1.901)
  for s in SIDES:disk(b,(s*.205,shoe_y,.716),.028,.078,'Rubber',X,n=14)
  ship(b,'StepTop',(0,-.45,.495),'Upper face of deployed step')
 with b.part('Water',(0,0,.131),note='Drain the tank below the entrance before lowering the door.'):
  squircle(b,(0,0,.127),1.109,.779,.038,'Lake',.025)
  for i in range(7):
   a=i*2.4;r=.021+.026*cos(a)**2
   oval(b,(-.308+.09*cos(a),.14+.145*sin(2*a),.144),(r,r,r*.647),'FoamBlue',n=10)
  ship(b,'Float',(0,0,.146),'Waterline at tank centre')
 return b
register('WashTub',bath)
schedule('WashTub',dict(Bathe=(0,1,'Fill only behind closed door. Drain before reclining the gate.')),[
 ('Step','rotation.x','Bathe',1.901,[.565,1]),('Water','position.y','Bathe',.347,[.528,0])],lambda t:dict(Bathe=cliptime(t,.025,.47,.615,.986)),(5.45,-10.12,6.),.492,5.5)
def dryer(l=False):
 b=Kit('DryHood',l)
 with fix(b,'Cabin'):
  footing(b,1.36,1.049,.111,wood='Teak2',paint='Teak')
  for s in SIDES:
   box(b,(s*.584,0,.704),.07,.934,1.21,'Tide',.011)
   box(b,(s*.588,-.454,.662),.086,.097,1.111,'Sea',.006)
   for z in (.201,.914,1.195):button(b,(s*.588,-.504,z),SOUTH,.018)
  box(b,(0,.422,.702),1.165,.079,1.207,'Paint',.007)
  squircle(b,(0,0,1.311),1.356,1.04,.084,'Teak2',.048)
  squircle(b,(0,0,1.363),1.299,.978,.036,'Teak',.036)
  padded(b,(0,-.032,.168),1.073,.774,.143,'Fern','Pillow',.39)
  disk(b,(0,.365,.641),.349,.113,'Ink',Y,n=24)
  b.mount((0,.245,.641),.297,.35,.207,'Brass',Y,n=24)
  disk(b,(0,.226,.641),.017,.212,'Brass',Y)
  disk(b,(0,.133,.641),.071,.04,'Teak2',Y)
  button(b,(0,.111,.641),SOUTH,.032)
  for j in range(8):
   a=j*pi/4
   cable(b,(.047*cos(a),.136,.641+.047*sin(a)),(.322*cos(a),.136,.641+.322*sin(a)),.008,'Blue',7)
  for r in (.14,.228):b.ring((0,.133,.641),r,.006,'Blue',22,5,SOUTH)
  for h in [.919,1.274]:box(b,(0,-.39,h),1.169,.093,.047,'Teak',.004)
  box(b,(.386,-.399,1.093),.334,.076,.322,'Cream',.007)
  for i,x in enumerate([.315,.452]):
   disk(b,(x,-.451,1.112),.052,.058,'Quilt'if i else 'Teak2',Y,14)
   box(b,(x,-.479,1.128),.012,.009,.049,'Pillow',.002)
  for i in range(4):
   disk(b,(-.161,-.392,.986+.074*i),.01,.842,'Brass',X)
  ship(b,'Mat',(0,-.062,.221),'Centre of drying pad')
 with b.part('Fan',(0,.231,.641),note='Impeller turns behind the fixed wire guard.'):
  disk(b,(0,.23,.641),.084,.095,'Tide',Y)
  for j in range(6):
   with b.at((0,.231,.641),axes=side_frame(SOUTH)):
    with b.at(rot=j*TAU/6):
     convex(b,Z,[(.046,.017),(.111,.083),(.233,.109),(.272,.081),(.261,.001),(.207,-.046),(.11,-.031),(.048,-.011)],.033,'SeaGlass'if j else 'Peach',UP)
 for i in range(4):
  h=.986+.074*i
  with b.part('Vent'+str(i+1),(-.161,-.392,h),note='Adjust the louvres as a bank.'):
   with b.at((-.161,-.392,h),tilt=1.245):
    box(b,Z,.718,.072,.017,'Oat'if i%2 else 'Pillow',.003)
 return b
register('DryHood',dryer)
schedule('DryHood',dict(Run=(0,1,'Fan rotation.'),Vent=(0,1,'Aim the air vanes.')),
 [('Fan','rotation.z','Run',-4*TAU)]+[('Vent'+str(i+1),'rotation.x','Vent',-1.561)for i in range(4)],
 lambda t:dict(Run=smooth(t),Vent=cliptime(t,.01,.296,.756,.966)),(4.11,-11.78,3.03),.33,4.5)
def washer(l=False):
 b=Kit('PawWasher',l)
 with fix(b,'RinseCup'):
  disk(b,(0,0,.039),.217,.078,'Tide',n=20)
  b.turned([(.054,.198),(.117,.213),(.337,.242),(.37,.26),(.409,.26),(.428,.247),(.428,.225),(.386,.21),(.251,.197),(.076,.174)],['Cream','Cream','Tide','Sea','Sea','Pillow','Sea','Sea','Cream','Cream'],20,seal=False)
  for h,r in [(.081,.206),(.287,.237)]:b.mount((0,0,h),r-.006,r+.012,.025,'Teak2',n=20)
  disk(b,(0,0,.137),.194,.054,'Lake',n=20)
  b.mark((0,-.23,.211),SOUTH,.059)
  b.rope([(.238,0,.313),(.317,0,.346),(.38,0,.275),(.358,0,.164),(.281,0,.119),(.213,0,.141)],.028,'Teak',9,guide=Y)
  ship(b,'Paw',(0,0,.416),'Vertical rinse opening')
 with b.part('BrushRing',(0,0,.333),note='Reverse this bank of flexible fins between rinses.'):
  b.mount((0,0,.325),.174,.198,.165,'SeaGlass',n=20)
  b.mount((0,0,.414),.179,.223,.039,'Brass',n=20)
  for j in range(12):
   a=TAU*j/12
   with b.at(rot=a):
    for i in range(3):
     brush(b,(.951,.153,.266),(-.186,0,.274+i*.053),.019,.109,'MistGreen'if i%2 else 'Cream',7)
    if j%3==0:button(b,(-.202,0,.435),UP,.013,'Flag'if not j else 'Rim')
 return b
register('PawWasher',washer)
one('PawWasher','Scrub','BrushRing','rotation.y',1.34,'Work the brush forwards and backwards.',curve=lambda t:sin(TAU*2*t),minimum=-1.,eye=(5.63,-8.97,9.9),span=3.)
def lift_table(l=False):
 b=Kit('GroomTable',l)
 h=.155;angle=.303;L=.828;dx=L*cos(angle);dz=L*sin(angle);x=-dx*.5;u=dx*.5
 with fix(b,'Plinth'):
  footing(b,1.186,.891,.084,paint='Rim')
  for s in SIDES:
   box(b,(0,s*.276,.091),.997,.153,.046,'Brass',.004)
   box(b,(x,s*.276,.153),.109,.143,.094,'Teak',.007)
  disk(b,(x,0,h),.019,.746,'Blue',Y)
  ship(b,'FixedPost',(x,0,h),'Lower permanent pin')
 with b.part('Rising',(x,0,h),note='Outboard pair of arms on the fixed lower pin.'):
  for s in SIDES:
   y=s*.31
   b.rod((x,y,h),(u,y,h+dz),.067,.044,'Paint',Y,.007)
   for x0,z in [(x,h),(u,h+dz)]:disk(b,(x0,y,z),.037,.048,'Paint',Y)
   button(b,(x,y+s*.032,h),scale(Y,s),.027)
  disk(b,(0,0,h+dz*.5),.02,.728,'Gold',Y)
  for s in SIDES:button(b,(0,s*.37,h+dz*.5),scale(Y,s),.037,'Brass','Pillow')
  disk(b,(u,0,h+dz),.021,.712,'Teak',Y)
  ship(b,'UpperPin',(u,0,h+dz),'Upper sliding pin')
 with b.part('Crossing',(0,0,h+dz*.5),'Rising','Opposite pair turns at twice the local angle.'):
  for s in SIDES:
   y=s*.248
   b.rod((u,y,h),(x,y,h+dz),.066,.044,'Teak2',Y,.006)
   for x0,z in [(u,h),(x,h+dz)]:disk(b,(x0,y,z),.04,.047,'Teak2',Y)
  for x0,z in [(u,h),(x,h+dz)]:disk(b,(x0,0,z),.023,.728,'Blue',Y)
  ship(b,'SlidingPost',(u,0,h),'Lower sliding pin')
 with b.part('Shoe',(u,0,h),'Crossing','Lower shoe stays parallel to the slide.'):
  for s in SIDES:
   box(b,(u,s*.299,h),.104,.04,.084,'Brass',.007)
   button(b,(u,s*.37,h),scale(Y,s),.029)
 z=h+dz
 with b.part('Table',(x,0,z),'Crossing','The deck stays level as the linkage opens.'):
  for s in SIDES:
   box(b,(x,s*.304,z+.009),.102,.051,.101,'Brass',.007)
   box(b,(0,s*.287,z+.052),1.0,.129,.038,'Teak',.004)
   button(b,(x,s*.369,z),scale(Y,s),.025)
  squircle(b,(0,0,z+.098),1.227,.905,.063,'Teak2',.069,.007)
  squircle(b,(0,0,z+.155),1.176,.859,.06,'Harbour',.066)
  for i in range(6):
   dab(b,(-.416+i*.037,-.378,z+.185),UP,0,.028 if i%2==0 else .013,.006,.002,'Pillow')
  b.mark((.47,-.349,z+.186),UP,.052)
  ship(b,'Top',(0,0,z+.185),'Flat upper grooming surface')
 return b
register('GroomTable',lift_table)
schedule('GroomTable',dict(Raise=(0,1,'Open the scissor linkage. The platform stays level.')),[
 ('Rising','rotation.z','Raise',.811),('Crossing','rotation.z','Raise',-1.622),('Table','rotation.z','Raise',.811),('Shoe','rotation.z','Raise',.811)],
 lambda t:dict(Raise=cliptime(t)),(5.82,-10.32,3.99),.42,5.)
def tools_case(l=False):
 b=Kit('KitCase',l)
 with fix(b,'Case'):
  chamber(b,0,0,0,1.061,.571,.286,'Paint',.036)
  plate(b,(0,-.284,.134),.249,.11,.02,'Teak2')
  fish(b,(0,-.296,.134),.186,'Cream','Brass')
  for s in SIDES:
   for q in SIDES:
    for i in SIDES:
     x=s*.365+i*.105
     disk(b,(x,.291*q,.169),.017,.094,'Iron',Y,10)
     button(b,(x,q*.34,.169),scale(Y,q),.029)
   box(b,(0,s*.226,.426),.028,.044,.809,'Teak',.005)
   disk(b,(0,s*.226,.838),.034,.049,'Brass',Y)
  cable(b,(0,-.246,.838),(0,.246,.838),.029,'Walnut',10)
  for i in range(3):
   x=(i-1)*.311
   with b.at((x,0,.128),axes=side_frame(Y)):
    disk(b,Z,.103,.354,'Pillow'if i!=1 else 'Terra',UP,14)
    disk(b,Z,.108,.09,'Fawn',UP,14)
 for s,n in zip(SIDES,('Soap','Brushes')):
  x=s*.365;u=s*.224
  for i,post in zip(SIDES,('FrontLink','BackLink')):
   with b.part(n+post,(x+i*.105,0,.169),note='Paired equal-length tool caddy arms.'):
    for q in SIDES:
     y=.312*q
     b.rod((x+i*.105,y,.169),(u+i*.105,y,.522),.042,.024,'Teak2',Y,.004)
     disk(b,(u+i*.105,y,.522),.023,.093,'Brass',Y,12)
     button(b,(u+i*.105,q*.362,.522),scale(Y,q),.025)
  with b.part(n,(u-.105,0,.522),n+'FrontLink','Tray counter-rotates on the parallel linkage.'):
   chamber(b,u,0,.421,.405,.566,.167,'Teak',.027)
   if s<0:
    for i in range(2):
     x0=u+(i-.5)*.159
     disk(b,(x0,.127,.551),.065,.22,'Pillow'if i else'MistGreen',n=12)
     disk(b,(x0,.127,.667),.041,.055,'Brass',n=10)
    padded(b,(u,-.115,.51),.304,.192,.156,'Apricot','Oat',.501,False)
   else:
    for i in range(2):
     x0=u+(i-.5)*.151
     disk(b,(x0,-.026,.496),.034,.433,'Teak2',Y)
     oval(b,(x0,.083,.503),(.069,.143,.061),'Quilt'if not i else 'Teak')
     for j in range(5):
      box(b,(x0,.02+j*.036,.565),.099,.022,.085,'Cream',.005)
   ship(b,n+'Tray',(u,0,.444),'Base of the swing-out tray')
 return b
register('KitCase',tools_case)
_carry=[]
for s,n in zip(SIDES,('Soap','Brushes')):
 for p in ['FrontLink','BackLink']:_carry.append((n+p,'rotation.z','Open',-s*1.191))
 _carry.append((n,'rotation.z','Open',s*1.191))
schedule('KitCase',dict(Open=(0,1,'Spread the paired level caddies.')),_carry,lambda t:dict(Open=cliptime(t)),(4.05,-10.79,6.78),.386,4.)
def towel(l=False):
 b=Kit('TowelRack',l)
 with fix(b,'TowelTree'):
  for s in SIDES:
   x=s*.454
   squircle(b,(x,0,.04),.169,.569,.08,'Teak',.034)
   box(b,(x,0,.596),.075,.089,1.038,'Tide',.007)
   for q in SIDES:
    b.rod((x,q*.214,.064),(x,0,.293),.04,.051+.003*q,'Teak2',X,.004)
   disk(b,(x,0,1.061),.107,.094,'Sea',X)
   button(b,(x+s*.056,0,1.061),scale(X,s),.044)
  disk(b,(0,.016,.177),.029,.941,'Teak2',X)
  disk(b,(0,0,1.061),.022,1.008,'Iron',X)
  disk(b,(0,-.196,.958),.017,.98,'Brass',X)
  for s in SIDES:box(b,(s*.454,-.104,.958),.066,.218,.073,'Paint',.007)
 with b.part('Spool',(0,0,1.061),note='Feed from the front tangent of the spool.'):
  disk(b,(0,0,1.061),.142,.688,'MistGreen',X,n=24)
  for s in SIDES:
   disk(b,(s*.306,0,1.061),.145,.033,'Pillow',X,n=24)
   disk(b,(s*.364,0,1.061),.159,.042,'Teak2',X,n=20)
   button(b,(s*.39,-.084,1.129),scale(X,s),.022)
  for i in range(3):
   a=i*TAU/3
   disk(b,(0,.135*cos(a),1.061+.135*sin(a)),.009,.573,'SeaGlass',X,8)
 with b.part('Cloth',(0,-.147,1.061),note='Extend the terry cloth from the front wrap.'):
  def terry(u,v,q):return((u-.5)*.674,-.147+.003*sin(u*TAU*4)*(1-v)**2+.016*q, .909+.152*v)
  weave(b,terry,18 if l else 32,5,lambda u,v:'Pillow'if .036<min(u,1-u)<.078 else 'MistGreen','SeaGlass')
 with b.part('Border',(0,-.147,.917),note='The decorative hem travels unscaled.'):
  plate(b,(0,-.139,.917),.678,.075,.033,'Pillow',.012)
  for i in range(16):
   x=(i-7.5)*.041
   cable(b,(x,-.14,.891),(x+.006*sin(i),-.143,.842+.006*cos(i)),.008,'Pillow'if i%3 else 'Teak2',6)
  b.mark((0,-.157,.918),SOUTH,.028)
  ship(b,'Hem',(0,-.149,.89),'Grab here to dispense a towel')
 return b
register('TowelRack',towel)
schedule('TowelRack',dict(Dispense=(0,.663,'Lower the hem by this many metres.')),[
 ('Spool','rotation.x','Dispense',1/.142),('Cloth','scale.y','Dispense',1/.152),('Border','position.y','Dispense',-1)],
 lambda t:dict(Dispense=.663*cliptime(t)),(5.83,-10.43,3.33),.447,4.)
def weigh(l=False):
 b=Kit('CheckInScale',l)
 with fix(b,'Chassis'):
  footing(b,1.093,1.137,.117,paint='Paint',wood='Teak',r=.106)
  squircle(b,(0,-.083,.154),.811,.784,.099,'Tide',.167)
  for q in SIDES:
   for s in SIDES:
    disk(b,(s*.304,q*.281-.069,.213),.041,.129,'Brass',n=10)
  box(b,(0,.457,.448),.158,.126,.682,'Teak',.011)
  disk(b,(0,.399,.814),.342,.136,'Rim',Y,n=28)
  disk(b,(0,.329,.814),.306,.025,'Brass',Y,n=28)
  disk(b,(0,.312,.814),.289,.02,'Cream',Y,n=28)
  for i in range(21):
   a=pi*(.772-i*.0772)
   with b.at((0,.3,.814),axes=side_frame(SOUTH)):
    with b.at(rot=a):
     box(b,(0,.239,0),.013,.051 if i%5==0 else .025,.009,'Quilt'if i>=17 else 'Rim',.002)
  disk(b,(0,.29,.814),.024,.061,'Brass',Y)
  button(b,(0,.253,.814),SOUTH,.041,'Rim','Gold')
  b.mark((0,.301,.653),SOUTH,.047)
 with b.part('DialHand',(0,.274,.814),note='Display response in radians relative to the empty platform.'):
  convex(b,(0,.274,.814),[(.073,-.025),(.035,-.069),(-.179,.151)],.014,'Flag')
  disk(b,(0,.275,.814),.042,.017,'Flag',Y)
 with b.part('Pad',(0,-.081,.281),note='Give slightly as the cat steps on.'):
  squircle(b,(0,-.082,.304),1.029,.917,.079,'Teak2',.179)
  squircle(b,(0,-.082,.352),.987,.877,.037,'Harbour',.168)
  for x in [-.19,.19]:b.mark((x,-.335,.372),UP,.047,'Pillow')
  ship(b,'Surface',(0,-.081,.37),'Centre of scale pad')
 return b
register('CheckInScale',weigh)
def settle(t):
 w=cliptime(t,.064,.201,.718,.871)
 f=max(0,t-.201)
 return dict(Step=w,Weight=w*(.79+.197*sin(f*45.)*math.exp(-12*f)))
schedule('CheckInScale',dict(Step=(0,1,'Platform press.'),Weight=(0,1,'Calibrated visual response. No measuring units.')),[
 ('Pad','position.y','Step',-.052),('DialHand','rotation.z','Weight',-2.112)],
 settle,(4.51,-10.,6.29),.44,4.25)
