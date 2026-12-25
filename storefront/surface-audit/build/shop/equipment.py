"""Five special builds. Visual models of hub drives, trail tyres and bindings."""
from deck import *
XAXES=((0,1,0),(0,0,1),(1,0,0))
MINX=((0,-1,0),(0,0,1),(-1,0,0))
def mountainwheel(h,p):
 r=p.dia*.5;w=p.breadth*.5
 trail=p.n==90;steps=64
 rad=r-w*1.58
 alloy=p.identtruck;trim=p.stripe
 steps=64
 with h.at(axes=XAXES):
  rings=[(-.50,rad-1.1),(-.84,rad+2.4),(-.97,rad+6.6),(-1,r-w*.87),(-.972,r-w*.69),(-.86,r-w*.562),(-.59,r-6.75),(-.31,r-4.5),(-.22,r-.7),(-.16,r),(.16,r),(.22,r-.7),(.31,r-4.5),(.59,r-6.75),(.86,r-w*.562),(.972,r-w*.69),(1,r-w*.87),(.97,rad+6.6),(.84,rad+2.4),(.5,rad-1.1)]
  skins=[p.identwheel]*len(rings);skins[7]='Bore';skins[11]='Bore';skins[17]='Grease'
  skins[16]=[trim if i in (6,7,8,9,10,12,14) else p.identwheel for i in range(steps)]
  h.turned([(az*w,rr*cos(pi/steps)) for az,rr in rings],skins,steps,off=pi/steps,smooth=True,seal=False)
  # Directional shoulder blocks. They taper into a continuous rolling rib.
  count=24 if trail else 20
  for sign in [-1,1]:
   for j in range(count):
    theta=(j+(.5 if sign>0 else 0))*TAU/count
    bands=[]
    for u,t,q,b in [(.275,r-5.1,r-1.17,.6),(.37,r-6.75,r-.68,1),(.565,r-8.48,r-1.81,1),(.776,r-w*.60,r-w*.303,.97),(.855,r-w*.68,r-w*.44,.69)]:
     mid=theta+(u-.5)*.21;half=b*.625*pi/count
     points=[]
     for rr,v in [(t,-1),(q,-.91),(q,0),(q,.91),(t,1)]:
      a=mid+v*half
      points.append((rr*sin(a),-rr*cos(a),sign*u*w))
     bands.append(points)
    h.loft(bands[::sign],p.identwheel,[False,False,False,False])

  R=rad;v=w*.8
  h.turned([(-v,R+2.13),(v,R+2.13),(v,R-1.04),(v-2,R-4.75),(-v+2,R-4.75),(-v,R-1.04)],[alloy,trim,alloy,'Steel',alloy,trim],32,smooth=[True,False,True,True,True,False],seal=False)
  q=w-5.6
  h.turned([(-q,13.6),(-q+2,16),(q-2,16),(q,13.6),(q,10.3),(q-.48,9.7),(q-.48,6.6),(q,6.11),(q,4.54),(-q,4.54)],['Steel',alloy,alloy,trim,'Stainless','Bore','Steel','Stainless','Steel','Stainless'],24,smooth=[True,True,True,False,True,False,True,False,True,False],seal=False)
  sp=7 if trail else 6
  for i in range(sp):
   with h.at(rot=TAU*i/sp):
    delta=R-16
    h.loft([[(x,y,z) for x,y in [(11,-5.35),(R-2,-2),(R-2,7.3),(11,5.35)]] for z in (-v*.57,v*.57)],alloy)
    h.cyl((R-8.25,1.83,v*.57+.76),2.4,2.1,'Stainless',6)
    h.cyl((R-8.25,1.83,v*.57+1.94),1.02,.74,'Bore',6)
def traction(h,p):
 # Stationary hub housings, on the inboard side of each rear wheel.
 a=(p.track-p.breadth)*.5
 for sign in (-1,1):
  with h.at(axes=XAXES if sign==1 else MINX):
   size=24 if not p.pneumatic else 33
   end=a-2.8
   mech=[(end-26,12),(end-23,size-3),(end-20,size),(end-16,size),(end-15,size-1.9),(end-13,size-1.9),(end-12,size),(end-4,size),(end,size-3),(end,9.1),(end-26,9.1)]
   h.turned(mech,['Steel','Bore','Gasket','Steel',p.core,p.core,'Gasket','Bore','Steel','Grease','Steel'],24,smooth=True,seal=False)
   for i in range(6):
    theta=TAU*i/6;h.cyl(((size-7)*sin(theta),-(size-7)*cos(theta),end-23),2.08,2.3,'Stainless',6,b=.29,off=theta)
def dampers(h,p):
 # Wide axles have a heavier central beam with a pair of inclined rubber stops.
 m=p.identtruck;a=(p.track-p.breadth)*.5
 for sign in (-1,1):
  with h.at(axes=XAXES if sign==1 else MINX):
   h.turned([(15,12.5),(25,14),(35,13.8),(a*.68,11.3),(a*.74,9.2)],m,16,smooth=True)
  z=p.axleheight+p.riser if not p.thru else p.axleheight-p.thick-6
  pos=18 if not p.thru else 14
  base=(pos*sign,-6,z-4)
  tip=(.345*a*sign,0,6)
  normal=unit(sub(base,tip));i=unit(cross((0,1,0),normal));j=cross(normal,i)
  span=norm(sub(base,tip))
  with h.at(tip,axes=(i,j,normal)):
   h.turned([(0,8),(4,9.3),(7.4,9.3),(8,7.9),(span-11,7.9),(span-10,10.2),(span-5,10.2),(span-3.8,7.9),(span,7.35)],['Steel',m,'Stainless',p.core,'Stainless',m,'Steel','Grease'],14,smooth=True)
def pack(h,p):
 # The narrow flanges follow the bent deck. Housings remain separately selectable.
 g=Form(p);w=p.W*.355
 for s in (-1,1):
  d=82 if p.n==45 else (114 if s==-1 else 97)
  inset=64 if p.n==45 else 132 if p.n==100 else 75
  cy=p.axley(s)-s*(inset+d/2)
  depth=29 if p.n==45 else 38 if p.n==75 else 44
  z=min(g.surface(0,cy+t*d*.5) for t in (-1,0,1))-depth
  def rim(reduce=0,tab=0):
   width=w-reduce;size=d*.5-reduce;r=min(13,size*.44)
   return [(sx*(width-r)+r*cos(ang+k*pi/6),cy+sy*(size-r)+r*sin(ang+k*pi/6)) for ang,sx,sy in [(0,1,1),(pi*.5,-1,1),(pi,-1,-1),(1.5*pi,1,-1)] for k in range(4)]
  rings=[[(x,y,z+t) for x,y in rim(rd)] for rd,t in [(15,0),(9,4),(7,depth-9),(0,depth-7)]]
  rings.append([(x,y,g.surface(x,y)+.65) for x,y in rim(0)])
  # A planar terminal cap remains seated below the lowest deck height.
  rings[-1]=[(x,y,z+depth+.35) for x,y,_ in rings[-1]]
  h.loft(rings,['SteelBlue','Bore',p.core,'Gasket'],[True,False,True,True])
  # Bonded landing bosses support the plate, including at the curved outer edge.
  for ix in (-1,1):
   for jy in (-1,1):
    x=ix*(w-21);y=cy+jy*(d*.5-20);t=g.surface(x,y)
    h.cyl((x,y,(z+depth-5+t+.55)/2),7.24,t+.55-(z+depth-5),'Gasket',12,smooth=True)
    h.cyl((x,y,z+.36),3.46,2.6,'Magnesium',12,b=.3)
    h.cyl((x,y,z-.95),1.76,.37,'Bore',6)
  if s>0:
   for j in range(-5,6):h.box((j*8,cy,z-.98),(4.4,d*.59,2.5),'Bore',.89)
  else:
   h.box((0,cy,z-.86),(87,26,2.17),'Gasket',1.3)
   h.cyl((23,cy,z-2),9,1.8,'Steel',18,b=.67)
   h.cyl((23,cy,z-2.92),5.9,.42,p.core,18)
   for j in range(4):h.box((-31+9*j,cy,z-2.13),(5.1,12,1.25),p.core if j<3 else 'Steel',.43)
   for ix in (-1,1):
    u=(p.track-p.breadth)*.5-15
    points=[(ix*u,p.axley(s)+16,p.dia/2+9),(ix*u,p.axley(s)+38,p.dia/2+16),(ix*(w-19),cy-d*.5-12,z+8),(ix*(w-34),cy-d*.5+15,z+11)]
    for a,b in zip(points,points[1:]):h.bar(a,b,3.12,'Bore',9)
    for a in points[1:-1]:h.globe(a,3.11,'Bore',9)
def bindings(h,p):
 g=Form(p)
 # An arched strap per stance. Each padded strap follows a continuous sweep
 # between two visible anchors, slightly splayed for left and right feet.
 for s in (-1,1):
  x=0;y=s*198;rot=radians(-s*15)
  with h.at((x,y,0),rot=rot):
   footz=[]
   for t in (-1,1):
    u=t*73
    z=g.surface(x-u*sin(rot),y+u*cos(rot))+p.thick
    footz.append(z+9)
    h.box((0,u,z+5),(104,38,12),'Gasket',3.4)
    h.box((0,u,z+14),(86,25,16),'SteelBlue',4.6)
    for q in (-1,1):
     h.cyl((q*45,u,z+10.6),5,3,'Stainless',10,b=.9)
     h.cyl((q*45,u,z+12.2),2.34,.81,'Bore',6)
   def strap(start,end,w,base,thick,k):
    loops=[]
    for i in range(23):
     a=lerp(start,end,i/22)
     ring=[];b=min(1.6,thick*.28)
     for u,v in [(-w,b),(-w,thick-b),(-w+2,thick),(w-2,thick),(w,thick-b),(w,b),(w-2,0),(-w+2,0)]:
      r=base+v;ring.append((u,-(73+r)*cos(a),lerp(*footz,a/pi)+(102+r)*sin(a)))
     loops.append(ring)
    h.loft(loops,k,True)
   strap(0,pi,37,-3,10,'Bore')
   strap(.33,2.66,32,5.8,5,p.core)
   strap(.57,2.28,17,10,4,'SteelBlue')
   strap(1.78,2.07,36,12.9,9,'Magnesium')
   strap(1.81,2.04,21,21,3,'Bore')
