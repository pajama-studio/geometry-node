"""Needle fans, pendulous shoots and two different palm architectures."""
from crown import *
def at(points,v):
 q=min(1,max(0,v))*(len(points)-1)
 j=min(len(points)-2,int(q))
 return blend(points[j],points[j+1],q-j)
def special(s,i,b):
 if s.weep:
  shoots(s,i,b)
  cascade(s,i,b)
 else:sprays(s,i,b)
def sprays(s,i,b):
 f,angle,out,side,p,shoulder,elbow,size,w,base=b
 m=s.m;g=s.rng;h=s.h;k=s.k
 tree=s.fir;spire=s.narrow
 twig=s.kind
 # The centre of each whorl has its own green growth, even at a distance.
 if tree:
  center=s.centers[next(j for j in range(len(s.intervals)) if s.intervals[j]>=max(s.base*.66,p[2]/h-.066))]
  primary=[(p,0.,.84,.01),(p,-.87,.78,-.14),(p,.86,.83,-.11),
           (shoulder,1.21,.91,-.26),(s.middle(.638),-1.29,.88,-.33),(elbow,1.37,.81,-.18),
           (elbow,-1.137,.804,.178),(blend(p,shoulder,.34),2.66,.344,.465),(center,.235,.841,.18)]
  primary+=[(center,-1.672,.85,.65),(center,2.217,.803,.79)]
  if k in (51,52,56,59,60):primary+=[(center,-.306,.409,1.07)]
 elif spire:
  primary=[(p,0,.56,.931),(p,.971,.64,1.009),(p,-1.107,.5,1.19),
           (shoulder,1.65,.61,1.14),(s.middle(.72),-1.65,.878,.93),
           (elbow,.722,.48,1.32),(elbow,-.883,.426,1.44)]
 else:
  primary=[(p,0,1.03,.065),(p,-.725,.96,.09),(p,.78,1.,-.15),
           (p,-1.57,.891,.36),(p,1.647,.815,.116),
           (blend(shoulder,p,.4),-1.88,.824,.027),(shoulder,1.967,.995,.195),
           (s.middle(.831),-1.12,.81,.314),(s.middle(.283),1.05,.68,.24),
           (shoulder,2.67,.458,.515)]
 for j,(root,offset,stretch,raiseBy) in enumerate(primary):
  q=angle+offset+g.uniform(-.186,.177)
  dir=rad(q);tangent=rad(q+.5*pi)
  length=size*g.uniform(.86,1.12);tr=length*(stretch+g.uniform(-.076,.089))
  dy=(raiseBy+g.uniform(-.113,.14))*length
  if spire:dy+=s.h*.055
  if tree:dy+=length*(.32*f-.25) if j<7 else length*.222
  if not tree and not spire and k in (74,76,77):dy*=.774
  tip=root+dir*tr+U*dy
  middle=blend(root,tip,.561)+tangent*length*g.uniform(-.091,.068)+U*length*(-.102 if not tree else .12)
  bark=blend(s.wood*.885,base,.37)
  rw=max(.0053,min(w*.313,length*.061));tipW=rw*.266
  m.tube('Sprig',[root,middle,tip],[rw,rw*.665,tipW],bark,3)
  c=base*g.uniform(.776,1.186)
  serrations=6 if tree else 9 if spire else 8
  if k in (57,58,74,77,80):serrations+=1
  step=g.uniform(.94,1.14)
  for a in range(serrations):
   for sign in (-1,1):
    t=(a+(.182 if sign>0 else .564))/serrations
    u=blend(root,middle,t/.561) if t<.561 else blend(middle,tip,(t-.561)/.439)
    tier=(0,2,0,1,0,0,0,2,1,0)[a] if tree else (0,2,0,1,0,1,0,2,1,0)[a]
    slope=sign*(.66+.78*(1.-t))+g.uniform(-.213,.232)
    dz=(-.55+.82*t+g.uniform(-.23,.28)) if tree else ((1.67+.55*t if spire else .29+.84*t)+g.uniform(-.32,.54))
    if a%3==0:dz+=.465 if not spire else -.23
    if tree:
     if j in (0,1,2,3,4,5,6):dz-=.674
     else:dz+=.832 if a%2!=0 else -.26
    if k in (54,57):dz-=.164
    if k in (71,76,77):dz*=.635
    lift=rad(q+slope,1,dz).unit()
    L=length*(.803 if tree else .74 if spire else .684)*step*(1.19-.47*t)*g.uniform(.746,1.227)
    if k==57:L*=.859
    if tree and j>=7:L=max(L,h*.068)
    if tree and j<=6 and a%2==1:L+=h*.034
    if spire:L+=h*.034
    width=L*(.134 if tree else .139 if spire else .147)*g.uniform(.75,1.16)
    if k in (57,58,77):width*=.81
    if twig=='long':width*=1.26
    cc=blend(c,s.sun,t*.265)*g.uniform(.784,1.22)
    leaf(m,u,lift*L,width,cc,'needle' if tier==0 else 'long',tier,U,sign*g.uniform(-.15,.975),None,0 if tier==0 else 1,'Needle',(.057 if spire else .107)*sign,.261)
  L=length*(.526 if tree else .662 if spire else .429)
  if spire:L+=h*.044
  leaf(m,tip,(dir+U*(1.88 if spire else .39 if tree else .761)).unit()*L,L*.151,blend(c,s.sun,.38),'long',0,U,.22,None,1,'Needle',.098,.388)
  if j==1 and i%4==0 and k not in (44,45,48):
   cone(m,middle,-U*min(.275,.316*size)+dir*(.076*size),min(.073,.092*size),rgb(0xb3743d))
 if i==s.n-1 and (spire or tree):
  # Slender leader with rising sprays. The pole and every blade run to a point.
  stem=s.centers[-1];end=stem+U*(s.h*.066)
  for j in range(122 if tree else 36):
   f=j/(122 if tree else 36);q=j*GOLDEN+s.phase
   L=s.h*(.108 if tree else .086)*(1.-.742*f)
   top=at([*s.centers[-4:],end],f) if tree else blend(stem,end,f)
   dir=rad(q,1.-.71*f,.356+1.187*f-(.614 if tree and j%2==0 else 0)).unit()
   leaf(m,top,dir*L,L*.17,base*g.uniform(.736,1.376),'long',0 if j%3!=0 else 1,U,.411,None,1,'Needle',-.067,.3)
def cascade(s,i,b):
 f,angle,out,side,p,shoulder,elbow,size,w,base=b
 h=s.h;k=s.k;m=s.m;g=s.rng
 droop=[.41,.387,.343,.323,.36,.31,.368,.385,.414,.422][k-61]
 # Vary the ends of hanging shoots to leave readable gaps in the curtain.
 span=4 if i<.715*s.n else 3
 for j in range(span):
  hook=p if j==0 else blend(shoulder,p,.799 if j<3 else .24)
  q=angle+[0,1.17,-1.174,2.164][j]+g.uniform(-.19,.157)
  D=rad(q);across=rad(q+.5*pi)
  fall=min(hook[2]-.335,h*droop*g.uniform(.65,1.163)*(1.-.49*f))
  length=size*g.uniform(.72,1.22)*(1.24 if j==0 else 1.035)
  curve=1.77 if k==63 else 1.0
  pts=[];phi=g.random()*tau
  for s0 in range(8):
   t=s0/7
   x=length*(1.-(1.-t)**3.62)+length*t*sin(t*pi*2.105+phi)*.081*curve
   y=.09*length*t*curve*sin(t*7.94+phi)
   z=length*.196*sin(3.8*t)-fall*t**1.514
   pts.append(hook+D*x+across*y+U*z)
  bc=blend(s.wood,base,.6);r0=min(.015,size*.022)
  m.tube('Hanging shoot',pts,[r0*(1-.78*j/7) for j in range(8)],bc,3)
  pairs=10 if k in [61,62,63,66,68] else 7
  ink=base*g.uniform(.931,1.22)
  for a in range(pairs):
   for sign in (-1,1):
    t=(a+(.24 if sign<0 else .748))/pairs
    anchor=at(pts,t)
    sweep=rad(q+sign*(1.37+.33*t)+.314*sin(phi+a*.62),1,-.436-1.512*t+g.uniform(-.38,.13)).unit()
    tier=(0,1,0,2,0,1,0,2,0,1)[a]
    L=min(.405,fall*.193,size*.49)*g.uniform(.73,1.164)*(1.144-.29*t)
    wd=L*(.118 if k in (61,62,63,66) else .219)
    pigment=blend(ink,s.sun,t*.427)*g.uniform(.914,1.194)
    if k in (64,65):pigment=blend(pigment,s.crown,.375)
    leaf(m,anchor,sweep*L,wd,pigment,s.kind,tier,D,g.uniform(-.57,.57),None,2 if tier==2 else 1,'Leaf',.129,.252)
    if k in (64,65) and a in (2,4) and sign<0:
     flower(m,k,anchor,rad(q+.29,1,-.35),L*.43,blend(s.crown,s.accent,.61),g,1)
  leaf(m,pts[-1],(D*.29-U)*min(fall*.124,.194),.025,s.sun,'long',0,D,.28,None,1,'Leaf',.061,.18)
def ribbon(m,a,path,width,c,tier,anchor,key,across,tilt=.2):
 # V-folded cross sections on a three-dimensional rib. The terminal is a single point.
 vs=[a];cs=[c*.713];fs=[]
 for j,p in enumerate(path[:-1]):
  q=(path[j+1]-(path[j-1] if j else a)).unit()
  x,y=perp(q,across);w=width[j]
  if y.dot(U)<0:x=-x;y=-y
  x1=x*cos(tilt)+y*sin(tilt)
  if j and x1.dot(prev)<0:x1=-x1
  prev=x1
  vs.extend((p-x1*w,p+y*(w*.34),p+x1*w*.922))
  k=len(vs)-3
  cs.extend([c*(.736+.121*j),c*(1.041+.075*j),c*(.846+.084*j)])
  if j==0:fs.extend([(0,1,2),(0,2,3)])
  else:fs.extend([(k-3,k,k+1),(k-3,k+1,k-2),(k-2,k+1,k+2),(k-2,k+2,k-1)])
 k=len(vs)
 vs.append(path[-1]);cs.append(c*1.153)
 fs.extend([(k-3,k,k-2),(k-2,k,k-1)])
 m.atom(key,vs,fs,cs,tier,anchor,False,('ribbon',))
 return vs[5]
def palm(s):
 h=s.h;r=s.r;k=s.k;g=s.rng;m=s.m
 head=s.centers[-1]
 fanPalm=s.kind=='pleat'
 for i in range(s.n):
  f=i/(s.n-1);angle=s.phase+i*GOLDEN+g.uniform(-.202,.201)
  D=rad(angle);across=rad(angle+pi/2)
  col=s.base_paint(f)
  root=blend(s.centers[-2],head,.07+.93*f)
  spread=(1.-s.taper*f**2)*r*g.uniform(.86,1.06)
  slope=(f*1.573-.664)
  drop=(1.-s.base)*h*g.uniform(.89,1.117)
  # Leaf bases sheath the crown. The curved rachis is a real tapered tube.
  def trace(t):
   z=drop*(.618*sin(t*pi)+slope*t)
   return root+D*(spread*t)+across*(s.swerve*.43*r*t*t)+U*z
  steps=5 if fanPalm else 9
  pts=[trace(j/steps*(.62 if fanPalm else 1)) for j in range(steps+1)]
  w=s.trunk*g.uniform(.233,.357)
  radii=[w*(1-.76*(j/steps)**.427) for j in range(steps+1)]
  m.tube('Rachis',pts,radii,blend(s.wood,col,.493),5,shades=[.686+.66*j/steps for j in range(steps+1)])
  if fanPalm:
   base=pts[-1];forward=(pts[-1]-pts[-2]).unit()
   u=(forward*.58+D*.447+U*(.74*f-.289)).unit()
   x,y=perp(u,across)
   spreadFan=1.043 if k==82 else 1.233 if k==87 else .934
   count=17 if k==82 else 15 if k==84 else 19
   L=r*(.641 if k==87 else .574)*g.uniform(.82,1.146)
   for j in range(count):
    t=2*j/(count-1)-1
    v=(u*cos(t*spreadFan)+x*sin(t*spreadFan))
    l=L*(1-.23*t*t)*g.uniform(.886,1.041)
    fold=x*cos(t*spreadFan)-u*sin(t*spreadFan)
    cc=col*g.uniform(.839,1.216)
    tip=v*l
    bend=(.21 if k==82 else .09 if k==87 else .144)*g.uniform(.68,1.184)
    rail=[base+tip*.27,base+tip*.699-U*bend*.145*l,base+tip-U*bend*l]
    leafBase=ribbon(m,base,rail,[.047*L,.061*L],cc,0 if j%3!=1 or j%2==0 else 1,base,'Fan leaf',fold,.23*(-1 if j%2 else 1))
    if j%2==0:
     start=leafBase
     leaf(m,start,tip*.24-fold*(L*.088)-U*l*bend*.937,l*.023,col*1.1,'feather',2,fold.cross(v),.11,start,1,'Leaflet',.054,.262)
  else:
   count=17 if k in (81,83,86,89,90) else 14
   for j in range(count):
    for sign in (-1,1):
     t=.127+.814*(j+(.112 if sign>0 else .479))/count
     origin=at(pts,t)
     L=r*(.245 if k!=88 else .293)*s.swell*(.46+.62*sin(t*3.39)**.74 if t<.91 else .427)*g.uniform(.816,1.178)
     q=angle+sign*(1.372-.86*t)
     v=rad(q)
     tip=v*L
     acrossLeaf=rad(q+pi*.5)
     bend=(.37 if k in (81,86,90) else .22)*g.uniform(.72,1.214)*(.416+t)
     rise=(f-.63)*.554+.097+g.uniform(-.115,.097)
     rail=[origin+tip*.274+U*L*(.121+rise*.32),
           origin+tip*.673+U*L*(.11+rise*.67-.231*bend),
           origin+tip+U*L*(rise-bend)]
     w0=L*g.uniform(.099,.159)
     priority=0 if j%3!=1 else 1 if j%6==1 else 2
     ribbon(m,origin,rail,[w0*.731,w0],col*g.uniform(.79,1.142),priority,origin,'Pinna',acrossLeaf,sign*.25)
   a=pts[-1];q=(a-pts[-2]).unit()
   L=.14*r
   for j in (-1,1):
    leaf(m,a,(q+across*j*.34)*L,.127*L,col*1.15,'feather',0,U,.19*j,None,1,'Leaflet',.133,.194)
 if k in (81,83,85,90):
  for j in range(6):
   v=rad(s.phase+j*tau/6)
   start=blend(s.centers[-2],head,.67)
   L=.221 if k==81 else .14
   end=start+v*(s.thickness(s.tip)*.97+L*.56)-U*L*(.415 if j%2==0 else 1.013)
   m.tube('Nut stem',[start,end],[.014,.009],s.wood,4)
   m.drop('Nut',end-U*(L*.726),end+U*(L*.313),[(.16,L*.355),(.58,L*.43),(.89,L*.293)],rgb(0x92703b) if k==81 else rgb(0xab632e),8,0,None,.04)
 s.forkData=[('rachis',i) for i in range(s.n)]
