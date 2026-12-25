from beacons import *
RX=25.61496; RY=19.73914
def boundary(a,add=0,z=0):return ((RX+add)*sin(a),-(RY+add)*cos(a),z)
def dock():
 out={}
 b=part(11,'Engine hull','Mount the deck on this load ring with six reinforced hip positions.','Top centre')
 elm(b,[(-8.71,9,6),(-8.38,10,7),(-7.95,10,7),(-7.56,13.8,10.2),(-6.32,19,14.2),(-6.14,20.4,14.9),(-5.89,20.6,15.1),(-5.45,22,15.9),(-3.19,23.68,18.02),(-3.07,24.08,18.43),(-2.55,24.27,18.6),(-2.29,24.6,18.88),(-.68,RX-.48,RY-.48),(-.57,RX-.47,RY-.47)],['Tarnish','Brass','Ink','Peacock','Sea','Brass','Jet','Hull','Dark','LightBrass','Sea','Ivory','Dark'])
 for i in range(48):
  a=(i+.5)*TAU/48
  u=boundary(i*TAU/48,-.93,-1.42);v=boundary((i+1)*TAU/48,-.93,-1.42)
  with b.at(linear(u,v,.5),rot=atan2(v[1]-u[1],v[0]-u[0])):
   if i%12 in (3,4,7,8):
    b.box((0,-.041,0),(norm(sub(u,v))*.899,.234,.16),'Brass')
   elif i%4==0:
    b.box((0,-.05,0),(norm(sub(u,v))*.88,.41,1.55),'Tile')
    for x in [-.83,.83]:bolt(b,(x,-.319,0),.124)
   else:
    face(b,(0,-.068,0),.504,.406,'Sea',10)
    face(b,(0,-.282,0),.394,.098,'Dark',10)
    face(b,(0,-.342,0),.274,.035,'Dusk' if i%5 in (1,2) else 'Window',10)
    wheel(b,(0,-.369,0),.362,.072,.104,'Brass',10)
  a=i*TAU/48
  if i%2==0:
   b.bar(boundary(a,-3.15,-5.93),boundary(a,-2.05,-3.11),.188,'Copper',7)
   b.bar(boundary(a,-2.05,-3.11),boundary(a,-.36,-.22),.174,'Tarnish',7)
 for z,offset,rd,m in [(-5.75,-3.2,.25,'Brass'),(-5.14,-2.68,.153,'Copper'),(-3.42,-1.88,.18,'Sea')]:
  for i in range(48):b.bar(boundary(TAU*i/48,offset,z),boundary(TAU*(i+1)/48,offset,z),rd,m,7)
 out[11]=b
 b=part(12,'Promenade deck','Set the origin at street level. Two side openings accept the loading piers.','Walk surface centre')
 elm(b,[(-.61,RX,RY),(-.48,RX+.21,RY+.21),(-.22,RX+.21,RY+.21),(-.088,RX,RY),(0,RX,RY)],['Chestnut','Sea','LightBrass','Sanded'])
 elm(b,[(-.016,RX-.192,RY-.192),(.021,RX-.192,RY-.192),(.021,RX-2.25,RY-2.25),(-.016,RX-2.25,RY-2.25)],'Oak',seal=False)
 # planked border and top guard. Small 2.53 m gaps at east and west.
 for i in range(48):
  a=i*TAU/48;aa=(i+1)*TAU/48
  u=boundary(a,-.37);v=boundary(aa,-.37)
  for j in range(4):
   ii=a+j*(aa-a)/4
   b.timber(linear(boundary(a,-.21,.018),boundary(aa,-.21,.018),j/4),linear(boundary(a,-2.223,.018),boundary(aa,-2.223,.018),j/4),.023,.017,'Bean',C)
  if i in (11,12,35,36):
   mid=linear(u,v,.5)
   if i in (11,35):v=mid
   else:u=mid
   b.cyl(plus(mid,(0,0,.57)),.11,1.14,'Dark',8)
  if i not in [12,36]:
   b.cyl(plus(u,(0,0,.57)),.073,1.14,'Sea',7)
   b.cyl(plus(u,(0,0,1.17)),.091,.14,'LightBrass',7)
  for z,e,m in [(.48,.03,'Dark'),(1.1,.069,'Bottle')]:
   b.bar(plus(u,(0,0,z)),plus(v,(0,0,z)),e,m,6)
 with b.at(layer='Compass inlay'):
  for j,a in enumerate([0,pi]):
   with b.at((0,(-1 if not j else 1)*15.936,.0004),rot=a):
    if j:continue
    b.tube((0,0,.001),1.202,1.267,.00334,'Bottle',32)
    b.tube((0,0,.002),1.128,1.164,.00564,'Brass',32)
    for k in range(8):
     with b.at(rot=k*pi/4):
      p=(0,-1.079 if not k%2 else -.776)
      b.poly([(0,-.16),(-.169,-.362),p],-.003,.009,'Bottle')
      b.poly([(0,-.16),p,(.167,-.362)],-.003,.009,'LightBrass')
    b.cyl((0,0,.003),.24,.011,'Sea',16)
    b.cyl((0,0,.009),.126,.009,'LightBrass',12)
  for f in [2.393,2.546]:
   elm(b,[(-.007,RX-f,RY-f),(.003,RX-f,RY-f),(.003,RX-f-.048,RY-f-.048),(-.007,RX-f-.048,RY-f-.048)],'Chestnut',seal=False)
 out[12]=b
 b=part(13,'Tide drum','Raise the keeper tower by 6.106 m. Front aligns with the head of the grand stair.')
 h=MAIN-DECK
 b.turned([(0,5.215),(.26,5.215),(.43,4.931),(.84,4.931),(1.08,4.87),(3.79,4.87),(3.97,4.948),(4.42,4.948),(4.74,4.83),(5.49,4.83),(5.82,5.06),(h,5.06)],['Stone','Ashlar','Sea','Bottle','Sail','Tarnish','Sea','LightBrass','Sea','Iron','Chestnut'],32)
 for i in range(16):
  with b.at(rot=i*pi/8):
   if i not in (0,1,15):arch(b,(0,-4.872,.62),1.279,2.78,.27,'Sea');panel(b,0,-4.989,1.903,.89,1.39,'Copper',True,True)
   b.box((0,-4.861,5.079),(.817,.136,.29),'Dark')
   bolt(b,(0,-4.96,5.073),.105)
 out[13]=b
 b=part(14,'Keeper stair','Rise 6.106 m toward local +Y over 34 treads with twin rails.','Top centre projected to ground')
 d=.279;w=2.73;n=34
 for i in range(n):
  z=h*(n-i)/n
  b.box((0,-(i+.5)*d,(z-.075)*.5),(w,d+.0002,z-.075),'Stone' if i%3 else 'Ashlar')
  b.box((0,-(i+.5)*d,z-.051),(w+.16,d+.038,.102),'Limewash')
 for side in [-1,1]:
  x=side*(w/2-.045)
  for i in [0,4,8,12,16,20,24,28,33]:
   b.cyl((x,-(i+.5)*d,h*(n-i)/n+.467),.066,1.035,'Sea',7)
  for z,r,m in [(1.,.076,'Brass'),(.58,.036,'Sea')]:
   b.bar((x,-d*.5,h+z),(x,-(n-.5)*d,h/n+z),r,m)
  b.timber((x,0,h-.314),(x,-(n-.5)*d,.122),.23,.19,'Sea',A)
 out[14]=b
 for i,name,p,r,m in [(15,'Pilot stairwell',WEST,1.37,'Brick'),(16,'Chart rotunda',NORTH,3.37,'Sea'),(17,'Signal locker',EAST,1.173,'Ocean')]:
  h=p[2]-DECK;n=12 if i!=16 else 24
  b=part(i,name,'Use as a street-level tower base or a round kiosk. Stack a light on top.')
  b.turned([(0,r+.065),(.32,r+.065),(.48,r-.055),(h-.58,r-.055),(h-.34,r+.025),(h-.17,r+.126),(h,r+.126)],['Stone','Sea','Limewash' if i!=17 else 'Milk',m,'Tarnish',m],n)
  arch(b,(0,-r,.032),1.285,2.54,.32,m)
  arch(b,(0,-r-.147,.032),1.1,2.39,.1,'Bottle')
  roundwin(b,(0,-r-.231,1.738),.256)
  bolt(b,(.396,-r-.236,1.03),.075)
  for j in range(1,8 if i==16 else 4):
   with b.at(rot=j*TAU/(8 if i==16 else 4)):panel(b,0,-r+.028,h/2,1.28 if i==16 else .713,1.41 if i==16 else 1.1,m,j%3==2)
  out[i]=b
 b=part(18,'Belly condenser','Finish the underside of the engine hull with a ring of copper cooling vanes.','Top centre')
 b.turned([(-2.16,3.56),(-1.82,4.02),(-1.06,4.18),(-.572,5.75),(0,5.8)],['Brass','Bottle','Copper','Jet'],24)
 for a,x,y in circle(4.144,20):
  with b.at(rot=a):b.box((0,-4.112,-1.18),(.436,.58,1.27),'Tarnish')
 b.cyl((0,0,-2.32),1.77,.42,'Sea',20)
 b.cyl((0,0,-2.58),1.38,.23,'Brass',20)
 out[18]=b
 b=part(19,'Folding pier','Attach at a side gap. Projects 6 metres along local -Y.','Shore hinge at walking height')
 for i in range(20):b.box((0,-.15-i*.3,-.087),(2.316,.294,.174),['Sawn','Oak','Sanded','Oak'][i%4])
 for x in [-1,1]:
  b.box((x,-3,-.334),(.265,6.04,.358),'Beam')
  b.timber((x,.47,-2.42),(x,-5.42,-.34),.22,.23,'Sea',A)
  for i in range(4):
   b.box((1.062*x,-i*1.94-.097,.485),(.119,.117,1.14),'Sea')
  for z in [.65,1.068]:b.box((x*1.062,-3,z),(.125,6,.079),'Sea' if z<1 else 'LightBrass')
 out[19]=b
 b=part(20,'Boarding ladder','Reach a raised deck or add a service route on a vertical wall.','Bottom centre')
 for side in (-1,1):
  b.bar((side*.432,0,0),(side*.432,0,4.86),.058,'Iron')
  for z in [.25,2.17,4.075]:b.bar((side*.432,0,z),(side*.432,.42,z),.052,'Brass')
 for i in range(13):b.bar((-.432,0,.278+i*.302),(.432,0,.278+i*.302),.044,'LightBrass')
 out[20]=b
 return out
