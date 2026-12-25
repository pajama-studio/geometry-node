"""Life beside the stream. Vein tracery and articulated tail segments."""
from pollen import *
def etch(s,count,hue,m=.00081):
 b=s.b
 s.vein((.034,-.515),(.97,-.646),hue,.00143,.00086)
 s.vein((.03,.131),(.962,.302),hue,.0011,.0008)
 for j in range(count):
  if b.lite and j%2:continue
  v=j/count
  s.vein((.084+v*.806,-.89),(.188+v*.780,.90),hue,m,.721*m,b.lod(6,3,2))
def dart(b,j,h,c,tone):
 # Narrow segmented tail with a flexible steering section. The terminal club has its own rigid bone.
 P0=(0,.031,.0);long=[.228,.217,.18,.166,.151,.161,.158,.12,.136,.211][j]
 width=[.015,.009,.015,.012,.014,.015,.019,.018,.019,.014][j]
 a=0
 for g in range(3):
  begin=(0,.031+g*long/3,0.)
  def steer(t,g=g):
   if j==9:return (10+g*3)*beat(t,2,-g*.046)
   if j in (0,2,3):return (3.5+g*1.6)*beat(t,2,-g*.101)
   return 3*beat(t,1,-g*.123)
  bone=['TailBase','TailMiddle','TailEnd'][g]
  with b.bone(bone,begin,steer,UP if j in (0,1,2,6,9)else X,parent=['Thorax','TailBase','TailMiddle'][g]):
   for e in range(3):
    u=3*g+e;p=plus(begin,(0,long*e/9,0));q=plus(p,(0,long*.116,0))
    r=width*(1-.036*u)*(1.728 if j==9 and g==2 else 1)
    # The coloured band is continuous with the turned shell, never a second stacked sleeve.
    profile=[(-.035,.635),(.021,.953),(.337,1.011),(.697,.962),(.766,1.036),(.892,1.02),(.979,.911),(1.02,.652)]if b.detail else[(.012,.914),(.327,1.012),(.698,.966),(.896,1.045),(.99,.899)]
    ring=[]
    for v,y in profile:
     a=lerpv(p,q,v)
     ring.append([plus(a,(r*y*x,0,-r*y*z))for x,z in circ(b.radial(r))])
    b.spanform(ring,lerpv(p,q,-.074),lerpv(p,q,1.079),[tone if .69<=v<.89 else c for v,_ in profile])
    if j in(0,1,2,9):
     b.oval(plus(lerpv(p,q,.525),(0,0,r*.918)),(.39*r,.029*long,.197*r),'InkWing')
    if u==8:
     if j in(6,3):
      for k in ([-1,0,1] if j==3 else SIDES):
       v=lerpv(p,q,.828)
       with b.bone('Thread'+str(k+1),v,lambda t,k=k:8*beat(t,2,.128*k),X):
        ll=.175 if j==3 else .093
        b.rodcurve([v,plus(v,(k*.017,.03,.011)),plus(v,(k*.22*ll,.77*ll,.064)),plus(v,(k*.45*ll,ll,.073))],(.00284,.00093),'Wool'if j==3 else'Anise',b.lod(17,8,4))
     elif j in (0,1,2,9):
      for k in SIDES:b.capsule(q,plus(q,(k*.008,.024,.007)),r*.42,tone,.00129)
def net(b,j,c,tone):
 for k in SIDES:
  for f in (True,False):
   p=(k*(.013 if f else .018),-.024 if f else .012,.024 if f else .017)
   def turn(t,k=k,f=f):
    phase=.07 if f else -.064
    if j==0:angle=36+32*beat(t,7,phase);rot=-8 if f else 7
    elif j==1:angle=36+47*cycle(t,2,phase);rot=8 if f else 18
    elif j==2:angle=12+pulse(t,.081,.159,.802,.883)*(23+28*beat(t,8,phase));rot=0 if f else 8
    elif j==3:angle=61+19*beat(t,3,phase);rot=20 if f else 5
    elif j==4:angle=24+18*cycle(t,1,phase);rot=37-27*cycle(t,1,phase)
    elif j==5:angle=27+17*beat(t,2,phase);rot=25+7*beat(t,2,phase)
    elif j==6:angle=16+8*beat(t,3,phase);rot=40+4*beat(t,2)
    elif j==7:angle=26+11*cycle(t,2,phase);rot=36+4*beat(t,3)
    elif j==8:angle=14+9*cycle(t,1,phase);rot=32-9*beat(t,1)
    else:angle=33+25*beat(t,6,phase)+6*k*beat(t,2);rot=-6 if f else 9
    return qmul(qrot(UP,rot*k*DEG),qrot(Y,-k*angle*DEG))
   with b.bone(('Forewing'if f else'Hindwing')+label(k),p,quat=turn):
    L=[.255,.213,.198,.181,.196,.216,.161,.163,.191,.214][j]*(1 if f else .52 if j==3 else .831 if j in(4,6,8)else .961)
    w=[.031,.023,.03,.056,.044,.037,.029,.041,.049,.029][j]*(1 if f else .636 if j==3 else 1.179)
    y=(-.017 if f else .019) if j in(0,1,2,9)else -.027 if f else .013
    def paint(u,v,top):
     if j==1 and .478<u<.758:return 'Indigo'
     if j in(7,8):return 'ChestnutWing' if j==7 else 'DewGrey'
     return 'Glazing'
    rib=['Hoop','NightBlue','CopperShell','AmberEye','Fern','Whisker','Whisker','Spore','SlateBlue','IronBlue'][j]
    s=Sail(b,k,p,L,w,y,paint,rib,.093,.16 if j in(0,2,9) else .682,-.005 if f else .011,.0021,.0064,.016,line=rib,th=.00188)
    if j in(0,1,2,4,8,9):etch(s,[8,7,7,5,11,6,6,6,8,7][j],rib)
    else:s.ribcage(rib,4,.00116)
    if j in (0,1,2,9):s.spot(.824,-.733,.008,tone if j!=0 else 'Indigo',.443)
    if j in (5,7,8):
     for z in range(6):s.spot(.212+.121*z,.519*beat(z/6,2),.00476,'Nutmeg'if j==5 else'Wheat'if j==7 else 'Harbour')
def assemble(b,j):
 h=[.101,.107,.081,.1,.09,.077,.069,.072,.08,.104][j]
 c=['BlueMor','Lagoon','Lava','Dune','Sprout','Dune','Whisker','Nutmeg','Hoop','Basalt'][j]
 accent=['InkWing','NightBlue','ChestnutWing','CopperEye','Meadow','Nutmeg','Pollen','AmberEye','Anise','Pollen'][j]
 mode=['drift','still','launch','drift','still','sway','walk','probe','idle','drift'][j]
 travel=flight(mode if j!=7 else 'dip',2)
 with b.bone('Thorax',(0,0,h),move=travel):
  legs(b,h,travel,mode if mode not in('still','sway')else 'idle',span=.104 if j in(0,1,9)else .112,gauge=.00391 if j!=8 else .0058,hip=.013,between=.027,rise=-.009 if j in(0,1,2,3,9)else .004,coat=accent if j!=9 else 'Anise',knee=c,long=1.37)
  with b.local((0,0,h)):
   hull(b,(0,-.008,0),.033,.058,.033,c,point=.163)
   if j in (0,1,2,9):
    for k in SIDES:
     b.capsule((.016*k,-.037,.018),(.023*k,.006,.023),.00441,accent,.00298)
   dart(b,j,h,c,accent);net(b,j,c,accent)
   if j in (0,1,2,9):
    with b.bone('Head',(0,-.054,.001),lambda t:9*beat(t,2),UP):
     p=(0,-.073,0)
     b.oval(p,(.036,.022,.024),c)
     for k in SIDES:
      a=plus(p,(k*.025,-.004,.012))
      eye(b,a,(.023 if j!=1 else .018,.022,.023),'Petrol'if j in(0,9)else'Spore'if j==2 else 'Rain',(.519*k,-1,.543),shine=.188)
      b.capsule(plus(p,(.009*k,-.016,.012)),plus(p,(.015*k,-.03,.022)),.00216,accent,.00071)
     b.oval(plus(p,(0,-.014,-.009)),(.017,.011,.012),accent)
   else:
    def jaw(b,w,d,h):
     for k in SIDES:
      root=(k*.018,-.016,-.005)
      with b.bone('Tusk'+label(k),root,lambda t,k=k:k*17*cycle(t,2)):
       b.rodcurve([root,(k*.044,-.047,.018),(k*.029,-.097,.014),(.005*k,-.121,.004)],(.00614,.00188),'Nutmeg',b.lod(18,9,6))
    face(b,(0,-.061,0),(.034,.032,.028)if j==8 else(.027,.024,.024),c,'AmberEye' if j==4 else 'Basalt','pilot'if j==5 else 'straight',.166 if j==7 else .116 if j==4 else .068,.441,8,spec=jaw if j==8 else None)
