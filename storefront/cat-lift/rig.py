"""Bellwater cat lift. Native coordinates are right-handed X right, Z up; the front is -Y."""
from bench import *
W=Path(os.environ.get('W',Path(__file__).resolve().parent/'build'))
H=Path(os.environ.get('H',W/'out'))
M=H/'Model';Q=H/'Checks';VIS=H/'Preview'
for d in (W,W/'logs',W/'draft',M,Q,VIS):d.mkdir(parents=True,exist_ok=True)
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
POST=.849;BACK=.267
PC=3.786;PR=.182;LX=PR;RX=1.124;WX=RX+PR
ROPE=.0155;GUIDE=.660;GY=.099;FLOOR=.096
LOW_PIN=1.049;HIGH_PIN=3.218
PIVOT=(1.222,-.191,3.475);ARM=.381
PULL_Y=-.537;KNOT=.282;STROKE=.068
RISE=2.4;MAX_LIFT=2.47
LADDER=(-1.321,-.042,2.468)
FRAMES=108;FPS=24
def clamp(x,lo=0.,hi=1.):return min(max(x,lo),hi)
def smooth(t):
 t=clamp(t);return t*t*(3-2*t)
def ease(t):
 t=clamp(t);return (1.-cos(pi*t))*.5
def sample(i):
 # The painted loop catches before departure. Pad re-engages after the car settles.
 return ease((i-14)/79)*RISE,smooth((i-3)/10)*(1-smooth((i-94)/10))*STROKE
def motion(d=0.,s=0.):
 assert -.000001<=d<=MAX_LIFT+.000001 and -.000001<=s<=STROKE+.000001
 t=-math.asin(s/ARM)
 return {
 'Basket':dict(p=(0.,0.,d)),
 'Counterweight':dict(p=(WX,0.,HIGH_PIN-d)),
 'PulleyLoad':dict(a=d/PR),
 'PulleyReturn':dict(a=d/PR),
 'Brake':dict(a=t),
 'PullKnot':dict(p=(PIVOT[0]-ARM*cos(t),PULL_Y,KNOT-s)),
 'LoadLine':dict(z=PC-LOW_PIN-d),
 'BalanceLine':dict(z=PC-HIGH_PIN+d)}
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
 def __init__(self,label='BellwaterLift'):
  super().__init__(label)
  self.root=label
  self.nodes={label:dict(par=None,p=Z,note='Ground datum' if label=='BellwaterLift'else 'Mount at LadderSocket')}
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
   while owner and Path(owner.f_code.co_filename).name in ('rig.py','bench.py'):owner=owner.f_back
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
 def table(self,d=0.,s=0.):
  pose=motion(d,s);res={}
  for k,src in self.nodes.items():
   val=pose.get(k,{})
   a=val.get('a',0.);p=val.get('p',src['p']);z=val.get('z',1.)
   if src['par']:
    parent=res[src['par']]
    assert parent['z']==1.
    p=plus(parent['at'],rotate_y(p,parent['a']))
    a+=parent['a']
   res[k]=dict(at=p,a=a,z=z)
  return res
 def resolved(self,d=0.,s=0.):
  trans=self.table(d,s)
  return {name:[plus(trans[name]['at'],rotate_y((v[0],v[1],v[2]*trans[name]['z']),trans[name]['a']))for v in m.v]for name,m in self.layers.items()}
