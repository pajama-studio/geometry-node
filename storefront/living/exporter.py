from joinery import *
def encoded_positions(m):
 v=np.asarray(m.v,dtype='float64');j=np.array([p[:3]for p in m.f])
 f=np.cross(v[j[:,1]]-v[j[:,0]],v[j[:,2]]-v[j[:,0]])
 if len(m.f):
  quads=np.array([n for n,q in enumerate(m.f)if len(q)==4],dtype=int)
  if len(quads):
   d=np.array([q[3]for q in m.f if len(q)==4])
   f[quads]=np.cross(v[j[quads,2]]-v[j[quads,0]],v[d]-v[j[quads,1]])
 ll=np.linalg.norm(f,axis=1)
 assert ll.min()>1e-11,(np.argmin(ll),ll.min())
 f/=ll[:,None]
 a=np.zeros_like(v)
 for p,fn,s in zip(m.f,f,m.smooth):
  if s:
   for i in p:a[i]+=fn
 a/=np.maximum(1e-12,np.linalg.norm(a,axis=1)[:,None])
 return f.tolist(),a.tolist()
@lru_cache(None)
def color(key):return tuple(round(65535*x)for x in rgb(key))+(65535,)
class Export:
 def __init__(self,b):
  self.b=b
  self.bin=bytearray()
  self.doc=dict(asset=dict(version='2.0',generator='Pajama Miniatures',copyright='Pajama Miniatures'),scenes=[dict(name=b.root+'Assembly',nodes=[0])],scene=0,nodes=[],meshes=[],accessors=[],bufferViews=[],buffers=[],materials=[])
  self.index={key:i for i,key in enumerate(b.nodes)}
  self.mat_index={}
 def field(self,data,d,component=5126,norm=False,bounds=False,target=None):
  box=np.array(data,dtype={5123:'<u2',5125:'<u4',5126:'<f4'}[component]).reshape(-1,d)
  v=dict(buffer=0,byteOffset=len(self.bin),byteLength=box.nbytes)
  if target:v['target']=target
  self.bin.extend(box.tobytes());self.bin.extend(bytes((-len(self.bin))%4))
  rec=dict(componentType=component,count=len(box),type=['','SCALAR','VEC2','VEC3','VEC4'][d],bufferView=len(self.doc['bufferViews']))
  if norm:rec['normalized']=True
  if bounds:rec.update(min=box.min(axis=0).tolist(),max=box.max(axis=0).tolist())
  self.doc['bufferViews'].append(v);self.doc['accessors'].append(rec)
  return len(self.doc['accessors'])-1
 def texture(self,tag):
  from finish import bitmap
  raw=bitmap(tag)
  v=dict(buffer=0,byteOffset=len(self.bin),byteLength=len(raw))
  self.bin.extend(raw);self.bin.extend(bytes((-len(self.bin))%4))
  self.doc['bufferViews'].append(v)
  idx=len(self.doc.setdefault('images',[]))
  self.doc.setdefault('samplers',[dict(wrapS=10497,wrapT=10497,magFilter=9729,minFilter=9987)])
  self.doc['images'].append(dict(name=tag,mimeType='image/png',bufferView=len(self.doc['bufferViews'])-1))
  self.doc.setdefault('textures',[]).append(dict(name=tag,sampler=0,source=idx))
  return idx
 def material(self,tag):
  if tag not in self.mat_index:
   r,m=PBR[tag];self.mat_index[tag]=len(self.doc['materials'])
   pbr=dict(metallicFactor=m,roughnessFactor=r)
   if tag in ('Timber','Cord') and not self.b.lite:
    pbr['baseColorTexture']=dict(index=self.texture('QuarterSawn'if tag=='Timber'else'Canvas'))
   if tag in ('Glass','Water'):pbr['baseColorFactor']=[1.,1.,1.,.094 if tag=='Glass'else .17]
   self.doc['materials'].append(dict(name=tag,pbrMetallicRoughness=pbr,**({'alphaMode':'BLEND'}if tag in ('Glass','Water') else {'emissiveFactor':[1.,.62,.24]} if tag=='Light'else {})))
  return self.mat_index[tag]
 def mesh(self,name):
  m=self.b.layers[name];normals,smoothed=encoded_positions(m)
  groups={}
  atoms=lookup(m)
  for i,(q,k,s,n) in enumerate(zip(m.f,m.codes,m.smooth,normals)):
   substance=surface(k)
   if self.b.lite and substance not in ('Brass','Glass','Water','Light'):substance='Paint'
   if substance not in groups:groups[substance]=([],[],[],[],[],{})
   ps,ds,cs,uvs,ix,cache=groups[substance]
   face=[]
   for v in q:
    d=smoothed[v]if s and dot(smoothed[v],n)>.025 else n
    uv=faceuv(m.v[v],n,substance,atoms[i]) if substance in ('Cord','Timber') else None
    key=(v,k,tuple(round(x,7)for x in d),uv);idx=cache.get(key)
    if idx is None:
     idx=len(ps);cache[key]=idx;ps.append(gl(m.v[v]));ds.append(gl(d));cs.append(color(k))
     if uv:uvs.append(uv)
    face.append(idx)
   for j in range(2,len(q)):ix.extend([face[0],face[j-1],face[j]])
  primitives=[]
  for kind,(points,normals,colors,uvs,ix,_)in groups.items():
   index_type=5123 if len(points)<65536 else 5125
   attrs=dict(POSITION=self.field(points,3,bounds=True,target=34962),NORMAL=self.field(normals,3,target=34962),COLOR_0=self.field(colors,4,5123,norm=True,target=34962))
   if uvs:attrs['TEXCOORD_0']=self.field(uvs,2,target=34962)
   primitives.append(dict(attributes=attrs,indices=self.field(ix,1,index_type,target=34963),material=self.material(kind)))
  self.doc['meshes'].append(dict(name=name+'Geometry',primitives=primitives))
  return len(self.doc['meshes'])-1
 def write(self,dest,anim=None,pose=None):
  for k,n in self.b.nodes.items():
   a=dict(name=k,translation=gl(n['p']))
   if pose and k in pose:a.update(pose[k])
   if n['note']:a['extras']=dict(use=n['note'])
   if n['par']:self.doc['nodes'][self.index[n['par']]].setdefault('children',[]).append(self.index[k])
   if k in self.b.layers:a['mesh']=self.mesh(k)
   self.doc['nodes'].append(a)
  if anim:
   for label,time,samples in anim:
    clock=self.field(time,1,bounds=True)
    clip=dict(name=label,samplers=[],channels=[])
    for who,props in samples[0].items():
     for field in props:
      vals=[frame[who][field] for frame in samples]
      clip['channels'].append(dict(target=dict(node=self.index[who],path=field),sampler=len(clip['samplers'])))
      clip['samplers'].append(dict(input=clock,output=self.field(vals,len(vals[0])),interpolation='LINEAR'))
    self.doc.setdefault('animations',[]).append(clip)
  if hasattr(self.b,'extend'):self.b.extend(self)
  self.doc['buffers']=[dict(byteLength=len(self.bin))]
  h=json.dumps(self.doc,separators=(',',':'),ensure_ascii=True).encode()
  h+=b' '*((-len(h))%4)
  raw=struct.pack('<5I',0x46546c67,2,28+len(h)+len(self.bin),len(h),0x4e4f534a)+h+struct.pack('<2I',len(self.bin),0x004e4942)+self.bin
  dest.parent.mkdir(parents=True,exist_ok=True)
  dest.write_bytes(raw)
  return dict(file=dest.name,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest(),triangles=self.b.ntri(),nodes=len(self.doc['nodes']),meshes=len(self.doc['meshes']),primitives=sum(len(a['primitives'])for a in self.doc['meshes']))
def document(b):
 vals=[plus(p,b.origins[k])for k,m in b.layers.items()for p in m.v]
 return dict(root=b.root,units='metres',up='+Y',front='+Z',bounds=bounds([gl(p)for p in vals]),nodes={k:dict(parent=n['par'],position=gl(n['p']),rootSpace=gl(b.origins[k]),use=n['note']) for k,n in b.nodes.items()},**b.notes)
def writekit(create):
 docs={}
 for l in (False,True):
  b=create(l).center()
  if not l:docs=document(b);docs['files']=[]
  else:assert document(b)['nodes']==docs['nodes']
  info=Export(b).write(HOME/(b.root+('-Lite'if l else '')+'.glb'))
  print(info)
  docs['files'].append(info)
 (HOME/(b.root+'.json')).write_text(json.dumps(docs,indent=2,ensure_ascii=True)+'\n')
 return docs
