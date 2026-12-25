"""The shop counter. A removable open corner set for the complete boards."""
from export import *
P.update(Oak='B37645',LightOak='D79759',OakDust='E5BB83',Elm='C28A51',Ashwood='E5AE6B',Seagrass='50705D',BottlePaint='23544D',Petrol='2F5558',Wall='F1DEBF',Tea='EDE2C2',Tin='A8B8B3',Plinth='753C2F',Oil='303437',Chili='C84729',Curry='FFC254',Gum='BA7841',Enamel='F7EACF',Shell='F6F2E5',Rakish='A6B1A0',Ink='243D40',Cutting='478378',Board='427B75',BeamLight='DAAC73',Hemp='CE9967',Rosewood='9E593B',Blush='CEA187',LeafMint='AAD7BC',Bark='906044',Salt='F1E7D1',PaneDay='BCDAD8',WindowSun='ECA754',BrickDay='F3D899')
POSTERS=[1,19,37,23,58,92,46]
WALL=1232;DISPLAY=1124;SHELF=815;BENCH=845
def front_h(h,c,r,length,m,n=18,b=0):
 # +Y back. The visible cap looks toward the shop entrance.
 with h.at(c,tilt=pi/2):h.cyl((0,0,0),r,length,m,n,b=b,smooth=True)
def boardsign(h,word,x,y,z,height,width):
 # Round-ended sign brush strokes. Each coordinate is developed in a 12 x 20 cell.
 glyph={
 'B':[[(0,0),(0,19),(7,19),(11,16),(11,13),(8,10),(0,10)],[(8,10),(12,7),(12,3),(9,0),(0,0)]],
 'O':[[(0,4),(0,15),(4,19),(8,19),(12,15),(12,4),(8,0),(4,0),(0,4)]],
 'A':[[(0,0),(5.4,19),(6.6,19),(12,0)],[(2.3,7),(9.7,7)]],
 'R':[[(0,0),(0,19),(8,19),(12,16),(12,12),(9,9),(0,9)],[(6,9),(12,0)]],
 'D':[[(0,0),(0,19),(7,19),(12,14),(12,5),(7,0),(0,0)]],
 'W':[[(-1,19),(1.6,0),(6,7),(10.4,0),(13,19)]],
 'L':[[(0,19),(0,0),(11,0)]],
 'K':[[(0,19),(0,0)],[(12,19),(0,7)],[(5,12),(12,0)]]}
 fac=height/19;pitch=width/len(word)
 for i,k in enumerate(word):
  cx=x+(i-(len(word)-1)*.5)*pitch
  tip=fac*1.59
  terminals=set()
  for seq in glyph[k]:
   chain=[(cx+(a-6)*fac+.12*b*fac,y,z+(b-9.5)*fac) for a,b in seq]
   for p,q in zip(chain,chain[1:]):h.bar(p,q,tip,'Enamel',10)
   for p in sorted(set(chain)-terminals):front_h(h,p,tip,2*tip,'Enamel',12,b=tip*.46)
   terminals.update(chain)
def lakebox(h):
 # A thin scenic insert behind the glazed opening, as in a miniature theatre.
 # Front is the +X side. Each relief layer is closed and glued to the backing.
 P.update(SkyTile='BBDBD9',HighHill='91B4AB',NearHill='5E9181',LakeTile='6EB3BC',GoldTile='FFD688',CloudTile='FFEDD2')
 with h.at(axes=XAXES,layer='Lake and frosted glass'):
  h.box((-65,1541,-1934),(1564,1340,16),'SkyTile',2)
  h.cyl((365,1907,-1921),178,11,'GoldTile',48,b=2,smooth=True)
  for y0,z0,size in [(-421,1990,131),(-225,2032,67),(-7,1810,126),(494,2108,83)]:
   h.box((y0,z0,-1916),(size*2.23,size*.183,24),'CloudTile',8)
  for relief,colour,zmin in [( [(-837,1435),(-680,1582),(-552,1539),(-323,1769),(-208,1710),(-32,1435),(53,1462),(312,1762),(426,1666),(556,1736),(708,1641)],'HighHill',-1910),
  ([(-837,1317),(-623,1418),(-494,1364),(-274,1331),(-194,1381),(-77,1375),(81,1299),(272,1454),(418,1398),(586,1574),(708,1621)],'NearHill',-1903)]:
   h.poly([(-837,1002),(708,1002)]+relief[::-1],-1927,zmin+1927,colour)
  h.box((-66,1102,-1911),(1544,419,33),'LakeTile',2)
  for i in range(7):
   h.box((362+(-1)**i*64,1276-i*39,-1894),(281-i*17,13,11),'CloudTile',3)
  for i in range(7):
   u=-561+i*164;ht=93+i%3*41
   h.poly([(u-48,1311),(u+48,1311),(u,1311+ht)],-1928,28,'Pine')
  h.box((-65,1543,-1873),(1521,1316,6),'PaneDay',1.7)


def building():
 h=Maker('Boardwalk shop')
 with h.at(layer='Floor'):
  h.box((0,0,-78),(3910,2590,108),'Rosewood',17)
  h.box((0,0,-118),(3860,2540,53),'Plinth',12)
  for j in range(18):
   spans=[-1945,-1298+398*(j%3),54+398*(j%3),1945]
   for k,(a,b) in enumerate(zip(spans,spans[1:])):
    y=-1278+(j+.5)*142
    h.box(((a+b)*.5,y,-12),(b-a-2,141,24),['LightOak','OakDust','Ashwood','BeamLight','Hemp'][(j*3+3*k)%5],2)
    for x in (a+16,b-16):h.cyl((x,y,-.6),3.22,1.41,'Oak',8)
  h.box((0,-1284,-11),(3884,13,25),'Oak',3)
  h.box((1947,0,-14),(12,2558,28),'Elm',3)
 with h.at(layer='Main wall'):
  h.box((0,1256,1275),(3890,78,2550),'Wall',6)
  h.box((0,1202,360),(3890,32,720),'BottlePaint',3)
  for j in range(28):h.box(((j-13.5)*137.8,1179,345),(135,14,658),('BottlePaint','Petrol','BottlePaint','BottlePaint')[j%4],4)
  for z,hgt,m in [(43,86,'Ink'),(708,38,'Teak'),(743,42,'Elm'),(2544,60,'Oak')]:
   h.box((0,1182 if z<2000 else 1254,z),(3920 if z>2000 else 3900,84 if z<2000 else 136,hgt),m,5)
  for x in (-1900,1900):
   h.box((x,1190,1266),(91,141,2532),'Oak',7)
   h.box((x,1111,1244),(67,24,2488),'LightOak',5)
  h.box((0,1159,2494),(3904,130,72),'Petrol',6)
  h.box((0,1150,2443),(3904,88,32),'BeamLight',4)
 with h.at(layer='Window wall'):
  # The window opening and reveal are part of the wall, not a black decal.
  h.box((-1901,-37,443),(86,2495,886),'Wall',5)
  h.box((-1901,-37,2375),(86,2495,350),'Wall',5)
  for y,d in [(-1051,466),(949,522)]:h.box((-1901,y,1543),(86,d,1314),'Wall',5)
  h.box((-1847,-33,363),(27,2488,726),'BottlePaint',4)
  for k in range(17):h.box((-1825,-1215+k*145,366),(19,23,709),'Seagrass',4)
  h.box((-1828,-31,738),(66,2490,46),'Elm',4)
  h.box((-1826,-31,40),(60,2490,80),'Ink',3)
  h.box((-1889,-56,2544),(142,2484,60),'Oak',4)
  h.box((-1850,-35,2473),(100,2500,70),'Petrol',4)
  h.box((-1886,-1241,1262),(125,96,2524),'Elm',5)
  lakebox(h)
  for y in [-818,-321,189,690]:
   h.box((-1846,y,1543),(103,55,1366),'BottlePaint',5);h.box((-1789,y,1543),(15,34,1320),'Enamel',3)
  for z in [885,1682,2201]:h.box((-1843,-64,z),(109,1586,54),'BottlePaint',4)
  h.box((-1788,-64,1690),(20,1573,24),'Enamel',4)
  h.box((-1801,-65,871),(262,1701,58),'Oak',7);h.box((-1782,-65,913),(260,1686,30),'BeamLight',5)
  h.box((-1838,-65,2234),(130,1710,63),'Elm',6)
  for j in range(4):h.box((-1771,-65,2211-j*29),(69,1620,35),'Tea' if j%2 else 'OakDust',7)
  h.bar((-1728,647,2179),(-1728,647,1827),2.8,'Teak',7)
  h.bar((-1755,647,2179),(-1728,647,2179),4,'Teak',7)
  h.globe((-1728,647,1822),11,'Curry',12,1.55)
 with h.at(layer='Rack panel'):
  h.box((-425,1182,1468),(2580,70,1341),'Teak',6)
  for j in range(18):
   h.box((-425+(j-8.5)*141.4,1135,1460),(139,22,1314),['OakDust','BeamLight','OakDust','Ashwood','OakDust','OakDust'][j%6],3)
  for z in [803,2123]:h.box((-425,1142,z),(2620,136,45),'Elm',7)
  for x in [-1715,865]:h.box((x,1142,1463),(38,129,1289),'Oak',4)
  for z in [1097,1748]:
   h.box((-425,1100,z),(2519,48,42),'Teak',5)
   h.box((-425,1071,z),(2519,14,22),'Rosewood',2)
   for i in range(8):front_h(h,(-1635+346*i,1061,z),5.1,10,'Brass',10)
 with h.at(layer='Painted sign'):
  h.box((-418,1152,2290),(2512,132,245),'BottlePaint',12)
  h.box((-418,1080,2290),(2490,21,221),'Chili',8)
  for z in [2197,2383]:h.box((-418,1066,z),(2468,9,10),'Curry',2)
  boardsign(h,'BOARDWALK',-418,1066,2290,133,1550)
  for sign in [-1,1]:
   front_h(h,(-418+sign*1000,1067,2290),63,19,'Curry',32,b=4)
   front_h(h,(-418+sign*1000,1058,2290),45,11,'BottlePaint',24,b=3)
   front_h(h,(-418+sign*1000,1053,2290),26,12,'Enamel',20,b=4)
   front_h(h,(-418+sign*1000,1048,2290),12,11,'Teak',12,b=2)
 return h
def display(h,p,x):
 # A pair of brackets carries the OUTER front tyres. A lower felt button steadies the tail.
 item=board(p);cy=DISPLAY-item.bounds()[1][2]-98
 cz=1748-p.axley(1)+p.dia/2
 bottom=cz+p.axley(1)-p.dia/2
 rr=p.dia/2
 reach=max(p.W,p.breadth+p.track)*.5+26
 with h.at(layer='Hangers'):
  for sign in (-1,1):
   b=sign*reach;axis=sign*p.track/2
   h.box((x+b,(cy+rr+1069)/2,bottom-22),(19,1069-cy-rr+26,27),'Petrol',5)
   h.box((x+b,1060,bottom),(28,19,80),'Petrol',4)
   h.box((x+(axis+b)/2,cy+rr,bottom-22),(abs(b-axis)+20,28,27),'Petrol',5)
   h.box((x+axis,cy+rr,bottom-8),(p.breadth+6,37,12),'Petrol',3.5)
   h.box((x+axis,cy+rr,bottom-1.5),(p.breadth+3,31,3),'Ink',.7)
   front_h(h,(x+b,1048,bottom+19),5,10,'Brass',8)
   h.box((x+axis,cy+rr-20,bottom-4),(p.breadth-2,6,15),'Ink',2)
  ry=cy+p.base+p.thick;rz=cz+p.axley(-1)
  # The central support avoids the four screw heads and meets the flat grip.
  if p.thru:ry+=6
  back=1065 if abs(rz-1097)<32 else DISPLAY
  front_h(h,(x,(back+ry)/2,rz),13,back-ry,'Petrol',12)
  front_h(h,(x,ry+3,rz),15,6,'Gasket',16)
 return dict(n=p.n,pos=[x,cy,cz],rot=[pi/2,0,pi],support='Twin cradle',height=bottom,contactY=cy+rr)
def install_boards(h):
 mounts=[]
 for j,n in enumerate(POSTERS):
  mounts.append(display(h,BOOK[n-1],-425+(j-3)*349))
 return mounts
def clockface(h,x,y,z):
 front_h(h,(x,y,z),211,79,'Chili',48,14)
 front_h(h,(x,y-40,z),190,9,'Enamel',48,3)
 for j in range(12):
  a=j*pi/6
  h.bar((x+143*sin(a),y-45,z+143*cos(a)),(x+171*sin(a),y-45,z+171*cos(a)),7,'Petrol',9)
 for a,size,m in [(-1.17,102,'Ink'),(.98,144,'Petrol'),(2.86,156,'Chili')]:
  h.bar((x,y-53,z),(x+size*sin(a),y-53,z+size*cos(a)),9 if m!='Chili' else 4,m,10)
 front_h(h,(x,y-52,z),18,24,'Curry',12,3)
def binder(h):
 with h.at(layer='Clock and bins'):
  clockface(h,1382,1179,2174)
  # Pair of wall-mounted oak shelves with tins of enamel.
  for idx,z in enumerate([1271,1683]):
   h.box((1380,1100,z),(818,246,41),'Elm',6)
   for x in [1046,1714]:
    h.box((x,1190,z-84),(38,55,159),'BottlePaint',5)
    h.timber((x,997,z-24),(x,1177,z-151),34,25,'BottlePaint',(1,0,0))
   if idx==1:
    for j,m in enumerate(['Chili','Curry','Petrol','BottlePaint','OakDust']):
     with h.at((1084+j*142,1064,z+20.5)):
      h.cyl((0,0,63),61,126,m,20,b=4,smooth=True)
      h.cyl((0,0,7),63,11,'Tin',20,b=2)
      h.cyl((0,0,127),64,15,'Stainless',20,b=5)
      h.cyl((0,0,135),53,6,m,20,b=1)
      h.cyl((0,0,64),62,41,'Tea',20,smooth=True)
      h.box((0,-62,61),(45,8,17),m,3)
   else:
    for j,m in enumerate(['BottlePaint','Curry','Chili']):
     x=1120+j*261
     h.box((x,1091,z+96),(232,203,151),m,5)
     h.box((x,1086,z+160),(244,213,36),'Tea',4)
     h.box((x,986,z+79),(105,11,47),'Shell',3)
     h.box((x,979,z+82),(39,6,14),'Ink',2)
 with h.at(layer='Parts cabinet'):
  h.box((1380,808,56),(712,555,112),'Petrol',9)
  h.box((1380,808,527),(766,614,857),'BottlePaint',13)
  for j in range(4):
   for sign in (-1,1):
    z=222+j*208;x=1380+sign*181
    h.box((x,490,z),(355,59,197),'Elm' if j%2 else 'LightOak',7)
    h.box((x,456,z),(294,13,139),'OakDust',4)
    h.box((x,443,z),(105,21,28),'Brass',5)
    h.box((x,429,z-5),(82,15,25),'Teak',5)
    h.box((x,436,z+42),(76,27,25),'Enamel',4)
  h.box((1380,806,963),(826,681,67),'Teak',11)
  h.box((1380,806,1002),(835,690,21),'Ashwood',7)
  # Three turned display rods and spare wheel sets.
  for j,i in enumerate([13,38,59]):
   x=1087+j*140;y=686;z=1012.5;q=BOOK[i-1]
   h.cyl((x,y,z+10),55,20,'Petrol',18,b=4)
   h.cyl((x,y,z+101),3.92,171,'Steel',10)
   for j2 in range(3):
    with h.at((x,y,z+20+q.breadth*(j2+.5)),axes=((0,0,1),(1,0,0),(0,1,0))):
     rolling(h,q)
def leaves(h,x,y,z,size):
 f=size
 with h.at((x,y,z)):
  h.turned([(0,62*f),(16*f,66*f),(119*f,83*f),(130*f,91*f),(150*f,91*f),(151*f,79*f),(135*f,72*f)],['Brick','Brick','Poppy','Coral','Coral','Brick'],18,smooth=True)
  h.cyl((0,0,135*f),73*f,6*f,'Beam',20)
  for j in range(11):
   with h.at((0,0,136*f),rot=2.4*j):
    span=(130+j%3*52)*f
    reach=(75+j*6)*f
    loops=[]
    for u,q in [(0,.08),(.29,.28),(.51,.81),(.68,1),(.85,.71),(1,.07)]:
     w=36*q*f;d=8*q*f;cy=reach*(u**1.5);cz=span*(1.62*u-.62*u*u)
     loops.append([(-w,cy,cz),(0,cy-d,cz),(w,cy,cz),(0,cy+d,cz)])
    h.loft(loops,['Pine','Green','Reed','Sage'][j%4],True)
def magazine(h,x,y,z,ang):
 with h.at((x,y,z),rot=ang):
  h.box((0,0,10),(182,239,20),'Tea',4)
  h.box((0,0,19),(184,243,5),'Petrol',2)
  h.cyl((0,-25,21),53,3,'Curry',28)
  h.box((0,72,21),(121,27,3),'Tea',1)
  for j in range(3):h.box((0,-53+j*16,23),(132-j*12,7,3),'Chili',1)
def setup_bench(h):
 p=BOOK[51];b=board(p)
 x=-792;y=-345;z=BENCH+5+max(m[2] for d in b.layers.values() for m in d.v)+42
 with h.at(layer='Assembly bench'):
  # Pine trestles, a lower shelf and a cutting mat.
  for i in (-1,1):
   for j in (-1,1):
    h.box((x+i*669,y+j*263,411),(87,92,822),'Elm',7)
    h.box((x+i*669,y+j*263,30),(91,96,60),'Petrol',6)
    front_h(h,(x+i*666,y+j*263-46,701),15,13,'Brass',12)
   h.box((x+i*662,y,223),(96,599,83),'Oak',5)
   h.box((x,y+i*260,713),(1260,75,140),'Teak',5)
   h.box((x,y+i*266,213),(1262,73,71),'Oak',4)
  h.box((x,y,268),(1257,551,46),'LightOak',6)
  h.box((x,y,BENCH-29),(1550,704,58),'OakDust',11)
  h.box((x,y,BENCH-48),(1552,705,15),'Oak',4)
  h.box((x,y,BENCH+2.5),(1054,488,5),'Cutting',1)
  for i in range(21):h.box((x+(i-10)*48,y-203,BENCH+5),(1.32,18 if i%5 else 30,.68),'LeafMint')
  for j in range(2):
   h.box((x-318+j*620,y,403),(552,472,224),'Chili' if not j else 'Petrol',14)
   h.box((x-318+j*620,y,512),(568,487,24),'OakDust',8)
   h.box((x-318+j*620,y-240,413),(179,23,53),'Tea',5)
   h.box((x-318+j*620,y-254,408),(88,12,12),'Teak',4)
  for i in [-1,1]:
   xx=x+p.centre(i)
   high=z-BENCH-5-p.base-p.thick
   h.box((xx,y,BENCH+5+(high-8)*.5),(37,58,high-8),'Elm',4)
   h.box((xx,y,BENCH+5+high-4.4),(35,44,8.8),'Gasket',2)
  # T tool, driver and tray on the bench.
  with h.at((x+614,y-81,BENCH),rot=-.32):
   h.bar((-79,0,13),(79,0,13),11.5,'Chili',16)
   for j in [-1,1]:
    h.bar((66*j,0,13),(90*j,0,13),13,'Steel',10)
   h.bar((0,0,13),(0,134,13),11.5,'Chili',12)
   h.bar((0,106,13),(0,153,13),13,'Steel',10)
  with h.at((x+642,y+174,BENCH)):
   h.box((0,0,6),(170,136,12),'Petrol',4)
   for s in (-1,1):
    h.box((0,s*62,16),(166,9,32),'Ink',3)
    h.box((s*80,0,16),(9,121,32),'Ink',3)
   for j in range(9):
    xx=30*(j%3-1);yy=32*(j//3-1)
    h.cyl((xx,yy,17),9,10,'Stainless',6,b=1)
    h.cyl((xx,yy,25),4,14,'Steel',10)
  with h.at((x-627,y+28,BENCH)):
   h.turned([(0,58),(4,61),(45,62),(48,60),(48,27),(0,27)],['Ink','Oil','Oil','Tea','Oak','Ink'],28,smooth=True,seal=False)
   # A small inspection pencil points toward the stock.
   h.bar((-42,-192,8),(38,-89,8),8,'Curry',8)
   h.bar((38,-89,8),(47,-77,8),8,'BeamLight',8,1.6)
 return dict(n=p.n,pos=[x,y,z],rot=[0,pi,-pi/2],height=z-p.base-p.thick,support='Work blocks')
def props(h):
 with h.at(layer='Accessories'):
  leaves(h,1554,822,1012.5,1.29)
  leaves(h,-1802,350,928,.81);leaves(h,-1802,22,928,.52)
  magazine(h,1247,900,1012.5,.18)
  # Glazed shop mug in the open spot on the counter.
  with h.at((1660,574,1012.5)):
   h.turned([(0,42),(6,47),(99,47),(102,45),(102,41),(17,41)],['Enamel','Enamel','Enamel','Tea','Tea'],20,smooth=True)
   h.cyl((0,0,83),42,6,'Beam',18)
   for a,b in [((39,0,79),(73,0,81)),((72,0,81),(69,0,31)),((69,0,31),(41,0,24))]:h.bar(a,b,8,'Enamel',10)
  # Hanging shades on rigid arms. No invisible ceiling is needed.
  for x in [-1350,507]:
   y=748
   h.box((x,1114,2511),(114,114,96),'Ink',6)
   h.bar((x,1151,2524),(x,y,2524),18,'Petrol',14)
   h.bar((x,y,2524),(x,y,2415),17,'Petrol',14);h.globe((x,y,2523),20,'Petrol')
   h.turned([(2300,146),(2312,150),(2320,150),(2403,38),(2432,32)],['Chili','Chili','Chili','Petrol'],32,(x,y),smooth=True)
   h.cyl((x,y,2302),135,15,'Lamp',32,b=4)
   h.globe((x,y,2291),37,'Light',18,1.1)
def parts_shop():
 h=building()
 mounts=install_boards(h);binder(h)
 mounts.append(setup_bench(h));props(h)
 mounts.append(dict(n=90,pos=[960,-595,0],rot=[0,0,-1.204],support='Floor',height=0))
 return h,mounts
def shop(quick=False):
 clean();fixture,mounts=parts_shop()
 group=col('00 | Room');rack=install(fixture,group)
 location=[]
 for tag in mounts:
  p=BOOK[tag['n']-1]
  g=col('Board '+p.ident+' | '+p.name)
  root=install(board(p),g,scale(tag['pos'],.001));root.rotation_euler=tag['rot']
  root['Display']=tag['support']
  location.append(dict(**tag,shape=p.cut))
 ctx.view_layer.update()
 (W/'shop.json').write_text(json.dumps(dict(mounts=location,room=fixture.spec()),indent=1))
 if not quick:glb(K/'Boardwalk-Shop.glb')
 lights=shoplights()
 if not quick:save(NATIVE/'Boardwalk-Shop.blend','The Boardwalk shop')
 else:render('counter',10)
def shoplights(w=1620,h=1220):
 g=studio((-.025,.03,1.203),(3.6,-7.83,3.85),5.91,-.15,paper='Paper',w=w,h=h)
 for x in [-1.35,.507]:point(g,(x,.747,2.211),6.15,.191)
 return g
if __name__=='__main__':shop('quick' in sys.argv)
