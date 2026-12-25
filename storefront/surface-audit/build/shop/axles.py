"""Cast hangers, pivot struts, removable fasteners and rolling stock."""
from deck import *
from equipment import *
XAXES=((0,1,0),(0,0,1),(1,0,0))
MINX=((0,-1,0),(0,0,1),(-1,0,0))
def rolling(h,p):
 # The tyre, shoulders, bead, both bearing faces and inner sleeve form one
 # continuous, bored shell. Local +X is outboard. The flats take a 4 mm spindle.
 r=p.dia/2;w=p.breadth/2
 n=32;wide=p.breadth>=40
 m=p.identwheel;edge=p.stripe
 # Face paint and an index tick stay with the rotating wheel.
 tick=[edge if i in (2,3,4) else m for i in range(n)]
 tick2=[edge if i not in (4,5,7) else m for i in range(n)]
 roll=2.4 if wide and p.code not in ('mini','slalom') else 4.7 if wide else [5.1,3.3,4.2,5.9,3.7][p.n%5]
 a=w-5.6
 points=[(-w,12.35),(-w,r-roll),(-w+roll*.23,r-roll*.37),(-w+roll*.57,r-roll*.08),
         (-w+roll,r),(w-roll,r),(w-roll*.56,r-roll*.08),(w-roll*.21,r-roll*.34),(w,r-roll),(w,r-roll-1.3),
         (w-.27,r-roll-2.22),(w-.54,r-roll-3.6),(w-.69,14.25),(w-1.16,12.35),(a,11.88),(a,10.86),(a-.52,10.17),(a-.52,6.85),(a,6.16),(a,4.59),(-a,4.59),(-a,6.16),(-a-.52,6.85),(-a-.52,10.17),(-a,10.86),(-a,11.88)]
 paint=[m,m,m,m,m,m,m,m,tick2 if p.n%4 else m,m,tick if p.n%4 else edge,m,edge if wide else m,m,'Stainless','Steel','Bore','Steel','Stainless','Steel','Stainless','Steel','Bore','Steel','Stainless',m]
 soft=[False,True,True,True,True,True,True,True,False,False,False,False,True,True,False,True,False,True,False,True,False,True,False,True,False,True]
 assert len(paint)==len(points)==len(soft)
 with h.at(axes=XAXES):
  h.turned([(z,t*cos(pi/n)) for z,t in points],paint,n,off=pi/n,smooth=soft,seal=False)
def rounded(w,d,r,z,x=0,y=0):
 a=w*.5;b=d*.5
 return [(x+sx*(a-r)+r*cos(ang+k*pi/4),y+sy*(b-r)+r*sin(ang+k*pi/4),z) for ang,sx,sy in [(0,1,1),(pi*.5,-1,1),(pi,-1,-1),(1.5*pi,1,-1)] for k in range(3)]
def slab(h,cy,zlo,zhi,w,d,r,e,mat):
 e=min(e,(zhi-zlo)*.43)
 h.loft([rounded(w-2*q,d-2*q,r-q,z,y=cy) for z,q in ((zlo,e),(zlo+e,0),(zhi-e,0),(zhi,e))],mat,[True,False,True])
def mounting_plate(h,cy,zlo,zhi,w,d,r,e,mat):
 # Four closed bores align with the full-thickness drill lands in the plank.
 e=min(e,(zhi-zlo)*.42);lut={};verts=[];faces=[];soft=[]
 def v(x,y,z):
  key=round(x,6),round(y,6),round(z,6)
  if key not in lut:lut[key]=len(verts);verts.append((x,y+cy,z))
  return lut[key]
 def f(q,s):
  faces.append(tuple(q));soft.append(s)
 for a,b in ((1,1),(-1,1),(-1,-1),(1,-1)):
  def section(t,z):
   x=w*.5-t;y=d*.5-t;rad=r-t
   arc=[(x-rad+rad*cos(i*pi/8),y-rad+rad*sin(i*pi/8)) for i in range(5)]
   points=[(0,0),(x,0),(x,17),(x,25)]+arc+[(16,y),(8,y),(0,y),(0,25),(0,17)]
   return [v(a*i,b*j,z) for i,j in points]
  rows=[section(t,z) for t,z in ((e,zlo),(0,zlo+e),(0,zhi-e),(e,zhi))]
  def hole(z):
   ring=[]
   for k in rows[0]:
    xx,yy,_=verts[k]
    u=atan2(yy-cy-b*HALF,xx-a*BOLT)
    ring.append(v(a*BOLT+3.18*cos(u),b*HALF+3.18*sin(u),z))
   return ring
  bores=[hole(zhi),hole(zlo)]
  for layer,(low,high) in enumerate(zip(rows+bores,rows[1:]+bores+rows[:1])):
   for j in range(1,11) if layer<3 else range(14):
    k=(j+1)%14
    q=(low[j],low[k],high[k],high[j])
    f(q if a*b==1 else q[::-1],layer in (0,1,2,4))
 used=sorted({i for f in faces for i in f});lookup={k:i for i,k in enumerate(used)}
 h.raw([verts[k] for k in used],[tuple(lookup[k] for k in f) for f in faces],mat,soft)


def hardware(h,p,s):
 off=p.sensor(s);z0=p.base-p.dia/2;z1=z0+p.thick
 if p.thru:z1+=6
 bottom=(p.axleheight-5.5) if not p.thru else z0
 if p.gear=='Surf' and s>0:bottom+=p.riser
 for i in (-1,1):
  for j in (-1,1):
   x=i*BOLT;y=off+j*HALF
   # Screw with dark hex recess, threaded end and a locknut below.
   with h.at((x,y,0)):
    h.cyl((0,0,(bottom+z1-7)*.5),2.25,z1-bottom+7,'Steel',10,smooth=True)
    # The socket itself is modelled into the head.
    h.turned([(z1-.37,3.85),(z1+.39,4.65),(z1+1.06,4.08),(z1+1.06,1.95),(z1+.47,1.52)],['Stainless' if (j<0 or s<0) else 'Brass']*3+['Bore'],12,smooth=[True,True,False,True])
    h.cyl((0,0,bottom-2.39),4.26,5.22,'Steel',6,b=.51)
    h.cyl((0,0,bottom-5.04),3.75,.91,'Grease',10)
def casting(h,p,s):
 alloy=p.identtruck;cb=p.sensor(s)
 swivel=p.gear=='Surf' and s>0
 az=p.axleheight
 # Adhesive-free interface. Fasteners are separate from the hanger.
 if p.thru:
  mounting_plate(h,cb,az,az+6,55,73,6,1.17,alloy)
  slab(h,cb,az-p.thick-5,az+.9,20,61,4,1.1,'Steel')
  slab(h,cb,az-p.thick-6,az-p.thick-.07,39,47,5,.81,alloy)
  cr=az-p.thick-5
 else:
  if swivel:az+=p.riser
  if p.riser and not swivel:
   mounting_plate(h,cb,az,az+p.riser,54,72,5,.67,'Gasket')
  mounting_plate(h,cb,az-5.5,az,55,73,6,1.12,alloy)
  cr=az-5
 if swivel:
  # Stepped spring housing, race and eccentric arm on the front only.
  h.turned([(cr-26,16.2),(cr-24,18.4),(cr-21.9,18.4),(cr-21.6,17.1),(cr-19,17.1),(cr-18.1,19),(cr-14,19.6),(cr+.8,20.1)],['Magnesium',alloy,'Steel','Gasket','Steel',alloy,alloy],24,(0,cb+6),smooth=True)
  slab(h,cb-5,cr-28,cr-23,31,52,8,1.4,alloy)
  h.cyl((0,cb+7,cr-27.5),8,3,'Steel',18,b=.53,smooth=True)
  cr-=27
 a=p.track*.5-p.breadth*.5
 # Continuous axle with shouldered casting, spacers and recessed axle nuts.
 with h.at(axes=XAXES):
  prof=[(0,10.9),(a*.35,10.74),(a*.63,9.87),(a-4,9.3),(a-1.8,8.61),(a-1.8,6.2),(a+.24,6.2)]
  h.turned([(-q,r) for q,r in prof[:0:-1]]+prof,alloy,16,off=pi/16,smooth=True)
  h.cyl((0,0,0),3.98,p.track+p.breadth+4,'Steel',12,smooth=True)
 for sign in (-1,1):
  with h.at(axes=XAXES if sign==1 else MINX):
   h.cyl((0,0,a+2.75),6.01,5.7,'Stainless',16,b=.39,smooth=True)
   x=a+p.breadth-5.6
   h.cyl((0,0,x+3.23),6.42,6.47,'Stainless',6,b=.79)
   h.cyl((0,0,x+6.17),5.92,1.37,'Steel',14,b=.33,smooth=True)
   h.cyl((0,0,x+7.39),3.61,1.03,'Bore',12,b=.23)
 # Cast strut converging on a rubber cup. Mirror the leverage for reverse trucks.
 rev=p.reverse
 q=1 if rev else -1
 corner=(-19 if rev else 5) if not swivel else 2
 y=(-20 if rev else 4) if not swivel else -1
 def ellipse(z,c,rx,ry,k=16):
  return [(rx*cos(i*TAU/k),c+ry*sin(i*TAU/k),z) for i in range(k)]
 h.loft([ellipse(2,0,a*.689,7.8),ellipse(8,0,a*.592,8.1),ellipse(15,corner*.36,21.1,8.7),ellipse(cr-14,y*.87,9.3,8.74),ellipse(cr-7,y,7.8,7.73)],alloy,True)
 h.turned([(cr-11,9.4),(cr-10,10.4),(cr-8,10.36),(cr-7.8,11.65),(cr+.43,12.8)],['Gasket','Gasket','Steel',alloy],16,(0,y),smooth=True)
 yk=5.5 if rev else (-22.5 if swivel else -24.)
 ang=radians(27 if rev else 12 if not swivel else 18)
 # The central eye and two polyurethane bushings are separated by washers.
 run=cr/cos(ang)
 depth=min(43.,run-3.5)
 eye=depth*.48
 st=(0,yk+q*sin(ang)*eye,cr-cos(ang)*eye)
 with h.at((0,yk,cr),tilt=q*ang):
  stack=[(-depth,6.32),(-depth+4.77,6.32),(-depth+4.82,9.9),(-depth+6.14,10.37),(-depth+6.14,9.2),(-eye-4,11.12),(-eye-4,13.37),(-eye+4,13.37),(-eye+4,11.74),(-5.4,12.4),(-5.4,13.05),(-3.9,13.17),(-3.7,13.46),(2,14.4)]
  h.turned(stack,['Steel','Stainless','Steel','Stainless',p.core,alloy,alloy,alloy,p.core,'Stainless','Steel','Steel',alloy],16,smooth=[True,False,True,False,True,False,True,False,True,False,True,False,True])
  h.cyl((0,0,-depth+.68),6.42,6.83,'Stainless',6,b=.48)
  h.cyl((0,0,-depth-2.66),4.78,1.05,'Bore',12,b=.22)
  h.cyl((0,0,-depth-3.12),3.65,1.16,'Steel',10,b=.41)
 # Taper the hanger back to the bushing cradle, rather than a flat bridge.
 k=unit(st);ey=cross(k,(1,0,0))
 with h.at(axes=((1,0,0),ey,k)):
  v=norm(st)
  h.loft([ellipse(1,0,a*.65,6.74),ellipse(7,0,a*.493,6.28),ellipse(v*.61,0,15.5,5.03),ellipse(v-3,0,12,3.75)],alloy,True)
def board(p):
 h=Maker(p.label);h.axes={};h.p=p
 h.info=dict(Number=p.ident,Design=p.name,Cut=p.cut,Series=p.series,Length_mm=p.L,Width_mm=p.W,Axle_span_mm=p.span,Wheel_mm=p.dia)
 with h.at(layer='Deck'):blank(h,p)
 if p.code in ('hammer','reissue','free'):
  with h.at(layer='Guards'):pads(h,p)
 if p.powered:
  with h.at(layer='Drive housings'):pack(h,p)
 if p.n==90:
  with h.at(layer='Bindings'):bindings(h,p)
 for s,end in [(1,'Front'),(-1,'Rear')]:
  cy=p.axley(s);axis=(0,cy,p.dia/2)
  with h.at(axis,rot=pi if s<0 else 0):
   with h.at(layer=end+' truck'):
    casting(h,p,s)
    if s<0 and p.powered:traction(h,p)
    if p.pneumatic:dampers(h,p)
   with h.at(layer=end+' bolts'):hardware(h,p,s)
  for direction,side in [(1,'R'),(-1,'L')]:
   origin=(direction*p.track/2,cy,p.dia/2)
   with h.at(origin,rot=pi if direction<0 else 0,layer=end+' wheel '+side):
    h.axes[h.layer]=origin
    (mountainwheel if p.pneumatic else rolling)(h,p)
 for layer,d in h.layers.items():
  assert len(d.v)==len({i for f in d.f for i in f}),(p.ident,layer,'unused vertex')
 return h
if __name__=='__main__':
 for p in BOOK:
  h=board(p);sp=h.spec();assert abs(sp['min'][2])<.0001
  if p.n%5==1:print(p.ident,sp['min'],sp['max'],sp['triangles'],sp['vertices'],sp['solids'])
