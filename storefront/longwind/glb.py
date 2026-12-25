"""An explicit, indexed glTF 2.0 writer for rigid parts. No extra runtime required."""
from parts import *
import struct,collections,numpy as np
from functools import lru_cache
def cv(v):return (v[0],v[2],-v[1])
@lru_cache(None)
def substance(m):
 if m in ['Glass','Clear']:return 'Glass'
 if m in ['Light','Dusk','Prism','Lamp','Flame']:return 'Glow'
 if m in ['Brass','Copper','LightBrass','Steel','Tin','Tarnish','Iron','Zinc','Gold']:return 'Metal'
 return 'Paint'
@lru_cache(None)
def color(m):return tuple(round(c*65535) for c in rgb(m))+(65535,)

def hinge(axis,a):
 xyz=scale({'X':A,'Y':B,'Z':C}[axis],sin(a*.5))
 return (*cv(xyz),cos(a*.5))
def vertex_streams(b,name,d,base):
 out={}
 v=np.array(d.v,np.float64)-np.asarray(base)
 j=np.array([f[:3] for f in d.f],np.int32)
 p,q,r=v[j[:,0]],v[j[:,1]],v[j[:,2]]
 normals=np.cross(q-p,r-p)
 lengths=np.linalg.norm(normals,axis=1)
 assert lengths.min()>1e-11,(b.name,name,lengths.min())
 normals/=lengths[:,None]
 soft_normals=np.zeros_like(v)
 for f,smooth,normal in zip(d.f,d.smooth,normals):
  if smooth:
   for u in f:soft_normals[u]+=normal
 soft_normals/=np.maximum(1.e-15,np.linalg.norm(soft_normals,axis=1))[:,None]
 v=v.tolist();soft_normals=soft_normals.tolist()
 for f,m,n,smooth in zip(d.f,d.codes,normals.tolist(),d.smooth):
  k='Leaf' if name in ('Needles','Leaves','Bunting','Fabric','Spray','Pages') else substance(m)
  if k not in out:out[k]=([],[],[],[],{})
  ps,ns,cs,ix,keys=out[k]
  face=[]
  for u in f:
   normal=cv(soft_normals[u] if smooth and dot(soft_normals[u],n)>.001 else n)
   key=(u,m,normal);idx=keys.get(key)
   if idx is None:
    idx=len(ps);keys[key]=idx
    ps.append(cv(v[u]));ns.append(normal);cs.append(color(m))
   face.append(idx)
  for i in range(1,len(f)-1):ix.extend([face[0],face[i],face[i+1]])
 return out
class Writer:
 def __init__(self,label):
  self.doc={'asset':dict(generator='Pajama Miniatures',version='2.0',copyright='Pajama Miniatures'),'scene':0,'scenes':[{'name':label,'nodes':[]}], 'nodes':[], 'meshes':[], 'materials':[], 'accessors':[],'bufferViews':[]}
  self.buf=bytearray();self.midx={};self.mats={};self.nodes={}
 def mat(self,k):
  if k not in self.mats:
   p=dict(baseColorFactor=[1.,1.,1.,.175 if k=='Glass' else 1.],metallicFactor=.427 if k=='Metal' else 0.,roughnessFactor={'Metal':.357,'Glass':.144}.get(k,.671))
   m=dict(name=k,pbrMetallicRoughness=p)
   if k=='Glass':m.update(alphaMode='BLEND',doubleSided=True)
   if k=='Leaf':m.update(doubleSided=True)
   if k=='Glow':m.update(emissiveFactor=[.78,.356,.086])
   self.mats[k]=len(self.doc['materials']);self.doc['materials'].append(m)
  return self.mats[k]
 def bufdata(self,values,n,ctype=5126,lim=False,kind=None,normed=False):
  x=np.array(values,{5123:'<u2',5125:'<u4',5126:'<f4'}[ctype]).reshape(-1,n)
  start=len(self.buf);self.buf.extend(x.tobytes());self.buf.extend(bytes((-len(self.buf))%4))
  bv=dict(buffer=0,byteOffset=start,byteLength=x.nbytes)
  if kind:bv['target']=kind
  ac=dict(bufferView=len(self.doc['bufferViews']),componentType=ctype,count=len(x),type=['','SCALAR','VEC2','VEC3','VEC4'][n])
  if lim:ac.update(min=x.min(axis=0).tolist(),max=x.max(axis=0).tolist())
  if normed:ac['normalized']=True
  self.doc['bufferViews'].append(bv);self.doc['accessors'].append(ac)
  return len(self.doc['accessors'])-1

 def mesh(self,b,name,d,base):
  label=b.name+' | '+name
  if label not in self.midx:
   m=dict(name=label,primitives=[])
   for k,(ps,ns,cs,ix,_) in vertex_streams(b,name,d,base).items():
    a=dict(POSITION=self.bufdata(ps,3,lim=True,kind=34962),NORMAL=self.bufdata(ns,3,kind=34962),COLOR_0=self.bufdata(cs,4,5123,kind=34962,normed=True))
    m['primitives'].append(dict(attributes=a,indices=self.bufdata(ix,1,5123 if len(ps)<65535 else 5125,kind=34963),material=self.mat(k)))
   self.midx[label]=len(self.doc['meshes']);self.doc['meshes'].append(m)
  return self.midx[label]
 def attach(self,b,at=Z,ang=0,tag='',hide=(),moving=True):
  uid=tag or b.name
  assert uid not in self.nodes
  root=len(self.doc['nodes']);self.nodes[uid]=root
  extras=dict(asset=b.info['id'],detail=b.info['detail'],base=b.info['base'])if 'id'in b.info else {}
  self.doc['nodes'].append(dict(name=uid,translation=cv(at),rotation=hinge('Z',ang),children=[],extras=extras))
  self.doc['scenes'][0]['nodes'].append(root)
  for k,d in b.layers.items():
   if k in hide:continue
   pivot=b.axes.get(k,{})
   origin=pivot.get('at',Z)
   idx=len(self.doc['nodes'])
   self.doc['nodes'].append(dict(name=uid+' | '+k,translation=cv(origin),mesh=self.mesh(b,k,d,origin)))
   self.doc['nodes'][root]['children'].append(idx)
   if moving and pivot.get('motion'):
    self.spin(idx,pivot)
 def spin(self,idx,record):
  tracks=self.doc.setdefault('animations',[dict(name='Eight seconds on the post road',channels=[],samplers=[])])[0]
  m=record['motion']
  samples=angles(m)
  # Blender imports glTF joint rotations as normalized, linearly interpolated
  # quaternion components. Sample continuous rotations every frame at 24 fps
  # so Blender's curve and a player's SLERP agree at the authored poses.
  if m['kind']=='cycle':
   steps=round(m['seconds']*24)
   samples=[(i/24.,radians(m['degrees'])*i/steps)for i in range(steps+1)]
  tracks['channels'].append(dict(sampler=len(tracks['samplers']),target=dict(node=idx,path='rotation')))
  tracks['samplers'].append(dict(input=self.bufdata([s[0] for s in samples],1,lim=True),output=self.bufdata([hinge(record['axis'],q) for t,q in samples],4),interpolation='LINEAR'))
 def save(self,p):
  self.doc['buffers']=[dict(byteLength=len(self.buf))]
  d=json.dumps(self.doc,separators=(',',':'),allow_nan=False).encode()
  d+=b' '*(-len(d)%4)
  p=p.with_suffix('.glb');tmp=p.with_suffix('.partial')
  tmp.write_bytes(struct.pack('<4sIII4s',b'glTF',2,len(d)+len(self.buf)+28,len(d),b'JSON')+d+struct.pack('<I4s',len(self.buf),b'BIN\x00')+self.buf)
  tmp.replace(p)
  return dict(label=p.name,bytes=p.stat().st_size,meshes=len(self.doc['meshes']),nodes=len(self.doc['nodes']),animations=[a['name'] for a in self.doc.get('animations',[])])

def make_glb(b,output=None):
 where=output if output else K/partpath(b.n,b.lod)
 where=Path(where);where.parent.mkdir(parents=True,exist_ok=True)
 w=Writer(b.name)
 w.attach(b)
 return {**b.spec(),'sha256':bundle_hash(w,where),'file':where.name,'pivots':b.axes,'bytes':where.stat().st_size}
def bundle_hash(w,where):
 w.save(where)
 return hashlib.sha256(where.read_bytes()).hexdigest()
if __name__=='__main__':
 for n in seq(sys.argv[1:]or['1-100']):
  print(n,[make_glb(piece(n,lod))['bytes']for lod in range(3)],flush=True)
