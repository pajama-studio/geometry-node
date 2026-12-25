"""Mantles, coordinated curls, suckers and paired fins."""
from shore import *
from ribbons import frill
from tenants import whirl
def arm(b,name,z,r,m,under,k,long=False,rest=False,water=False):
 size=1.438 if long else 1.
 p=(.068,0,z+.052)
 with mover(b,name,p,lambda t,k=k:((17 if water else 8)*beat(t,2,k*.127) if not rest else 0),UP):
  mid=(.212*size,.018,z)
  a=[p,(.119*size,-.013,z+.036),(.176*size,-.006,z+.006),mid]
  b.bend(a,[.057,.051,.043,.035],m,b.lod(11,8,5))
  if b.detail:
   for x in [1,2]:small(b,plus(a[x],(0,-.037 if x==1 else -.031,-.008)),.013,under)
  phase=.142*k
  amount=(34. if long else 51. if water else 24.)
  with mover(b,name+'Curl',mid,lambda t,k=k:-amount*cycle(t,2 if k%3 else 1,k*.112),Y):
   c=[mid,(.266*size,.04,z+.002),(.323*size,.042,z+.017),(.354*size,.019,z+.062),(.349*size,-.022,z+.105),(.315*size,-.054,z+.121),(.289*size,-.049,z+.112)]
   if long:c=[mid,(.263*size,.031,z+.012),(.337*size,-.006,z+.051),(.398*size,-.029,z+.095),(.439*size,-.011,z+.144),(.437*size,.042,z+.164),(.401*size,.061,z+.146)]
   b.bend(c,[.036,.033,.028,.022,.017,.011,.004],m,b.lod(10,7,6))
   b.peb(mid,.037,m)
   for n in range(1,5 if b.detail else 3):
    q=plus(c[n],(0,-.033+n*.003,-.004))
    small(b,q,.016-.002*n,under)
def jar(b):
 with b.local((0,.036,.184),tip=90):
  b.lathe(Z,[(-.323,.122),(-.3,.146),(-.263,.146),(-.231,.151),(-.191,.181),(-.107,.184),(-.089,.181),(-.067,.18),(.0,.169),(.017,.174),(.041,.18),(.064,.18),(.072,.163),(.069,.145),(-.022,.141),(-.195,.134),(-.26,.104)],['Teak','Spice','OakShell','Rust','Clay','Cream','Spice','Clay','OakShell','Rust','Crab','Bone','Pale','Clam','OakShell','Teak'],n=b.lod(32,16,9))
  for k in SIDES:b.loop((.176*k,0,-.032),.063,.019,'Spice',Y)
def head(b,j,p,w,m,under):
 x,y,z=p
 # One continuous forehead from chin to crown.
 profiles=[(-.97,.083),(-.891,.396),(-.683,.711),(-.393,.924),(-.091,.996),(.16,.993),(.363,.959),(.573,.9),(.784,.811),(.968,.657),(1.11,.461),(1.193,.206),(1.215,.091)]
 if not b.detail:profiles=profiles[::2]
 else:
  # Round each successive meridian interval without lifting either pole.
  a=[(x,y,0)for x,y in profiles];out=[]
  for n,(u,v)in enumerate(zip(a,a[1:])):
   prev=a[n-1]if n else(a[0][0],-a[0][1],0)
   nxt=a[n+2]if n+2<len(a)else(a[-1][0],-a[-1][1],0)
   out.extend([u[:2],(.5625*(u[0]+v[0])-.0625*(prev[0]+nxt[0]),.5625*(u[1]+v[1])-.0625*(prev[1]+nxt[1]))])
  profiles=out+[a[-1][:2]]
 b.loft([[(x+u*w*r,y+v*w*.884*r+.016*smooth((h-.084)/.966),z+w*h)for u,v in circ(b.lod(41,16,9))]for h,r in profiles],m,soft=True)
 browline=trace_skin(b) if j==1 else None
 for k in SIDES:
  q=(x+k*w*.581,y-.683*w,z+.026)
  with mover(b,'Brow'+str(k),q,lambda t,k=k:7*beat(t,1,k*.123),UP):
   b.peb(q,w*.399,m)
   glance(b,plus(q,(.008*k,-.028,.009)),.043 if w<.149 else .052,'Butter',(k*.144,-1,.21),bulge=.586)
  q=(x+k*.58*w,y-(.666 if j in (2,3) else .739)*w,z-.037)
  small(b,q,(.021,.012,.013),under)
  if j==1:
   for n in range(4):
    q2=(x+k*(.22+.149*n)*w,y-(.374-.029*n)*w,z)
    loc=browline(q2)
    if not loc:continue
    with b.local(loc,roll=k*(14+13*n),tip=27):
     b.loop(Z,.022,.005,'Cobalt',UP,n=14)
 b.oval((x,y-w*.883,z-.026),(.028,.021,.026),under)
 b.oval((x,y-w*.883-.018,z-.025),(.014,.008,.015),'Wine')
def octo(b,j):
 m,under=[('Poppy','Peony'),('Apricot','ShellInside'),('Grape','Orchid'),('Tentacle','Peach'),('Berry','Blush')][j]
 if j==0:jar(b)
 if j==2:
  # Split nut with a visible pale layer at the cut.
  b.lathe(Z,[(.0,.081),(.009,.136),(.032,.196),(.054,.204),(.059,.183),(.052,.167),(.022,.109)],['OakShell','Chocolate','Teak','Milk','Cream','ShoreSand'],n=b.lod(22,16,10))
  p=(0,.204,.286)
  with mover(b,'CoconutLid',p,lambda t:-(15+31*pulse(t)),X):
   b.lathe((0,.029,.282),[(0,.183),(.007,.193),(.018,.193),(.068,.163),(.103,.112),(.122,.061),(.124,.024),(.114,.023),(.105,.05),(.086,.09),(.049,.146),(.016,.168),(.0,.168)],['Cream','Teak','OakShell','Chocolate','OakShell','Teak','Cork','Shell','Shell','Cream','Milk','Milk','Cream'],n=b.lod(25,14,8),seal=False)
   b.disc((0,.029,.397),.032,.023,'OakShell',UP)
   for a in [-.5,0,.5]:small(b,(.059*sin(a),.009+.04*cos(a),.390),.016,'Coffee')
   b.peb(p,.033,'OakShell')
  b.bend([(0,.106,.057),(0,.176,.185),p],.024,'OakShell')
  elbow=(.216,-.068,.119)
  b.rodcurve([(.111,-.035,.088),(.185,-.079,.081),elbow],(.043,.033),m,b.lod(8,5,4))
  b.peb(elbow,.034,m)
  finger=lambda t:swing((.177,-.006,.293),p,X,-(15+31*pulse(t)))
  with reach(b,'LiftArm',elbow,finger)as d:
   b.bend([Z,(.016,0,.45*d),(.012,0,.72*d),(0,0,d)],[.034,.028,.022,.017],m)
   small(b,(.001,-.012,d),.022,under)
   for u in (.38,.59,.8):small(b,(.013,-.022,u*d),.011,under)
 if j==4:
  with mover(b,'Drift',(0,0,.24),lambda t:8*beat(t),Y,move=lambda t:(.0,.051*beat(t),.063*cycle(t,3))):
   head(b,j,(0,0,.381),.147,m,under)
   b.oval((0,0,.315),(.119,.103,.158),m)
   for i in range(8):
    with b.local(Z,yaw=22.5+i*45):arm(b,'Arm'+str(i),.161,.04,m,under,i,water=True)
   for k in SIDES:
    with mover(b,'Web'+str(k),(k*.076,0,.262),lambda t,k=k:-k*19*beat(t,3,k*.109),Y):
     shape(b,(k*.047,.022,.31),(k*.425,.043,.264),.175,.021,'Rose',UP,-.039)
     for n in range(4):
      dest=(k*(.319+.062*sin(n)),.109*n-.14,.23+.021*cos(n))
      b.bend([(k*.05,.0,.31),(k*.175,.035*n-.041,.253),dest],[.027,.018,.008],under)
  return
 if j==0:
  b.oval((0,-.029,.131),(.124,.156,.098),'Velvet')
  with mover(b,'Peek',(0,-.058,.167),lambda t:4*beat(t),Y,move=lambda t:(0,-.084*pulse(t),.011*beat(t,2))):
   head(b,j,(0,-.091,.198),.146,m,under)
   b.oval((0,-.112,.124),(.128,.133,.089),m)
  for i in range(8):
   with b.local((0,-.144,0),yaw=-180+25.72*i,s=.923 if i in(0,7)else .861):
    arm(b,'Arm'+str(i),.049,.043,m,under,i)
  return
 if j in (1,3):
  # Flat undersurface anchors the cluster as the tips rise in sequence.
  b.oval((0,0,.083),(.151,.133,.083),m)
 if j==2:
  b.oval((0,.012,.106),(.166,.137,.096),m)
  with mover(b,'Tenant',(0,0,.105),None,move=lambda t:(0,-.043*pulse(t),.044*pulse(t))):
   head(b,j,(0,-.042,.198),.11,m,under)
 else:
  with mover(b,'Mantle',(0,0,.145),lambda t:9*beat(t,2),Y,size=lambda t:(1,.986+.047*beat(t,2),1+.06*beat(t,2))):
   head(b,j,(0,0,.221),.167 if j==1 else .131,m,under)
 for i in range(8):
  if j==2:
   if i==7:continue
   with b.local((0,-.042,.009),yaw=-195+30*i,s=.91):
    arm(b,'Arm'+str(i),.069,.043,m,under,i)
  else:
   with b.local(Z,yaw=i*45+22.5):
    arm(b,'Arm'+str(i),.054,.043,m,under,i,long=(j==3 and i in(4,7)))
def squid(b,j):
 m,s,v,p=[('Orchid','Berry','Milk','Plum'),('Pacific','NavyFin','Turquoise','Indigo'),('Cinnamon','Spice','Peach','SeaStone'),('Goldfish','Clam','Butter','Teak'),('Turquoise','Lagoon','MintFin','Cobalt')][j-5]
 d=[.196,.474,.315,.146,.434][j-5]
 w=[.144,.092,.146,.127,.124][j-5]
 z=.379 if j==8 else .387
 with b.local(Z,yaw=36):
  with mover(b,'Jet',(0,0,z),lambda t:7*beat(t,2),Y,move=lambda t:(-.142*cycle(t,2)if j==6 else -.059*cycle(t),.043*beat(t),.046*beat(t,2))):
   with b.at((0,0,z)):
    b.oval((-.109,0,0),(.13,w*.91,.122),m)
    if j==8:
     whirl(b,(.112,0,.084),.259,'Milk','Rust','Spice')
    else:
     form=[(0,.371),(.21,.948),(.451,1),(.714,.861),(.888,.548),(1,.068)]
     if j==6:form=[(0,.837),(.261,1),(.685,.874),(.879,.493),(1,.061)]
     with mover(b,'Intake',(-.061,0,0),None,size=lambda t:(.941+.059*cycle(t,3),1+.069*beat(t,3),1+.069*beat(t,3))):
      shape(b,(-.116,0,0),(d,0,.021),w,w*.923,m,UP,.036,form,n=b.lod(22,13,9))
      crest=trace_skin(b)
      for i in range(6):
       x=(-.052+(d+.047)*i*.147)
       a=crest((x,0,0))
       if a:b.oval(a,(.013,w*(.329+.159*sin(i*.67)),.014),v if i%2 else s,n=10,l=4)
     for k in SIDES:
      hinge=(d*.228,k*w*.581,0)
      with mover(b,'Fin'+str(k),hinge,lambda t,k=k:k*(28 if j==5 else 21)*beat(t,3,k*.031),X):
       if j==5:b.oval((.026,k*.146,.04),(.102,.061,.041),s)
       elif j==6:
        shape(b,(.271,k*.041,0),(.438,k*.167,.047),.079,.018,s,UP,.022)
        b.rod2((.271,.047*k,-.005),(.451,.17*k,.044),.014,v,.007)
       else:
        frill(b,(d*.372,k*w*.573,.014),k,d*.99,.117,.016,.019 if j==7 else .009,5,s,v,.018)
    for k in SIDES:
     x=(-.132,k*w*.815,0)
     b.peb(x,.063,s)
     glance(b,plus(x,(-.019,.034*k,0)),.051,v,(-.6,k,.216))
    for i in range(12 if j==8 else 8):
     a=i*TAU/(12 if j==8 else 8);p0=(-.181,.071*cos(a),.078*sin(a))
     with mover(b,'Curl'+str(i),p0,lambda t,i=i:17*beat(t,2,i*.119),UP):
      q=(-.329+.023*sin(a*3),.144*cos(a),.119*sin(a)-.056)
      end=plus(q,(-.016,.046*cos(a),.037*sin(a)+.031))
      b.bend([p0,(-.256,.087*cos(a),.077*sin(a)-.006),q,end],[.023,.018,.012,.005],m)
      if b.detail:small(b,q,.015,v)
    if j!=8:
     for k in SIDES:
      r=(-.159,k*.077,-.049)
      with mover(b,'Club'+str(k),r,lambda t,k=k:14*beat(t,3,.061*k),Y,size=lambda t,k=k:(.649+.398*cycle(t,1,k*.095),1.,1.)):
       f=(-.491,k*.139,-.105)
       b.bend([r,(-.297,k*.101,-.077),f],[.021,.014,.012],s)
       shape(b,(-.456,k*.131,-.105),(-.577,k*.166,-.127),.035,.028,m,UP,.006)
       if b.detail:
        for q in range(3):small(b,(-.486-.022*q,k*.158,-.124-.005*q),.009,v)
def make(b,j):
 if j<5:octo(b,j)
 else:squid(b,j)

