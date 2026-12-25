"""Build the broad leaves only on articulated, load-bearing twigs."""
from wood import *
def shoots(s,i,b):
 f,theta,forward,side,p,shoulder,elbow,size,w,base=b
 h=s.h;r=s.r;k=s.k;m=s.m;g=s.rng
 tall=s.narrow
 # The leading tip is flanked by two laterals, an upshoot and infill back to the fork.
 paths=[(p,.0,.83,.27),(p,-.994,.737,.17),(p,1.185,.743,.094),
        (blend(shoulder,p,.39),-1.586,.657,-.242),(s.middle(.807),1.474,.736,.32),
        (blend(shoulder,p,.723),2.73,.519,.732),(s.middle(.437),-2.12,.476,.535)]
 if s.shade or k in [22,23,25,32,33]:paths += [(s.middle(.18),2.35,.523,.421)]
 if tall:paths=paths[:6]
 for l,(fork,turn,extent,rise) in enumerate(paths):
  az=theta+turn+g.uniform(-.215,.219)
  thick=min(.036,w*(.33 if l>2 else .218))
  thrust=rad(az)
  if tall:
   rise=.76+rise*.62+g.uniform(.08,.52)
   extent*=.76
  elif s.shade:rise=rise*.733+(f-.4)*.195
  else:rise+=.49*(f-.322)
  delta=thrust*(size*extent)+U*(size*(rise+g.uniform(-.217,.246)))
  if tall:delta+=U*(h*.056)
  tip=fork+delta
  crook=blend(fork,tip,.495)+rad(az+pi/2,size*g.uniform(-.105,.097),-size*g.uniform(.016,.124))
  ink=blend(s.wood,base,.33)
  rr=max(s.trunk*.043,thick*.263)
  m.tube('Shoot',[fork,crook,tip],[thick,thick*.668,rr],ink,3,shades=[.773,1.,1.22])
  spread=s.kind
  L=size*g.uniform(.38,.548)*(1.2 if tall else 1.)
  tc=base*g.uniform(.872,1.21)
  if s.blossom:L*=.869 if k!=5 else 1.14
  if spread=='fine':L*=1.16
  if s.flower and (s.blossom or k==95):
   tint={1:.765,2:.89,3:.36,4:.856,5:.075,6:.654,7:.169,8:.584,9:.083,10:.72,64:.743,65:.42,95:.46}[k]
   tc=blend(tc,s.crown,tint*g.uniform(.37,1.))
  blossom=s.flower and (l<4 or g.random()<(.78 if s.blossom else .19))
  # Terminal and opposite leaves, rotated slightly at each node. These axes are
  # present at distance. Infill unfolds below them on the same piece of wood.
  offsets=[(1.0,.086,0),(.911,-.91,0),(.835,1.08,0),(.58,-1.412,0),(.44,1.49,0),(.706,.28,0),(.261,-1.83,1),(.236,1.92,1),(.686,-.78,2),(.532,1.012,2),(.154,.132,2)]
  for j,(loc,bend,tier) in enumerate(offsets):
   if blossom and j==0 and not tall:continue
   t=loc+g.uniform(-.053,.05) if j else 1.
   a=blend(crook,tip,(t-.5)*2) if t>.5 else blend(fork,crook,2*t)
   aa=az+bend+g.uniform(-.245,.239)
   incline=g.uniform(-.58,.964)+rise*(.43 if not tall else .74)
   if not j:incline=rise+.129
   if tall:incline+=.52
   if s.shade:incline*=.771
   direction=rad(aa,1,incline).unit()
   if j in (5,8):direction=(direction+U*g.uniform(.69,1.41)).unit()
   length=L*g.uniform(.83,1.22)*(1.09 if tier==0 else .95 if tier==1 else .829)
   if tall and s.kind=='scale':length*=1.56
   wid=WIDTH.get(spread,.31)*length*g.uniform(.842,1.148)
   if j==0 or j==5:color=blend(tc,s.sun,.20)*1.062 if not s.blossom else tc*1.11
   else:color=tc*g.uniform(.817,1.133)*(.815+t*.27)
   tilt=g.uniform(-.954,.918)
   leaf(m,a,direction*length,wid,color,spread,tier,U,tilt,None,2 if j in (0,1,5,9) or tier==2 else 1,'Leaf',g.uniform(-.066,.18),g.uniform(.18,.389))
  if blossom:
   flower_head(s,tip,thrust,size,l,az,rise)
  if s.orchard and l in (1,2,3,4) and (l==3 or g.random()<.327):
   cluster(s,crook,tip,az,size,l)
 if k==100 and i in (0,1,3,4,6,7,8):
  for c in range(1+(i%2)):
   a=blend(shoulder,p,.21+.53*c);b=V(a[0],a[1],0)
   mid=blend(b,a,.43)+side*(.106 if c==0 else -.068)
   m.tube('Aerial root',[b,blend(b,mid,.096),mid,blend(mid,a,.62)+side*.139,a],[w*1.341,w*.634,w*.473,w*.297,w*.526],s.wood,5,axis=U)
def flower_head(s,tip,thrust,size,l,az,rise):
 k=s.k;g=s.rng;m=s.m
 flowerColor=blend(s.crown,s.accent,g.uniform(.168,.75)) if k in (1,2,4,6,8,10,64,65) else s.accent
 n=(thrust+U*g.uniform(-.42,.891)).unit()
 r=size*g.uniform(.182,.236) if s.blossom or k==95 else size*g.uniform(.132,.207)
 if k==5:r*=1.23;n=blend(n,U,.644).unit()
 if k in (9,10,91,92,99):r*=.724
 if k in (1,2,4,6,8,64,65):r*=1.07
 flower(m,k,tip,n,r,flowerColor,g,0)
 if s.blossom or k in (92,93,95,99):
  total=3 if k in (9,10,91,92,99) else 2 if k in (1,2,3,4,6,7,8,64,65,95) else 1
  for j in range(total):
   tier=1 if j==0 else 2
   qa=az+(-1.616 if j==1 else 1.713 if j==0 else .27)
   out=rad(qa,1,g.uniform(-.5,1.45) if j!=2 else 1.63).unit()
   if k==99:out=blend(out,-U,.68).unit()
   to=tip+out*(r*(1.161 if j<2 else 1.596))
   m.tube('Flower stalk',[tip,to],[.052*r,.031*r],blend(s.leafbase,s.wood,.51),3,tier,tip)
   flower(m,k,to,out,r*g.uniform(.62,.84),blend(flowerColor,WHITE,g.random()*.22),g,tier,tip)
def cluster(s,crook,tip,az,size,l):
 k=s.k;g=s.rng
 radscale={11:.172,12:.11,13:.174,14:.178,15:.143,16:.106,17:.14,18:.158,19:.053,20:.176}[k]
 n=5 if k==19 else 3 if k==16 else 2 if k==12 else 1
 for j in range(n):
  a=blend(crook,tip,.154+.735*(j+.49)/n)
  r=size*radscale*g.uniform(.806,1.01)
  v=rad(az+(-1 if j%2 else 1)*1.32)
  s.m.tag=s.m.count+1
  if j:
   p=a+v*(r*.95)
   s.m.tube('Fruit fork',[a,p],[.09*r,.06*r],s.wood,3,1,a)
   hanging(s.m,k,p,v,r,s.accent,s.leafbase,s.wood,g,1,a)
  else:hanging(s.m,k,a,v,r,s.accent,s.leafbase,s.wood,g,0 if l==3 else 1)
  s.m.tag=0
