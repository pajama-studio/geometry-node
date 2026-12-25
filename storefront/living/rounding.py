"""Contouring pass for organic and turned components.
Evaluate the spline on the production mesh, so the shape survives GLB export.
Both the editable control loops and the triangle versions use this file.
"""
from art import *
from art import Art as Original
def between(a,b,c,d,u):
 # A short centripetal tangent at every joint. Avoid pulling a short link off a long one.
 ab=sub(b,a);bc=sub(c,b);cd=sub(d,c)
 dab=max(norm(ab)**.5,1e-7);dbc=max(norm(bc)**.5,1e-7);dcd=max(norm(cd)**.5,1e-7)
 m0=scale(plus(scale(ab,dbc/dab),scale(bc,dab/dbc)),dbc/(dab+dbc))
 m1=scale(plus(scale(bc,dcd/dbc),scale(cd,dbc/dcd)),dbc/(dbc+dcd))
 return plus(lerpv(b,c,u*u*(3-2*u)),plus(scale(m0,u*(1-u)**2),scale(m1,-u*u*(1-u))))
def arc_samples(ps,r,closed,detailed):
 p=list(ps);N=len(p);v=[];w=[];angles=[]
 radii=r if isinstance(r,(list,tuple))else [r]*N
 if not detailed and max(radii)<.017:return p,r
 for i,b in enumerate(p):
  if not closed and i in (0,N-1):angles.append(0);continue
  d=dot(unit(sub(b,p[i-1])),unit(sub(p[(i+1)%N],b)))
  angles.append(math.acos(max(-1.,min(1.,d)))/DEG)
 for i in range(N):
  b=p[i];v.append(b);w.append(radii[i])
  if not closed and i==N-1:continue
  j=(i+1)%N;c=p[j]
  angle=max(angles[i],angles[j])
  if angle<14 or angle>139:continue
  h=max(radii[i],radii[j]);L=norm(sub(c,b))
  if L<1.52*h or L<.012:continue
  step=16 if h>=.017 else 24 if h>.008 else 28
  count=min(5 if h>.016 else 3,ceil(angle/step))if detailed else min(2,ceil(angle/49))
  a=p[i-1] if closed or i>0 else plus(b,sub(b,c))
  d=p[(i+2)%N] if closed or i+2<N else plus(c,sub(c,b))
  for k in range(1,count):
   u=k/count;v.append(between(a,b,c,d,u));w.append(lerp(radii[i],radii[j],u))
 return v,w
class Art(Original):
 def __init__(self,*a,**kw):
  super().__init__(*a,**kw);self.turning=0;self.contours=True
 def radial(self,r,kind=0):
  r=r*max(norm(x)for x in self.ax)
  if not self.detail:return max(5,min(14,round(4+sqrt(r)*18)))
  if r<.006:return 9
  if r<.012:return 11
  if r<.018:return 13
  if r<.036:return 16
  if r<.055:return 20
  if r<.086:return 24
  if r<.137:return 29
  if r<.227:return 34
  return 40
 @contextmanager
 def direct(self):
  self.turning+=1
  try:yield
  finally:self.turning-=1
 def oval(self,p,r,m,n=None,l=None):
  x,y,z=p;u,v,w=vec(r)
  n=max(n or self.lod(14,9,6),self.radial(max(u,v)))
  if self.detail:
   l=max(l or 9,ceil(self.radial(max(w,min(u,v)))*.515))
   if l%2:l+=1
  else:l=max(l or self.lod(9,6,4),round(min(8,n*.54)))
  # Keep the same contact poles and soften the silhouette with true ellipsoid samples.
  # Each pole has one smooth fan. No skinny caps, even on tiny angled beads.
  l=max(4,l)
  profiles=[(cos(a),sin(a))for a in graded(-pi/2,pi/2,l)[1:-1]]
  path=circ(n);vs=[(x,y,z-w)]+[(x+u*rx*ca,y+v*rx*sa,z+w*dz)for rx,dz in profiles for ca,sa in path]+[(x,y,z+w)]
  first=1+(l-2)*n;last=len(vs)-1
  fs=[]
  for j in range(n):
   k=(j+1)%n
   fs.append((0,1+k,1+j))
   for t in range(1,first,n):fs.append((t+j,t+k,t+k+n,t+j+n))
   fs.append((first+j,first+k,last))
  self.raw(vs,fs,m,True)
 def rope(self,points,r,m,k=7,closed=False,soft=True,guide=None):
  p=list(points)
  if self.contours and soft and not callable(guide):
   p,r=arc_samples(p,r,closed,self.detail)
   h=max(r)if isinstance(r,(list,tuple))else r
   k=max(k,self.radial(h))
  with self.direct():super().rope(p,r,m,k,closed,soft,guide)
 def rod2(self,p,q,r,m,r2=None,n=None):
  if r2 is None:r2=r
  D=unit(sub(q,p));w=max(r,r2)
  count=max(n or self.lod(10,7,5),self.radial(w))
  i,j,_=side_frame(D)
  rings=[[plus(pos,plus(scale(i,rr*ca),scale(j,rr*sa))) for ca,sa in circ(count)]for pos,rr in [(p,r),(q,r2)]]
  super().loft(rings,m,soft=True)
 def loop(self,p,r,t,m,axis=Y,n=None):
  with self.direct():super().loop(p,r,t,m,axis,n=max(n or self.lod(20,13,9),self.radial(r)))
 def turned(self,profile,m,n=24,c=(0,0),off=0,smooth=False,seal=True):
  with self.direct():
   super().turned(profile,m,max(n,self.radial(max(r for h,r in profile)))if smooth else n,c,off,smooth,seal)
 def loft(self,loops,m,soft=False,seal=True):
  if not self.detail or self.turning or soft!=True or len(loops[0])<6 or len(loops[0])>37:
   return super().loft(loops,m,soft,seal)
  # Preserve the original colour boundaries on a richer circular or lobed outline.
  n=len(loops[0]);r=max(norm(sub(row[0],row[n//2]))for row in loops)*.5
  if self.radial(r)<=n:return super().loft(loops,m,soft,seal)
  rows=[]
  for row in loops:
   path=[]
   for j,q in enumerate(row):
    pre=row[j-1];nxt=row[(j+1)%n];after=row[(j+2)%n]
    path.extend([q,between(pre,q,nxt,after,.5)])
   rows.append(path)
  if not isinstance(m,str):m=[s if isinstance(s,str)else [col for col in s for j in range(2)]for s in m]
  super().loft(rows,m,soft,seal)

