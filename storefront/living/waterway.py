"""Three travelling paths, an articulated ride, and a fishing game."""
from marquee import *
def assemble(b,j):[dodgems,coaster,rocket,ducks,whale][j](b)
def car(b,p,m):
 with b.local(p):
  b.chamfer((0,0,.091),(.903,.537,.157),'Carbon',.247,.046)
  b.chamfer((0,0,.162),(.818,.495,.133),m,.232,.044)
  b.chamfer((.242,0,.227),(.311,.438,.116),m,.115,.041)
  b.chamfer((-.084,0,.208),(.393,.379,.095),'SeatHide',.091,.021)
  with b.local((-.256,0,.31),yaw=90,tip=15):
   b.plate(Z,(.431,.116,.317),'SunCream',.106,.031)
  for k in SIDES:
   b.disc((.387,.128*k,.191),.063,.034,'Gold',X)
   b.disc((.402,.128*k,.191),.042,.021,'SunCream',X)
   b.disc((-.383,.101*k,.187),.048,.037,'FloatRed',X)
  b.rod2((.207,0,.215),(.133,0,.399),.021,'Brass')
  b.loop((.133,0,.399),.108,.014,'Carbon',(-.075,0,.18))
  b.rod2((.133,-.104,.399),(.133,.104,.399),.012,'Nickel')
  b.rod2((-.347,0,.179),(-.351,0,1.609),.011,'Brass')
  b.disc((-.351,0,1.609),.052,.051,'Nickel',UP)
  b.oval((-.351,0,1.368),(.053,.053,.101),m)
def dodgems(b):
 platform(b,4.321,2.977,.168,'Pond','Gold','Midnight')
 b.chamfer((0,0,.155),(4.115,2.818,.069),'ThinSteel',.377,.017)
 for k in SIDES:
  b.block((k*2.058,0,.218),(.11,2.766,.137),'SeatHide',.024)
  b.block((0,k*1.382,.23),(4.092,.124,.153),'SeaBlue',.023)
  for j in SIDES:
   p=(k*2.016,j*1.379)
   b.disc((*p,.998),.062,1.727,'PierRed',UP)
   for z in [.296,1.784]:b.disc((*p,z),.091,.169,'Brass',UP)
  b.chamfer((0,k*1.378,1.901),(4.316,.168,.231),'SeaBlue',.078,.017)
  for j in range(9):stud=(.405*(j-4),1.469*k,1.906);b.disc(stud,.049,.052,'SunCream'if j%2 else 'HoneyGold',Y)
  b.chamfer((k*2.045,0,1.891),(.16,2.724,.156),'CherryPaint',.051,.019)
 b.chamfer((0,0,1.814),(4.219,2.773,.021),'Glazing',.108,.004)
 # A roof contact foil carries two spring shoes.
 for j in range(9):b.rod2(((j-4)*.403,-1.377,1.839),((j-4)*.403,1.377,1.839),.018,'Brass')
 for k in SIDES:
  # Start side by side at the pass and turn away from the other machine.
  a=lambda t,k=k:TAU*t+.178*k*beat(t)
  path=lambda t,k=k,a=a:(k*(.991-.644*cos(a(t))),k*.796*sin(a(t)),.175)
  heading=lambda t,k=k,a=a:90-360*t-.178*k*beat(t)/DEG+(180 if k<0 else 0)
  with active(b,'Dodgem'+str(k),Z,heading,UP,move=path):
   car(b,Z,'PierRed'if k<0 else 'HoneyGold')
def coaster(b):
 band(b,0,1.981,.142,'SeaBlue','Honey')
 b.disc((0,0,.154),1.885,.041,'IceGreen',UP)
 radius=1.592
 z=lambda a:.901+.314*sin(2*a)+.164*cos(a)+.075*sin(3*a)
 slope=lambda a:(.628*cos(2*a)-.164*sin(a)+.225*cos(3*a))/radius
 def point(a,r):return(r*cos(a),r*sin(a),z(a))
 for delta in [-.125,.125]:
  n=b.lod(144,96,64)
  b.rope([point(TAU*i/n,radius+delta)for i in range(n)],.036,'PierRed',b.lod(10,7,5),closed=True)
 for i in range(32):
  a=TAU*i/32;x,y,h=point(a,radius)
  with b.local((x,y,h),yaw=a/DEG):
   b.rod2((-.178,0,-.042),(.178,0,-.042),.027,'Gold')
   if i%2==0:
    b.rod2((0,0,.14-h),(0,0,-.04),.055,'SeaBlue')
    b.disc((0,0,.196-h),.101,.074,'SunCream',UP)
 b.lathe((0,0,.157),[(0,.298),(.056,.321),(.126,.182),(.533,.142),(.847,.124),(.951,.157),(1.045,.145)],['SeaBlue','Gold','SunCream','PierRed','SunCream','Midnight'])
 b.disc((0,0,1.289),.124,.202,'LightBulb',UP)
 tent(b,(0,0,1.387),.192,.172,'PierRed','PierRed',6)
 with active(b,'RailOrbit',Z,lambda t:360*t,UP):
  for j in range(3):
   a=-j*TAU/16
   with b.local(Z,yaw=a/DEG):
    with active(b,'Hill'+str(j+1),(radius,0,0),move=lambda t,a=a:(0,0,z(TAU*t+a)+.098)):
     with b.local((radius,0,0),yaw=90):
      with active(b,'Bogie'+str(j+1),Z,lambda t,a=a:-math.atan(slope(a+t*TAU))/DEG,Y):
       for k in SIDES:
        b.disc((0,k*.125,0),.079,.076,'Carbon',Y)
        b.disc((0,k*.165,0),.045,.015,'Gold',Y)
       b.disc(Z,.024,.331,'Brass',Y)
       b.chamfer((0,0,.103),(.492,.379,.12),['PierRed','SeaBlue','HoneyGold'][j],.074,.021)
       b.chamfer((-.024,0,.165),(.344,.326,.062),'SeatHide',.071,.014)
       with b.local((-.162,0,.269),yaw=-90):b.plate(Z,(.351,.066,.247),'SunCream',.073,.016)
       b.rod2((.168,-.145,.147),(.168,-.145,.28),.018,'Brass')
       b.rod2((.168,.145,.147),(.168,.145,.28),.018,'Brass')
       b.disc((.168,0,.271),.021,.321,'Gold',Y)
       if j==0:b.disc((.243,0,.134),.069,.047,'SunCream',X)
def rocket(b):
 band(b,0,2.058,.182,'SeaBlue')
 b.disc((0,0,.184),1.928,.027,'ThinSteel',UP)
 b.lathe((0,0,.183),[(0,.71),(.117,.694),(.231,.466),(.554,.314),(.644,.292),(.838,.198),(.998,.19)],['PierRed','Gold','Pond','Gold','SeaBlue','Brass'])
 with active(b,'Beacon',(0,0,1.149),lambda t:360*t,UP):
  b.disc((0,0,1.201),.331,.317,'CherryPaint',UP)
  b.lathe((0,0,1.341),[(0,.271),(.41,.203),(.521,.245),(.811,.211),(.912,.271),(1.341,.03)],['SunCream','Brass','CounterLight','Gold','PierRed'])
  b.peb((0,0,2.681),.066,'HoneyGold')
  for i in range(3):
   with b.local(Z,yaw=i*120):
    p=(.37,0,1.196);q=(1.492,0,1.196)
    b.disc(p,.119,.266,'SeatHide',Y)
    f=lambda t,i=i:21*beat(t,2,i/3)-5
    with active(b,'LaunchArm'+str(i+1),p,f,Y):
     b.rod2(p,q,.066,'SeaBlue')
     b.disc((.37,0,1.196),.077,.313,'Brass',Y)
     b.disc(q,.081,.117,'Gold',Y)
     with active(b,'Rocket'+str(i+1),q,lambda t,f=f:-.68*f(t),Y):
      with b.local(q):
       m=['PierRed','VioletInk','SeaBlue'][i]
       with b.local((0,0,.226),tip=-90):
        b.lathe(Z,[(-.557,.206),(-.498,.146),(-.431,.206),(-.309,.227),(.248,.226),(.298,.22),(.412,.181),(.558,.075),(.607,.013)],['Night','Gold','SunCream',m,'Brass','SunCream',m,m])
       for k in SIDES:
        b.oval((k*.247,-.302,.171),(.171,.226,.051),'HoneyGold')
        b.disc((k*.204,.117,.277),.113,.059,'Gold',X)
        b.disc((k*.232,.117,.277),.087,.018,'LightBulb',X)
       b.oval((0,-.303,.421),(.067,.151,.186),'SunCream')
def duck(b,p,m):
 with b.local(p):
  b.oval(Z,(.144,.218,.094),m)
  b.oval((0,.117,.122),.116,m)
  b.oval((0,.226,.104),(.074,.079,.031),'PierRed')
  for k in SIDES:
   b.oval((.123*k,-.019,.037),(.044,.132,.064),'SunCream')
   b.peb((k*.078,.197,.155),.019,'Midnight')
  b.oval((0,-.186,.075),(.069,.083,.072),m)
  b.loop((0,.117,.269),.058,.012,'Brass',Y)
def ducks(b):
 band(b,0,1.144,.438,'Pond')
 b.disc((0,0,.472),1.059,.1,'WaterGlint',UP)
 hoop(b,(0,0,.514),1.019,1.106,.169,'PierRed')
 b.disc((0,0,.651),.202,.336,'Brass',UP)
 b.chamfer((.042,0,.848),(.51,.369,.191),'Midnight',.091,.021)
 def arm(t):return 9+29*cycle(t,2)
 with active(b,'Rod',(.039,0,.969),lambda t:-arm(t),Y):
  b.disc((.039,0,.969),.073,.188,'Gold',Y)
  b.rod2((-.073,0,.969),(.788,0,.969),.027,'Honey',.014)
  q=(.788,0,.969)
  with active(b,'Hook',q,arm,Y):
   b.rod2(q,(.788,0,.872),.007,'Hemp')
   b.arc((.788,0,.831),X,UP,.046,.047,.009,'Brass',-204,95,n=21)
 with active(b,'Channel',Z,lambda t:360*t,UP):
  for j in range(6):
   with b.local(Z,yaw=60*j):
    with active(b,'Duck'+str(j+1),(.72,0,.568),lambda t,j=j:9*beat(t,3,j*.126),X,move=lambda t,j=j:(0,0,.023*beat(t,3,j*.173))):
     duck(b,(.72,0,.568),'SunCream'if j==3 else 'HoneyGold')
def whale(b):
 platform(b,3.049,1.643,.193,'Pond','Gold','Tea')
 b.chamfer((0,0,.232),(2.917,1.516,.103),'Pond',.212,.021)
 for j in range(2):
  for i in range(9):
   k=i-4;x=k*.314
   b.oval((x,-.723+.058*j,.253),(.183,.038,.101+.052*cos(i*.913+j*2)),'SunCream'if j==1 else 'IceGreen')
 b.oval((-.412,.225,.51),(.867,.469,.261),'SeaBlue')
 b.oval((.292,.238,.427),(.768,.516,.183),'SunCream')
 for k in SIDES:
  with b.local((-1.183,.264,.774+.135*k),roll=k*36):
   b.oval(Z,(.322,.114,.107),'ConeBlue')
 b.rod2((-1.111,.226,.411),(-1.269,.254,.806),.089,'SeaBlue')
 p=(-.786,.231,.734)
 b.disc(p,.108,1.091,'Brass',Y)
 for k in SIDES:b.disc((-.786,.231+.549*k,.734),.075,.022,'SunCream',Y)
 with active(b,'WhaleJaw',p,lambda t:-23*pulse(t,.088,.271,.669,.877),Y):
  b.oval((-.008,.198,.991),(1.012,.482,.36),'ConeBlue')
  for k in SIDES:
   b.oval((.451,.198+.422*k,1.031),(.121,.045,.13),'SunCream')
   b.peb((.474,.198+.456*k,1.044),.073,'Midnight')
   b.oval((-.29,.198+.419*k,.862),(.272,.149,.081),'SeaBlue')
  for i in range(4):
   x=.211+i*.184
   b.oval((x,-.083,.807+.11*i/4),(.08,.066,.109),'SunCream')
 for k in SIDES:b.rod2((-1.341,-.48+.086*k,.308),(1.341,-.48+.086*k,.308),.027,'Brass')
 with active(b,'Skiff',Z,move=lambda t:(-.954+1.899*rise(t),0,0)):
  b.chamfer((0,-.48,.387),(.603,.22,.135),'PierRed',.115,.034)
  b.chamfer((0,-.48,.456),(.614,.229,.051),'Gold',.116,.011)
  b.oval((.151,-.48,.476),(.123,.101,.074),'CherryPaint')
  b.plate((-.138,-.48,.517),(.116,.213,.133),'SunCream',.034,.011)

