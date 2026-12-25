"""Bellwater curved joinery. Assumes metres in a Z-up authoring frame."""
from rounding import *
class Enamel(Art):
 # Limit the error between a circular arc and the rim chord. Preserve bearings and fit.
 def radial(self,r,kind=0):
  prior=super().radial(r,kind)
  d=r*max(norm(a) for a in self.ax)
  if d<.027:return prior
  limit=.000218 if self.detail else .00198
  count=math.ceil(pi/math.acos(1-min(.5,limit/d)))
  return max(prior,min(72 if self.detail else 24,4*math.ceil(count/4)))
 # Set a genuine soft corner around both ends. Preserve the exact nominal face planes.
 def chamfer(self,c,d,m,rounding=.035,edge=.006,n=None):
  x,y,z=c;u,v,h=[a*.5 for a in d]
  r=min(rounding,.982*u,.982*v)
  assert min(r,h)>0
  e=min(edge,h*.84,r*.82)
  ns=n or (max(3,min(10,ceil(self.radial(r)*.25)))if self.detail else (3 if r>.022 else 2))
  # Share the same tangent points at the start and end of each long straight edge.
  cross=[]
  for i,(a,b)in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))):
   for q in graded(i*pi*.5,(i+1)*pi*.5,ns):
    cross.append((x+(u-r)*a,y+(v-r)*b,cos(q),sin(q)))
  def row(zz,s):return [(u0+(r-s)*ca,v0+(r-s)*sa,z+zz)for u0,v0,ca,sa in cross]
  loops=[]
  if self.lite or e<=.00001:loops=[row(-h,0),row(h,0)]
  else:
   count=3 if e>.009 else 2
   for ang in graded(-pi*.5,0,count):loops.append(row(-h+e+e*sin(ang),e*(1-cos(ang))))
   for ang in graded(0,pi*.5,count):loops.append(row(h-e+e*sin(ang),e*(1-cos(ang))))
  with self.direct():self.loft(loops,m,True)
 def dowel(self,p,r,h,m='Brass',axis=UP,bevel=0,n=None,smooth=True):
  if not smooth:return super().dowel(p,r,h,m,axis,bevel,n,False)
  n=max(n or (10 if self.detail else 7),self.radial(r))
  a=h*.5;e=min(.863*a,.637*r,bevel)
  with self.at(p,axes=side_frame(axis)):
   if self.lite or not e:return self.turned([(-a,r),(a,r)],m,n,smooth=True)
   rings=[]
   count=3 if e>.009 else 2
   for t in graded(-pi*.5,0,count):rings.append((-a+e+e*sin(t),r-e+e*cos(t)))
   for t in graded(0,pi*.5,count):rings.append((a-e+e*sin(t),r-e+e*cos(t)))
   self.turned(rings,m,n,smooth=True)
 def sleeve(self,p,r0,r1,h,m='Brass',axis=UP,bead=0):
  a=h/2;e=min((r1-r0)*.41,.68*a,bead)
  with self.at(p,axes=side_frame(axis)):
   if self.detail and e:
    path=[(-a,r1-e),(-a+e,r1),(a-e,r1),(a,r1-e),(a,r0+e),(a-e,r0),(-a+e,r0),(-a,r0+e)]
   else:path=[(-a,r1),(a,r1),(a,r0),(-a,r0)]
   self.turned(path,m,max(self.n,self.radial(r1)),smooth=True,seal=False)
 def mount2(self,p,q,r,m='Brass',collar='Gold',f=.55):
  self.rod2(p,q,r,m)
  if self.detail:self.disc(lerpv(p,q,f),r*1.29,r*.897,collar,sub(q,p),bev=.002)
 def bell(self,p,r,h,m,up=UP):
  with self.at(p,axes=side_frame(up)):
   self.lathe(Z,[(h*v,r*u)for u,v in [(1,0),(1,.1),(.98,.25),(.916,.474),(.791,.653),(.61,.814),(.413,.937),(.22,.98),(.09,1)]],m)
 def rail(self,p,q,r,m='Brass',cap='Gold'):
  self.rod2(p,q,r,m)
  for end in (p,q):self.peb(end,r*1.091,cap)
def around(n,r,start=0):return [(r*x,r*y,0)for x,y in circ(n,start)]
def zoff(p,z):return (p[0],p[1],p[2]+z)
def shop_curve(t):
 return pulse(t,.068,.441,.653,.942)

