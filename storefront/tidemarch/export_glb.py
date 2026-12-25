"""An explicit, indexed glTF 2.0 writer for rigid parts. No extra runtime required."""
from city import *
import struct,collections,numpy as np
from functools import lru_cache
def cv(v):return (v[0],v[2],-v[1])
def cq(v):return (v[1],v[3],-v[2],v[0])
def merge(names,models,label):
 thing=Maker(label)
 for n in names:
  if not n['mesh']:continue
  with thing.at(n['at'],axes=tuple(qvec(n['q'],v) for v in [A,B,C])):thing.embed(models[n['mesh']],True)
 return thing
@lru_cache(None)
def substance(m):
 if m in ['Glass','Clear']:return 'Glass'
 if m in ['Light','Dusk','Prism','Lamp','Flame']:return 'Glow'
 if m in ['Brass','Copper','LightBrass','Steel','Tin','Tarnish','Iron','Zinc','Gold']:return 'Metal'
 return 'Paint'
@lru_cache(None)
def color(m):return tuple(round(c*65535) for c in rgb(m))+(65535,)
def vertex_streams(b,fast=False):
 out={}
 for name,d in b.layers.items():
  # One flat normal per face. All hard edges remain separate across the winding.
  v=np.array(d.v,np.float64)
  j=np.array([f[:3] for f in d.f],np.int32)
  p,q,r=v[j[:,0]],v[j[:,1]],v[j[:,2]]
  nn=np.cross(q-p,r-p)
  ll=np.linalg.norm(nn,axis=1)
  assert ll.min()>1e-10,(b.name,name,ll.min())
  nn=(nn/ll[:,None]).tolist()
  for f,m,n in zip(d.f,d.codes,nn):
   k='Paint' if fast and substance(m)=='Metal' else substance(m)
   if k not in out:out[k]=([],[],[],[],{})
   ps,ns,cs,ix,keys=out[k];normal=cv(n)
   face=[]
   for u in f:
    key=(name,u,m,normal);idx=keys.get(key)
    if idx is None:
     idx=len(ps);keys[key]=idx
     ps.append(cv(d.v[u]));ns.append(normal);cs.append(color(m))
    face.append(idx)
   for i in range(1,len(f)-1):ix.extend([face[0],face[i],face[i+1]])
 return out
class Writer:
 def __init__(self,label,fast=False):
  self.fast=fast
  self.doc={'asset':dict(generator='Pajama Miniatures',version='2.0',copyright='Pajama Miniatures'),'scene':0,'scenes':[{'name':label,'nodes':[]}], 'nodes':[], 'meshes':[], 'materials':[], 'accessors':[],'bufferViews':[]}
  self.buf=bytearray();self.midx={};self.mats={};self.nodes={}
 def mat(self,k):
  if k not in self.mats:
   p=dict(baseColorFactor=[1.,1.,1.,.175 if k=='Glass' else 1.],metallicFactor=.427 if k=='Metal' else 0.,roughnessFactor={'Metal':.357,'Glass':.144}.get(k,.671))
   m=dict(name=k,pbrMetallicRoughness=p)
   if k=='Glass':m.update(alphaMode='BLEND',doubleSided=True)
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
 def mesh(self,b):
  if b.name not in self.midx:
   m=dict(name=b.name,primitives=[])
   for k,(ps,ns,cs,ix,_) in vertex_streams(b,self.fast).items():
    a=dict(POSITION=self.bufdata(ps,3,lim=True,kind=34962),NORMAL=self.bufdata(ns,3,kind=34962),COLOR_0=self.bufdata(cs,4,5123,kind=34962,normed=True))
    m['primitives'].append(dict(attributes=a,indices=self.bufdata(ix,1,5123 if len(ps)<65535 else 5125,kind=34963),material=self.mat(k)))
   self.midx[b.name]=len(self.doc['meshes']);self.doc['meshes'].append(m)
  return self.midx[b.name]
 def attach(self,scene,models):
  for o in scene:
   name=o['name'];n=dict(name=name,translation=cv(o['at']),rotation=cq(o['q']))
   if o['mesh']:n['mesh']=self.mesh(models[o['mesh']])
   k=len(self.doc['nodes'])
   if o['parent']:self.doc['nodes'][self.nodes[o['parent']]].setdefault('children',[]).append(k)
   else:self.doc['scenes'][0]['nodes'].append(k)
   assert name not in self.nodes;self.nodes[name]=k;self.doc['nodes'].append(n)
 def clip(self,label,frames):
  a=dict(name=label,channels=[],samplers=[])
  ts=self.bufdata([i/RATE for i in range(len(frames))],1,lim=True)
  for line in zip(*frames):
   name=line[0]['name'];idx=self.nodes[name]
   for prop,x,key,num in [('translation',cv,'at',3),('rotation',cq,'q',4)]:
    arr=[x(o[key]) for o in line]
    if np.max(np.ptp(np.asarray(arr),axis=0))<1e-7:
     if np.max(np.abs(np.array(self.doc['nodes'][idx][prop])-np.array(arr[0])))<1e-7:continue
    if num==4:
     for i in range(1,len(arr)):
      if sum(xx*yy for xx,yy in zip(arr[i],arr[i-1]))<0:arr[i]=tuple(-x1 for x1 in arr[i])
    a['channels'].append(dict(sampler=len(a['samplers']),target=dict(node=idx,path=prop)))
    a['samplers'].append(dict(input=ts,output=self.bufdata(arr,num),interpolation='LINEAR'))
  self.doc.setdefault('animations',[]).append(a)
 def save(self,p):
  self.doc['buffers']=[dict(byteLength=len(self.buf))]
  d=json.dumps(self.doc,separators=(',',':'),allow_nan=False).encode()
  d+=b' '*(-len(d)%4)
  p=p.with_suffix('.glb');tmp=p.with_suffix('.partial')
  tmp.write_bytes(struct.pack('<4sIII4s',b'glTF',2,len(d)+len(self.buf)+28,len(d),b'JSON')+d+struct.pack('<I4s',len(self.buf),b'BIN\x00')+self.buf)
  tmp.replace(p)
  return dict(label=p.name,bytes=p.stat().st_size,meshes=len(self.doc['meshes']),nodes=len(self.doc['nodes']),animations=[a['name'] for a in self.doc.get('animations',[])])
def machine(path,lib=None,solo=False,static=False):
 m=lib or models()
 w=Writer('Tidemarch')
 nodes=rig(None,solo)
 if not solo:
  m=dict(m);m[1001]=merge(layout(),m,'Deck and harbour')
  nodes+=[node('Waterfront',Z,I,1001,'Hull')]
 if static:
  final=world(nodes);mm=merge([{**n,'at':final[n['name']][0],'q':final[n['name']][1]} for n in nodes],m,'Tidemarch')
  w.attach([node('Tidemarch',mesh=1)],{1:mm})
 else:
  w.attach(nodes,m)
  w.clip('Tread',[rig(i/(RATE*TIME),solo) for i in range(RATE*TIME+1)])
 r=w.save(path);print(r,flush=True)
if __name__=='__main__':machine(W/'preview'/'Tidemarch.glb')
