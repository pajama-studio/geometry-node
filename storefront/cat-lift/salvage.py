"""Recover intact carpenter's parts from the studio's fused Sack Hoist GLB.
This reads the unmodified original and stores only its eight reusable stock pieces.
"""
from pathlib import Path
import os,json,hashlib,numpy as np
from collections import defaultdict
source=Path(os.environ['MATERIAL'])
raw=source.read_bytes()
digest=hashlib.sha256(raw).hexdigest()
assert digest=='cf42fef022c0b087913bb27e9a772fe6bd515b5dd48cac049ac2043facf160bc'
n=int.from_bytes(raw[12:16],'little');doc=json.loads(raw[20:20+n]);base=28+n
def read(index):
 row=doc['accessors'][index];view=doc['bufferViews'][row['bufferView']]
 assert 'byteStride'not in view
 return np.frombuffer(raw,{5126:'<f4',5125:'<u4',5123:'<u2'}[row['componentType']],offset=base+view.get('byteOffset',0)+row.get('byteOffset',0),count=row['count']*(3 if row['type']=='VEC3'else 1)).reshape(-1,3)
parts={}
for p in doc['meshes'][0]['primitives']:
 mat=doc['materials'][p['material']]['name'].split(' | ')[-1]
 if mat not in ('MillWood','Stone','Cedar'):continue
 v,ix=np.unique(read(p['attributes']['POSITION']),axis=0,return_inverse=True)
 faces=ix[read(p['indices'])].tolist()
 x,y,z=v.T;v=np.stack([x,-z,y],axis=1).astype('float64')
 adjacent=defaultdict(set)
 for i,j,k in faces:
  adjacent[i].update([k,j]);adjacent[j].update([k,i]);adjacent[k].update([j,i])
 left=set(range(len(v)))
 while left:
  comp=set();todo={min(left)}
  while todo:
   i=todo.pop();comp.add(i);todo.update(adjacent[i]-comp)
  left.difference_update(comp)
  idx=sorted(comp)
  pts=v[idx]
  use=[[idx.index(x)for x in tri]for tri in faces if tri[0]in comp]
  x,y,z=pts.mean(axis=0);w,d,h=np.ptp(pts,axis=0)
  if z<2.3 and mat=='Cedar':continue
  side='L'if x<0 else'R'
  name='Foot'+side if mat=='Stone'else ('Upright'+side if h>2 else'Header')if mat=='MillWood'else ('Boom'if d>.7 else'Brace'+side)
  print(name,mat,len(pts),len(use),pts.min(axis=0).round(5),pts.max(axis=0).round(5))
  assert name not in parts
  parts[name]=dict(stock=mat,vertices=pts.round(7).tolist(),faces=use)
assert len(parts)==8
Path('stock.json').write_text(json.dumps(dict(original='Lakeside Life / Sack-Hoist.glb',sha256=digest,parts=parts),indent=1)+'\n')
