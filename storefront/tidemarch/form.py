"""Small closed solids for Tidemarch. Metres. Local forward = -Y."""
import math,os,sys,json,random,hashlib
from pathlib import Path
from math import pi,cos,sin,sqrt,radians,hypot,atan2,tan,atan,ceil,floor
from contextlib import contextmanager
TAU=pi*2
D=Path(__file__).resolve().parent
W=Path(os.environ.get("W",D/'build'))
H=Path(os.environ.get("H",W/'Production'))
K=H/'Tidemarch'; R=H/'Verification'; M=H/'Listing/Media'
for folder in (K/'Blender',K/'GLB/Parts',K/'Guide',H/'Integration',R,M,W/'preview',W/'logs'):folder.mkdir(exist_ok=True,parents=True)
P=dict(
 Milk='FAF0D8',Chalk='F6F2DF',Pearl='E5E5CF',Almond='EEDDB7',Buff='E7C894',Wheat='E5B579',Ochre='CD8E46',Lemon='F5BF4F',Saffron='EEA431',Sand='D8BC95',
 Rust='A2442B',Brick='B9583D',Coral='C86C4C',Poppy='D1422C',Vermilion='E44932',Cherry='A82D25',Claret='803C34',Rose='DA8970',Pink='E3AE89',
 Iron='273B40',Coal='222F32',Jet='20292C',Slate='445864',Zinc='7C8C8B',Granite='878371',Pebble='B2A792',Rock='786A5A',Clay='B9997B',Dune='C8B998',Ash='A49B85',Ivory='F1DDBF',
 Lake='346582',Sky='6D9EB5',Mist='A2C3C4',Ceramic='E3F2EC',Navy='233E50',Reed='739275',Sage='81A795',Pine='205044',Green='346D55',Jade='30836E',Bottle='205153',Verdigris='438476',Pool='79B5A7',
 Teak='91603F',Cedar='A76A48',Pinewood='D79759',Cut='E5B46F',Mocha='744529',Beam='5D3C2C',Rope='DAB686',Cord='EBD0A0',Copper='BD683B',Brass='C79345',Honey='EDA648',Gold='FFCE72',
 Window='56878B',Shade='305861',Curtain='E8D5AB',Glass='9CD3D7',Clear='B9E4E0',Lamp='FFCF67',Prism='FFDD8C',Flame='FFF0AE',Light='F8BE61',Dusk='C49958',
 Ground='9EAC60',Grass='9CAA5E',Moss='879751',Hill='8E9E57',Field='B2B561',Daisy='FFE8A1',Leaf='729741',LeafLight='99B44B',Stem='506F36',Fir='285948',Spruce='3D7550',Bay='4E8153',Cypress='476340',
 Breaker='CDE7D6',Shallow='65B6AE',Water='419BA1',Deep='267787',Reef='509D97',Foam='DBECE0',Path='DABC89',Plaster='F1DABE',Paving='D8C199',Strata='877361',Ledge='B49B78',Drift='E1C38F',Mud='9A795D',Paper='ECDCBF',CoolPaper='BECEC7',BluePaper='28455D',White='FFFFFF',
)
def tint(h):
 def lin(x):return x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4
 return tuple(lin(int(h[i:i+2],16)/255) for i in (0,2,4))
def rgb(key):return tint(P[key])
def stable(k):return int.from_bytes(hashlib.sha256(str(k).encode()).digest()[:5],'little')
def ring(r,z=0,n=24,off=0,c=(0,0)):
 # r measured to face centre. Start from front-left.
 R=r/cos(pi/n)
 return [(c[0]+R*sin(a),c[1]-R*cos(a),z) for a in (off+(2*i-1)*pi/n for i in range(n))]
def plus(a,b):return (a[0]+b[0],a[1]+b[1],a[2]+b[2])
def sub(a,b):return (a[0]-b[0],a[1]-b[1],a[2]-b[2])
def scale(a,k):return (a[0]*k,a[1]*k,a[2]*k)
def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def dot(a,b):return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
def norm(a):return sqrt(dot(a,a))
def unit(a):return scale(a,1/norm(a))
def lerp(a,b,k):return a+(b-a)*k
def xf(p,axes):
 x,y,z=p; i,j,k=axes
 return (x*i[0]+y*j[0]+z*k[0],x*i[1]+y*j[1]+z*k[1],x*i[2]+y*j[2]+z*k[2])
def frame(rot=0,tilt=0):
 c=cos(rot);s=sin(rot);a=cos(tilt);b=sin(tilt)
 return ((c,s,0),(-s*a,c*a,b),(s*b,-c*b,a))
def xy(r,a,z=0): return (r*sin(a),-r*cos(a),z)
def rolled(pts,t):
 s,c=sin(t),cos(t)
 return [(c*x-s*y,s*x+c*y,z) for x,y,z in pts]
def bounds(pts):
 ax=list(zip(*pts));return [tuple(min(v) for v in ax),tuple(max(v) for v in ax)]
def mixname(s):return ''.join(c for c in s if c.isalpha() or c.isdigit() or c in '-_ ')
class Data:
 def __init__(self):
  self.v=[];self.f=[];self.codes=[];self.smooth=[];self.count=0;self.atom=[]
 def add(self,vs,fs,mats,soft):
  o=len(self.v);self.count+=1;self.atom.append((o,len(vs),len(self.f),len(fs)))
  self.v.extend(vs)
  self.f.extend([tuple(i+o for i in f) for f in fs])
  if isinstance(mats,str):self.codes.extend([mats]*len(fs))
  else:self.codes.extend(mats)
  if isinstance(soft,bool):self.smooth.extend([soft]*len(fs))
  else:self.smooth.extend(soft)
 def triangles(self):return sum(len(f)-2 for f in self.f)
class Maker:
 def __init__(self,name):
  self.name=name;self.layers={};self.layer='Body';self.ori=(0,0,0);self.ax=frame()
  self.info={};self.notes=[]
 def __repr__(self):
  return self.name+'  '+str({k:m.triangles() for k,m in self.layers.items()})
 @contextmanager
 def at(self,c=(0,0,0),rot=0,tilt=0,layer=None,axes=None):
  o=self.ori,self.ax,self.layer
  self.ori=self.world(c)
  self.ax=tuple(xf(a,self.ax) for a in (axes or frame(rot,tilt)))
  if layer:self.layer=layer
  try:yield self
  finally:self.ori,self.ax,self.layer=o
 def world(self,x):return plus(self.ori,xf(x,self.ax))
 def raw(self,vs,fs,m,soft=False):
  if self.layer not in self.layers:self.layers[self.layer]=Data()
  assert len(fs)>0 and (isinstance(m,str) or len(fs)==len(m)),(self.layer,len(fs),m)
  self.layers[self.layer].add([self.world(v) for v in vs],fs,m,soft)
 def meshbox(self,A,B,m):
  self.box(tuple((a+b)*.5 for a,b in zip(A,B)),sub(B,A),m)
 def box(self,c,d,m,b=0,horiz=False):
  x,y,z=c;u,v,h=[a/2 for a in d]
  assert min(u,v,h)>0,(self.layer,c,d,m)
  if b:
   e=min(b,u*.6,v*.6,h*.6)
   def rec(t):
    s=u-t;q=v-t;r=e-.5*t
    return [(-s+r,-q),(s-r,-q),(s,-q+r),(s,q-r),(s-r,q),(-s+r,q),(-s,q-r),(-s,-q+r)]
   if horiz:self.loft([[(x+a,y+b,t) for a,b in rec(0)] for t in (z-h,z+h)],m)
   else:self.loft([[(x+a,y+b,t) for a,b in rec(red)] for t,red in [(z-h,e),(z-h+e,0),(z+h-e,0),(z+h,e)]],m)
   return
  vs=[(x+a,y+b,k) for k in (z-h,z+h) for a,b in [(-u,-v),(u,-v),(u,v),(-u,v)]]
  self.raw(vs,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m)
 def loft(self,loops,m,soft=False,seal=True):
  # closed monotone shells. With seal=False rings run up the outside and back down inside.
  n=len(loops[0]);l=len(loops);assert n>2 and l>=2 and all(len(r)==n for r in loops)
  f=[];c=[];s=[]
  for i in range(l-int(seal)):
   color=m if isinstance(m,str) else m[i]
   a=i*n;b=(i+1)%l*n
   for j in range(n):
    k=(j+1)%n;f.append((a+j,a+k,b+k,b+j))
    c.append(color if isinstance(color,str) else color[j]);s.append(soft if isinstance(soft,bool) else soft[i])
  if seal:
   f.extend([tuple(reversed(range(n))),tuple(range((l-1)*n,l*n))]);s.extend([False,False])
   c.extend([c[0],c[-1]])
  self.raw([v for row in loops for v in row],f,c,s)
 def turned(self,profile,m,n=24,c=(0,0),off=0,smooth=False,seal=True):
  self.loft([ring(r,z,n,off,c) for z,r in profile],m,smooth,seal)
 def tube(self,c,r1,r2,h,m,n=20,off=0):
  assert 0<r1<r2 and h>0
  x,y,z=c;a=z-h/2;d=z+h/2
  self.turned([(a,r2),(d,r2),(d,r1),(a,r1)],m,n,(x,y),off,seal=False)
 def cyl(self,c,r,h,m,n=20,r2=None,b=0,off=0,smooth=False):
  x,y,z=c;r2=r if r2 is None else r2
  assert min(h,r,r2)>0,(c,r,h,m)
  a=z-h/2;d=z+h/2
  p=[(a,r),(d,r2)]
  if b:
   e=min(r*.6,r2*.6,h*.4,b)
   p=[(a,r-e),(a+e,r),(d-e,r2),(d,r2-e)]
  self.turned(p,m,n,(x,y),off,smooth)
 def bar(self,a,b,r,m,n=7,r2=None):
  dz=sub(b,a);dist=norm(dz);assert dist>1e-5,(self.name,a,b)
  k=scale(dz,1/dist);i=unit(cross((0,0,1) if abs(k[2])<.94 else (0,1,0),k));j=cross(k,i)
  with self.at(a,axes=(i,j,k)):self.cyl((0,0,dist/2),r,dist,m,n,r2)
 def timber(self,a,b,wide,deep,m,ref=(0,1,0)):
  k=unit(sub(b,a)); i=unit(cross(ref,k) if abs(dot(ref,k))<.998 else cross((1,0,0),k));j=cross(k,i)
  with self.at(scale(plus(a,b),.5),axes=(i,j,k)):self.box((0,0,0),(wide,deep,norm(sub(a,b))),m)
 def poly(self,pp,z,h,m):
  self.loft([[(x,y,t) for x,y in pp] for t in (z,z+h)],m)
 def globe(self,c,r,m,n=12,zscale=1):
  self.turned([(c[2]+r*zscale*z,r*w) for z,w in [(-1,.22),(-.77,.67),(-.35,.947),(.17,1),(.72,.705),(1,.202)]],m,n,c[:2],smooth=True)
 def embed(self,other,flat=False):
  old=self.layer
  for key,d in other.layers.items():
   if not flat:self.layer=key
   self.raw(d.v,d.f,d.codes,d.smooth)
  self.layer=old
 def bounds(self):
  return bounds(v for m in self.layers.values() for v in m.v)
 def ntri(self):return sum(m.triangles() for m in self.layers.values())
 def nv(self):return sum(len(m.v) for m in self.layers.values())
 def spec(self):
  a,b=self.bounds()
  return dict(name=self.name,layers=list(self.layers),min=[round(v,6) for v in a],max=[round(v,6) for v in b],
    vertices=self.nv(),triangles=self.ntri(),solids=sum(m.count for m in self.layers.values()),**self.info)
P.update(Milk='FFF1D1',Porcelain='FFFAE8', Sail='F6E3B6', Straw='DFC289', Sea='256857', Peacock='225457', Plum='67392D', Tile='C35035', Poppy='E04A2D', Clayred='A54127', Roof='904032', Dark='263D40', Jet='1C3439', Bottle='194C43', Aqua='609F88', Foam='A8CEB8', Ocean='35777A', Grass='9EB455', Birch='C1C96F', Cypress='497C50', Fern='618845', Ebony='524434', Oak='C58756', Sawn='D4975E', Sanded='E3B275', Chestnut='9A5739', Brawn='845038', Biscuit='F8C281', Rust='9B532F', Marigold='EEA62A', Pale='BCE0D4', Apricot='F59964', LightBrass='EAB35E',Brass='C4863B', Tarnish='8D582D', Amber='CD772D', Copper='B25F3D', Verdigris='3D8A79', Seaglass='78B5AE', Stone='CFB793', Limewash='E6D3AC', Ashlar='BFA280', Steel='749094', Reef='519A94', Tin='ADBDB5', Olive='7A823F', Brick='B05136',Hull='2D5C58',CopperRed='B95B37',Lagoon='4D8D83',Shell='F9EAD4', Canvas='F8E8BA', Bay='477960', Bean='81523D',Ink='253C40')
Z=(0,0,0)
A=(1,0,0);B=(0,1,0);C=(0,0,1)
def linear(a,b,t):return plus(a,scale(sub(b,a),t))
def face(b,c,r,l,m,n=16,**kw):
 with b.at(c,tilt=pi/2):b.cyl(Z,r,l,m,n,**kw)
def wheel(b,c,r,t,h,m,n=16):
 with b.at(c,tilt=pi/2):b.tube(Z,r-t,r,h,m,n)
def orb(b,c,r,m,n=8,k=1):
 b.turned([(c[2]+r*k*z,r*w) for z,w in [(-1,.25),(-.4,.91),(.37,1),(1,.38)]],m,n,c[:2])
def rail(b,r,z,n=24,h=1.1,post='Iron',top='LightBrass',th=.047,nb=2):
 for a,x,y in circle(r,n):
  b.cyl((x,y,z+h*.5),th,h,post,7)
 for i in range(nb):
  y=z+h*(i+1)/nb;s=th*(1.3 if i==nb-1 else .63)
  b.tube((0,0,y),r*cos(pi/n)-s,r*cos(pi/n)+s,s*2,top if i==nb-1 else post,n,pi/n)
def circle(r,n,off=0):
 for i in range(n):
  a=off+i*TAU/n;yield a,r*sin(a),-r*cos(a)
def bolt(b,c,r=.06,m='LightBrass'):face(b,c,r,r*2.36,m,6,off=pi/6)
def curve(b,pts,r,m,n=6):
 # Mitred pipe, with one shared ring at each turn.
 dirs=[unit(sub(v,u)) for u,v in zip(pts,pts[1:])]
 rows=[];t=dirs[0];i=unit(cross((0,0,1) if abs(t[2])<.94 else (0,1,0),t))
 for j,p in enumerate(pts):
  q=unit(plus(dirs[max(j-1,0)],dirs[min(len(dirs)-1,j)]))
  k=unit(cross(q,i));i=unit(cross(k,q))
  rows.append([plus(p,xf(x,(i,k,q))) for x in ring(r,0,n)])
 b.loft(rows,m)
def gear(b,c,r,t,m='Brass',n=16,bore=.31):
 # Machined wheel with independent through bore, six spokes and integral tooth rims.
 rr=[];root=r*(1-1.65/n); ri=root*.79
 for i in range(n):
  for a,d in ((-.303,root),(-.181,r),( .181,r),(.303,root)):
   rr.append(((i+a)*TAU/n,d))
 with b.at(c):
  b.loft([[(d1*sin(a),-d1*cos(a),z) for a,d in rr for d1 in [v or d]] for z,v in [(-t/2,0),(t/2,0),(t/2,ri),(-t/2,ri)]],m,False,False)
  b.tube(Z,bore*r,(bore+.105)*r,1.27*t,m,16)
  for a,x,y in circle(r,6):
   with b.at(rot=a):b.box((0,-(ri+bore*r+r*.075)*.5,0),(.118*r,ri-bore*r-.022*r,t*.82),m)
def arch(b,c,w,h,d,m,n=12):
 with b.at(c,tilt=pi/2):
  r=w/2
  pts=[(-r,0),(r,0)]+[(r*cos(pi*i/n),h-r+r*sin(pi*i/n)) for i in range(n+1)]
  b.poly(pts,-d/2,d,m)
def panel(b,x,y,z,w,h,t='Iron',light=False,split=True):
 # a boxed display recess with glass outside the reveal
 b.box((x,y+.021,z),(w,.16,h),t)
 b.box((x,y-.067,z),(w-.14,.024,h-.15),'Dusk' if light else 'Window')
 b.box((x,y-.106,z),(w-.14,.024,h-.15),'Clear')
 for sign in [-1,1]:
  b.box((x+sign*(w-.09)/2,y-.084,z),(.09,.13,h),t)
  b.box((x,y-.082,z+sign*(h-.09)/2),(w,.133,.09),t)
 if split:
  b.box((x,y-.126,z),(.046,.064,h-.16),'Milk')
  b.box((x,y-.124,z+.093*h),(w-.16,.07,.05),'Milk')
 b.box((x,y-.11,z-h/2),(w+.18,.28,.09),'Milk')
def roundwin(b,c,r,m='Brass',lit=True):
 x,y,z=c
 face(b,(x,y+.067,z),r,.22,'Iron',14)
 face(b,(x,y-.052,z),r*.82,.027,'Dusk' if lit else 'Window',14)
 face(b,(x,y-.102,z),r*.82,.02,'Glass',14)
 wheel(b,(x,y-.075,z),r,r*.17,.183,m,14)
 b.box((x,y-.137,z),(r*1.72,.054,.045),m)
 b.box((x,y-.137,z),(.045,.054,r*1.78),m)
def key(s):return s.replace(' ','-')
GROUPS=['Lanterns','Dock','Walker','Transmission','Shops','Boardwalk','Signals','Boatyard','High Street','Headland']
def part(i,name,note,pivot='Ground centre'):
 b=Maker('%03d-%s'%(i,key(name)));b.info=dict(id=i,title=name,group=GROUPS[(i-1)//10],use=note,pivot=pivot);return b
def ell(r,s,h,n=48,off=0):return [(sin(a)*r,-cos(a)*s,h) for a in [off+i*TAU/n for i in range(n)]]
def elm(b,profile,colors,n=48,seal=True):
 b.loft([ell(r,s,z,n) for z,r,s in profile],colors,seal=seal)
def pointbox(b,c,d,m):b.box(c,d,m,min(*d)/8)
