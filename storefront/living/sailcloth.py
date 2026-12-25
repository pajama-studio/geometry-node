"""Windward. Joined canvas, paper and ribbon shells.
The skin is shared by painted faces, hems and trim. Keep bind-space coordinates
in the tool copy for precise export and reproduction in the editable master.
"""
from enamel import *
from cuticle import SkinWriter
from collections import defaultdict
P.update(Canvas='F1DBAD',Saffron='E8A932',BloodOrange='CC5231',Baked='923C2F',Oat='EAD8B8',PearlPaint='F8EDD8',SailWhite='FFF4D7',SprucePaint='144F4B',Creek='277E77',JadePaint='4D9789',Cobalt='315586',Iris='7281A8',Deeps='20364A',SeaGlass='99C9BF',Gale='376375',IronGrey='4B5C64',BlueTin='809CA3',Tin='B2C0BC',Rum='A86B42',Linseed='9C6D46',Oiled='73442C',Fig='823044',Cider='EDA446',Koi='DB4B34',Slipper='D57A82',Lilypad='879950',Almond='FFDFAB',Nori='203F3B',Swede='E6BD6A',TarBlue='29353F',Board='B9784C',PumpRed='B83A27',CopperLight='C8814A',Clove='593728',Verdigris='438876',Ecru='F8E3C5',PostBlue='38556C',Buttercup='FBCD55',RopeWhite='DEB682',Salt='FFF5E5',Flax='D9A55E',HarbourRed='BA3E2E',Twill='376785')
METAL.update('Tin BlueTin CopperLight IronGrey'.split())
def xyz(x=0,y=0,z=0):return(x,y,z)
def vz(z):return(0.,0.,z)
def gust(t,p=0):
 return .52+.324*sin(TAU*(t-p-.205))+.135*sin(TAU*(2*t-2*p+.09))
def hitch(t,p=0):
 return t-.311/TAU*(cos(TAU*(t-p-.205))-cos(TAU*(-p-.205)))-.174/(TAU*2)*(cos(TAU*(2*t-2*p+.09))-cos(TAU*(-2*p+.09)))
def wash(t,u=0,rate=3,delay=0):
 return (.57+.48*gust(t,delay+.13*u))*sin(TAU*(rate*(t-delay)-.827*u))+.143*sin(TAU*((rate+2)*(t-delay)-.787*u+.04))
def id3(i):return f'{i:03}'
class SailWriter(SkinWriter):
 def mesh(self,root):
  pools={};index={v:i for i,v in enumerate(self.names)}
  for name in self.names:
   if name not in self.segments:continue
   m=self.segments[name];origin=self.b.origins[name]
   normals,smoothed=encoded_positions(m)
   table=self.b.weights.get(name,{})
   caches=defaultdict(dict)
   for i,(ring,tag,soft,n)in enumerate(zip(m.f,m.codes,m.smooth,normals)):
    material=surface(tag)
    if material not in ('Glass','Light','Brass'):material='Paint'
    P,N,C,J,W,F=pools.setdefault(material,([],[],[],[],[],[]))
    output=[];cache=caches[material]
    for v in ring:
     normal=smoothed[v]if soft and dot(smoothed[v],n)>.025 else n
     key=(v,tag,*[round(x,7)for x in normal])
     if key not in cache:
      cache[key]=len(P)
      P.append(gl(plus(m.v[v],origin)));N.append(gl(normal));C.append(color(tag))
      pairs=table.get(v,((name,65535),));pad=[0]*(4-len(pairs))
      J.append([index[k]for k,val in pairs]+pad);W.append([val for k,val in pairs]+pad)
     output.append(cache[key])
    for k in range(2,len(output)):F.extend((output[0],output[k-1],output[k]))
  primitives=[]
  for mat,(pts,ds,colors,ids,weights,idx)in pools.items():
   n=len(pts)
   def attr(data,w=3,fmt=5126,norm=False,bounds=False):return self.field(data,w,fmt,norm,bounds,34962)
   names=dict(POSITION=attr(pts,bounds=True),NORMAL=attr(ds),COLOR_0=attr(colors,4,5123,True),JOINTS_0=attr(ids,4,5123),WEIGHTS_0=attr(weights,4,5123,True))
   primitives.append(dict(attributes=names,indices=self.field(idx,1,5123 if n<=65535 else 5125,target=34963),material=self.material(mat)))
  self.doc['meshes'].append(dict(name=root+'Canvas',primitives=primitives))
  return 0

def influences(names,u):
 # Cubic Bernstein blends between sections give continuous gradients at the ribs.
 span=len(names)-1;x=max(0.,min(1.,u))*span
 j=int(x);v=x-j;r=1.-v
 h=defaultdict(float)
 for a,b in enumerate([r**3,(4.-6*v*v+3*v**3),(1.+3*v+3*v*v-3*v**3),v**3]):
  h[names[max(0,min(span,j-1+a))]]+=b/6.
 if x<1:
  pull=h.get(names[1],0.)*(1.-x)
  h[names[1]]-=pull;h[names[0]]+=pull
 if x>span-1:
  pull=h.get(names[-2],0.)*(x-span+1.)
  h[names[-2]]-=pull;h[names[-1]]+=pull
 h={k:round(65535*v)for k,v in h.items()if round(65535*v)>0}
 h[max(h,key=h.get)]+=65535-sum(h.values())
 return tuple(h.items())
class Wind(Enamel):
 def __init__(self,*a,**k):
  super().__init__(*a,**k);self.weights=defaultdict(dict);self.flexible=set();self.rotors=set()
 def extend(self,w):
  if isinstance(w,SailWriter):w.bones()
  for key in self.paths:
   rec=w.doc['nodes'][w.index[key]].setdefault('extras',{})
   rec['wind']='flutter'if key in self.flexible else 'revolution'if key in self.rotors else 'driven'
 def save(self,path):
  if not self.weights:return super().save(path)
  info=self.spec()
  assert len(self.paths)and self.root not in self.layers
  self.center();writer=SailWriter(self)
  d=writer.write(Path(path),[self.take()],self.sample(0))
  d.update(bounds=[gl(info['min']),gl(info['max'])],solids=info['solids'],seconds=self.seconds,tracks={k:list(v.keys())for k,v in self.paths.items()},joints=list(self.nodes)[1:],blended=sum(sum(len(a)>1 for a in w.values())for w in self.weights.values()))
  d['bounds']=[list(x)for x in zip(*[sorted(v)for v in zip(*d['bounds'])])]
  return d
 def rotor(self,key,p,turns,axis=Y,phase=0,initial=0,note='Revolving axle'):
  self.rotors.add(key)
  return self.moving(key,p,lambda t:initial+360.*turns*hitch(t,phase),axis,par=self.layer,note=note)
 def sway(self,key,p,rot,axis,note='Wind response'):
  self.flexible.add(key)
  return self.moving(key,p,rot,axis,par=self.layer,note=note)
 def chain(self,key,centre,axis,theta,spans=6):
  parent=self.layer;names=[]
  for i in range(spans+1):
   name=key+'Rib'+str(i).zfill(2);u=i/spans
   self.flexible.add(name)
   with self.moving(name,centre(u),lambda t,u=u:theta(t,u),val(axis,u),par=parent,note='Flexion at '+str(round(100*u))+' percent of the span'):pass
   names.append(name);parent=name
  return names
 def fabric(self,names,values):
  k=self.layer;table=self.weights[k];off=len(self.layers[k].v)-len(values)
  assert off>=0
  assign={u:influences(names,u)for u in set(values)}
  table.update({off+i:assign[u] for i,u in enumerate(values)})
 @contextmanager
 def stitched(self,names,measure):
  k=self.layer;a=len(self.layers[k].v)if k in self.layers else 0
  yield
  self.fabric(names,[measure(p)for p in self.layers[k].v[a:]])
 def textile(self,pt,col,nu=24,nv=10,thick=.008,names=None,edge=None,coords=None):
  # u runs away from the support. Thickness measured along the local sheet normal.
  pos={};vertices=[];param=[];faces=[];tags=[];flags=[]
  for i in range(nu+1):
   for j in range(nv+1):
    pos[i,j]=pt(i/nu,j/nv)
  for sign in [1,-1]:
   for i in range(nu+1):
    for j in range(nv+1):
     a=sub(pos[min(nu,i+1),j],pos[max(0,i-1),j]);d=sub(pos[i,min(nv,j+1)],pos[i,max(0,j-1)])
     p=plus(pos[i,j],scale(unit(cross(a,d)),sign*thick*.5))
     vertices.append(p);param.append(coords(i/nu,j/nv)if coords else i/nu)
  def put(f,c,soft=True):faces.append(f);tags.append(c);flags.append(soft)
  def v(i,j):return i*(nv+1)+j
  def ink(i,j):return col((i+.5)/nu,(j+.5)/nv)if callable(col)else col
  off=(nu+1)*(nv+1)
  for i in range(nu):
   for j in range(nv):
    face=(v(i,j),v(i+1,j),v(i+1,j+1),v(i,j+1));colour=ink(i,j)
    put(face,colour);put(tuple(a+off for a in face[::-1]),colour)
  def close(a,c,m):put((a,a+off,c+off,c),edge or m,False)
  for i in range(nu):
   close(v(i,0),v(i+1,0),ink(i,0));close(v(i+1,nv),v(i,nv),ink(i,nv-1))
  for j in range(nv):
   close(v(nu,j),v(nu,j+1),ink(nu-1,j));close(v(0,j+1),v(0,j),ink(0,j))
  self.raw(vertices,faces,tags,flags)
  if names:self.fabric(names,param)
 def deformed(self,layer,mesh,matrix,trans):
  points=trans(mesh.v,matrix(layer));table=self.weights.get(layer,{})
  if not table:return points
  if not hasattr(self,'batching'):self.batching={}
  if layer not in self.batching:
   bind=np.asarray(mesh.v)+np.asarray(self.origins[layer]);batches=defaultdict(list)
   for v,pairs in table.items():
    for key,val in pairs:batches[key].append((v,val))
   rows=[]
   for key,pairs in batches.items():
    idx,quant=zip(*pairs)
    rows.append((key,list(idx),bind[list(idx)]-np.asarray(self.origins[key]),np.array(quant)[:,None]/65535.))
   self.batching[layer]=rows
  points[list(table)]=0.
  for key,idx,vertices,factors in self.batching[layer]:
   points[idx]+=trans(vertices,matrix(key))*factors
  return points
