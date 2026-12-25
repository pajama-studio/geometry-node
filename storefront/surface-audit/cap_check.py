from report import *
import hashlib,struct
OUT=Path(os.environ['OUT'])
def unpack(b):
 index=struct.unpack_from('<I',b,12)[0];j=json.loads(b[20:20+index]);body=bytearray(b[28+index:])
 assert len(j['buffers'])==1 and not j.get('animations') and not j.get('skins')
 def view(ix):
  a=j['accessors'][ix];v=j['bufferViews'][a['bufferView']]
  assert 'byteStride'not in v and not a.get('sparse')
  offset=v.get('byteOffset',0)+a.get('byteOffset',0)
  dt={5126:'<f4',5123:'<u2',5125:'<u4',5121:'u1'}[a['componentType']]
  n={'VEC3':3,'VEC2':2,'VEC4':4,'SCALAR':1}[a['type']]
  return np.frombuffer(body,dtype=dt,count=a['count']*n,offset=offset).reshape(-1,n)
 return j,body,view
def get(data):
 j,body,view=unpack(data)
 for i,m in enumerate(j['meshes']):
  if 'Ferry-Inn' not in m.get('name','')or 'Frontage' not in m.get('name',''):continue
  print(i,m['name'],len(m['primitives']))
  for n,p in enumerate(m['primitives']):
   f=view(p['indices']).reshape(-1,3);pts=view(p['attributes']['POSITION']);uv=pts[f].astype('f8')
   score=np.linalg.norm(uv-np.roll(uv,1,axis=1),axis=2).min(axis=1)
   if score.min()>1e-5:continue
   print(n,j['materials'][p['material']].get('name',''),p['attributes'],len(f),pts.shape,score.min(),(score<4e-6).sum(),(score<1e-5).sum(),(score<1e-4).sum(),hashlib.sha256(pts).hexdigest()[:9])
   print(np.unique(score[score<1e-5])[:9])
   print(uv[score.argmin()],f[score.argmin()])
if __name__=='__main__':
 for x in data('assets'):
  if x['zero']or '03-Ferry-Inn.glb'in x['source']:
   print(x['source']);get((OUT/x['source']).read_bytes())
