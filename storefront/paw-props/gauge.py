"""Identify repeated shapes independently of names, colours, ordering and global or per-axis scaling."""
from binding import *
import numpy as np
def signature(path,rig):
 raw=path.read_bytes();size=struct.unpack_from('<I',raw,12)[0]
 obj=json.loads(raw[20:20+size]);offset=28+size
 assert raw[offset-4:offset]==b'BIN\0'
 pts=[]
 for node in obj['nodes']:
  if 'mesh'not in node:continue
  assert not any(a in node for a in ('rotation','scale','matrix'))
  pos=np.array(rig['nodes'][node['name']]['rootSpace'])
  for pr in obj['meshes'][node['mesh']]['primitives']:
   a=obj['accessors'][pr['attributes']['POSITION']]
   view=obj['bufferViews'][a['bufferView']]
   assert a['componentType']==5126 and a['type']=='VEC3' and view.get('byteStride',12)==12
   v=np.frombuffer(raw,dtype='<f4',count=3*a['count'],offset=offset+view.get('byteOffset',0)+a.get('byteOffset',0))
   pts.append(v.reshape(-1,3)+pos)
 v=np.concatenate(pts)
 lo=v.min(axis=0);hi=v.max(axis=0)
 q=np.rint((v-lo)/(hi-lo)*100000).astype('<i4')
 points=np.unique(q,axis=0)
 return dict(sha256=hashlib.sha256(points.tobytes()).hexdigest(),points=len(points),minimum=lo.tolist(),maximum=hi.tolist())
def survey(base):
 checks=[]
 for r in ROWS:
  rig=json.loads((base/r['interface']).read_text())
  record=dict(id=r['id'],key=r['key'])
  for t in ['file','lite']:record[t]=signature(base/r[t],rig)
  checks.append(record)
 for tag in ['file','lite']:assert len({r[tag]['sha256'] for r in checks})==100
 return checks
if __name__=='__main__':
 records=survey(DATA);print('Distinct shape signatures',len(records),'at both LODs')
 writefile(W/'shapes.json',json.dumps(records,indent=2)+'\n')
