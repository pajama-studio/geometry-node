"""Crustacean joints, segmented tails and a retracting barnacle net."""
from shore import *
def platformlegs(b,j,x,z,w,scaleL=1,m='Crab',c='CoralTip',tip='Butter',pairs=5,move=False):
 for k in SIDES:
  for i in range(pairs):
   a=(i/(pairs-1)-.5)
   p=(x+a*.273,k*w*.68,z-.01);jnt=(p[0]+a*.094,k*(w+.041),z-.064)
   knee=(p[0]+a*.152,k*(w+.116*scaleL),z+.003+.025*sin(i*1.15))
   foot=(p[0]+a*.143-.036,k*(w+.127*scaleL),.008)
   r=(.016 if j<4 else .019)*scaleL
   with (mover(b,'Kick'+str(k)+'_'+str(i),p,lambda t,k=k,i=i:-k*(2+22*cycle(t,3,.114*i)),X)if move else b.at()):
    b.bend([p,jnt,knee],[r*1.13,r,r*.877],m)
    small(b,knee,r*1.19,c)
    mid=lerpv(knee,foot,.78)
    b.rod2(knee,mid,r*.762,c,r*.682);b.rod2(mid,foot,.684*r,tip,.0045)
    small(b,foot,.008,tip)
def shrimp(b,j):
 m,l,v,tip=[('Salmon','Crab','Peach','Cream'),('Crab','Milk','Cream','Lobster'),('Goldfish','Teak','Lemon','Wine'),('Ivy','Pacific','Electric','Velvet'),('NavyFin','Pacific','BlueFin','Milk'),('Spice','Clam','Belly','OakShell'),('ShoreSand','Clam','Bone','SeaStone')][j]
 x=-.089;z=[.255,.214,.19,.214,.163,.163,.163][j]
 w=[.081,.082,.09,.094,.132,.137,.162][j]
 h=[.104,.093,.121,.129,.128,.137,.098][j]
 # broad forebody and a series of overlapping dorsal plates.
 b.oval((x,.0,z),(.239,w,h),m,n=b.lod(22,12,8))
 b.oval((x-.066,0,z-h*.355),(.136,w*1.014,h*.559),v)
 for k in SIDES:
  b.oval((x+.013,k*w*.775,z+h*.164),(.131,w*.276,h*.381),l)
  if b.detail:
   for i in range(3):
    small(b,(x+.074-.046*i,k*w*.983,z+h*.113),(.011,.009,.021),tip)
 if j==1:shape(b,(-.315,0,z+.081),(.071,0,z+.067),.023,.021,'Milk',bow=.031)
 elif j in (0,2,4,5):
  b.rod2((-.23,0,z+.032),(-.428 if j<3 else -.348,0,z+.114),.036,l,.004)
  if b.detail:
   for a in range(4):b.rod2((-.265-.021*a,0,z+.04+.008*a),(-.294-.024*a,.002,z+.091+.009*a),.008,v,.002,7)
 # segments turn at the abdomen, terminal fan on its own hinge.
 a0=(.06,0,z)
 def bendtail(t):return [-.08,.34,.082,.095,.07,.116,.185][j]*-20+(23*pulse(t,.19,.367,.604,.825)if j==0 else 8*beat(t,2))
 with mover(b,'Abdomen',a0,bendtail,Y):
  x1=.102
  for a in range(5):
   u=a/4;w1=w*(.974-.383*u);r=.075 if j in (0,1)else .086
   z1=z+(.038 if j<3 else .017)*sin(pi*u)-(.079 if j<3 else .017)*u
   x1=.094+a*(.06 if j<3 else .071)
   with b.local((x1,0,z1),roll=(u-.28)*(49 if j<3 else 14)):
    b.oval(Z,(r,w1,h*(.847-.4*u)),m if a%2==0 or j>1 else l,n=b.lod(15,9,7),l=b.lod(7,5,3))
    if a%2==0 or b.detail:
     with b.local((.021,0,0),roll=90):
      rim(b,Z,h*(.809-.39*u),w1*.983,.008 if j!=5 else .012,v,count=b.lod(14,10,7))
   if j==0 and a<3:
    for k in SIDES:
     for side in SIDES:small(b,(x1+.016*k,.028*side,z1-h*(.832-.39*u)),.024,'Butter')
  fan=(x1+.013,0,z1)
  with mover(b,'TailFan',fan,lambda t: -15*cycle(t,3)+(-38*pulse(t,.08,.295,.651,.819) if j in (0,1)else 0),Y):
   for i in range(-2,3):
    a=i*.321
    q=plus(fan,(.159*cos(a),.18*sin(a),-.02+.007*abs(i)))
    shape(b,fan,q,.043,.014,v if i==0 else l,UP,bow=.011)
    if b.detail:b.rod2(lerpv(fan,q,.155),plus(lerpv(fan,q,.863),(0,0,.014)),.008,m,.003,6)
 platformlegs(b,j,-.062,z,w,.838 if j<4 else 1.03,m,l,tip)
 for k in SIDES:
  p=(-.247,k*w*.516,z+.027)
  eye=(-.292,k*(w*.927),z+.084)
  if j==3:eye=(-.308,k*.103,z+.188)
  with mover(b,'Eye'+str(k),p,lambda t,k=k:k*(5 if j!=3 else 23)*beat(t,2,k*.107),Y):
   b.rod2(p,eye,.023,l,.026)
   if j==3:
    b.oval(eye,(.055,.047,.064),'Turquoise')
    b.oval(eye,(.058,.049,.022),'NavyFin')
    bead(b,plus(eye,(-.023,k*.034,.012)),.023)
   else:glance(b,eye,.034 if j in (0,1,2)else .042,v,(-.562,k,.197))
  p=(-.253,k*.036,z+.039)
  b.peb(p,.028,l)
  with mover(b,'Antenna'+str(k),p,lambda t,k=k:k*(6+11*beat(t,2,.145*k)),UP):
   if j==6:
    shape(b,p,(-.569,.146*k,z+.014),.094,.026,m,UP,.034)
    for a in range(4):
     b.rod2((-.327,k*.069,z+.059),(-.499+.016*a,k*(.075+.04*a),z+.068),.011,tip,.007)
   else:
    f=.763 if j in (1,5)else .574
    if j==5:
     b.rod2(p,(-.413,.102*k,z+.181),.042,m,.022)
     for a in range(4):b.rod2((-.317-.023*a,(.051+.011*a)*k,z+.076+a*.023),(-.345-.025*a,(.087+.016*a)*k,z+.113+a*.024),.012,tip,.005,7)
    b.rodcurve([p,(-.433,k*.082,z+.261),(-f+.081,k*.261,z+.363),(-f,k*.271,z+.161)],(.013 if j!=5 else .022,.0048),l,b.lod(10,6,4))
    whisk(b,p,(-.376,k*.137,z+.057),(-.485,k*.177,z-.037),.008,tip,.32)
  if j in (2,3,4):
   r=(-.177,k*w*.791,z-.025);q=(-.254,k*(w+.089),z-.05);u=(-.387,k*(w+.105),z-.022)
   b.bend([r,q,u],[.043,.032,.037],m)
   small(b,q,.041,l)
   if j==3:
    with mover(b,'Spring'+str(k),u,lambda t,k=k:83*pulse(t,.4+.102*k,.458+.102*k,.547+.102*k,.802+.102*k),Y):
     p=plus(u,(.033,k*.003,.152))
     shape(b,u,p,.041,.047,'Sea',Y,.012)
     b.oval(p,(.053,.048,.064),'Spice')
     b.oval(plus(p,(-.026,.002,.019)),(.044,.05,.044),'Tentacle')
   else:
    reach=.296 if j==2 and k<0 else .134 if j==2 else .317 if k<0 else .271
    with b.local(u,yaw=-k*75):
     claw(b,Z,k,reach,lambda t,k=k:k*8*beat(t,2,k*.12),lambda t,k=k:-k*(33*(1-pulse(t,.363,.431,.57,.851))if j==2 else 24*cycle(t,2,k*.25)),l,m,tip,1.086 if k<0 else .812,'Pinch'+str(k),spines=3 if j==4 else 0)
 if j==5:
  for i in range(5):
   x=-.197+.048*i
   for k in SIDES:b.rod2((x,k*.069,z+.062),(x-.031,k*.109,z+.161-.009*i),.026,m,.004)
def hopper(b):
 for a in range(6):
  u=a/5;x=.312*u-.159;z=.157+.176*sin(u*2.744+.139)
  b.oval((x,0,z),(.101,.094-.026*u,.119-.036*u),'Apricot'if a%2 else 'Spice')
 for k in SIDES:
  glance(b,(-.205,k*.076,.207),.041,'Belly',(-.47,k,.25))
  p=(-.22,k*.05,.197)
  with mover(b,'Feel'+str(k),p,lambda t,k=k:16*beat(t,3,.13*k),UP):whisk(b,p,(-.295,k*.177,.417),(-.409,k*.149,.296),.009,'Teak')
  for j in range(3):
   base=(-.193+j*.064,k*.061,.193+j*.017)
   joint=(-.149+.067*j,.117*k,.138)
   foot=(-.189+.085*j,k*.124,.009)
   b.bend([base,joint,foot],[.015,.012,.008],'Cinnamon');small(b,foot,.009,'Spice')
 p=(.169,0,.25)
 with mover(b,'Fold',p,lambda t:-31*cycle(t,2),Y):
  for j in range(4):
   b.oval((.188+.043*sin(j*.88),0,.247-.046*j),(.072,.079-.007*j,.059),'Amber'if j%2 else 'Crab')
  for k in SIDES:
   p=(.211,k*.036,.123)
   with mover(b,'Knee'+str(k),p,lambda t,k=k:31*beat(t,2,.062*k),X):
    shape(b,p,(.273,k*.09,.214),.033,.025,'Rust',Y)
    shape(b,(.265,k*.09,.2),(.365,k*.171,.133),.015,.01,'Apricot',UP,.021)
def crawler(b):
 for j in range(7):
  u=j/6;x=-.236+.483*u
  with b.local((x,0,.064+.026*sin(u*pi)),roll=(u-.5)*22):
   b.oval(Z,(.101,.157-.054*abs(2*u-1),.079),'DampRock' if j%2 else 'SeaStone')
   if b.detail:small(b,(0,0,.077),(.03,.022,.009),'LimePeel')
  for k in SIDES:
   p=(x,k*.066,.088);f=(x-.032,k*(.216-.044*abs(2*u-1)),.008)
   b.bend([p,(x+.013,k*.154,.074),f],[.021,.018,.006],'SeaGrape');small(b,f,.008,'Bottle')
 for k in SIDES:
  glance(b,(-.276,k*.083,.106),.033,'Apricot',(-1,k,.28))
  with mover(b,'Probe'+str(k),(-.269,k*.041,.104),lambda t,k=k:k*22*beat(t,2,.168*k),UP):
   b.bend([(-.269,k*.041,.104),(-.362,k*.081,.135),(-.396,k*.177,.052),(-.439,k*.22,.041)],[.013,.011,.008,.004],'Teak')
  shape(b,(.261,k*.042,.071),(.417,k*.104,.055),.024,.013,'DampRock',UP,.025)
def barnacle(b):
 stone(b,Z,(.271,.236,.087),'DampRock',19)
 b.lathe((0,0,.048),[(0,.171),(.024,.17),(.203,.092),(.225,.085),(.217,.068),(.067,.064)],'Clam',n=13)
 for j in range(8):
  with b.local((0,0,.071),yaw=45*j):
   shape(b,(.163,0,.0),(.074,0,.209),.063,.024,'Oyster'if j%2 else 'Bone',X,.009,form=[(0,.992),(.32,1.),(.742,.844),(1.,.44)])
 b.disc((0,0,.153),.08,.061,'OakShell',UP)
 f=lambda t:pulse(t,.103,.26,.689,.836)
 for k in SIDES:
  p=(k*.073,0,.255)
  with mover(b,'Valve'+str(k),p,lambda t,k=k:63*k*f(t),Y):
   shape(b,p,(k*.0,0,.312),.07,.021,'Porcelain',UP,.023)
 with mover(b,'Net',(0,0,.211),lambda t:21*beat(t,3)*f(t),X,move=lambda t:(0,0,-.036+.084*f(t)),size=lambda t:(.291+.709*f(t),.26+.74*f(t),.238+.762*f(t))):
  b.rod2((0,0,.053),(0,0,.272),.024,'OakShell',.019)
  for j in range(9):
   a=-1.152+j*.286;p=(0,0,.251);q=(.187*sin(a),0,.251+.188*cos(a))
   b.bend([p,(.091*sin(a),-.058,.251+.118*cos(a)),q],[.013,.008,.004],'Goldfish',6)
   if b.detail:
    for k in SIDES:b.rod2(lerpv((.091*sin(a),-.058,.251+.118*cos(a)),q,.49),plus(q,(.019*k,-.01,-.011)),.0048,'Rust',.0025,5)
def make(b,j):
 if j<7:
  with b.local(Z,yaw=48):shrimp(b,j)
 elif j==7:
  with b.local(Z,yaw=27):hopper(b)
 elif j==8:
  with b.local((0,0,.01526),yaw=42):crawler(b)
 else:barnacle(b)

