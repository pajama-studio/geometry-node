"""One indexed primitive per tree. No textures, required extensions or external URIs."""
from names import *
from struct import pack,unpack_from
import numpy as np
def weights(v):return tuple(round(float(x),7) for x in v)
def portable(st):
 # Some importers allocate custom attributes in insertion order but read them
 # from an unordered set. Equal widths allow either traversal to be correct.
 if st['_FLEX'].shape[1]==3:return st
 return {**st,'_FLEX':np.column_stack((st['_FLEX'],st['_BUD'][:,3])),'_BUD':np.ascontiguousarray(st['_BUD'][:,:3])}
def encode(k,level,streams,cuts):
 streams=portable(streams)
 n,f=cuts[level];x=spec(k)
 total=bytearray();views=[];accessors=[];attributes={}
 for key in ('POSITION','NORMAL','COLOR_0','_FLEX','_BUD','INDICES'):
  isindex=key=='INDICES'
  a=streams[key][:f if isindex else n]
  if isindex:a=a.ravel()
  view=dict(buffer=0,byteLength=a.nbytes,byteOffset=len(total),target=34963 if isindex else 34962)
  acc=dict(bufferView=len(views),componentType={'u1':5121,'u2':5123,'f4':5126}[a.dtype.str[1:]],count=len(a),type='SCALAR' if isindex else 'VEC'+str(a.shape[1]))
  if key=='POSITION':acc.update(min=a.min(axis=0).astype(float).tolist(),max=a.max(axis=0).astype(float).tolist())
  elif key=='COLOR_0':acc.update(normalized=True)
  if not isindex:attributes[key]=len(views)
  views.append(view);accessors.append(acc)
  total.extend(a.tobytes());total.extend(bytes(-len(total)%4))
 meta=dict(id=code(k),family=x['family'],level=kinds(level),height=x['h'],spread=x['d'],indexCounts=[m*3 for _,m in cuts[:level+1]])
 primitive=dict(attributes=attributes,indices=5,material=0,mode=4)
 doc=dict(asset=dict(version="2.0",generator="Pajama Miniatures | Bellwater Grove 1.0.0",copyright="Pajama Miniatures 2026"),scene=0,
  scenes=[dict(name=title(k),nodes=[0])],nodes=[dict(name=title(k),mesh=0,extras=meta)],
  meshes=[dict(name=title(k)+' '+kinds(level),primitives=[primitive])],
  materials=[dict(name="Painted foliage",doubleSided=True,pbrMetallicRoughness=dict(metallicFactor=0,roughnessFactor=.84))],
  buffers=[dict(byteLength=len(total))],bufferViews=views,accessors=accessors)
 label=json.dumps(doc,ensure_ascii=True,separators=(',',':')).encode()
 label+=b' '*(-len(label)%4)
 return pack('<4sIII4s',b'glTF',2,28+len(label)+len(total),len(label),b'JSON')+label+pack('<I4s',len(total),b'BIN\0')+bytes(total)
def decode(path):
 data=Path(path).read_bytes()
 assert unpack_from('<4sII',data,0)==(b'glTF',2,len(data))
 size=unpack_from('<I',data,12)[0]
 doc=json.loads(data[20:20+size])
 streams={}
 prim=doc['meshes'][0]['primitives'][0]
 for k,i in dict(prim['attributes'],INDICES=prim['indices']).items():
  a=doc['accessors'][i];v=doc['bufferViews'][a['bufferView']]
  dt={5121:'u1',5123:'<u2',5126:'<f4'}[a['componentType']]
  streams[k]=np.frombuffer(data,dtype=dt,offset=size+28+v['byteOffset'],count=v['byteLength']//np.dtype(dt).itemsize).reshape(-1,3 if k=='INDICES' else int(a['type'][-1]))
 if streams['_FLEX'].shape[1]==3:
  streams['_BUD']=np.column_stack((streams['_BUD'],streams['_FLEX'][:,2]))
  streams['_FLEX']=np.ascontiguousarray(streams['_FLEX'][:,:2])
 return streams,doc
