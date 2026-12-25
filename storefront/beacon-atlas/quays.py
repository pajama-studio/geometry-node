"""Houses, shop fronts and working boats to give the beacons a town."""
from detail import *
cottages=[
# name width length wall roof shutters storeys canopy 
('Chart Shop',5.72,6.424,'Ivory','Jade','Green',2,'Poppy'),
('Guest House',5.249,6.442,'Ochre','Slate','Bottle',2,None),
('Fishing Loft',5.024,5.653,'Rust','Iron','Milk',2,None),
('Salt Cottage',4.723,5.77,'Milk','Brick','Lake',1,None),
('Pottery',5.076,6.02,'Rose','Brick','Cherry',1,'Green'),
('Rest House',5.34,6.09,'Sky','Coal','Poppy',2,None),
('Button Maker',4.89,5.342,'Wheat','Cherry','Bottle',2,'Lake'),
('Port Office',6.85,6.53,'Pine','Rust','Ivory',2,None),
('Parlour',4.968,5.255,'Jade','Slate','Ivory',1,'Saffron'),
('Boatyard Hall',7.921,7.95,'Brick','Claret','Bottle',2,None),
('Tide Room',4.33,5.11,'Pearl','Poppy','Jade',1,None),
('Sailmaker',5.82,6.69,'Mustard','Navy','White',1,'Poppy'),
('Coast House',5.506,5.584,'Almond','Copper','Navy',2,None),
('Captain House',6.514,5.951,'Pearl','Slate','Pine',2,None),
('Ship Kitchen',6.28,6.513,'Poppy','Teak','Milk',1,'Bottle'),
('Weather Post',5.009,6.001,'Buff','Rust','Cherry',1,None)]
P['Mustard']='CB8833'
def blossom(b,c,w):
 with b.at(c):
  b.box((0,-.137,0),(w,.344,.244),'Cedar',.042,True)
  b.box((0,-.172,.101),(w+.063,.388,.064),'Cut')
  for i in range(4):
   b.globe(((i-1.5)*w*.215,-.184,.165+.047*(i%2)),.159,'Leaf' if i!=2 else 'Fir',6,.744)
   b.globe(((i-1.5)*w*.215,-.278,.252),.078,'Daisy' if i%2==0 else 'Poppy',5)
def home(i):
 nm,w,d,wall,cap,color,s,awning=cottages[i]
 b=Maker(nm);b.layer='House';h=2.805*s+.374
 k=(i*5+1)%9
 if k%4==2 and awning:k-=1
 lodge(b,w,d,h,wall,cap,color,k,s)
 if awning:
  with b.at((0,-d/2,2.836),layer='Awning'):
   a=(w-.364)/9
   for j in range(-4,5):
    col='Ivory' if j%2 else awning
    with b.at((a*j,-.559,-.195),tilt=.394):
     b.box((0,0,0),(a,1.307,.096),col)
    b.box((a*j,-1.155,-.524),(a,.092,.238),col,.03,True)
   for x in (-w*.374,w*.374):
    b.timber((x,-.077,-.72),(x,-1.082,-.398),.064,.068,'Teak',ref=(1,0,0))
    b.cyl((x,-1.112,-1.632),.048,2.408,'Teak',7)
 if w>4.565 and i%3!=2:
  for j in (-1,1):blossom(b,(w*j*.301,-d/2,1.001),1.098)
 if s==2 and i in (0,1,7,12,13):
  with b.at((0,-d/2,3.344),layer='Balcony'):
   b.box((0,-.459,0),(w-.351,.956,.164),color)
   for j in range(11):b.box((((j/10)-.5)*(w-.484),-.852,.505),(.06,.064,.912),color)
   for x in (-w*.327,w*.327):
    b.timber((x,-.015,-.598),(x,-.758,-.065),.125,.109,color,ref=(1,0,0))
   b.box((0,-.851,.949),(w-.4,.087,.087),'Cut')
   for x in (-(w-.477)/2,(w-.477)/2):b.box((x,-.471,.951),(.077,.781,.097),color)
 if i in (3,7,9,12,15):
  with b.at((w*.491,-.212*d,0),layer='Sign'):
   b.box((.456,-.051,2.668),(1.102,.101,.091),'Iron')
   for x in (.289,.834):b.cyl((x,-.051,2.411),.023,.489,'Teak',6)
   b.box((.563,-.051,2.1),(.871,.134,.574),'Lake',.074,True)
   with b.at((.564,-.133,2.099),tilt=pi/2):b.cyl((0,0,0),.18,.061,'Almond',9)
 b.info.update(kind='House',floors=s)
 return b
def hull(b,L,A,H,color,edge):
 # Bow points toward local -Y. Section widths taper to the stem and transom.
 pts=[(-.079,-.5),(.079,-.5),(.316,-.352),(.486,-.072),(.499,.217),(.456,.441),(.371,.5),(-.371,.5),(-.456,.441),(-.499,.217),(-.486,-.072),(-.316,-.352)]
 cuts=[]
 for z,u,r in ((-.38,.641,.79),(.09,.855,.91),(.42,.982,.997),(.79,1,1),(.93,1.042,1.016),(1,1.042,1.016)):
  cuts.append([(x*A*u,y*L*r,z*H+max(0,(-y-.31)*H*z)) for x,y in pts])
 b.loft(cuts,['Iron',color,color,edge,'Teak'])
 b.poly([(x*A*.899,y*L*.924) for x,y in pts],H-.087,.115,'Pinewood')
def vessel(i):
 nm,L,A,H,color,edge=[('Blue Cutter',10.618,3.584,.954,'Lake','Ivory'),('Tall Order',12.87,4.414,1.186,'Bottle','Honey'),('Lemon Tender',5.571,2.014,.664,'Saffron','Milk'),('Long Ferry',16.471,5.133,1.453,'Poppy','Ivory'),('Little Tug',8.992,4.053,1.173,'Iron','Poppy'),('Red Sail',7.865,2.939,.804,'Cream','Cherry')][i]
 b=Maker(nm);b.layer='Hull';hull(b,L,A,H,color,edge)
 for j in [-1,1]:
  for k in [-.137,.117,.334]:
   a=(A*.435*j,L*k,H+.13)
   b.cyl(a,.078,.38,'Iron',7)
   b.cyl(plus(a,(0,0,.234)),.118,.108,'Brass',7)
 if i in (0,1,5):
  with b.at((0,.143*L,H),layer='Cabin'):
   b.box((0,0,.456),(A*.606,L*.331,.924),edge,.145,True)
   b.box((0,0,.981),(A*.681,L*.366,.164),'Teak',.055,True)
   for s in [-1,1]:
    for j in [-1,1]:
     with b.at((s*A*.303,j*L*.088,.52),s*pi/2,pi/2):b.cyl((0,0,0),.185,.076,'Iron',10)
  b.layer='Rigging';high=L*1.157
  b.cyl((0,-L*.075,H+high/2),.113,high,'Pinewood',9,.06)
  b.timber((0,-.102*L,H+1.437),(0,.396*L,H+1.457),.139,.137,'Teak',ref=(1,0,0))
  b.bar((0,-L*.475,H+.146),(0,-L*.075,H+high*.918),.027,'Teak',6)
  b.bar((0,L*.474,H+.031),(0,-L*.075,H+high*.941),.027,'Teak',6)
  # Filled sail panels, with camber and reef seams. Each is a closed sheet.
  for j,(ay,by,z,tz) in enumerate([(-.069,.389,1.567,high*.92),(-.101,-.45,.866,high*.823)]):
   rows=[];cloth='Brick' if i==5 else ('Milk' if j==0 else 'Ivory')
   for k in range(8):
    t=k/7*.991
    ctr=lerp(ay,-.075,t);far=lerp(by,-.075,t)
    shape=[(math.sin(pi*j2/5)*(.064*L)*(1-t),L*lerp(ctr,far,j2/5),H+lerp(z,tz,t)) for j2 in range(6)]
    seq=shape+[plus(p,(-.047,0,0)) for p in shape[::-1]]
    rows.append(seq if by>ay else seq[::-1])
   b.loft(rows,[cloth if k!=5 or i!=1 else 'Mustard' for k in range(7)])
   b.bar(rows[0][0],(0,-L*.075,H+tz),.033,'Cut',6)
  flagstaff(b,0,-.075*L,H+high-.045,.886,'Poppy' if i!=5 else 'Saffron')
 elif i==2:
  for j in (-1,0,1):b.box((0,j*1.24,H+.11),(A*.653,.43,.142),'Cedar')
  for j in (-1,1):b.bar((j*.505,-1.53,H+.226),(j*.206,1.87,H+.226),.054,'Teak')
 else:
  with b.at((0,L*.053,H),layer='Cabin'):
   h=2.478;w=A*.706;l=L*.534
   b.box((0,0,h/2),(w,l,h),'Ivory',.219,True)
   for j in range(4):
    side,length=(l/2,w) if j%2==0 else (w/2,l)
    with b.at(xy(side,pi*j/2),pi*j/2):
     n=round(length/1.155)
     for k in range(n):lite(b,length*((k+.5)/n-.5),1.643,.814,.858,'Navy',bar=0)
   b.box((0,0,h+.026),(w+.43,l+.431,.232),color,.091,True)
   b.cyl((0,.201*l,h+1.231),.465,2.358,'Iron',16,.377)
   b.cyl((0,.201*l,h+1.973),.432,.359,'Poppy',16)
   flagstaff(b,0,-l*.27,h,2.808)
  for k in (-1,1):
   for j in range(-1,2):
    with b.at((k*A*(.451 if j<0 else .497),j*.177*L,H*.808),k*pi/2,pi/2):
     b.tube((0,0,0),.22,.449,.191,'Iron',14)
 b.info.update(kind='Boat',waterline=0)
 return b
P['Cream']='F5E8C4'

