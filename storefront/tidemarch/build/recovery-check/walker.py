from drydock import *
UP=7.58; LOW=11.65; HIP=9.61; ANK=1.34; REACH=10.63
RATE=24; TIME=4; STRIDE=6.4; STANCE=56/96
def axle(b,c,r,w,m='Iron'):
 face(b,c,r,w,m,14)
 for s in [-1,1]:
  x,y,z=c;d=w/2
  face(b,(x,s*(d+.07),z),r*.866,.16,'Brass',12)
  face(b,(x,s*(d+.183),z),r*.727,.089,'Bottle',12)
  face(b,(x,s*(d+.269),z),r*.433,.124,'LightBrass',10)
  face(b,(x,s*(d+.361),z),r*.296,.113,'Tarnish',6)
  for a,x1,z1 in circle(r*.594,6):
   bolt(b,(x+x1,s*(d+.24),z+z1),r*.069)
def link(b,x1,x2,w,h,d,colors):
 def ring(x,r,k,o):
  ww=w*r/2;hh=h*k/2;e=min(ww,hh)*.255
  return [(x,y,z+o) for y,z in [(ww-e,-hh),(ww,-hh+e),(ww,hh-e),(ww-e,hh),(-ww+e,hh),(-ww,hh-e),(-ww,-hh+e),(-ww+e,-hh)]]
 n=len(colors)
 b.loft([ring(lerp(x1,x2,j/n),1-.28*j/n,1-(j/n)*.41,d*sin(j*pi/n)) for j in range(n+1)],colors)
def pieces():
 out={}
 b=part(21,'Hip saddle','Attach to the load ring. The swivel axis passes through the origin.','Vertical pin')
 b.box((-2.039,0,0),(3.78,2.722,2.16),'Iron',.238)
 b.box((-2.164,0,.09),(1.95,3.17,2.56),'Sea',.208)
 b.cyl((-1.24,0,0),1.26,2.128,'Iron',16)
 for z in [-1.064,1.064]:b.cyl((-1.24,0,z),1.32,.208,'Brass',16)
 for s in [-1,1]:
  b.timber((-3.27,s*2.15,1.92),(-.432,s*.968,.057),.48,.431,'Tarnish',C)
  b.box((-1.69,s*1.043,.35),(.72,.381,2.108),'Tile')
  for x in [-2.82,-1.602]:
   for z in [-.77,.79]:bolt(b,(x,s*1.594,z),.158)
 out[21]=b
 b=part(22,'Swivel bearing','Turn the first joint around the vertical saddle pin.','Hip pivot')
 axle(b,Z,1.125,3.31,'Sea')
 out[22]=b
 b=part(23,'Ivory upper link','The far pin is 7.58 m along local X.','Hip pin')
 link(b,.854,UP-1.406,1.99,1.97,.196,['Sea','Ivory','Milk','Milk','Milk','Tile','Sea'])
 for s in [-1,1]:
  b.bar((.983,s*1.046,-.428),(UP-1.419,s*.711,-.389),.103,'Copper')
  b.bar((.959,s*.895,.856),(UP-1.517,s*.588,.727),.084,'Brass')
  b.bar((.889,s*.67,-.921),(UP-1.46,s*.56,-.551),.126,'Sea')
  for i in range(5):
   bolt(b,(1.442+i*1.023,s*(.96-.036*i),.447),.088)
  face(b,(UP*.5,s*.937,-.221),.228,.735,'Tarnish',9)
 b.box((UP*.768,0,.157),(.379,1.678,1.724),'Brass',.099)
 out[23]=b
 b=part(24,'Knee bearing','Set the hinge at the link end and rotate on local Y.','Knee pin')
 axle(b,Z,1.56,2.82,'Iron')
 out[24]=b
 b=part(25,'Lower strut','Run from knee to ankle along local X over 11.65 m.','Knee pin')
 link(b,1.422,LOW-.597,1.747,1.955,.064,['Sea','Bottle','Sea','Sea','Iron','Iron','Iron','Tarnish','Sea'])
 link(b,1.596,4.31,1.919,2.088,.16,['Tile','Milk','Milk','Tile'])
 for s in [-1,1]:
  b.bar((1.531,s*.888,.66),(10.711,s*.538,.524),.106,'LightBrass',7)
  b.bar((1.76,s*.889,-.657),(10.851,s*.602,-.467),.102,'Steel',7)
  b.bar((5.08,s*.654,.758),(10.096,s*.432,.546),.071,'Tin',7)
  face(b,(LOW*.411,s*.89,-.09),.206,1.081,'Brass',10)
  for k in range(3):bolt(b,(1.834+k*.81,s*(.949-.072*k),.23),.092,'Tarnish')
 for x,h,w,m in [(4.59,1.95,1.768,'Brass'),(5.165,1.821,1.766,'Tarnish'),(9.75,1.514,1.54,'Brass'),(10.22,1.363,1.52,'Sea')]:
  b.box((x,0,.027),(.29,w,h),m,.091)
 out[25]=b
 b=part(26,'Ram sleeve','Fit a telescoping piston. The open bore points along local X.','Upper clevis')
 face(b,Z,.323,.457,'Dark',10)
 for s in [-1,1]:bolt(b,(0,s*.247,0),.188)
 with b.at(axes=(B,C,A)):
  b.tube((0,0,1.954),.127,.221,3.523,'Copper',10)
  for z,m in [(.342,'Brass'),(.668,'Sea'),(3.279,'Sea'),(3.687,'LightBrass')]:b.tube((0,0,z),.124,.259,.184,m,10)
 out[26]=b
 b=part(27,'Polished ram','Slide the free end into the sleeve bore. Positive X runs toward the sleeve.','Lower clevis')
 face(b,Z,.291,.491,'Iron',10)
 for s in [-1,1]:bolt(b,(0,s*.256,0),.177)
 b.bar((.187,0,0),(3.812,0,0),.114,'Tin',10)
 b.bar((.216,0,0),(.543,0,0),.183,'Tarnish',10)
 out[27]=b
 b=part(28,'Ankle rocker','Centre the rocker on the ankle and keep its base level.','Ankle pin')
 axle(b,Z,.792,2.162,'Sea')
 for s in [-1,1]:b.box((0,s*.83,-.478),(.816,.374,1.04),'Tarnish',.121)
 out[28]=b
 b=part(29,'Marsh shoe','Keep the turntable level. Plant the rim at ground height.')
 elm(b,[(0,1.718,1.495),(.108,1.89,1.56),(.279,1.894,1.56),(.361,1.99,1.67),(.557,1.99,1.67),(.65,1.651,1.402),(.734,1.45,1.18)],['Dark','Jet','Tarnish','Brass','Sea','Bottle'],16)
 for a,x,y in circle(1.49,8,pi/8):b.cyl((x,y*.865,.676),.086,.138,'LightBrass',6)
 b.cyl((0,0,.759),1.117,.126,'Brass',16)
 out[29]=b
 b=part(30,'Toe cleat','Attach to the front of a marsh shoe. The heel tab faces local -X.','Tread centre')
 b.box((0,0,.2195),(.926,.755,.439),'Iron',.09)
 b.box((.11,0,.389),(.841,.85,.273),'Tile',.072)
 for s in [-1,1]:b.cyl((.134,s*.226,.564),.081,.112,'Brass',6)
 out[30]=b
 return out
def yaw(a):return (cos(a/2),0.,0.,sin(a/2))
def pitch(a):return (cos(a/2),0.,-sin(a/2),0.)
def qmul(p,q):
 a,b,c,d=p;w,x,y,z=q
 return (a*w-b*x-c*y-d*z,a*x+b*w+c*z-d*y,a*y-b*z+c*w+d*x,a*z+b*y-c*x+d*w)
def qvec(q,p):
 t=scale(cross(q[1:],p),2)
 return plus(p,plus(scale(t,q[0]),cross(q[1:],t)))
I=(1.,0.,0.,0.)
def node(name,at=Z,q=I,mesh=0,parent=None,group='Structure'):
 return dict(name=name,at=at,q=q,mesh=mesh,parent=parent,group=group)
def foot(t):
 u=t%1
 if u<=STANCE:return STRIDE*(u-.5*STANCE),0.
 v=(u-STANCE)/(1-STANCE)
 return STRIDE*(u-.5*STANCE-(3-2*v)*v*v),1.425*sin(pi*v)**2
def rig(t=None,solo=False):
 # World contact plane in Z. Advance the assembly by -STRIDE in Y to cancel the stance drift.
 bob=0 if t is None else .125*sin(t*TAU*2)
 z=0 if t is None else t*TAU
 g=[node('Tidemarch',group='Master'),node('Hull',(0,0,bob),I,0,'Tidemarch','Master')]
 for i in range(1 if solo else 6):
  a=TAU*i/6
  x,y,_=boundary(a,1.055);theta=atan2(y,x)
  if solo:x=y=theta=0
  root='Footway_%02d'%(i+1)
  shift,rise=foot(t+(i%2)*.5) if t is not None else (0.,0.)
  dx=REACH*cos(theta);dy=REACH*sin(theta)+shift;rz=theta+math.remainder(atan2(dy,dx)-theta,TAU)
  r=hypot(dx,dy);v=ANK+rise-HIP-bob;d=hypot(r,v)
  assert abs(UP-LOW)<d<UP+LOW
  u=atan2(v,r)+math.acos((UP*UP+d*d-LOW*LOW)/(2*UP*d))
  w=atan2(v-UP*sin(u),r-UP*cos(u))
  m=(UP*cos(u),0,UP*sin(u));end=(r,0,v)
  def attach(label,part,loc,rot=I,par='Gimbal'):
   g.append(node(root+'_'+label,loc,rot,part,root+'_'+par if par else 'Hull',root))
  attach('Saddle',21,(x,y,HIP),yaw(theta),None)
  attach('Gimbal',22,(x,y,HIP),yaw(rz),None)
  attach('Thigh',23,Z,pitch(u))
  attach('Knee',24,(UP,0,0),pitch(w-u),'Thigh')
  attach('Shin',25,Z,I,'Knee')
  attach('Ankle',28,(LOW,0,0),pitch(-w),'Knee')
  # Decouple contact yaw from the moving hip, including the two toe cleats.
  attach('Shoe',29,(0,0,-ANK),yaw(theta-rz),'Ankle')
  for k in [-1,1]:
   attach('Toe'+('A' if k<0 else 'B'),30,(1.703,k*.619,0),yaw(k*.186),'Shoe')
   p=plus(scale(m,.5),(.221*sin(u),k*1.221,-.221*cos(u)))
   e=plus(linear(m,end,.411),(.09*sin(w),k*1.221,-.09*cos(w)))
   direction=sub(e,p);alpha=atan2(direction[2],direction[0])
   g.append(node(root+('_Port' if k<0 else '_Star')+'Sleeve',p,pitch(alpha),26,root+'_Gimbal',root))
   g.append(node(root+('_Port' if k<0 else '_Star')+'Ram',e,pitch(alpha+pi),27,root+'_Gimbal',root))
 if not solo:g+=drives(t)
 if not solo:g.append(node('Beacon_motor',(0,0,MAIN+HEIGHT+.83+1.02),yaw(z),4,'Hull','Lanterns'))
 return g
def world(nodes):
 tr={}
 for o in nodes:
  p,u=tr.get(o['parent'],(Z,I))
  tr[o['name']]=(plus(p,qvec(u,o['at'])),qmul(u,o['q']))
 return tr
def tilt(a):return (cos(a*.5),sin(a*.5),0.,0.)
def mount(a):
 # Orient local +Z outwards and local X tangent to the elliptical hull.
 v=boundary(a,-.03,DECK-3.784)
 q=qmul(yaw(atan2(RY*sin(a),RX*cos(a))),tilt(pi/2))
 return plus(v,qvec(q,(-1.014,0,0))),q
def drives(t):
 out=[]
 for i,a in enumerate([.534,-.534,pi+.534,pi-.534]):
  pos,q=mount(a)
  angle=(1 if i%2 else -1)*TAU*(t or 0)
  for label,p,w,mesh in [('Drive',pos,angle,31),('Follower',plus(pos,qvec(q,(2.88,0,0))),pi/8-2*angle,32)]:
   out.append(node('%s_%02d'%(label,i+1),p,qmul(q,yaw(w)),mesh,'Hull','Transmission'))
 return out
if __name__=='__main__':
 print('Parts',[(i,b.ntri()) for i,b in pieces().items()])
 lens=[];heights=[]
 for j in range(97):
  m=world(rig(j/96))
  lens.append(norm(sub(m['Footway_02_PortSleeve'][0],m['Footway_02_PortRam'][0])))
  heights.extend([p[2] for k,(p,q) in m.items() if k.endswith('Shoe')])
 print('RAM',min(lens),max(lens),'foot',min(heights),max(heights))
