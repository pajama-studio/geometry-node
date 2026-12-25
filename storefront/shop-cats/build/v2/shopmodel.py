"""Small furniture and props, with centimetre construction guides and independent origins."""
from contact import *
from contextlib import contextmanager
def aim(x=0,y=0,z=0):return Euler(tuple(radians(t)for t in(x,y,z)),'XYZ').to_matrix()
def turn(d=0):return aim(z=d)
class Model(Form):
 def __init__(self,key):
    super().__init__(key);self.pieces=[];self.style('98613d')
 @contextmanager
 def piece(self,title,ink,pt=(0,0,0),rot=None,scale=None):
    n=len(self.v);m=len(self.f);old=self.ink;self.style(ink)
    yield
    if pt!=(0,0,0) or rot or scale:
      rot=rot or Matrix.Identity(3);scale=scale or (1,1,1);d=V3(pt)
      self.v[n:]=[tuple(d+rot@V3((x*scale[0],y*scale[1],z*scale[2])))for x,y,z in self.v[n:]]
    self.pieces.append((title,n,len(self.v),m,len(self.f)));self.style(old)
 def bevel(self,size,r=.26,segs=3,corner=None):
    a,b,c=[d*.5 for d in size];r=min(r,a*.89,b*.89,c*.89)
    corner=min(corner or r,min(a,b)*.996);corner=max(corner,r);ring=[]
    for step in range(2):
     for j in range(segs+1):
      th=pi*.5*((j/segs-1) if step==0 else j/segs)
      h=(1 if step else -1)*(c-r)+r*sin(th);rr=corner-r+r*max(.016,cos(th))
      row=[]
      for k in range(4):
       u=(a-corner)*(1 if k in (0,3) else -1);v=(b-corner)*(1 if k<2 else -1)
       for q in range(segs+1):
        alpha=pi*.5*(k+q/segs);row.append((u+rr*cos(alpha),v+rr*sin(alpha),h))
      ring.append(self.ring(row))
    self.close(ring)
 def cube(self,n,col,center,size,r=.28,rot=None,corner=None,q=3):
    with self.piece(n,col,center,rot):self.bevel(size,r,q,corner)
 def pod(self,n,col,center,radius,rot=None,power=1,seg=22,bands=14):
    with self.piece(n,col):self.ball(center,radius,seg,bands,rot,power)
 def lathe(self,n,col,center,profile,rot=None,seg=48,loop=False):
    with self.piece(n,col):self.revolve(center,profile,seg,rot,loop)
 def cord(self,n,col,ps,r,axis=(1,0,0),seg=10,loop=False):
    with self.piece(n,col):self.tube(ps,r,seg=seg,axis=axis,loop=loop)
 def loop(self,n,col,center,r,d,rot=None,seg=64,tube=10):
    with self.piece(n,col,center,rot):
     x,y=r if type(r)==tuple else (r,r)
     self.tube([(x*cos(q*tau/seg),y*sin(q*tau/seg),0)for q in range(seg)],d,seg=tube,axis=(0,0,1),loop=True)
 def badge(self,n,col,origin,points,t=.08,rot=None):
    with self.piece(n,col,origin,rot):
     self.patch([V3((x,y,0))for x,y in points],(0,0,0),(0,0,1),[(.923,0),(1,t*.265),(.99,t*.82),(.94,t)])
 def bounds(self):
    a=np.array(self.v);return a.min(axis=0),a.max(axis=0)
 def item(self,c,xyz=(0,0,0),angle=0,rough=.61):
    o=install(self,c);o.data.materials[0]=material('Pigment '+str(int(rough*100)),None,rough)
    o.location=V3(xyz)*.01;o.rotation_euler.z=radians(angle)
    return o
def star(n,r,core=.51,init=pi/2):
 return [(r*(core if i%2 else 1)*cos(init+i*pi/n),r*(core if i%2 else 1)*sin(init+i*pi/n))for i in range(n*2)]
ink='283d41';night='183f42';pine='19605c';pool='208580';cream='ffefcc';milk='fff5e0'
gold='e9ac48';ochre='c88537';honey='de9546';oak='b36638';elm='ca8a55';clay='b94734'
brass='d79c50';bark='75432b';berry='9a3939';ecru='f7d6a1';blue='54758e';lagoon='67a99b'
ASSETS={}
def item(key,caption,material=.58):
 def wrap(f):
    ASSETS[key]=(caption,material,f);return f
 return wrap
def asset(key):
 m=Model(key);ASSETS[key][2](m)
 return m

