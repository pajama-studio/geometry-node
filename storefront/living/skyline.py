"""The skyline · five complete rides, each on its own foundation."""
from marquee import *
def assemble(b,j):[sundown,shoal,teacups,corsair,tower][j](b)
def bucket(b,p,m,j):
 # A pivoted painted cabin. The cross axle lives on the wheel, the roof hangs freely below it.
 x,y,z=p
 with b.local(p):
  b.disc(Z,.068,.318,'Brass',Y)
  b.rod2((0,0,-.219),(0,0,.005),.046,'SunCream')
  b.lathe((0,0,-.249),[(0,.333),(.028,.352),(.054,.34),(.123,.173),(.152,.078)],['Gold',m,m,'Brass'])
  b.lathe((0,0,-.919),[(0,.164),(.044,.211),(.124,.272),(.235,.307),(.288,.318),(.317,.314),(.324,.27),(.223,.241),(.119,.17)],[m,m,m,m,'Gold','SunCream',m,'SeatHide'])
  for i in range(4):
   with b.local(Z,yaw=45+90*i):
    b.rod2((.257,0,-.641),(.29,0,-.216),.013,'Brass')
  b.chamfer((0,.044,-.717),(.407,.237,.108),'SeatHide',.053,.026)
  b.plate((0,.151,-.614),(.379,.072,.236),'SeatHide',.051,.022)
  for k in SIDES:
   b.disc((0,.301*k,-.699),.088,.031,'SunCream',Y)
   if b.detail:b.star((0,.324*k,-.703),.063,.019,m)
def sundown(b):
 h=platform(b,5.671,2.335,.231,'SeaBlue','Brass','Honey')
 R=2.137;H=3.419;p=(0,0,H)
 for k in SIDES:
  for j in SIDES:
   a=(j*1.29,.958*k,.283);c=(0,.816*k,H)
   b.chamfer((a[0],a[1],h+.052),(.551,.322,.133),'PierRed',.075,.013)
   b.rod2(a,c,.104,'SeaBlue',.083)
   for f in [.043,.112,.747]:b.disc(lerpv(a,c,f),.118,.087,'Gold',sub(c,a))
  b.rod2((-1.245,.953*k,.429),(1.245,.953*k,.429),.04,'CherryPaint')
  b.disc((0,.808*k,H),.244,.189,'SeaBlue',Y,bev=.029)
 axle(b,(0,-.991,H),(0,.99,H),.109)
 token(b,(0,-1.067,H),.312)
 for i in [-1,1]:
  x=i*1.849
  for a in range(4):
   xx=x+.224*i*a
   b.disc((xx,-.902,.427),.022,.42,'CherryPaint',UP)
   b.peb((xx,-.902,.636),.04,'Gold')
  b.rod2((x,-.902,.59),(x+.672*i,-.902,.59),.021,'SeaBlue')
 spinning=lambda t:360*t-3.2*beat(t,1)
 with active(b,'SkyWheel',p,spinning,Y):
  b.disc(p,.271,1.224,'PierRed',Y,bev=.036)
  for k in SIDES:
   y=k*.536
   b.loop((0,y,H),R,.047,'PierRed',Y)
   b.loop((0,y,H),R-.214,.039,'Gold',Y)
   b.loop((0,y,H),.712,.031,'SunCream',Y)
   for j in range(16):
    a=TAU*j/16;dx=sin(a);dz=cos(a)
    b.rod2((dx*.168,y,H+.168*dz),((R-.012)*dx,y,H+(R-.012)*dz),.031 if j%2==0 else .019,'Pond' if j%2==0 else 'SeaBlue')
    b.disc((dx*R,y,H+dz*R),.091,.109,'Brass',Y)
    if b.detail:
     for e in range(3):
      aa=a+e*TAU/48;di=sin(aa);dj=cos(aa)
      b.bead((di*R,y+k*(.065 if e==0 else .046),H+dj*R),.044,'SunCream')
  for j in range(8):
   a=TAU*j/8;P0=(R*sin(a),0,H+R*cos(a))
   b.disc(P0,.039,1.119,'Iron',Y)
   m=['PierRed','HoneyGold','Pond','ConeBlue','PierRed','IceGreen','HoneyGold','Pond'][j]
   with active(b,'Cabin'+str(j+1),P0,lambda t:-spinning(t),Y):
    bucket(b,P0,m,j)
def flying_fish(b,m):
 # The fish nose points down the local positive X axis. Side fins leave room for the saddle.
 b.oval((0,0,-.004),(.429,.193,.204),m)
 b.oval((.042,0,-.091),(.346,.168,.135),'SunCream')
 for k in SIDES:
  b.peb((.283,k*.132,.064),.048,'SunCream')
  b.peb((.295,k*.164,.066),.026,'Night')
  with b.local((-.41,0,.074*k),roll=k*33):
   b.oval(Z,(.224,.071,.079),m)
  with b.local((-.061,k*.181,.023),yaw=-k*29,roll=20):
   b.oval(Z,(.178,.117,.03),'IceGreen')
  b.rod2((.166,.092*k,.117),(.194,.127*k,.308),.017,'Gold')
 b.disc((.191,0,.309),.019,.347,'SeatHide',Y)
 b.chamfer((-.092,0,.164),(.303,.298,.094),'SeatHide',.077,.026)
def shoal(b):
 band(b,0,1.673,.163,'SeaBlue')
 b.disc((0,0,.586),.14,.982,'Brass',UP,bev=.028)
 with active(b,'Roundabout',(0,0,.236),lambda t:-360*t,UP):
  band(b,.152,1.558,.117,'PierRed','SunCream')
  b.disc((0,0,.275),1.51,.03,'Honey',UP,bev=.009)
  b.lathe((0,0,.268),[(0,.452),(.161,.496),(.338,.395),(.423,.326),(1.555,.322),(1.731,.47),(1.864,.449)],['Pond','Pond','Gold','Midnight','Gold','Pond'])
  for j in range(5):
   with b.local(Z,yaw=-90+72*j):
    x=1.107
    b.rod2((x,0,.274),(x,0,2.214),.027,'Brass')
    for a in [.321,1.97]:b.disc((x,0,a),.054,.096,'SunCream',UP)
    with active(b,'FlyingFish'+str(j+1),(x,0,.733),move=lambda t,j=j:(0,0,.287*cycle(t,2+j%2,.276*j))):
     with b.local((x,0,.733),yaw=-90):
      flying_fish(b,['PierRed','HoneyGold','Pond','VioletInk','Balloon'][j])
    with b.local((.33,0,1.356),yaw=90):
     b.plate(Z,(.252,.053,.85),'Rose',.093,.009)
     b.plate((0,-.029,0),(.225,.031,.809),'SunCream',.089,.009)
     b.star((0,-.049,.196),.079,.026,'Pond')
  tent(b,(0,0,2.043),1.662,.695,'PierRed')
  hoop(b,(0,0,2.006),1.503,1.588,.154,'SeaBlue')
  for i in range(12):
   with b.local(Z,yaw=i*30):
    b.oval((0,-1.566,1.955),(.161,.063,.104),'HoneyGold'if i%2 else 'SunCream')
    if b.detail:b.star((0,-1.628,1.954),.071,.015,'PierRed')
def teacups(b):
 band(b,0,1.714,.148,'Midnight')
 b.disc((0,0,.178),.317,.148,'Brass',UP)
 with active(b,'ServingTray',(0,0,.194),lambda t:360*t,UP):
  band(b,.144,1.661,.092,'Pond','IceGreen')
  hoop(b,(0,0,.243),.536,.573,.031,'SunCream')
  # An immobile teapot on the rotating table is its central hub.
  b.lathe((0,0,.229),[(0,.193),(.073,.201),(.174,.328),(.282,.36),(.427,.307),(.525,.171),(.551,.197),(.579,.167),(.619,.075)],['Gold','SunCream','PearlPaint','PearlPaint','SunCream','PierRed','PierRed','PierRed'])
  b.peb((0,0,.892),.056,'Gold')
  b.bend([(.221,0,.428),(.32,0,.509),(.421,0,.754),(.485,0,.795)],[.114,.093,.052,.049],'SunCream')
  b.arc((-.315,0,.534),X,UP,.159,.161,.035,'PierRed',72,293,n=24)
  for i in range(3):
   with b.local(Z,yaw=120*i-90):
    q=(1.139,0,.321)
    b.disc((q[0],0,.277),.199,.102,'Gold',UP,bev=.024)
    spin=lambda t,i=i:(-1 if i==1 else 1)*(720*t+28*beat(t,2,.342*i))
    with active(b,'Cup'+str(i+1),q,spin,UP):
     with b.local(q):
      m=['PierRed','HoneyGold','ConeBlue'][i]
      b.lathe(Z,[(-.017,.431),(.029,.513),(.057,.511),(.084,.315),(.137,.293),(.287,.417),(.404,.445),(.532,.447),(.611,.46),(.641,.428),(.635,.406),(.244,.342),(.181,.248)],[m,'Gold','SunCream','Gold',m,m,'SunCream',m,'Gold','SunCream','PearlPaint','SeatHide'])
      b.arc((.411,0,.404),X,UP,.149,.134,.034,m,-99,106,n=b.lod(25,15,10))
      b.chamfer((0,.112,.256),(.431,.287,.134),'SeatHide',.091,.025)
      b.plate((0,.26,.433),(.466,.095,.355),'CherryPaint',.077,.022)
      for j in range(8):
       with b.local(Z,yaw=j*45):
        b.disc((0,-.446,.469),.043,.019,m,Y,bev=.003)
def corsair(b):
 h=platform(b,4.381,2.198,.204,'SeaBlue','Brass','Teak')
 top=2.948
 for k in SIDES:
  y=k*.817
  for j in SIDES:
   q=(j*1.032,k*.886,.272)
   b.chamfer(q,(.525,.331,.198),'PierRed',.069,.019)
   b.rod2(q,(0,y,top),.118,'SeaBlue',.083)
  ring_axis(b,(0,y,top),.227)
 b.disc((0,0,top),.074,1.913,'Brass',Y)
 token(b,(0,-.988,top),.257)
 with active(b,'Pendulum',(0,0,top),lambda t:52*beat(t,2),Y):
  for k in SIDES:
   y=k*.423
   b.disc((0,y,top),.138,.105,'PierRed',Y)
   for j in SIDES:b.rod2((0,y,top),(.872*j,y,.916),.037,'Brass')
  # Waterlines of a clinker hull with a high bow and transom.
  rings=[]
  for w,d,z in [(.705,.277,.503),(.896,.398,.592),(1.018,.461,.746),(1.114,.492,.876),(1.124,.505,.951),(1.097,.444,.957),(.888,.355,.688)]:
   rings.append([(w*u,d*v,z+.21*u**4*(z-.457)/.515)for u,v in circ(b.lod(44,22,14))])
  b.loft(rings,['SeatHide','Chestnut','PierRed','Gold','SeaBlue','Teak'],True)
  for k in SIDES:
   b.disc((.872*k,0,.911),.053,.945,'Brass',Y)
   for j in SIDES:b.disc((.872*k,.435*j,.911),.072,.071,'Gold',Y)
  for x in [-.491,0,.491]:
   b.chamfer((x,0,.771),(.255,.764,.144),'SunCream',.048,.016)
  for j in SIDES:
   for i in [-1,0,1]:
    b.disc((.427*i,.454*j*(.899 if i else 1),.815),.081,.144,'Brass',Y)
    b.disc((.427*i,.529*j*(.922 if i else 1),.815),.059,.058,'SeaBlue',Y)
   b.rod2((1.047*j,0,.917),(1.208*j,0,1.329),.041,'Honey')
   b.peb((1.209*j,0,1.339),.093,'Gold')
  bunting(b,(1.027,0,1.034),.697,0)
def tower(b):
 h=platform(b,1.866,1.538,.196,'Pond','Gold','Honey')
 H=4.113
 b.plate((0,.161,2.109),(.391,.519,3.861),'SeaBlue',.068,.014)
 for k in SIDES:
  x=.336*k
  b.rod2((x,.09,h-.021),(x,.09,H),.056,'Brass')
  for z in [.321,4.029]:
   b.chamfer((x,.092,z),(.321,.363,.154),'PierRed',.066,.016)
  for j in range(4):
   b.disc((x,.09,.413+.044*j),.122-.005*j,.054,'Steel'if j%2 else 'Iron',UP,bev=.009)
  b.rod2((.676*k,-.311,h-.013),(.676*k,-.311,.411),.058,'Iron')
  b.disc((k*.676,-.311,.425),.113,.082,'RubberBlack',UP)
 for i in range(9):b.plate((0,-.109,.665+.354*i),(.28,.048,.161),'IceGreen' if i%2 else 'Pond',.041,.007)
 b.chamfer((0,.1,4.144),(1.354,.854,.207),'Midnight',.121,.031)
 for j in range(5):
  b.oval(((j-2)*.192,-.268,4.308+.113*cos(1.336*(j-2))),(.243,.152,.215),'SunCream')
 b.disc((0,-.394,4.252),.119,.149,'Brass',Y)
 token(b,(0,-.475,4.252),.217)
 z=.554
 f=lambda t:seqkey(t,(0,0),(.095,.061),(.442,2.454),(.528,2.454),(.67,.002),(.747,.249),(.819,.008),(.916,.047),(1,0))
 with active(b,'CloudBench',(0,0,z),move=lambda t:(0,0,f(t))):
  b.chamfer((0,-.437,z), (1.511,.587,.166),'PierRed',.122,.023)
  b.plate((0,-.209,z+.251),(1.421,.121,.625),'SeaBlue',.115,.031)
  for k in SIDES:
   b.sleeve((.336*k,.09,z+.211),.057,.119,.359,'Pond',UP,bead=.009)
   b.rod2((.336*k,.092,z+.261),(.336*k,-.215,z+.261),.054,'Brass')
   with b.local((.34*k,-.329,z)):
    b.chamfer((0,-.079,.103),(.523,.371,.097),'SeatHide',.093,.026)
    b.bend([(-.196,.151,.461),(-.19,-.196,.277),(.19,-.196,.277),(.196,.151,.461)],.033,'Gold')

