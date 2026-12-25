from form import *
def boat():
 out={}
 b=part(71,'Shore tender','An open, clinker-coloured skiff with three thwarts. Bow points along X.','Keel centre')
 # A rounded transom and pointed bow. Inner and outer planking share the rim.
 shape=[(-2.14,-.636),(-1.354,-.861),(-.441,-.949),(.371,-.898),(1.293,-.689),(1.945,-.339),(2.463,0),(1.945,.339),(1.293,.689),(.371,.898),(-.441,.949),(-1.354,.861),(-2.14,.636)]
 rows=[]
 for z,w,d in [(0,.402,.76),(.226,.717,.866),(.481,.902,.957),(.62,.976,.993),(.68,1.019,1),(.76,1.019,1),(.76,.899,.957),(.602,.845,.94),(.379,.729,.887),(.17,.402,.743)]:
  rows.append([(x*d,y*w,z+max(0,x-1)*max(0,z-.214)*.235) for x,y in shape])
 b.loft(rows,['Tarnish','Sea','Sea','Milk','Tile','Oak','Sanded','Oak','Sawn'])
 for x,w,z in [(-1.287,1.502,.609),(-.208,1.681,.629),(1.067,1.391,.641)]:
  b.box((x,0,z),(.369,w,.086),'Sanded')
  for s in [-1,1]:b.box((x,s*w*.412,z-.126),(.174,.114,.187),'Chestnut')
 b.box((0,0,.201),(2.41,.663,.066),'Oak')
 for s in [-1,1]:
  b.cyl((-.461,s*.888,.808),.047,.189,'Brass',8)
  wheel(b,(-.461,s*.888,.961),.137,.039,.072,'Brass',10)
 out[71]=b
 b=part(72,'Oar','Align the collar to the rowlock. The blade points along X.','Rowlock collar')
 b.bar((-1.128,0,0),(1.733,0,0),.052,'Oak',8,.04)
 b.bar((-.156,0,0),(.158,0,0),.075,'Copper',8)
 b.bar((-1.261,0,0),(-1.038,0,0),.062,'Sanded',8)
 b.poly([(1.458,-.042),(1.809,-.154),(2.391,-.129),(2.459,0),(2.391,.129),(1.809,.154),(1.458,.042)],-.032,.064,'Milk')
 b.box((2.145,0,0),(.108,.273,.072),'Tile')
 out[72]=b
 b=part(73,'Life ring','Hang on a railing or store beside the steps.','Centre on mounting plane')
 with b.at((0,-.13,0),tilt=pi/2):
  b.turned([(-.078,.421),(-.076,.492),(-.028,.531),(.034,.531),(.086,.485),(.086,.421),(.042,.374),(-.038,.374)],[[('Milk' if (j+1)%8<2 else 'Poppy') for j in range(32)]]*8,32,off=pi/32,seal=False)
  b.tube((0,0,0),.571,.603,.037,'Rope',24)
  for a,x,y in circle(.5,4):b.bar((x*.81,y*.81,0),(x*1.198,y*1.198,0),.036,'Brass',7)
 b.box((0,-.051,.469),(.154,.162,.173),'Sea')
 out[73]=b
 b=part(74,'Channel buoy','Set a waterline mark or keep a spare beside the hoist.')
 b.turned([(0,.423),(.088,.587),(.29,.606),(.423,.553),(.712,.297),(.876,.245),(.938,.19)],['Tarnish','Tile','Sail','Poppy','Sea','Brass'],12)
 wheel(b,(0,0,1.032),.165,.046,.092,'Iron',12)
 out[74]=b
 b=part(75,'Coiled painter','A stowed line with a loose end beside the cleat.')
 pts=[]
 for j in range(56):
  a=2*pi*j/13;r=.172+j*.0092
  pts.append((r*cos(a),r*sin(a),.0411))
 pts.extend([(-.16,.762,.042),(-.502,.845,.042),(-1.026,.785,.042)])
 curve(b,pts,.041,'Rope',6)
 for s in [-1,1]:b.box((0,s*.363,.066),(.099,.519,.058),'Chestnut')
 out[75]=b
 b=part(76,'Lobster pot','A curved wooden trap with battens and netting.')
 for x in [-.719,.719]:
  curve(b,[(x,.538*cos(i*pi/8),.08+.537*sin(i*pi/8)) for i in range(9)],.057,'Oak')
  b.bar((x,.539,.071),(x,-.539,.071),.069,'Chestnut')
  for j in range(-2,3):
   y=j*.152;b.bar((x,y,.068),(x,y,.061+sqrt(.538**2-y*y)),.022,'Rope',5)
 for j in range(9):
  t=pi*j/8
  b.bar((-.803,.523*cos(t),.089+.514*sin(t)),(.803,.523*cos(t),.089+.514*sin(t)),.041,'Sanded',6)
 b.box((0,0,.069),(1.577,1.073,.138),'Chestnut')
 out[76]=b
 b=part(77,'Stock anchor','Hang from the crown ring. The shank is vertical.','Crown ring centre')
 wheel(b,Z,.208,.066,.132,'Brass',12)
 b.cyl((0,0,-1.079),.089,1.917,'Iron',9)
 b.bar((-.808,0,-.589),(.808,0,-.589),.079,'Oak',8)
 for s in [-1,1]:
  orb(b,(s*.81,0,-.589),.131,'Brass')
  curve(b,[(0,0,-2.011),(s*.394,0,-1.958),(s*.678,0,-1.811),(s*.913,0,-1.489)],.088,'Iron',7)
  with b.at(rot=0 if s==1 else pi,tilt=pi/2):
   b.poly([(.644,-1.558),(1.073,-1.704),(.971,-1.169)],-.07,.14,'Steel')
 out[77]=b
 b=part(78,'Oil cask','Supply lamp oil or stack at a freight door.')
 b.turned([(0,.382),(.223,.454),(.564,.484),(.841,.452),(1.062,.382)],[[('Chestnut' if j%4==0 else 'Oak' if j%3 else 'Sawn') for j in range(12)]]*4,12)
 for z,r in [(.099,.42),(.311,.475),(.801,.478),(1.001,.412)]:b.tube((0,0,z),r-.077,r+.024,.069,'Iron',12)
 b.cyl((.17,0,1.076),.066,.058,'Tarnish',8)
 out[78]=b
 b=part(79,'Packing crate','Bring lamp parts to the deck on trolley 080.')
 b.box((0,0,.394),(.968,.714,.708),'Sawn')
 for s in [-1,1]:
  for z in [.069,.724]:b.box((0,s*.354,z),(1.051,.104,.138),'Chestnut')
  for x in [-.458,.458]:b.box((x,s*.343,.391),(.096,.151,.737),'Oak')
  b.timber((-.41,s*.389,.12),(.411,s*.389,.686),.103,.064,'Sanded')
  b.box((s*.481,0,.395),(.078,.799,.071),'Oak')
 out[79]=b
 b=part(80,'Parcel trolley','Set a crate at Z 0.662 m on the flat bed. Handles point along local +Y.')
 b.box((0,0,.587),(1.414,1.99,.15),'Chestnut')
 for x in [-.577,.577]:
  b.box((x,0,.389),(.12,1.84,.304),'Sea')
  b.timber((x,.733,.527),(x,1.435,1.275),.114,.123,'Sea',A)
 for y in [-.659,.659]:
  b.bar((-.847,y,.317),(.847,y,.317),.084,'Iron')
  for s in [-1,1]:
   b.bar((s*.706,y,.317),(s*.853,y,.317),.317,'Dark',16)
   b.bar((s*.851,y,.317),(s*.883,y,.317),.216,'Brass',12)
 b.bar((-.681,1.421,1.26),(.681,1.421,1.26),.071,'Oak')
 out[80]=b
 return out
