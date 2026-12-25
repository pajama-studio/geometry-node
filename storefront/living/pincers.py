"""A claw signal, a rocky reach and a dancer in the current."""
from shore import *
def shellback(b,j,w,h,d,z,m,trim):
 n=b.lod(38 if j in (3,9)else 28,16,10)
 def ring(r,dh):
  path=[]
  for a in [k*TAU/n for k in range(n)]:
   c=cos(a);s=sin(a);u=1
   if j in (0,2,7):u=1-.135*cos(4*a)-.054*s
   if j==2:u+=.162*cos(a)**14
   if j==3:u=.94+.073*cos(12*a)+.17*sin(a)
   if j==4:u=1-.086*sin(a)
   if j==9:u=1+.055*cos(16*a)
   u=1. if r<=.3 else u
   path.append((w*r*c*u,d*r*s*u,z+h*dh))
  return path
 profile=[(.29,-.96),(.783,-.69),(.987,-.312),(1,.071),(.941,.317),(.738,.73),(.419,.916),(.143,1)]
 b.loft([ring(*pair) for pair in profile],['Belly',trim,trim,m,m,m,m],True)
 if j==3:
  for i in range(12):
   a=TAU*i/12
   p=(w*.855*cos(a),d*.87*sin(a),z+.012)
   b.rod2(p,(w*1.304*cos(a),d*1.221*sin(a),z+.079),.034,trim,.003)
 if b.detail:
  for sign in SIDES:
   for q in range(3):
    u=.33+.128*q
    b.oval((w*u*sign,d*(-.23+.062*q),z+h*(.914-.087*q)),(.022-.003*q,.022-.003*q,.024),trim,n=8,l=4)
def walking(b,j,w,z,d,leg,tip,scaleLeg,trim):
 for k in SIDES:
  for i in range(4):
   length=scaleLeg*[1.,1.132,1.083,.919][i]
   angle=[-.514,-.164,.259,.798][i]
   p=(k*w*(.655 if i!=3 else .5),(i-1.5)*d*.361,z-.041)
   r=.024*(.741 if j==3 else 1.16 if j==9 else 1)
   knee=plus(p,(k*length*.61*cos(angle),length*.982*sin(angle),.031 if i<3 else -.021))
   ankle=plus(knee,(k*length*.341*cos(angle),length*.49*sin(angle),.045 if j!=3 else .093))
   dest=plus(ankle,(k*length*.237*cos(angle),.038*sin(angle),0))
   low=(*dest[:2],.0068)
   q='Flipper'+str(k)
   isfin=j==2 and i==3
   with (mover(b,q,p,lambda t,k=k:k*22*beat(t,3),UP)if isfin else b.at()):
    shape(b,p,knee,r*1.273,r,leg,normal=UP,bow=.01)
    small(b,knee,r*1.036,trim);small(b,p,r*1.38,leg)
    shape(b,knee,ankle,r*1.14,r*1.178,leg)
    small(b,ankle,r*1.15,leg)
    if isfin:
     shape(b,ankle,(low[0],low[1]+.217,z+.027),.082,.028,'Pacific',UP,.033)
     shape(b,ankle,(low[0],low[1]+.169,z+.05),.057,.016,'BlueFin',UP,.017)
    else:
     mid=lerpv(ankle,low,.729)
     b.rod2(ankle,mid,r*.971,leg,r*.605,8);b.rod2(mid,low,r*.687,tip,.006,7)
     if b.detail:b.peb(mid,r*.702,tip)
     small(b,low,.0068,tip)
def make(b,j):
 w,h,d,z,L=[(.183,.091,.139,.166,.232),(.21,.147,.184,.164,.182),(.267,.084,.151,.156,.268),(.169,.163,.222,.248,.403),(.238,.08,.158,.12,.197),(.202,.132,.183,.156,.197),(.163,.103,.167,.167,.246),(.191,.134,.167,.206,.313),(.194,.15,.205,.197,.277),(.254,.136,.171,.168,.192)][j]
 m,leg,trim,tip=[('Crab','Spice','Apricot','Velvet'),('Blush','CoralTip','Plaster','Belly'),('Pacific','NavyFin','BlueFin','Turquoise'),('Spice','Crab','Peach','Bone'),('Oyster','Salmon','Peach','Pepper'),('ShoreSand','OakShell','Cream','Cinnamon'),('Salmon','Tentacle','Bone','Velvet'),('Bone','ShoreSand','Plaster','Apricot'),('Marsh','Sargasso','LimePeel','Goldfish'),('Velvet','DeepRed','Spice','Pepper')][j]
 shellback(b,j,w,h,d,z,m,trim);walking(b,j,w,z,d,leg,tip,L,trim)
 e=.153 if j==7 else .123 if j==0 else .082 if j in (5,6)else .102
 for k in SIDES:
  x=k*w*(.329 if j!=5 else .249)
  p=(x,-.634*d,z+h*.369);q=(x*1.174,-.724*d,z+h*.353+e)
  unitEye='Periscope'+str(k)
  with mover(b,unitEye,p,lambda t,k=k:k*(18*pulse(t,.06,.172,.366,.697) if j==7 and k>0 else -18*pulse(t,.46,.597,.795,.876) if j==7 else 4*beat(t,2,k*.098)),Y):
   b.rod2(p,q,.021,m,.024)
   glance(b,q,.044 if j!=1 else .051,'Plaster',(k*.062,-1,.18),bulge=.588)
  if j not in (4,5):
   a=(k*.042,-d*.834,z+.001)
   whisk(b,a,(k*.059,-d*1.37,z+.065),(k*.104,-d*1.443,z+.093),.0072,leg,.387)
  p=(w*.593*k,-d*.557,z-.017)
  q=(w*1.05*k,-d*.945,z+.021)
  r=(k*w*1.088,-d*1.327,z+.041)
  if j==5:r=(k*.163,-.226-.026*k,z+.006)
  if j==3:r=(k*.201,-.341,z-.023)
  if j==8:r=(k*.211,-.284,z+.096)
  if j==0 and k==1:r=(.225,-.237,z+.16)
  if j==5:
   b.rod2(p,q,.036,leg,.038);b.rod2(q,r,.038,leg,.030)
  else:b.bend([p,q,r],[.036,.038,.03],leg)
  b.peb(q,.039,trim);b.peb(r,.036,leg)
  key='Forceps'+str(k)
  if j==0:
   if k>0:
    f=lambda t:-7-45*pulse(t,.04,.196,.269,.388)-55*pulse(t,.398,.533,.791,.922)
    claw(b,r,k,.345,f,lambda t:-26*cycle(t,2),m,'Spice','Bone',1.234,name=key,spines=3)
   else:claw(b,r,k,.139,lambda t:17*beat(t,3),lambda t:20*cycle(t,5),trim,leg,'Shell',name=key)
  elif j==1:
   claw(b,r,k,.175,lambda t,k=k:-k*(16+17*beat(t,2,k*.125)),lambda t,k=k:-k*26*cycle(t,6,k*.12),leg,m,trim,1.3,key,roll=k*8)
  elif j==2:
   claw(b,r,k,.251,lambda t,k=k:k*11*beat(t,3,k*.155),lambda t,k=k:-k*23*cycle(t,2),m,leg,'Milk',.831,key)
  elif j==3:
   claw(b,r,k,.302,lambda t,k=k:k*(13+26*beat(t,2,.17*k)),lambda t,k=k:-k*23*cycle(t,2,.17*k),m,leg,'Bone',.71,key,yaw=-k*28,spines=2)
  elif j==4:
   claw(b,r,k,.243,lambda t,k=k:k*6*beat(t,3),lambda t,k=k:-k*15*cycle(t),trim,leg,tip,1.12,key)
   p=(k*.062,-.149,.112)
   with mover(b,'Fan'+str(k),p,lambda t,k=k:29*beat(t,3,k*.111),X):
    end=(k*.085,-.237,.158)
    b.rod2(p,end,.013,leg)
    for l in range(7):
     a=(-.608+.209*l)
     b.bend([end,(k*(.085+sin(a)*.046),-.274,.212),(k*(.085+sin(a)*.109),-.264,.165+.124*cos(a))],[.006,.0047,.0027],'Ochre',6)
  elif j==5:
   with mover(b,'Shield'+str(k),r,lambda t,k=k:-k*(3+24*cycle(t)),Y):
    b.oval(r,(.076,.064,.082),leg)
    with b.local(r):
     b.oval((-.043*k,-.046,.037),(.132,.077,.139),trim)
     for a in range(3):
      b.oval(((a*.05-.092)*k,-.038,.146-.007*a),(.029,.052,.049),trim)
      small(b,((a*.052-.105)*k,-.109,.057+.032*(a%2)),.024,m)
     b.rod2((-.115*k,-.072,.083),(-.141*k,-.107,.139),.022,leg,.007)
  elif j==6:
   with mover(b,key,r,lambda t,k=k:-k*(13+62*cycle(t,2,.127*k)),Y):
    p=plus(r,(k*.159,-.03,.032));b.rod2(r,p,.034,m,.024)
    b.peb(p,.059,trim)
    with mover(b,'Pom'+str(k),p,lambda t:15*beat(t,5),X):
     with b.at(p):
      for a in range(b.lod(13,8,6)):
       v=a*2.39996;u=a*.177-.974 if b.detail else .253*a-.933;dx=math.sqrt(max(.02,1-u*u))
       n=(dx*cos(v),dx*sin(v),u)
       end=scale(n,.099+.018*(a%2))
       b.rod2(scale(n,.043),end,.017,'Peony',.011,6);small(b,end,.019,'SeaLily'if a%2 else 'Milk')
  elif j==7:
   claw(b,r,k,.184,lambda t,k=k:k*18*beat(t,1,k*.133),lambda t,k=k:-k*13*cycle(t,2),m,'Ochre',trim,.85,key)
  elif j==8:
   claw(b,r,k,.216,lambda t,k=k:-k*(6+83*pulse(t,.02,.391,.553,.911))if k>0 else -11+7*beat(t,3),lambda t,k=k:-k*15*cycle(t,3),leg,m,trim,.898,key,spines=2)
  elif j==9:
   claw(b,r,k,.258,lambda t,k=k:-k*(5+22*cycle(t,2)),lambda t,k=k:-k*29*cycle(t,2,-.057),m,leg,'Pepper',1.246,key,spines=4)
 if j==8:
  p=(0,.061,.274)
  with mover(b,'Crown',p,lambda t:11*beat(t,3),Y):
   for k in [-1,0,1]:wisp(b,(.086*k,.061,.283),.176+.065*(1-abs(k)),'Ivy',k)
   b.oval(p,(.131,.108,.062),'Moss')
   for k in SIDES:fronds(b,(.076*k,.001,.292),.113,.043,'Marsh','Crab',6)
 if j not in (4,5):
  b.oval((0,-d*.909,z-.019),(.071,.045,.042),trim)
  mouth(b,(0,-d*.909-.042,z-.024),.023,'Velvet')

