"""Five independent pieces of kinematics. Axles are all modelled and use metre coordinates."""
from factory import *
def assemble(b,j):globals()[('reduction','yoke','leather','geneva','regulator')[j]](b)
def foot(b,x,z,y=.654,c=None,w=.166):
 post(b,x,y,z+.061,c=c,w=w)
 bearing(b,(x,y,z),.139,.227,ax=Y)
 front=.406 if b.id==2 else .24
 b.disc((x,(front+.75)/2,z),.051,.75-front,'IronDark',bev=.005)
def involute(b,p,teeth,module=.041,offset=0.,m='ShellPaint',thick=.108,spokes=6):
 # Root, flank and relieved tip of a 20 degree tooth in radial coordinates.
 pitch=.5*module*teeth;phi=20*DEG;barrel=pitch*cos(phi);bottom=pitch-module*1.16;top=pitch+module*.891
 depth=max(.057,min(pitch*.23,.085));core=bottom-depth
 lo=max(bottom+.077*module,barrel)
 half=pi/(2*teeth)-.00145/pitch
 def flange(r):
  a=math.acos(min(1.,barrel/r));return half+tan(phi)-phi-(tan(a)-a)
 step=TAU/teeth
 profile=[]
 for j in range(teeth):
  a=offset+step*j;t=flange(lo)
  Q=[(-t-.108*step,bottom),(-t-.047*step,bottom+.025*module)]
  Q+=[(-flange(r),r)for r in graded(lo,top-.066*module,4 if b.detail else 2)]
  Q.append((-flange(top)+.009*step,top));Q+=[(-v,r)for v,r in reversed(Q)]
  for v,r in Q:profile.append((cos(a+v),sin(a+v),r))
 with b.local(p,tip=90):
  rings=[]
  slope=.0067 if b.detail else .0036
  for z,e,inside in [(-thick*.5,.0,True),(-thick*.5,slope,False),(-thick*.5+slope,0.,False),(thick*.5-slope,.0,False),(thick*.5,slope,False),(thick*.5,.0,True)]:
   rings.append([(x*(core if inside else r-e),y*(core if inside else r-e),z)for x,y,r in profile])
  b.loft(rings,m,False,False)
  for i in range(spokes):
   with b.local(Z,yaw=i*360/spokes+5):
    w=.125*pitch
    b.chamfer(((core+.154*pitch+.036)*.5,0,0),(core-.154*pitch-.012,w,thick*.68),m,.019,.006)
    if b.detail:b.disc((core+.014,0,thick*.495),.022*sqrt(pitch),.014,'Gold',UP)
  b.disc(Z,pitch*.18+.035,thick+.047,m,UP,bev=.012)
  for k in SIDES:b.disc((0,0,k*(thick*.5+.026)),pitch*.143+.022,.047,'Brass',UP,bev=.006)
 x,y,z=p;jewel(b,(x,y-.107,z),.076)
def reduction(b):
 plain(b)
 for j,(x,n,c)in enumerate([(-.565,14,'ShellPaint'),(.296,28,'EnamelRed')]):
  p=(x,.399,1.752)
  foot(b,x,p[2],c='Bottle')
  with b.link('Pinion'if j==0 else 'Crown',p,lambda t,j=j:720*t if j==0 else -360*t):
   involute(b,p,n,.041,0 if not j else pi/n,c,spokes=5 if j==0 else 7)
   if j==1:
    b.disc((x,.328,2.253),.031,.049,'Gold',Y)
    b.plate((x,.303,2.254),(.024,.017,.067),'ShellPaint',.009)
 b.plate((-.117,.768,1.487),(1.089,.107,.132),'Bottle',.052)
 dial(b,(-.789,.598,1.249),.221)
 b.plate((-.688,.69,1.237),(.255,.087,.098),'Bottle',.031)
 with b.link('Pointer',(-.789,.531,1.249),lambda t:97*beat(t,2)):
  needle(b,-.789,.531,1.249,.175)
  b.disc((-.789,.55,1.249),.021,.079,'Gunmetal',Y)
def yoke(b):
 plain(b)
 h=1.768;r=.322;p=(0,.506,h)
 foot(b,0,h,y=.672,c='IronDark')
 for k in SIDES:
  x=.754*k
  post(b,x,.459,2.419,c='Bottle')
  b.dowel((x,.284,1.752),.041,1.221,'Steel',UP,.014)
  for z in [1.153,2.358]:b.chamfer((x,.382,z),(.228,.354,.149),'Bottle',.054,.013)
  b.chamfer((x,.284,2.423),(.146,.147,.06),'Gold',.044,.012)
 b.chamfer((0,.553,2.44),(1.678,.113,.124),'Bottle',.029,.011)
 b.block((0,.655,1.605),(.111,.157,1.693),'Bottle',.009)
 with b.link('Crank',p,lambda t:360*t,Y):
  b.sleeve(p,.283,.404,.073,'PoppyPaint',Y,.009)
  b.disc(p,.078,.082,'Brass',Y)
  for a,d in circ(5):b.rod2(p,(.307*a,.504,h+.307*d),.032,'PoppyPaint')
  b.disc((r,.371,h),.047,.292,'Steel',Y,bev=.006)
  b.disc((r,.19,h),.077,.088,'HoneyGold',Y,bev=.011)
  b.disc((r,.142,h),.047,.031,'IronDark',Y,bev=.009)
 with b.link('Yoke',(0,.284,h),move=lambda t:(0,0,-r*beat(t))):
  for k in SIDES:
   b.plate((0,.284,h+k*.096),(1.489,.099,.085),'Bronze',.03)
   b.chamfer((k*.478,.284,h),(.2,.093,.271),'Bronze',.026,.009)
   b.sleeve((k*.754,.284,h),.046,.092,.339,'PearlPaint',UP,.008)
   b.plate((k*.491,.236,h),(.114,.019,.128),'IronDark',.035)
   b.fasten((k*.492,.216,h),.039)
   # Link the sleeve to the outer red strip.
   b.plate((k*.637,.234,h),(.182,.044,.121),'PoppyPaint',.019)
def wheel(b,p,r,c='EnamelRed',m='Brass'):
 b.sleeve(p,.754*r,r,.086,c,Y,.009);b.disc(p,.211*r+.022,.122,m,bev=.011)
 for a,d in circ(6):
  b.rod2(plus(p,(r*.15*a,0,r*.15*d)),plus(p,(r*.804*a,0,r*.804*d)),.049*r+.012,c)
 x,y,z=p;jewel(b,(x,y-.078,z),.053+.049*r)
def leather(b):
 plain(b,long=True)
 # An open, continuous belt with unequal pitch radii. Both rims run at the same linear speed.
 x0=-.642;x1=.514;r=.229;y=.364;z=1.637
 A=(x0,y,z);C=(x1,y,z);g=math.asin(r/(x1-x0))
 for k,(p,R0,m)in enumerate([(A,r,'EnamelRed'),(C,r*2,'ShellPaint')]):
  foot(b,p[0],z)
  with b.link('Driver' if k==0 else 'Driven',p,lambda t,k=k:t*(720 if k==0 else 360)):
   wheel(b,p,R0,m)
   b.plate((p[0]+R0*.846,y-.044,z),(.13*R0,.022,.025),'HoneyGold',.009)
 pts=[]
 for x,h,r0,a,c in [(x1,z,2*r,-pi*.5-g,pi*.5+g),(x0,z,r,pi*.5+g,1.5*pi-g)]:
  for ang in graded(a,c,b.lod(35,18,13)):
   pts.append((x,h,r0,cos(ang),sin(ang)))
 loops=[[(x+(rr+e)*u,y-d,h+(rr+e)*v)for x,h,rr,u,v in pts]for e,d in [(-.001,-.041),(.021,-.041),(.021,.041),(-.001,.041)]]
 # Loop orientation follows the local +Z normal of the x/z plane (world -Y).
 b.loft(loops,'Felt',True,False)
 b.plate((-.058,.691,1.177),(1.267,.079,.113),'Bottle',.032)

def geneva(b):
 # Positive input angle on the Y axis, clockwise from the front.
 plain(b,long=True);r=.814*sqrt(.5);z=1.689;D=.814;A=-.421;B=A+D
 for x in [A,B]:foot(b,x,z,.835,'Bottle')
 def cross(t):
  j=floor(t*4)
  a=clamp((4*t-j)*TAU-pi,-pi/4,pi/4)
  return -90*j-atan2(r*sin(a),D-r*cos(a))/DEG
 with b.link('DrivingPin',(A,.56,z),lambda t:-180+t*1440):
  wheel(b,(A,.56,z),.618,'EnamelRed')
  b.disc((A+r,.405,z),.037,.368,'Brass',Y,bev=.007)
  b.disc((A+r,.226,z),.039,.039,'ShellPaint',Y,bev=.009)
 with b.link('StarWheel',(B,.362,z),cross):
  b.disc((B,.362,z),.187,.106,'Bottle',Y,bev=.011)
  with b.local((B,.362,z),tip=90):
   for j in range(4):
    a=j*pi/2
    rows=[]
    for radius,h,adjust in [(.164,-.061,.008),(.554,-.061,.008),(.565,-.051,0),(.565,.051,0),(.554,.061,.008),(.164,.061,.008)]:
     w=math.asin((.056+adjust)/radius)
     rows.append([(radius*cos(a+u),radius*sin(a+u),h)for u in graded(w,pi*.5-w,b.lod(17,9,6))])
    # These shells have two open sides at the slots. Close each end with explicit faces.
    n=len(rows[0]);v=sum(rows,[]);f=[]
    for k in range(len(rows)):
     o=k*n;q=(k+1)%len(rows)*n
     for i in range(n-1):f.append((o+i,o+i+1,q+i+1,q+i))
    f+=[tuple(k*n for k in range(len(rows))),tuple((k+1)*n-1 for k in reversed(range(len(rows))))]
    # The first span goes out from the centre. Its tangent faces the back.
    b.raw(v,f,'ShellPaint'if j else 'HoneyGold')
    a+=pi/4
    b.disc((.411*cos(a),.411*sin(a),.063),.059,.029,'Bottle',UP,bev=.009)
    b.disc((.411*cos(a),.411*sin(a),.078),.036,.021,'Brass',UP,bev=.006)
  jewel(b,(B,.283,z),.125)
 b.block((-.001,.836,1.166),(.821,.131,.118),'PorcelainBlue',.013)
def regulator(b):
 # A pair of Watt-type arms. At full speed the weights spread and the collar rises.
 plain(b,long=True);y=.645;z=2.472;r=.662
 post(b,0,y,1.478,c='Cobalt',w=.268)
 b.lathe((0,y,1.409),[(0,.234),(.077,.233),(.111,.216),(.145,.141),(.226,.131),(.249,.184),(.289,.157)],['IronDark','Brass','Cobalt','Cobalt','Brass','Gold'])
 def out(t):return .419+.597*cycle(t)
 def bridge(t):return -.92*r*cos(out(t))
 def rod(t):return math.degrees(out(t))
 def rotor(t):return 360*(2*t-.57*sin(TAU*t)/TAU)
 with b.link('Rotor',(0,y,z),rotor,UP):
  b.disc((0,y,2.068),.037,1.153,'Gunmetal',UP,bev=.005)
  b.disc((0,y,z+.057),.08,.218,'Brass',UP,bev=.011)
  b.oval((0,y,z+.182),(.081,.081,.062),'EnamelRed')
  b.disc((0,y,z),.062,.269,'IronDark',Y)
  with b.link('Collar',(0,y,z),move=lambda t:(0,0,bridge(t))):
   b.sleeve((0,y,z),.034,.098,.118,'CopperTrim',UP,.011)
   b.disc((0,y,z),.041,.257,'Gold',Y)
   for k in SIDES:
    with b.link('Lower'+pos(k),(0,y,z),lambda t,k=k:k*rod(t)):
     b.rod2((0,y+.082*k,z),(0,y+.082*k,z+r*.46),.022,'Brass')
     b.disc((0,y+.061*k,z+r*.46),.037,.138,'IronDark',Y)
  for k in SIDES:
   with b.link('Weight'+pos(k),(0,y,z),lambda t,k=k:-k*rod(t)):
    b.rod2((0,y+.026*k,z),(0,y+.026*k,z-r),.026,'Gunmetal')
    b.disc((0,y+.026*k,z-r*.779),.038,.089,'Brass',UP)
    b.peb((0,y+.026*k,z-r),.136,'Brass')
    b.disc((0,y+.026*k,z-r),.139,.028,'EnamelRed',UP,bev=.006)

