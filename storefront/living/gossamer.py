"""Closed, cambered flying surfaces. A span station maps chord and skin to world positions."""
from hexapod import *
P.update(BlueMor='2573BD',SkyMor='5AC1D0',Robin='74CFD2',Salmon='E46742',RosyMaple='E97895',Evening='55373F',TigerWhite='FCE6BD',Meadow='A8C85E',NightBlue='273558',DawnGold='FCB534',Nutmeg='854734',MothGreen='D1E59E',MothMint='8CBDA1',Hoop='455667',IronBlue='2B414A',BlackSatin='2B2732',CopperEye='B3623F',DewGrey='BBD8D1',LimeBud='DCE26E',Anther='FCB84A',Petrol='16665E',Frost='E4EEE4',VioletShell='62528A')
class Sail:
 def __init__(self,b,k,root,L,W,drift,base,rim,band=.134,reach=.6,bow=0.,loft=.006,tip=.0,scallop=0,line=None,flip=0,th=.0033,seed=1,topcoat=None,station=0):
  self.b=b;self.k=k;self.root=root;self.L=L;self.W=W
  self.drift=drift;self.tip=tip;self.scallop=scallop;self.th=th;self.reach=reach;self.bow=bow;self.loft=loft;self.seed=seed
  n=station or b.lod(30,15,10);l=b.lod(34,16,12)
  if W<.032:n=b.lod(18,9,7);l=b.lod(22,10,8)
  if scallop>=.051:n=b.lod(46,23,12)
  us=[.5-.5*cos(j*pi/n) for j in range(n+1)]
  path=[];inks=[]
  def camber(u,v):
   # Curve the brush across chord stations while keeping the leading and trailing edge smooth.
   return u+flip*(v-.063)*(sin(pi*u)**2)
  for j in range(n-1):
   u=us[1+j];path.append([self.surface(camber(u,cos(TAU*a/l)),cos(TAU*a/l),k*sin(TAU*a/l),direct=True)for a in range(l)])
   if j==n-2:break
  for a,d in zip(us[1:-2],us[2:-1]):
   u=(a+d)*.5;tones=[]
   for j in range(l):
    v=cos(TAU*(j+.5)/l);top=k*sin(TAU*(j+.5)/l)>0
    r=sqrt(max(.0,1-(2*u-1)**2))
    dist=r*sqrt(max(0.,1-v*v))
    hue=base if isinstance(base,str) else base(u,v,top)
    if topcoat and not top:hue=topcoat
    if rim and (u<.022 or (1-u)<band*.392 or abs(v)>1-band*.56):hue=rim
    if line and j in (0,l-1):hue=line
    tones.append(hue)
   inks.append(tones)
  b.spanform(path,self.surface(0,0),self.surface(1,0),inks)
 def surface(self,u,v=0,z=1.,direct=False):
  r=sqrt(max(0.,4*u*(1-u)))
  w=r*(1+self.reach*(u-.5))
  edge=1.
  if self.scallop:
   edge+=self.scallop*sin(12*pi*u+self.seed)*(.626+.375*v)
  y=self.drift*u+self.bow*4*u*(1-u)+v*w*self.W*edge
  vertical=self.loft*r*r+.011*self.W*(1-v*v)*r+self.tip*u*u
  height=vertical+z*(1 if direct else sqrt(max(0.,1.-v*v)))*self.th*r
  return plus(self.root,(self.k*u*self.L,y,height))
 def vein(self,A,B,hue,r=.00157,tip=None,count=None,both=False):
  if tip is None:tip=r*.579
  count=count or self.b.lod(8,4,3)
  pts=[]
  for t in graded(0,1,count):
   u,v=lerp(A[0],B[0],t),lerp(A[1],B[1],t)
   pts.append(self.surface(u,v,.913))
  self.b.bend(pts,graded(r,tip,count),hue)
  if both:self.b.bend([self.surface(lerp(A[0],B[0],t),lerp(A[1],B[1],t),-.94)for t in graded(0,1,count)],graded(r,tip,count),hue)
 def ribcage(self,color='Basalt',n=5,strength=.00152,full=True):
  self.vein((.023,-.14),(.978,-.18),color,strength*1.24,strength*.84,self.b.lod(14,7,5))
  for i in range(n):
   j=(i+1)/(n+1)
   if self.b.lite and i%2==1:continue
   u=.097+.618*j
   self.vein((u,-.14),(.183+.80*j,.92),color,strength)
   if full:self.vein((u-.044,-.14),(.216+.693*j,-.926),color,strength*.94)
 def spot(self,u,v,r,m,ratio=1.,offset=0.,plump=.147):
  p=self.surface(u,v,.771 if self.b.lite else .89)
  a=sub(self.surface(u+.002,v),self.surface(u-.002,v))
  d=sub(self.surface(u,v+.002),self.surface(u,v-.002))
  n=unit(scale(cross(a,d),self.k));axes=side_frame(n,unit(d))
  with self.b.at(plus(p,scale(n,offset)),axes=axes):self.b.oval(Z,(r,r*ratio,min(max(.00115,r*plump),.00244)),m)
 def eye(self,u,v,r,tones=('InkWing','PollenLight','Tuber','SkyMor')):
  z=min(1.,r/.021)
  self.spot(u,v,r,tones[0],ratio=1.12)
  self.spot(u,v,r*.811,tones[1],ratio=1.04,offset=.00148*z)
  self.spot(u,v,r*.54,tones[2],offset=.00255*z,plump=.21)
  if self.b.detail:
   self.spot(u,v,r*.345,tones[3],offset=.00381*z,plump=.31)
   self.spot(u-.008,v-.052,r*.143,'Porcelain',offset=.00503*z,plump=.43)
 def beads(self,count,u,v,r,m):
  for j in range(count):
   t=j/max(1,count-1)
   self.spot(u(t),v(t),r*(.724+.315*sin(t*pi)),m)
def leaf_tail(s,u,v,n,ink,end,hint=.0,slim=False):
 b=s.b;k=s.k
 p=s.surface(u,v,0)
 w=.008 if slim else .016
 with b.bone(n+label(k),p,lambda t,k=k:k*(5*beat(t,2,k*.055)+5*hint),X):
  rows=[];marks=[]
  def mid(t):return plus(p,(k*(.029*t+.013*hint*sin(pi*t*1.4)),end*t,.023*sin(pi*t)+.022*t*hint))
  for t in graded(.01,.985,b.lod(20,9,6)):
   z=w*(.337+.59*(.5+.5*cos(t*TAU))+.19*t)*(.75+sin(pi*t)*.34)
   a0=t*2.16*hint;crossing=frame(0)
   rows.append([plus(mid(t),(z*cos(a+a0),0,-.00198*sin(a+a0))) for a in graded(0,2*pi,b.lod(14,8,6))[:-1]])
   marks.append(ink if t<.812 else 'PollenLight'if hint==0 else 'MothMint')
  b.spanform(rows,mid(0),mid(1),marks)
  if b.detail:b.bend([plus(mid(t),(0,0,.00157))for t in graded(.02,.962,16)],.00128,'DawnGold'if not hint else'Fern')
def ruff(b,p,w,d,h,count,shade,light):
 # Rounded fur combed towards the rear. One continuous surface from pole to pole.
 n=78 if b.detail else 30;depth=.803*d
 rows=[];tones=[];nsteps=b.lod(16,8,7);f=13 if b.detail else 6
 for z in graded(-1.47,1.47,nsteps):
  u=sin(z);r=cos(z)
  ls=[];stripe=[]
  for j in range(n):
   a=j*TAU/n
   lobe=.5+.5*sin(f*a-1.3*u+.45*cos(5*a+.7))
   crest=(.044+.056*u)*lobe+.017*cos(3*a)
   rr=(1+crest)*r
   ls.append(plus(p,(w*rr*cos(a)*1.561,depth*u,-h*1.452*rr*sin(a)+h*.24*(.5+u*.32))))
   stripe.append(light if (u>.78 and lobe<.46 and j%7==0) else shade)
  rows.append(ls);tones.append(stripe)
 b.spanform(rows,plus(p,(0,-depth,.045*h)),plus(p,(0,depth,.196*h)),tones)
def proboscis(b,d,h,length,color='Anise',rest=.0,swing=.7):
 top=(0,-d*.834,-h*.39)
 point=top
 with b.bone('FeedingTube',top,lambda t:rest+19*swing*cycle(t,2),X):
  q=plus(top,(0,-length*.523,-length*.186))
  b.capsule(top,q,.00311,color,.00242)
  with b.bone('Curl',q,lambda t:-51*swing*cycle(t,2),X):
   focus=plus(q,(0,-.143*length,-.129*length))
   b.rodcurve([q,plus(q,(0,-.397*length,-.029*length)),plus(q,(0,-.382*length,-.507*length)),plus(q,(0,-.06*length,-.404*length))],(.00257,.00193),color,b.lod(13,7,4))
   p=plus(q,(0,-.06*length,-.404*length))
   b.rodcurve([p,plus(p,(0,.176*length,.014*length)),plus(p,(0,.102*length,.266*length)),plus(p,(0,-.128*length,.118*length))],(.00196,.00141),color,b.lod(13,7,4))
def zig(u,v,amp=.2,p=6):return u+amp*(.5+.5*cos(p*pi*v))
def paired(b,name,mode='hover',T=0,rate=6,delay=0):
 def motion(t):
  p=delay;t0=t-p/rate;amount=cycle(t,rate,-p)
  if mode=='hover':return 4+42*beat(t,rate,-p)
  if mode=='display':return 23+21*cycle(t,1,-p)+15*cycle(t,2,-p)
  if mode=='buzz':return 11+24*beat(t,8,-p)*pulse(t,.065,.185,.666,.83)
  if mode=='tuck':return 6+64*pulse(t,.16,.35,.55,.854)+6*cycle(t,4,-p)
  return 15+T*amount
 return motion
