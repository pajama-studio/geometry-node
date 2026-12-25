"""Small, metre-based mesh workshop. Z is up until the glTF packing step."""
from math import sqrt,pi,tau,cos,sin,atan2
import numpy as np
class V(tuple):
 __slots__=()
 def __new__(cls,x,y,z):return tuple.__new__(cls,(x,y,z))
 def __add__(a,b):return V(a[0]+b[0],a[1]+b[1],a[2]+b[2])
 def __sub__(a,b):return V(a[0]-b[0],a[1]-b[1],a[2]-b[2])
 def __neg__(a):return V(-a[0],-a[1],-a[2])
 def __mul__(a,f):return V(a[0]*f,a[1]*f,a[2]*f)
 __rmul__=__mul__
 def dot(a,b):return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
 def cross(a,b):return V(a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
 def norm(a):return sqrt(a.dot(a))
 def unit(a):return a*(1/a.norm())
O=V(0,0,0);U=V(0,0,1);X=V(1,0,0);Y=V(0,1,0)
def rad(q,r=1,z=0):return V(cos(q)*r,sin(q)*r,z)
def blend(a,b,t):return a+(b-a)*t
def rgb(v):
 def linear(k):
  f=(k&255)/255
  return f/12.92 if f<.04045 else ((f+.055)/1.055)**2.4
 return V(*(linear(v>>p) for p in (16,8,0)))
def lit(c,k):return c*k
def frame(d):
 a=(U if abs(d[2])<.89 else X).cross(d).unit()
 return a,d.cross(a).unit()
def perp(d,u):
 a=(u-d*d.dot(u))
 if a.dot(a)<1e-9:return frame(d)
 a=a.unit();return a,d.cross(a)
def seam(n,p,q):
 return [f for j in range(n) for f in [(p+j,p+(j+1)%n,q+(j+1)%n),(p+j,q+(j+1)%n,q+j)]]
def fan(n,p,k,reverse=False):
 return [(k,p+(j+1)%n,p+j) if reverse else (k,p+j,p+(j+1)%n) for j in range(n)]
def point_in_ring(r,a):
 t=(a%tau)*len(r)/tau;k=int(t)
 return blend(r[k%len(r)],r[(k+1)%len(r)],t-k)
class Mesh:
 def __init__(s):
  s.layers=[[],[],[]];s.draw=[[],[],[]];s.count=0;s.owners=[[],[],[]];s.tag=0
 def atom(s,key,vs,faces,colors,tier=0,anchor=None,closed=True,mark=None):
  assert len(colors)==len(vs) and len(faces)
  assert not tier or anchor is not None
  s.layers[tier].append((key,vs,faces,colors,anchor,closed))
  s.draw[tier].append(mark);s.owners[tier].append(s.tag)
  s.count+=1
 def tube(s,key,p,d,c,n=6,tier=0,anchor=None,axis=None,shades=None,turn=0,wrinkle=0,start=None,streak=0):
  """Continuous capped sweep with minimally rotating local frames."""
  vs=[];col=[];faces=[];rings=[];u=start
  assert len(p)==len(d)
  for i,(v,r) in enumerate(zip(p,d)):
   t=axis or (p[min(i+1,len(p)-1)]-p[max(0,i-1)]).unit()
   u,w=perp(t,u) if u is not None else frame(t)
   ring=[]
   shade=shades[i] if shades else .83+.20*i/(len(p)-1)
   for j in range(n):
    a=tau*j/n+turn*i
    k=1+wrinkle*(.65*cos(5*a+.29*i)+.35*sin(3*a-.22*i))
    h=v+(u*cos(a)+w*sin(a))*(r*k)
    vs.append(h);ring.append(h)
    col.append(c*(shade*(1+streak*(.58*cos(5*a)+.42*sin(3*a+.35*i)))))
   rings.append(ring)
   if i:faces+=seam(n,n*(i-1),n*i)
  faces+=fan(n,0,len(vs),True)+fan(n,n*(len(p)-1),len(vs)+1)
  vs +=[p[0],p[-1]];col+=[c*(shades[0] if shades else .82),c]
  s.atom(key,vs,faces,col,tier,anchor,True,('tube',n))
  return rings
 def drop(s,key,a,b,profile,c,n=7,tier=0,anchor=None,edge=0,tint=None,angle=0):
  """Two point poles and independently drawn latitudes for fruit and buds."""
  d=(b-a).unit();u,w=frame(d);vs=[a];cs=[c*.64];faces=[]
  for j,(h,r) in enumerate(profile):
   center=blend(a,b,h)
   for k in range(n):
    q=angle+tau*k/n
    p=center+(u*cos(q)+w*sin(q))*(r*(1+edge*cos(3*q)))
    vs.append(p)
    cs.append(blend(c,tint or c,h)*((.69+.49*h)*(.99+.053*cos(q*2))))
   if j:faces+=seam(n,1+n*(j-1),1+n*j)
  faces+=fan(n,1,0,True)+fan(n,len(vs)-n,len(vs))
  vs.append(b);cs.append(tint or c)
  s.atom(key,vs,faces,cs,tier,anchor,True,('drop',n))
  return vs
 def finalize(s,h,d):
  vs=[];cs=[];ix=[];t=[];pivot=[];meta=[];cuts=[]
  for level,layer in enumerate(s.layers):
   for key,verts,faces,colors,attach,solid in layer:
    i=len(vs);m=len(ix);n=len(verts)
    meta.append((key,level,i,n,m,len(faces),int(solid)))
    vs+=verts;cs+=colors;t+=[level]*n;pivot+=[attach if level else O]*n
    ix.extend((i+a,i+b,i+c) for a,b,c in faces)
   cuts.append((len(vs),len(ix)))
  vs=np.array(vs,dtype='f8');pivot=np.array(pivot,dtype='f8')
  # An affine correction preserves every branch intersection and attachment.
  # Solve the horizontal shear about grade which centres the full crown.
  transform=np.eye(3)
  assert abs(vs[:,2].min())<1e-8,vs[:,2].min()
  for j in (0,1):
   lower,upper=-4.,4.
   for i in range(34):
    u=(lower+upper)/2
    a=vs[:,j]-vs[:,2]*u
    if a.max()+a.min()>0:lower=u
    else:upper=u
   transform[j,j]=d/2/max(abs(a.min()),abs(a.max()))
   transform[2,j]=-u*transform[j,j]
  transform[2,2]=h/vs[:,2].max()
  vs=vs@transform;pivot=pivot@transform
  ix=np.array(ix,dtype='u2');col=np.clip(np.array(cs),0,1)
  assert len(vs)<65535
  def convert(pts):
   return np.stack([pts[:,0],pts[:,2],-pts[:,1]],axis=1).astype('<f4')
  xyz=convert(vs)
  # Weighted surface normals, shared within each leaf, smooth bark section and fruit.
  fv=xyz[ix].astype('f8')
  fn=np.cross(fv[:,1]-fv[:,0],fv[:,2]-fv[:,0])
  if np.linalg.norm(fn,axis=1).min()<1e-11:raise ValueError('Degenerate triangle')
  norm=np.zeros_like(vs)
  for j in range(3):np.add.at(norm,ix[:,j],fn)
  norm/=np.linalg.norm(norm,axis=1)[:,None]
  assert np.isfinite(norm).all()
  tier=np.array(t,dtype='<f4')
  bud=np.column_stack([np.where(tier[:,None]>0,xyz-convert(pivot),0),tier]).astype('<f4')
  base=np.where(tier>0,pivot[:,2],vs[:,2])
  flex=np.column_stack([np.full(len(t),4.),np.clip(base/h,0.,1.)**2]).astype('<f4')
  rgba=np.column_stack([np.rint(col*255),np.full(len(t),255)]).astype('u1')
  return {'POSITION':xyz,'NORMAL':norm.astype('<f4'),'COLOR_0':rgba,'_FLEX':flex,'_BUD':bud,'INDICES':ix},cuts,meta,transform.tolist()
