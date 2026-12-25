"""Two interchangeable renderable states of the same eleven ash steps."""
from rig import *
COUNT=11;GAP=.215
def roller_yoke(b):
 for s in SIDES:
  x=s*.197
  b.ring((x,0.,-.0018),.047,.014,'Twine',16,6,X)
  with b.at((x,0.,0.),rot=pi/2):
   for d in SIDES:b.pin((0.,d*.031,0.),.054,.016,'Brass',12,bevel=.003)
def rung(b,p,angle,i):
 with b.at(p,tilt=angle):
  b.box(Z,(.512,.076,.031),'Grain'if i%4 else 'LightGrain',.006)
  for s in SIDES:
   with b.at((s*.197,0.,0.),rot=pi/2):
    b.tube(Z,.010,.026,.042,'Matte',8)
  if i in (0,10):
   for s in SIDES:b.box((s*.238,0.,0.),(.018,.077,.035),'Teal',.004,True)
def hang(b):
 with b.part('LadderDown'):
  roller_yoke(b)
  def line(t):return (-.047-.158*t-.047*sin(pi*t),-t*2.405)
  for s in SIDES:
   x=s*.197
   b.rope([(x,*line(t))for t in graded(0,1,10)],.014,'Twine',7,guide=X)
   b.bar((x,-.052,-.052),(x,-.062,-.109),.019,'Soft',9)
   b.cyl((x,-.206,-2.38),.02,.066,'Hemp',8,b=.005)
  for i in range(COUNT):
   y,z=line((.164+GAP*i)/2.405)
   rung(b,(0.,y,z),0.,i)
   for s in SIDES:b.cyl((s*.197,y,z-.032),.023,.024,'Hemp',7)
 b.add('FootStep',(0.,*line((.164+GAP*(COUNT-1))/2.405)),note='Lower rung. Positive Y is up in the GLB.')
def roll(b):
 b.add('LadderSocket',LADDER,note='Attach LadderDown here at identity after hiding LadderRolled.')
 with b.part('LadderRolled',Z,'LadderSocket','Hide before attaching the open version.'):
  roller_yoke(b)
  cy=-.294;cz=-.186
  # Follow the rope continuously from the inside of the rolled bundle to the pin.
  pts=[];dist=0;kt=.012
  for i in range(129):
   u=i/128
   ang=-2.53*TAU*(1-u)+.41
   rad=.054+.187*u
   y,z=cy+rad*cos(ang),cz+rad*sin(ang)
   if i:dist+=hypot(y-pts[-1][1],z-pts[-1][2])
   pts.append((dist,y,z,ang))
  anchors=[]
  for j in range(COUNT):
   t=.058+GAP*j
   idx=next(i for i in range(1,len(pts))if pts[i][0]>=t)
   a,c=pts[idx-1],pts[idx]
   _,y,z,ang=lerpv4(a,c,(t-a[0])/(c[0]-a[0]))
   rung(b,(0.,y,z),ang-pi*.5,j)
   for fy in SIDES:
    for dz in SIDES:
     anchors.append((y+fy*.034*sin(ang)+dz*.013*cos(ang),z-fy*.034*cos(ang)+dz*.013*sin(ang)))
  for s in SIDES:
   x=s*.197
   b.rope([(x,y,z)for _,y,z,_ in pts[::2]]+[(x,-.052,-.061),(x,-.034,-.022)],.014,'Twine',6,guide=X)
   b.bar((x,-.062,-.075),(x,-.042,-.043),.019,'Soft',8)
  # Cinch the actual slats. The inside seam follows the outer contacts of the spiral.
  hull=wrap_hull(anchors)
  for s in SIDES:
   x=s*.128
   def edge(offset):
    points=[]
    for i,(y,z)in enumerate(hull):
     y0,z0=hull[i-1];y1,z1=hull[(i+1)%len(hull)]
     dy,dz=z1-z0,y0-y1
     r=hypot(dy,dz)
     points.append((y+offset*dy/r,z+offset*dz/r))
    return points
   ext=edge(.013);inner=edge(.0008)
   b.loft([[(x+q,y,z)for y,z in contour]for q,contour in [(-.026,ext),(.026,ext),(.026,inner),(-.026,inner)]],
          ['Sea','Rim','Paint','Teal'],seal=False)
   # Lever clasp at the middle of the outward-facing segment.
   jj=min(range(len(ext)),key=lambda i:(ext[i][0]+ext[i-1][0])*.5+abs((ext[i][1]+ext[i-1][1])*.5-cz)*.292)
   y0,z0=ext[jj-1];y1,z1=ext[jj]
   with b.at((x,(y0+y1)/2,(z0+z1)/2),tilt=atan2(y1-y0,z0-z1)):
    b.box((0.,-.008,0.),(.064,.023,.068),'Brass',.006)
    b.box((0.,-.021,0.),(.039,.013,.042),'Rim',.003,True)
   jj=max(range(len(ext)),key=lambda i:ext[i][0]+ext[i][1])
   yf,zf=ext[jj]
   b.rod((x,-.018,.004),(x,yf,zf),.043,.014,'Sea')
  b.bar((-.147,-.047,-.004),(.147,-.047,-.004),.016,'Grain',8)
  b.ring((0.,-.051,.039),.044,.011,'Gold',16,6,Y)
  b.rod((0.,-.054,.079),(0.,.009,.104),.047,.021,'Canvas')
  b.rod((0.,0.,.102),(0.,.043,.099),.054,.022,'Teal')
 b.add('LadderPull',(0.,.022,.099),'LadderRolled','Upper pull tab.')
def wrap_hull(pts):
 def half(rows):
  seq=[]
  for a,b in rows:
   while len(seq)>1:
    i,j=seq[-2];u,v=seq[-1]
    if (u-i)*(b-j)-(v-j)*(a-i)>1e-9:break
    seq.pop()
   seq.append((a,b))
  return seq[:-1]
 return half(sorted(pts))+half(sorted(pts,reverse=True))
def lerpv4(a,c,t):return tuple(lerp(x,y,t)for x,y in zip(a,c))
