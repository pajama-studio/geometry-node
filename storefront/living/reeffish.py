"""Head to the left throughout. Species have individual cross-sections and actions."""
from shore import *
def flank(b,stops,colors,belly=None,power=1.,warp=.0,n=None):
 # Stations run along X. stops are x,y radius,z radius and height.
 n=n or b.lod(24,14,10)
 def f(x):return math.copysign(abs(x)**power,x)
 rows=[[(x+w*warp*f(sin(a)),w*f(cos(a)),z+h*f(sin(a))) for a in [TAU*k/n for k in range(n)]]for x,w,h,z in stops]
 if isinstance(colors,str):colors=[colors]*(len(rows)-1)
 if belly:colors=[[c if sin(TAU*(j+.5)/n)>-.509 else belly for j in range(n)]for c in colors]
 b.loft(rows,colors,soft=True)
 return trace_skin(b)
def eye_pair(b,skin,x,z,r,c='Milk',out=.28,dotc='Pepper',style=0):
 for k in SIDES:
  d=(-.59,k,.38)
  p=skin((x,0,z),(0,k,0))
  q=plus(p,scale(unit(d),out*r))
  if style:b.oval(p,(r*1.27,r*.994,r*1.17),style)
  glance(b,q,r,c,d,dotc,.61)
def freckles(b,skin,x,z,d=1,r=.017,ink='Belly',h=.017):
 for k in SIDES:
  p=skin((x,0,z),(0,k,0))
  if p:small(b,p,(r,h,d*r),ink)
def stipple(b,skin,x,y,m='Belly',r=.016):
 p=skin((x,y,.05))
 if p:small(b,p,r,m)
def pec(b,p,w,h,k,m,d,angle,name='Fin',axis=UP):
 with mover(b,name+str(k),p,angle,axis):
  q=plus(p,d)
  shape(b,p,q,w,h,m,normal=UP,bow=.018,form=[(.0,.339),(.351,.839),(.739,1),(.914,.86),(1,.42)])
  rim=trace_skin(b)
  if b.detail:
   e=unit(cross(UP,d))
   for i in [-.56,0,.56]:
    pts=[]
    for u in [.215,.52,.79,.91]:
     a=plus(lerpv(p,q,u),scale(e,i*w*u))
     v=rim(a)
     if v:pts.append(v)
    if len(pts)>1:b.bend(pts,.004,'Bone'if i!=0 else 'Apricot',5)
def fan(b,p,width,height,m,c,name='Swish',fork=0,amp=24):
 x,y,z=p
 with mover(b,name,p,lambda t:amp*beat(t,3,.196),UP):
  if fork:
   for k in SIDES:
    end=(x+width*(1 if k>0 else 1-.32*(fork>1)),y,z+height*k)
    shape(b,p,end,.046,.015,m,normal=Y,bow=0,form=[(0,.52),(.329,.986),(.666,.779),(1,.063)])
    if b.detail:
     rr=trace_skin(b)
     for d in SIDES:
      pts=[rr(lerpv(p,end,t),(0,d,0)) for t in [.12,.34,.66,.901]]
      b.bend(pts,[.006,.006,.004,.002],c,6)
   b.oval(p,(.033,.029,.028),m)
  else:
   flank(b,[(x,.017,.021,z),(x+.41*width,.024,height*.649,z),(x+.759*width,.02,height,z),(x+.917*width,.013,height*.929,z),(x+width,.008,height*.603,z)],[m,c,m,c],n=b.lod(14,10,8))
   b.peb(p,.027,c)
def lip(b,p,w,z,m='Butter'):
 x,y,_=p
 b.oval(p,(.032,w,.021),m)
 with mover(b,'Lip',p,lambda t:18*cycle(t,3),Y,move=lambda t:(.0,0,-.012*cycle(t,3))):
  b.oval((x+.016,y,z-.023),(.039,w*.901,.019),m)
 b.oval((x+.005,y,z-.013),(.025,w*.8,.011),'Wine')
def comb(b,root,end,h,ink,m,angle=None,key='Sail'):
 x,y,z=root;u,v,w=end
 with mover(b,key,root,angle,Y):
  out=[(x-.009,.008,.01,z),(x+.027,.017,.5*h,z+.359*h),(x+(u-x)*.592,.018,.434*h,lerp(z,w,.57)+.383*h),(u,.009,.084*h,w)]
  rim=flank(b,out,ink)
  for j in range(6 if b.detail else 3):
   t=.083+j*(.133 if b.detail else .273)
   p=lerpv(root,end,t);q=plus(p,(.023,0,(1.1-.6*t)*h))
   b.rod2(p,q,.012,m,.002,n=b.lod(7,5,5))
def crest(b,j):
 # Blenny, goby, sculpin and mudskipper brace with paired forefins.
 m,side,ink,m2=[('Honey','Wheat','Berry','Apricot'),('Dune','Bone','Chocolate','BlueFin'),('Lobster','Belly','Velvet','Goldfish'),('Tidepool','Mist','Bottle','MintFin')][[0,1,7,9].index(j)]
 z={0:.186,1:.136,7:.188,9:.171}[j];w={0:.137,1:.11,7:.201,9:.112}[j]
 if j==9:
  jump=lambda t:.113*(peak(t,.261,.17)+.051/.113*peak(t,.653,.127))
 else:jump=lambda t:0.
 for k in SIDES:
  toe=(-.093,w*1.4*k,.021)
  with mover(b,'Brace'+str(k),toe,None,move=lambda t:(0,0,.879*jump(t))):
   rows=[(.004,-.094,1.58,.071,.039),(.019,-.089,1.59,.097,.057),(.052,-.068,1.56,.074,.041),(.563*z,-.06,1.43,.055,.037),(.75*z,-.086,1.193,.047,.044),(z-.021,-.121,.852,.046,.039)]
   b.loft([[(x+u*ca,w*f*k+v*sa,h) for ca,sa in circ(b.lod(17,10,7))]for h,x,f,u,v in rows],[side,m2,m2,m,m],soft=True)
   for r in (-1,0,1):
    u=-.104+r*.047
    b.oval((u,1.626*w*k,.014),(.028,.057,.014),m2,n=b.lod(12,8,5))
    if b.detail:
     b.bend([(-.083+r*.031,w*1.42*k+.032*k,z*.634),(-.079+.041*r,1.565*w*k+.035*k,.054),(u,1.604*w*k+.052*k,.022)],.005,side,6)
 root=(-.09,0,z)
 with mover(b,'Survey',root,lambda t: (10 if j==0 else 3.75)*beat(t),UP,move=lambda t:(0,0,jump(t))):
  tall=j==0
  top=.169 if tall else .11 if j==1 else .144 if j==7 else .099
  rows=[(-.326,.222*w,.039,z),(-.298,.646*w,.611*top,z+.006),(-.214,w,top,z+.01),(-.135,w*.993,.951*top,z+.012),(-.056,w*.894,.78*top,z+.009),(.043,.6*w,.672*top,z),(.115,.45*w,.57*top,z),(.225,.249*w,.038,z),(.276,.019,.023,z)]
  skin=flank(b,rows,[m,m,m,m,ink,m,m,m],side)
  if j!=9:eye_pair(b,skin,-.235,z+top*.457,.052 if j!=7 else .06,'Cream',.18,style=m2)
  else:
   for k in SIDES:
    p=(-.217,k*.052,z+.094)
    with mover(b,'Periscope'+str(k),p,lambda t,k=k:23*beat(t,1,.079*k),UP):
     b.oval(p,(.058,.053,.076),m)
     glance(b,plus(p,(-.018,.009*k,.03)),.046,'Celadon'if 'Celadon'in P else 'Mist',(-1,k*.559,.468))
  lip(b,(-.324,0,z),w*.529,z,side)
  for i in range(5):
   t=.018 if i%2==0 else -.014
   freckles(b,skin,-.153+i*.083,z+t,.859+i*.07,.025-.002*i,ink if j!=9 else m2)
   if b.detail:freckles(b,skin,-.135+i*.075,z+.043,.91,.01,'Milk',.009)
  for k in SIDES:
   p=(-.06,w*.788*k,z+.01)
   pec(b,p,.105 if j==7 else .062,.022,k,m2,(.163,(.196 if j==7 else .122)*k,-.071),lambda t,k=k:17*k*beat(t,3,k*.17))
  if j==0:
   for k in SIDES:
    for i in range(3):
     p=(-.202+.023*i,.063*k,z+.139)
     with mover(b,'Tuft'+str(i)+str(k),p,lambda t:16*beat(t,2),Y):
      fingertip(b,p,plus(p,(.026+i*.017,.029*k,.087-i*.012)),.018,ink,'Shell')
   comb(b,(-.119,0,z+.134),(.188,0,z+.035),.061,m2,ink,lambda t:7*cycle(t,3))
  if j in (1,9):
   comb(b,(-.111,0,z+.069),(.031,0,z+.04),.116 if j==1 else .077,m2,ink,lambda t:26*cycle(t,2))
   comb(b,(.054,0,z+.047),(.222,0,z+.031),.069,m,side,lambda t:15*cycle(t,2,.327),'Second')
  if j==7:
   for k in SIDES:
    for i in range(4):
     p=skin((-.121+.034*i,0,z+.083-.016*i),(0,k,0))
     b.rod2(p,plus(p,(.073,.053*k,.068)),.03,m2,.007)
   comb(b,(-.134,0,z+.129),(.214,0,z+.013),.116,m,ink,lambda t:7*beat(t))
  fan(b,(.238,0,z),.158,.09,m,ink,amp=21 if j!=1 else 36)
def lumpsucker(b):
 stone(b,(0,0,0),(.242,.186,.099),'DampRock',274,'MossBrick')
 b.lathe(Z,[(.093,.071),(.103,.096),(.118,.093),(.13,.076),(.174,.043)],['Bone','Salmon','Rose','CoralTip'])
 with mover(b,'Cling',(0,0,.132),lambda t:7*beat(t),Y):
  z=.264
  b.oval((-.018,0,z),(.24,.166,.162),'Rose',n=b.lod(28,15,9))
  surface=trace_skin(b)
  eye_pair(b,surface,-.161,z+.036,.057,'Milk',.224,style='Salmon')
  lip(b,(-.239,0,z-.031),.049,z-.031,'Peony')
  for j in range(5):
   x=-.118+j*.063
   stipple(b,surface,x,0,'Crab',.024+.009*sin(j*.745))
   for k in SIDES:stipple(b,surface,x+.035,k*.092,'Peony',.017)
  for k in SIDES:
   pec(b,(.03,.131*k,z-.017),.068,.019,k,'Salmon',(.091,.125*k,-.038),lambda t,k=k:26*k*beat(t,4,k*.043))
  fan(b,(.181,0,z),.131,.077,'CoralTip','Butter')
def sole(b):
 z=.052
 b.oval((0,0,.028),(.24,.121,.028),'Cream')
 with mover(b,'Ripple',(0,0,.053),lambda t:2*beat(t),X):
  skin=flank(b,[(-.323,.034,.026,z),(-.225,.134,.039,z+.008),(-.059,.198,.046,z+.003),(.13,.187,.041,z),(.253,.083,.029,z),(.284,.056,.016,z)],'Dune','Bone')
  for k in SIDES:
   p=skin((-.226+.025*k,-.038+.049*k,z))
   with mover(b,'Peek'+str(k),p,lambda t,k=k:21*beat(t,1,k*.172),UP):
    b.oval(p,.039,'AmberEye')
    glance(b,plus(p,(-.007,-.01,.013)),.031,'Butter',(-.643,-.45,1))
   for i in range(13):
    x=-.252+i*.042
    v=skin((x,0,z),(0,k,0))
    p=plus(v,(0,-.018*k,0))
    with mover(b,'Frill'+str(k)+'x'+str(i),p,lambda t,k=k,i=i:k*19*beat(t,2,i/13.),X):
     b.oval(plus(p,(.011,.033*k,.001)),(.029,.057,.012),'Clam' if i%3 else 'Pale')
  for i in range(16):
   a=i*2.4;stipple(b,skin,.212*cos(a),.131*sin(a*3),'Teak' if i%3 else 'Butter',.011+i%4*.004)
  with b.local((.252,0,z),tip=90):fan(b,Z,.136,.092,'Dune','Teak',amp=14)


def pipe(b,seahorse):
 h=.558 if seahorse else .349
 m,c,ink=('Goldfish','Butter','Spice')if seahorse else ('Leaf','MintFin','Sargasso')
 origin=(.039,0,.272) if seahorse else (.019,0,h)
 with mover(b,'Hover',origin,lambda t:8*beat(t,2),Y,move=lambda t:(.012*beat(t),.024*beat(t),.031*beat(t,2))):
  p=(-.061,0,h)
  if not seahorse:p=(-.258,0,h)
  with mover(b,'Reed',p,lambda t:15*beat(t,2,.167),Y):
   x=p[0]
   b.oval(p,(.089,.074,.082),m)
   b.rod2((x-.04,0,h-.008),(x-.256,0,h-.063),.048,m,.024,12)
   b.disc((x-.253,0,h-.062),.034,.033,c,X)
   b.disc((x-.271,0,h-.062),.019,.012,'Coffee',X)
   for k in SIDES:
    glance(b,(x-.031,.059*k,h+.021),.04,'Milk',(-.344,.699*k,.245))
   if seahorse:
    for i in range(4):
     p1=(x+.03*i-.025,0,h+.058-.006*i)
     fingertip(b,p1,plus(p1,(.028+.017*i,0,.111-.021*i)),.025,ink,c)
  if seahorse:
   neck=[p,(.037,0,.505),(.062,0,.419),(.01,0,.308),(.056,0,.215),(.187,0,.164)]
   b.bend(neck,[.066,.072,.076,.093,.062,.037],m,14)
   b.oval((-.024,0,.307),(.096,.071,.117),c)
   for i in range(5):
    u=.24+.16*i
    x=.065+.037*cos(4*u)
    b.rod2((x,0,.521-.061*i),(x+.062,0,.547-.067*i),.032,ink,.004)
   for k in SIDES:
    pec(b,(.06,.043*k,.358),.051,.015,k,'Peach',(.097,.062*k,.014),lambda t,k=k:24*k*beat(t,6))
   with mover(b,'Coil',neck[-1],lambda t:-17*cycle(t,2),Y):
    path=[(.182,0,.164),(.242,0,.164),(.295,0,.194),(.312,0,.253),(.29,0,.304),(.243,0,.321),(.204,0,.301),(.197,0,.267),(.212,0,.242),(.239,0,.243),(.251,0,.257)]
    b.bend(path,graded(.039,.006,len(path)-1),m)
    outer=trace_skin(b)
    for i in [1,3,5,7]:small(b,outer(path[i],(0,-1,0)),.014-.00094*i,c)
  else:
   striped(b,p,(.092,0,h+.042),.049,.039,[m,ink,m,c,m]*4)
   comb(b,(-.073,0,h+.047),(.044,0,h+.063),.068,c,ink,lambda t:17*beat(t,6))
   p=(.068,0,h+.04)
   with mover(b,'Bend',p,lambda t:22*beat(t,3),UP):
    q=(.332,0,h)
    striped(b,p,q,.04,.023,[c,m,ink,m]*4)
    with mover(b,'SnoutTail',q,lambda t:30*beat(t,3,-.169),UP):
     v=(.496,0,h+.032)
     striped(b,q,v,.026,.016,[m,c,ink]*3)
     fan(b,(.476,0,h+.028),.094,.047,'Sprout',ink)
def eel(b):
 for j in range(3):
  stone(b,((.139,-.11,0),(-.109,-.067,.008),(.033,.112,.017))[j],(.176,.134,.152+.032*j),('SeaStone','DampRock','Sargasso')[j],j+1,'Marsh' if j==1 else None)
 p=(.08,0,.082)
 with mover(b,'Rise',p,lambda t:8*beat(t),Y,move=lambda t:(0,0,-.039+.067*pulse(t))):
  q=(.072,0,.247);v=(.146,0,.367);r=(.097,0,.537)
  b.bend([p,q,v,(.155,0,.445),r],[.069,.064,.067,.054,.067],'Cobalt',14)
  b.bend([(.123,0,.098),(.134,0,.245),(.221,0,.357),(.209,0,.462),(.129,0,.552)],.023,'Lemon')
  b.peb(r,.071,'Cobalt')
  with mover(b,'Check',r,lambda t:22*beat(t,2,.243),UP):
   b.oval((-.013,0,.552),(.167,.075,.059),'BlueFin')
   for k in SIDES:
    glance(b,(.012,k*.066,.567),.029,'Lemon',(-.46,k,.25))
    fingertip(b,(-.11,.023*k,.575),(-.2,.041*k,.637),.021,'Lemon')
   shape(b,(.052,0,.512),(-.196,0,.529),.058,.016,'Lemon')
   with mover(b,'Gape',(.041,0,.508),lambda t:-6-24*cycle(t,2,.073),Y):
    shape(b,(.041,0,.502),(-.177,0,.505),.054,.025,'Cobalt')
    shape(b,(.012,0,.518),(-.17,0,.52),.041,.012,'CoralTip')
def lance(b):
 stone(b,(0,0,0),(.266,.18,.132),'ShoreSand',648)
 sand=trace_skin(b)
 for i in range(11):
  a=i*TAU/11
  small(b,sand((.183*cos(a),.103*sin(a),.081)),(.036,.031,.033),'Wheat'if i%2 else 'Dune')
 with b.local((0,0,.084),roll=63):
  with mover(b,'Dart',Z,None,move=lambda t:(-.084*pulse(t,.087,.2,.498,.788),0,0)):
   skin=flank(b,[(-.521,.011,.014,.0),(-.437,.039,.048,0),(-.357,.05,.065,0),(-.176,.041,.05,0),(.026,.032,.04,0),(.068,.021,.031,0)],'WaterBlue','Cloud')
   eye_pair(b,skin,-.42,.017,.028,'Bone')
   comb(b,(-.309,0,.049),(-.106,0,.035),.031,'BlueFin','Mist',lambda t:14*beat(t,4))
   for k in SIDES:
    p=(-.34,.035*k,-.011)
    pec(b,p,.033,.012,k,'Pacific',(.098,.073*k,.0),lambda t,k=k:26*k*beat(t,4))
def make(b,j):
 with b.local(yaw=29 if j not in(3,8)else 18):
  if j in (0,1,7,9):crest(b,j)
  if j==2:lumpsucker(b)
  if j==3:sole(b)
  if j in(4,5):pipe(b,j==5)
  if j==6:eel(b)
  if j==8:lance(b)

