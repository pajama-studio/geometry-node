"""Six independently jointed legs, with planted tarsi and a two-link solve baked to FK."""
from cuticle import *
P.update(Anise='332D31',Char='29343C',Basalt='1A2833',EnamelEye='13232C',Pollen='EDAD35',PollenLight='FFE894',ChestnutWing='974935',Wool='F4E3BE',Parsnip='F9E6C0',Caterpillar='9FBD54',Mallow='E5899A',PondWing='44998D',Marigold='F9B630',Whisker='513D36',ShellRed='CF3427',Spore='683C31',IvorySilk='FCEDCF',InkWing='2D3547',PineWing='265341',WingGlass='BCDCBE',Puff='DF702D',FirWing='1C6964',Wink='FDF9E7',SeaMist='AAD3C8',Fern='679352',JadeWing='42A67C',Tuscan='DC5536',CopperShell='AC562E',Tuber='743C3D',Banded='45343C')
def label(s):return '.L' if s<0 else '.R'
def qmul(a,b):
 return (*plus(plus(scale(a,b[3]),scale(b,a[3])),cross(a,b)),a[3]*b[3]-dot(a,b))
def inv(q):return (-q[0],-q[1],-q[2],q[3])
def align(p,q):
 a,c=unit(p),unit(q)
 r=1+dot(a,c);axis=cross(a,c);d=sqrt(2*r)
 assert d>.0001
 return (*gl(scale(axis,1/d)),r/d)
def flat(x):return (x[0],x[1],0.)
def force(v,length):return scale(unit(v),length)
def knee_solution(A,B,C,D):
 # The knee stays in its resting bend plane, projected onto the new end-to-end axis.
 x=sub(B,A);y=sub(C,B);span=sub(D,A);d=norm(span)
 u=unit(span);lo,hi=norm(x),norm(y)
 d0=max(abs(lo-hi)+1e-7,min(d,lo+hi-1e-7))
 start=(lo*lo+d0*d0-hi*hi)/(2*d0)
 bend=sqrt(max(1.e-12,lo*lo-start**2))
 e=unit(sub(x,scale(u,dot(u,x))))
 mid=plus(scale(u,start),scale(e,bend))
 q0=align(x,mid);q1=align(y,sub(scale(u,d0),mid))
 return q0,qmul(inv(q0),q1),inv(q1),abs(d0-d)
def flight(mode,rate=1,delay=0):
 if mode in ('hop','skip'):
  def value(t):
   a=pulse(t,.197,.43,.451,.705);forward=beat(t,1,.92)
   return (.005*forward,.015*forward,(.081 if mode=='skip' else .159)*a-.022*peak(t,.175,.093)-.018*peak(t,.73,.066))
  return value
 if mode=='drift':return lambda t:(.035*beat(t,rate,delay),.041*beat(t,rate*2,0),.084+.046*beat(t,rate*2,delay))
 if mode=='launch':return lambda t:(.013*beat(t,2)*pulse(t,.14,.362,.746,.91),-.034*pulse(t,.131,.392,.656,.938),.128*pulse(t,.144,.364,.675,.882))
 if mode=='walk':return lambda t:(.003*beat(t,rate,delay),.003*beat(t,rate*2),.002*beat(t,rate*2,delay))
 if mode=='still':return lambda t:(0,0,.0014*beat(t,rate,delay))
 if mode=='dip':return lambda t:(.001*beat(t,2),-.005*cycle(t,rate,delay),-.007*cycle(t,rate,delay))
 if mode=='sway':return lambda t:(.012*beat(t,rate,delay),.003*beat(t,rate*2),.002*beat(t,rate,delay))
 return lambda t:(.0019*beat(t,rate,delay),.0012*beat(t,rate*2),.0023*beat(t,rate,delay))
def stride(t,i,k,mode,n,start):
 phase=((n(t) if callable(n) else n*t)+.5*((i+(k>0))%2)+start)%1
 air=max(0.,sin(phase*TAU))**2
 if mode in ('walk','rush'):
  return (.002*k*air,-.023*cos(TAU*phase),.014*air)
 if mode=='probe'and i==0:
  return (.004*k*air,-.022*air,.031*air)
 if mode=='rub'and i==0:
  r=pulse(t,.063,.223,.716,.886);return (-.057*k*r,-.007*beat(t,5,k*.25)*r,.038*r)
 if mode in ('drift','launch','hop'):
  w={'drift':1.,'launch':pulse(t,.136,.352,.746,.893),'hop':pulse(t,.19,.411,.47,.683)}[mode]
  return (-k*w*(.014+.007*i),.021*w+.007*beat(t,n,phase*.0+i*.2)*w,w*(.013+.005*i+.005*beat(t,n,i*.3)))
 if mode=='swim':
  return (k*.01*beat(t,n,i/3),.051*beat(t,n,.18*i),.004*air) if i else Z
 if mode=='dig' and i==0:
  return (.012*k*air,-.033*cos(TAU*phase),.024*air)
 if mode=='kick'and i==2:
  r=pulse(t,.17,.398,.542,.879);return (k*.012*r,.053*r,.047*r)
 return Z
def leg(b,i,k,A,B,C,r,mat,heel,travel,mode,count,phase,kind='plain',bias=1):
 suffix=['Fore','Middle','Hind'][i]+label(k);s=(i+.18*k)/3
 pad=r*.92
 C=(*C[:2],pad)
 @lru_cache(maxsize=132)
 def fk(t):
  goal=stride(t,i,k,mode,count,phase)
  if mode=='wash'and i==0:
   amount=pulse(t,.071,.265,.701,.91)
   goal=((-C[0]+k*r*.664)*amount,(.018+.009*beat(t,5,k*.25))*amount,(.036+.008*beat(t,5,k*.25))*amount)
  if mode=='hop':
   # Lock the tarsi through the crouch. The tips extend just before take-off and then tuck.
   x,y,h=travel(t);lift=max(0.,h)
   tuck=pulse(t,.253,.44,.498,.654);isrear=i==2
   goal=(goal[0]*.68,goal[1]+(.039 if isrear else .009)*tuck,
    max(0.,lift-(.033 if isrear else .014))+(.047 if isrear else .016)*tuck-h)
   goal=(goal[0]-x*(1-tuck),goal[1]-y*(1-tuck),goal[2])
  if mode not in ('hop','launch','drift'):goal=sub(goal,travel(t))
  return knee_solution(A,B,C,plus(C,goal))
 if not hasattr(b,'footSolvers'):b.footSolvers={}
 b.footSolvers[suffix]=fk
 with b.bone('Femur'+suffix,A,quat=lambda t:fk(t)[0],note='Upper leg'):
  b.capsule(A,B,r,mat,.858*r,.27 if kind!='spring' else 1.16)
  if kind in ('paddle','leaf','feather','brush','pollen','spring')and i==2 or kind=='leaf':
   D=lerpv(A,B,.538)
   with b.at(D,axes=side_frame(sub(B,A))):b.oval(Z,(r*1.58,r*(3.348 if kind=='leaf'else 2.246),.47*norm(sub(B,A))),heel)
  b.button(B,r,heel)
  with b.bone('Tibia'+suffix,B,quat=lambda t:fk(t)[1],note='Lower leg'):
   b.capsule(B,C,.79*r,mat,.474*r,.086)
   if i==2 and kind in ('paddle','pollen','brush','flag','spine','leaf') or i==0 and kind in ('flag','shovel','flower'):
    D=lerpv(B,C,.596);width=2.32 if kind not in ('paddle','shovel')else 3.37
    with b.at(D,axes=side_frame(sub(C,B))):
     b.oval(Z,(width*r,r*1.29,norm(sub(C,B))*.293),heel)
     if kind=='pollen':
      b.oval((r*1.306,-r*.814,0),(r*2.394,r*2.167,r*3.035),'Pollen')
      if b.detail:
       for q in range(4):b.button((r*(1.428+1.26*beat(q/4)),r*(-2.566+.214*cos(q)),(q-1.5)*r*.975),.859*r,'PollenLight')
   if b.detail and kind in ('spine','spring','brush','shovel','flower') and i in (0,2):
    for j in range(4):
     start=lerpv(B,C,.315+.129*j)
     b.rod2(start,plus(start,(k*r*1.656,.677*r,-.762*r)),r*.343,heel,.142*r)
   with b.bone('Tarsus'+suffix,C,quat=lambda t:fk(t)[2],note='Foot. Counterrotates for floor contact.'):
    angle=atan2(C[1]-A[1],C[0]-A[0])
    with b.at(C,rot=angle):
     b.oval((r*.65,0,0),(2.011*r,r*.97,pad),mat)
     if b.detail:
      for z in SIDES:b.rod2((1.42*r,0,.177*r),(3.14*r,z*.658*r,-.41*r),.35*r,heel,.116*r)
def legs(b,H,travel,mode='idle',form='plain',span=.127,gauge=.0056,coat='Anise',knee='Whisker',rise=.038,hip=.022,long=1.,strideRate=3,phase=.0,omit=(),fore=1.,hind=1.,between=.024):
 for i in range(3):
  if i in omit:continue
  for k in SIDES:
   r=gauge*(1.08 if i==2 else 1.)
   a=[-1,0,1][i]
   reach=[fore,1.,hind][i]
   A=(k*hip,a*between,H-.011)
   M=(k*(hip+span*[.511,.59,.579][i]*reach),a*span*.477*long,H+rise*(1.66 if form=='spring'and i==2 else 1))
   T=(k*span*[.818,1.,.834][i]*reach,span*[-.904,.049,.982][i]*long,0)
   if form=='spring'and i==2:
    M=(k*span*.689,-.021,H+rise*1.626)
    T=(k*span*.929,.117*long,0)
   leg(b,i,k,A,M,T,r,coat,knee,travel,mode,strideRate,phase,form)


def capsuleline(b,points,r,m):
 # Barrels of an antenna. Short swept sections, not floating ink curves.
 for j,(p,q)in enumerate(zip(points,points[1:])):
  w=r if type(r)==float else r[j];end=r if type(r)==float else r[j+1]
  b.rod2(p,q,w,m if isinstance(m,str)else m[j],end)
  if j:b.button(p,w*1.051,m if isinstance(m,str)else m[j])
def hull(b,p,rx,ry,rz,m,shift=0.,point=0.,count=15,curve=.0):
 # Closed ovoid along +Y. Preserve shape changes and narrow the rear where appropriate.
 n=b.radial(max(rx,rz));v=[]
 steps=count if b.detail else max(7,int(count*.54))
 for t in graded(-1.49,1.49,steps):
  u=sin(t);r=cos(t)*(1-point*u)
  x,y,z=plus(p,(shift*u,ry*u,curve*(1-u*u)))
  v.append([(x+rx*r*a,y,z-rz*r*c)for a,c in circ(n)])
 if callable(m):m=[m((i+.5)/steps)for i in range(steps)]
 b.spanform(v,plus(p,(-shift,-ry,0)),plus(p,(shift,ry,0)),m)
def eye(b,c,r,iris='Basalt',look=(0,-1,.55),spot='Wink',shine=.32):
 # Dark bead with tiny maker's catchlights, no drawn sprites.
 a,d,h=vec(r);q=unit(look)
 b.oval(c,(a,d,h),iris)
 if b.detail:
  p=plus(c,(q[0]*a*.937,q[1]*d*.937,q[2]*h*.937))
  b.button(p,min(a,d,h)*shine,spot)
def feelers(b,H,w,l,style='pin',stalk='Anise',pearl='ChestnutWing',start=.0):
 if style=='none':return
 slender=style in ('pilot','plume')
 for k in SIDES:
  p=(k*.281*w,-.602*w,H+.481*w)
  q=plus(p,(.717*k*l,-.794*l,.534*l))
  if style=='guard':
   p=(k*.521*w,-.294*w,H+.57*w);q=plus(p,(k*.759*l,.464*l,.543*l))
  if style=='arch':q=plus(p,(k*1.021*l,-.259*l,.406*l))
  if style=='back':q=plus(p,(k*.684*l,.752*l,.546*l))
  if slender:q=plus(p,(k*.32*l,-1.135*l,.582*l))
  if style=='straight':q=plus(p,(k*.271*l,-1.072*l,.289*l))
  if style=='beetle':q=plus(p,(k*.986*l,-.568*l,.149*l))
  rad=max(.00153,min(.00329,l*.035))
  def sense(t,k=k):return k*(.565 if slender else 1)*(8*beat(t,2,.077*k+start)+7*peak(t,.619+.086*k,.166))
  with b.bone('Feeler'+label(k),p,sense,UP):
   pts=[p,plus(lerpv(p,q,.27),(-.069*l*k,-.074*l,l*.196)),plus(lerpv(p,q,.645),(-.071*l*k,-.092*l,.141*l)),q]
   if style=='elbow':pts=[p,plus(p,(k*.575*l,-.208*l,.414*l)),q]
   if style=='guard':pts=[p,plus(p,(k*.468*l,.036*l,.562*l)),q]
   if style=='back':pts=[p,plus(p,(k*.252*l,-.389*l,.463*l)),plus(p,(k*.461*l,.126*l,.622*l)),q]
   if style in ('beetle','elbow','back','guard'):capsuleline(b,pts,graded(rad,.675*rad,len(pts)-1),[stalk,stalk,pearl][:len(pts)-1])
   else:b.bend(pts,graded(rad*1.144,rad*.695,len(pts)-1),stalk)
   if style in ('fuzz','comb','plume'):
    for j in range(11 if b.detail else 6):
     u=(j+.52)/(11 if b.detail else 6)
     d=u*3;v=int(d);p0=lerpv(pts[v],pts[v+1],d-v)
     r0=l*(.077+.119*sin(u*pi))
     for a in SIDES:b.rod2(p0,plus(p0,(k*a*r0*.727,a*r0*.726,r0*.77)),rad*.732,pearl,rad*.211)
   elif style=='pin':b.button(q,rad*1.888,pearl)
   elif style in ('club','pilot','beetle'):
    p0=lerpv(pts[-2],q,.632)
    b.capsule(p0,plus(q,force(sub(q,pts[-2]),rad*1.236)),rad*1.394,pearl,rad*2.041)
   else:b.button(q,rad,pearl)
def face(b,p,r,c='Anise',tone='InkWing',feel='pin',length=.055,eyes=.374,look=0,beak=False,spec=None,pose=None,antennacolor=None):
 x,y,z=p;w,d,h=vec(r);gaze=look or 6.
 with b.bone('Head',(x,y+.651*d,z-.097*h),axis=UP if not pose else pose[0],rot=pose[1]if pose else(lambda t:gaze*beat(t,1)+.289*gaze*beat(t,3))):
  with b.local(p):
   b.oval(Z,(w,d,h),c)
   for k in SIDES:
    a=(k*w*.649,-d*.631,.123*h)
    eye(b,a,(w*eyes,d*eyes*.707,h*eyes*1.162),tone,(.204*k,-1,.641))
   if feel!='none':
    with b.local((0,-d*.102,h*.02),s=(1,d/w,h/w)):
     feelers(b,0,w,length,feel,*(antennacolor or ('Anise',tone)))
   if beak:b.oval((0,-.884*d,-.346*h),(.34*w,.267*d,.168*h),'Pollen')
   if spec:spec(b,w,d,h)
def toe_probe(b):
 return max(s(t/48)[-1]for s in b.footSolvers.values()for t in range(49))

