"""Ground at z=0 in the native workshop. Convert points to (x, z, -y) for GLB."""
from bench import *
from functools import lru_cache
import numpy as np
import struct
BASE=Path(__file__).resolve().parent
W=BASE/'build'
HOME=Path(os.environ.get("HANDOFF",W/'stage'))
HOME.mkdir(exist_ok=True,parents=True)
P.update(
 Slate='354842', Ink='1D393B', Coal='263637', Mortise='462E26', Leather='85452B',
 Oak='AB6943', Timber='8E5335', Old='774732', Heart='6A4131', Grain='B4794D', LightGrain='D8A062',
 Sea='257467', Paint='236358', Rim='1D534D', Teal='3D9282', Flake='77AE90', Patina='367261', Cap='477C71',
 Chalk='F6E9CA', Canvas='EEE1BC', Drift='B98D60', Straw='E1B87B', Honey='D29556',
 Cane='E6BB81', Reed='EFCD93', Willow='C98848', Rush='C18E52', Ash='F4CE8F', Shell='EDDAAC',
 Iron='384C49', Blue='4D6364', Brass='CD9141', Matte='BA7831', Gold='E9B359', Fillet='F1C86D', Oxide='91612F',
 Twine='CC9757', Hemp='A6743D', Soft='E8C28B', Milk='FFF2CD', Thread='CFAC78',
 Brick='A73724', Red='D74B2C', Vermilion='ED6939', RedShade='B9432B', Rust='B05738',
 Foundation='D1B99A', Limestone='BAA080', Footing='E0C9A9', Linen='E1CFAD', Bark='84502F',
)
METAL={'Iron','Blue','Brass','Matte','Gold','Fillet','Oxide','Patina'}
FIBRE={'Twine','Hemp','Soft','Thread','Cane','Reed','Willow','Straw','Rush','Ash','Vermilion','RedShade'}
Z=(0.,0.,0.);X=(1.,0.,0.);Y=(0.,1.,0.);UP=(0.,0.,1.)
SIDES=(-1,1)
def clamp(x,lo=0.,hi=1.):return min(max(x,lo),hi)
def smooth(t):
 t=clamp(t);return t*t*(3-2*t)
def ease(t):
 t=clamp(t);return (1.-cos(pi*t))*.5
def gl(v):return (v[0],v[2],-v[1])
def rotate_y(v,a):return (v[0]*cos(a)+v[2]*sin(a),v[1],v[2]*cos(a)-v[0]*sin(a))
def lerpv(v,w,t):return plus(v,scale(sub(w,v),t))
def side_frame(axis,ref=(0,0,1)):
 k=unit(axis)
 if abs(dot(k,ref))>.97:ref=X
 i=unit(cross(ref,k));return i,cross(k,i),k
def circ(n=24,start=0):return [(cos(start+j*TAU/n),sin(start+j*TAU/n))for j in range(n)]
def graded(a,b,n):return [a+(b-a)*i/n for i in range(n+1)]
class Studio(Maker):
 def __init__(self,label='ScratchTree'):
  super().__init__(label)
  self.root=label
  self.nodes={label:dict(par=None,p=Z,note='Ground datum')}
  self.cues={}
  self.where={}
 def add(self,name,p=Z,par=None,note=None):
  if par is None:par=self.root
  if name in self.nodes:
   assert (self.nodes[name]['par'],self.nodes[name]['p'])==(par,p)
   return
  assert par in self.nodes,par
  self.nodes[name]=dict(par=par,p=p,note=note)
 @contextmanager
 def part(self,name,p=Z,par=None,note=None):
  if name!=self.root:self.add(name,p,par,note)
  with self.at(layer=name):yield self
 def raw(self,vs,fs,m,soft=False):
  if os.environ.get('TRACE'):
   import inspect
   owner=inspect.currentframe().f_back
   while owner and Path(owner.f_code.co_filename).name in ('joinery.py','bench.py','art.py','enamel.py','rounding.py'):owner=owner.f_back
   self.where[self.layer,len(self.layers[self.layer].atom)if self.layer in self.layers else 0]=f'{Path(owner.f_code.co_filename).name}:{owner.f_lineno}'
  assert self.layer in self.nodes
  assert (m in P if isinstance(m,str)else set(m).issubset(P)),m
  super().raw(vs,fs,m,soft)
 def pin(self,point,r,h,mat='Brass',n=10,bevel=0):
  with self.at(point,tilt=pi/2):self.cyl(Z,r,h,mat,n,b=bevel,smooth=False)
 def stud(self,point,r=.015,mat='Gold',n=8):
  self.pin(point,r,r*.70,mat,n)
 def rod(self,a,b,w,d,m,ref=(0,1,0),bevel=0):
  k=unit(sub(b,a))
  with self.at(lerpv(a,b,.5),axes=side_frame(k,ref)):self.box(Z,(w,d,norm(sub(b,a))),m,bevel)
 def rope(self,points,r,m,k=7,closed=False,soft=True,guide=None):
  points=list(points);n=len(points)
  assert n>=3
  dirs=[unit(sub(s,t))for t,s in zip(points,points[1:]+([points[0]]if closed else []))]
  loops=[]
  for i,p in enumerate(points):
   axis=dirs[0]if i==0 and not closed else dirs[-1]if i==n-1 and not closed else unit(plus(dirs[i-1],dirs[i%len(dirs)]))
   if guide is not None:
    ref=guide(i,p)if callable(guide)else guide
    right=unit(sub(ref,scale(axis,dot(ref,axis))))
   elif i==0:right=side_frame(axis)[0]
   else:right=unit(sub(right,scale(axis,dot(right,axis))))
   up=cross(axis,right)
   rad=r[i]if isinstance(r,list)else r
   loops.append([plus(p,plus(scale(right,s*rad),scale(up,t*rad)))for s,t in circ(k)])
  self.loft(loops,m,soft=soft,seal=not closed)
 def ring(self,c,r,t,m,n=16,k=6,axis=UP):
  with self.at(c,axes=side_frame(axis)):
   self.rope([(x*r,y*r,0.)for x,y in circ(n)],t,m,k,True,guide=UP)
 def roundbar(self,p,q,r,m,n=8,b=.004):
  with self.at(lerpv(p,q,.5),axes=side_frame(sub(q,p))):self.cyl(Z,r,norm(sub(p,q)),m,n,b=b)
 def wrap(self,p,q,r,m,n=8):
  self.bar(p,q,r,m,n)
 def chip(self,x,y,z,w,h,mat='Grain',slope=.2):
  # A tiny section of exposed end grain follows a worn corner.
  pts=[(-.5,-.23),(-.283,-.5),(.396,-.217),(.5,.08),(.025,.5),(-.433,.16)]
  with self.at((x,y,z),tilt=pi*.5):self.poly([(u*w,(v+slope*u)*h)for u,v in pts],-.0017,.0032,mat)
P.update(
 Chestnut='8D5239',Teak='B7794E',Teak2='C78853',Teak3='BC7948',Pitch='4D372C',Cork='C68E55',
 Tar='253C38', Fir='337264', Wake='498474', Cream='FFEBBE', Flag='BD412A', Star='ECAE4A',
 Sisal='D4A267',Bleach='EDC688',Manila='E1B070',ShadowTwist='B47D48', Patch='F2CC93',Fray='F2D59F',
 BarkDark='874023', ReedDark='99603B', SeaGlass='75A797',GreenCord='346B65',SkyCord='6E9E90',
 Candle='F4E1AF', Denim='40676A', Glaze='D95630', LeatherRed='AB3526', Sand='EDD29F',ShellBrown='B78153'
)
FIBRE.update('Sisal Bleach Manila ShadowTwist Patch Fray Thread Canvas GreenCord SkyCord Cream Denim Sand'.split())
WOODS=set('Chestnut Teak Teak2 Teak3 Pitch Cork Oak Timber Old Heart Grain LightGrain Leather BarkDark ReedDark Honey ShellBrown'.split())
def surface(c):
 if c in {'Glow','LightBulb','Firefly','GlowAmber','GlowBlue'}:return 'Light'
 if c=='WaterTint':return 'Water'
 if c=='Glazing':return 'Glass'
 return 'Brass' if c in METAL else 'Timber' if c in WOODS else 'Cord' if c in FIBRE else 'Paint'
P['Glazing']='84B7BA'
PBR={'Light':(.39,0.),'Water':(.145,.02),'Glass':(.193,0.),'Brass':(.39,.49),'Timber':(.61,0.),'Cord':(.86,0.),'Paint':(.596,0.)}
def yz(p):return p[0],-p[2],p[1]
def axisx(angle):
 return ((1,0,0),(0,cos(angle),sin(angle)),(0,-sin(angle),cos(angle)))
class Kit(Studio):
 def __init__(self,name,lite=False):
  super().__init__(name)
  self.lite=lite
  self.n=10 if lite else 18
  self.origins={name:Z}
  self.track={}
  self.limits={}
  self.notes={}
  self.clip={}
  self.reference={}
  self.done=False
 def add(self,name,p=Z,par=None,note=None):
  parent=par or self.root
  self.origins[name]=p
  super().add(name,sub(p,self.origins[parent]),parent,note)
 def center(self):
  if self.done:return self
  for key,mesh in self.layers.items():
   mesh.v=[sub(v,self.origins[key]) for v in mesh.v]
  self.done=True
  return self
 def box(self,c,d,m,b=0,horiz=False):
  if self.lite and (b<.0055 or min(d)<.024):b=0
  super().box(c,d,m,b,horiz or self.lite)
 def dowel(self,p,r,h,m='Brass',axis=UP,bevel=0,n=None,smooth=True):
  with self.at(p,axes=side_frame(axis)):
   self.cyl(Z,r,h,m,n or self.n,b=bevel if not self.lite else 0.,smooth=smooth)
 def screw(self,p,r=.012,axis=(0,-1,0),mat='Gold'):
  if self.lite:return
  self.dowel(p,r,r*.69,mat,axis,.0022,n=8,smooth=False)
 def mount(self,p,r0,r1,h,m='Brass',axis=UP,n=None):
  with self.at(p,axes=side_frame(axis)):
   self.tube(Z,r0,r1,h,m,n or self.n)
 def chamfer(self,c,d,m,rounding=.035,edge=.006,n=None):
  # Tangent quarter arcs along an extruded, softly shouldered rectangle.
  x,y,z=c;u,v,h=[j/2 for j in d]
  r=min(rounding,.97*u,.97*v)
  v0=min(edge,h*.72,r*.79)
  rings=[]
  for q,shrink in ([(-h,0),(h,0)] if self.lite or not v0 else [(-h,v0),(-h+v0,0),(h-v0,0),(h,v0)]):
   loop=[]
   for i,(a,b) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))):
    for k in graded(i*pi*.5,(i+1)*pi*.5,n or (1 if self.lite else 3)):
     loop.append((x+(u-r)*a+(r-shrink)*cos(k),y+(v-r)*b+(r-shrink)*sin(k),z+q))
   rings.append(loop)
  self.loft(rings,m)
 def mark(self,p,normal=Y,r=.044,metal='Gold'):
  # A small maker's punch, one pad and three toes.
  with self.at(p,axes=side_frame(normal)):
   self.dowel((0,0,0),r,.007,'Rim',n=14)
   self.dowel((0,-r*.18,.004),r*.39,.004,metal,n=9)
   for i in (-1,0,1):self.dowel((i*r*.45,r*(.43 if not i else .255),.0043),r*.165,.004,metal,n=7)
 def wind(self,c,r,h,pitch,m='Sisal',m2='Manila',n=None):
  # Turned cord with a real shoulder on each wrap, continuous manifold core.
  x,y,z=c; wraps=max(2,round(h/pitch)); t=h/wraps
  if self.lite:wraps=max(2,wraps//3);t=h/wraps
  profile=[(z-h/2,r-pitch*.19)]; colors=[]
  for i in range(wraps):
   start=z-h/2+i*t
   for f,off in ([(.53,.0),(1.,-.19)] if self.lite else [(.27,0.),(.67,0.),(1.,-.19)]):
    profile.append((start+f*t,r+off*pitch))
    colors.append(m2 if i%5 in (0,2) else m)
  self.turned(profile,colors,n or self.n,c[:2],smooth=True)
def seq(a,b):return tuple(a[j]+b[j]for j in range(3))
def faceuv(p,normal,mat,partIndex):
 x,y,z=p
 main=max(range(3),key=lambda k:abs(normal[k]))
 if mat=='Cord':
  u,v=[(y,z),(x,z),(x,y)][main]
  return (u/.048+.65+partIndex*.258,-v/.048+.5+partIndex*.324)
 u,v=[(y,z),(z,x),(y,x)][main]
 return (u/.284+.68+partIndex*.272,v/.957+.43+partIndex*.311)
def lookup(m):
 return [i for i,(_,_,_,count) in enumerate(m.atom) for q in range(count)]
