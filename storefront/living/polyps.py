"""Suspension feeders. The two pelagic bells pulse at different tempos."""
from shore import *
def anemone(b,j,idx=0):
 # Collar stays on the rock, central tentacles collapse first.
 pre='Crown'+str(idx)
 light=j==0
 z=.337 if light else .142
 r=.118 if light else .151
 m,c,tip=[('ShellInside','Cream','Butter'),('DeepRed','Crab','Salmon'),('Lobster','CoralTip','Peach')][j]
 b.lathe(Z,[(0,r*.897),(.014,r*1.119),(.043,r*1.016),(z*.624,r*.843),(z-.032,r*.955),(z-.008,r*1.04),(z,r*.959),(z-.011,r*.7),(z-.039,r*.618)],[c,m,m,m,c,'Pale',m,'Coffee'],n=b.lod(24,16,9))
 skin=trace_skin(b)
 n=15 if b.detail else 9
 for i in range(n):
  a=i*TAU/n
  d=(cos(a),sin(a),0)
  if light:
   p=skin((0,0,.032),d);q=skin((0,0,z-.019),d)
   u=skin((0,0,z*.612),d)
   b.bend([p,u,q],[.013,.012,.014],'Cream')
  else:
   for v in ([.031,.062,.095]if j==2 else[.091]):
    small(b,skin((0,0,v),d),.012,'LightBulb' if j==2 else 'BlueFin')
 def close(t):return cycle(t,1,idx*.218)**2 if j==2 else pulse(t,.12,.428,.571,.885)
 with mover(b,pre,(0,0,z-.046),None,size=lambda t:(1-.522*close(t),1-.522*close(t),1-.803*close(t))):
  b.oval((0,0,z-.021),(r*.889,r*.889,.044),c)
  b.oval((0,0,z+.006),(.054,.054,.032),'Lobster' if j==1 else tip)
  b.loop((0,0,z+.029),.03,.009,m,UP)
  for layer in range(3 if light else 2):
   nn=[17,13,8][layer] if b.detail else [12,8,6][layer]
   for i in range(nn):
    with b.local(yaw=i*360/nn+37*layer):
     p=(r*(.723-.227*layer),0,z-.011)
     d=.114-.031*layer
     h=(.156 if light else .089)+(.046 if light else .027)*layer+.016*sin(i*2.47)
     with mover(b,pre+'Bloom'+str(layer)+'x'+str(i),p,lambda t,i=i:6*beat(t,2,i/nn)-23*close(t),Y):
      q=plus(p,(d,-.036,h))
      b.bend([p,plus(p,(.036,0,.591*h)),plus(p,(d*.722,.0,h*.862)),q],[.019,.022,.016,.011],m if layer==1 else c,b.lod(7,5,4))
      small(b,q,.017 if light else .023,tip)
      if light and b.detail:
       for k in SIDES:
        v=plus(q,(-.011,.033*k,.036));b.rod2(q,v,.01,'Milk',.004,5)
        pin(b,v,.01,'Peach')
def tube_fan(b):
 b.lathe(Z,[(0,.12),(.036,.137),(.061,.092),(.189,.066),(.265,.061),(.297,.071),(.32,.07),(.329,.057),(.327,.047),(.213,.047)],['Teak','Clam','Dune','Bone','Cinnamon','Dune','Cream','Teak','OakShell'])
 for i in range(3):rim(b,(0,0,.109+.036*i),.082-i*.006,.082-i*.006,.011,'ShoreSand')
 b.oval((0,0,.237),(.053,.053,.033),'Chocolate')
 close=lambda t:pulse(t,.276,.348,.516,.86)
 with mover(b,'Withdraw',(0,0,.269),None,size=lambda t:(1-.918*close(t),1-.811*close(t),1-.913*close(t))):
  b.rod2((0,0,.251),(0,0,.361),.036,'Clam')
  for k in SIDES:
   p=(0,0,.342)
   with mover(b,'Fan'+str(k),p,lambda t,k=k:k*(18*close(t)+9*beat(t,2)),Y):
    for j in range(14 if b.detail else 9):
     a=(j*(5.623 if b.detail else 9.144)+7)*DEG
     v=(.313+.044*sin(a*2))
     q=(k*v*cos(a),.042*sin(a*4),.342+v*sin(a))
     striped(b,p,q,.009,.013,['Poppy','Belly','Crab','CoralTip','Peony','Spice','Cream','Salmon','Spice','Bone'],5)
     if b.detail:
      for u in [.46,.583,.761,.916]:
       r=lerpv(p,q,u)
       b.rod2(r,plus(r,(-k*.033*sin(a),-.006,.033*cos(a))),.005,'Peach' if u<.5 else 'Poppy',.002,5)
def spiral(b):
 stone(b,(0,0,0),(.367,.263,.181),'DampRock',8441,'Marsh')
 for k in SIDES:
  p=(k*.108,.027*k,.192)
  close=lambda t,k=k:pulse(t,.17+.04*k,.342+.048*k,.604,.896)
  b.oval(plus(p,(0,0,-.029)),(.098,.098,.035),'Sargasso')
  with mover(b,'Tuck'+str(k),p,None,size=lambda t:(1-.833*close(t),1-.833*close(t),1-.951*close(t))):
   h=.29-.046*k
   b.rod2(p,plus(p,(0,0,h)),.023,'Bone',.009)
   with b.local(p):
    n=36 if b.detail else 24
    for j in range(n):
     t=j/(n-1)
     with b.local((0,0,t*h),yaw=j*972./n):
      r=.175-.115*t
      c=('Lemon' if j%4<2 else 'Goldfish')if k<0 else('BlueFin' if j%4<2 else 'Milk')
      a=(r,0,.069-.022*t)
      b.bend([Z,(r*.46,.018,.023),a],[.014,.023,.012],c,6)
      pin(b,a,.015,'Milk' if k<0 else 'MintFin')
def jelly(b,j):
 flipped=j==7
 moon=j==6
 z=.0 if flipped else .431 if moon else .551
 r=.269 if not moon else .336
 h=.168 if not moon else .106
 m,c,s=[('Apricot','Spice','Belly'),('SeaGlass','Mist','Foam'),('Peony','CoralTip','Blush')][j-5]
 if flipped:
  b.oval((0,0,.051),(.188,.188,.051),m)
 with mover(b,'Float',(0,0,z),None,move=(lambda t:(.021*beat(t),.017*beat(t),.084*cycle(t,2)))if not flipped else None,size=lambda t:(1-.139*cycle(t,3),1-.139*cycle(t,3),1+.193*cycle(t,3))):
  with b.local((0,0,.193 if flipped else z),tip=180 if flipped else 0):
   n=b.lod(48,24,12)
   rows=[[(cos(a)*u*r,sin(a)*u*r,h*v+.022*cos(8*a)*(u**9))for a in [i*TAU/n for i in range(n)]]for u,v in [(.15,.466),(.483,.465),(.776,.247),(.916,.031),(.963,.037),(1,.107),(.927,.439),(.736,.787),(.441,.956),(.16,1)]]
   b.loft(rows,[s,m,s,m,c,s,m,m,m],soft=True)
   skin=trace_skin(b)
   b.oval(Z,(.129,.129,.107),s)
   if moon:
    for j in range(4):
     a=TAU*j/4
     with b.local((.109*cos(a),.109*sin(a),.098),yaw=j*90,roll=4):
      b.loop(Z,.055,.012,'Lavender',UP)
   for i in range(8 if moon else 12):
    with b.local(yaw=i*(45 if moon else 30)):
     if flipped:
      p=(.071,0,0)
      with mover(b,'Stalk'+str(i),p,lambda t,i=i:13*beat(t,2,i*.074),Y):
       length=.174+.074*sin(i*2.29)
       q=(.164,0,-length)
       b.bend([p,(.12,0,-.074),q],[.03,.023,.012],'Blush')
       for k in range(3):
        end=plus(q,(.03*cos(k*2),.031*sin(k*2),-.06-.024*cos(k*2)))
        b.rod2(q,end,.019,'Orchid',.011,6)
        small(b,end,.021,'SeaLily')
     else:
      a=(.834*r,0,.033)
      L=(.23 if moon else .35)+.063*cos(i*2.19)
      with mover(b,'Stream'+str(i),a,lambda t,i=i:14*beat(t,2,i*.123),Y):
       b.bend([a,(.733*r,.019,-.292*L),(.753*r,.031,-.57*L),(.72*r,-.016,-.823*L),(.847*r,-.036,-L)],[.011,.01,.009,.007,.004],s if i%2 else c)
      if i%2==0:
       p=(.073,0,-.013)
       with mover(b,'Ribbon'+str(i),p,lambda t,i=i:11*beat(t,2,i*.132),X):
        end=(.116,-.021,-L*.811-.058)
        shape(b,p,end,.038,.013,s if moon else 'Goldfish',X,.013,twist=1.317)
def pen(b):
 b.lathe(Z,[(0,.112),(.034,.146),(.063,.09),(.087,.048),(.198,.037)],['Dune','ShoreSand','Peach','Rose'])
 with mover(b,'Quill',(0,0,.117),lambda t:13*beat(t),Y):
  b.bend([(0,0,.092),(.032,0,.261),(.046,0,.441),(.014,0,.673)],[.039,.04,.034,.017],'Rose')
  for i in range(11):
   x=.04*sin(i*.259+.447);z=.211+.041*i
   for k in SIDES:
    p=(x,0,z);d=.099+.106*sin(.274*i)
    with mover(b,'Frond'+str(k)+'x'+str(i),p,lambda t,k=k,i=i:-k*(7+41*cycle(t,2,.083*i)),Y):
     v=plus(p,(k*d,.025*sin(i*1.91+k*.674),.091-.036*i/10))
     shape(b,p,v,.027,.018,'Salmon'if i%2 else 'CoralTip',Y,.014)
     tops=trace_skin(b)
     for a in range(4 if b.detail else 2):
      q=lerpv(p,v,.331+.164*a)
      small(b,tops(q,UP),.009,'Peony')
     small(b,v,.012,'Milk')
def squirt(b):
 b.lathe(Z,[(0,.114),(.041,.169),(.159,.19),(.254,.157),(.303,.121),(.324,.067)],['Velvet','CoralTip','Crab','Apricot','Salmon'])
 skin=trace_skin(b)
 for i in range(30 if b.detail else 15):
  d=(cos(2.4*i),sin(2.4*i),0)
  p=skin((0,0,.048+.231*((i*13)%31/30)),d)
  small(b,p,(.024,.024,.037),'Belly' if i%3 else 'Peach')
 for i,(p,w) in enumerate([((-.068,0,.273),-24),((.096,-.066,.183),62)]):
  with b.local(p,roll=w):
   with mover(b,'Siphon'+str(i),Z,None,size=lambda t,i=i:(1-.39*cycle(t,2,i*.167),1-.39*cycle(t,2,i*.167),1-.149*cycle(t,2,i*.167))):
    b.lathe(Z,[(0,.059),(.119,.096),(.166,.077),(.19,.085),(.207,.081),(.213,.065),(.211,.042),(.177,.039)],['Crab','Apricot','Salmon','Lobster','Milk','Apricot','Wine'])
    b.oval((0,0,.189),(.058,.058,.026),'Apricot')
    with mover(b,'Valve'+str(i),(0,0,.209),None,size=lambda t,i=i:(1-.918*cycle(t,2,i*.167),1-.918*cycle(t,2,i*.167),1)):
     b.oval((0,0,.21),(.045,.046,.011),'Wine')
def make(b,j):
 if j in (0,1):anemone(b,j)
 elif j==2:
  stone(b,Z,(.388,.293,.095),'DampRock',602)
  for i,(x,y,s) in enumerate([(-.142,-.029,.824),(.139,-.08,.707),(.06,.129,.634)]):
   with b.local((x,y,.082),s=s):anemone(b,j,i)
 elif j==3:tube_fan(b)
 elif j==4:spiral(b)
 elif j in (5,6,7):jelly(b,j)
 elif j==8:pen(b)
 elif j==9:squirt(b)

