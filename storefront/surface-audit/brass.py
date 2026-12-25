"""Repair the sub-micrometre pole seam of Ferry Inn brass. Never change originals."""
from cap_check import *
from scipy.spatial import cKDTree
def sha(b):return hashlib.sha256(b).hexdigest()
def repair(x):
 src=OUT/x['source']; raw=src.read_bytes()
 assert sha(raw)==x['sha256']
 j,body,view=unpack(raw)
 target=[m for m in j['meshes']if m.get('name')=='03-Ferry-Inn / Frontage']
 assert len(target)==1
 primitive=target[0]['primitives'][6]
 assert j['materials'][primitive['material']]['name']=='Quay / Brass'
 pos,index=primitive['attributes']['POSITION'],primitive['indices']
 assert sum(p.get('indices')==index or p['attributes']['POSITION']==pos for m in j['meshes']for p in m['primitives'])==1
 pts=view(pos);orig=pts.copy();faces=view(index).reshape(-1,3)
 assert sha(pts).startswith('e9e4afe55')and len(faces)==4538
 xyz,into=np.unique(pts,axis=0,return_inverse=True)
 edges=cKDTree(xyz).query_pairs(2e-7)
 # Only weld tiny edges which actually close one of the affected faces, not unrelated vertices.
 ids=into[faces];flat=set(tuple(sorted((i,j))) for a,b in zip(ids.T,np.roll(ids,1,axis=1).T)for i,j in zip(a,b))
 neighbors=edges&flat
 parent=np.arange(len(xyz))
 def get(i):
  while parent[i]!=i:i=parent[i]
  return i
 for a,b in sorted(neighbors):
  a,b=get(a),get(b);parent[max(a,b)]=min(a,b)
 mapping=np.array([get(i)for i in range(len(xyz))])
 pts[:]=xyz[mapping[into]]
 delta=float(np.linalg.norm(pts-orig,axis=1).max())
 assert delta<2.01e-7,delta
 replacement=mapping[ids]
 valid=np.all(replacement!=np.roll(replacement,1,axis=1),axis=1)
 keep=faces[valid].copy()
 assert len(faces)-len(keep)==24
 world=pts[keep].astype('f8')
 assert np.linalg.norm(world-np.roll(world,1,axis=1),axis=2).min()>1e-4
 ix=j['accessors'][index];iv=j['bufferViews'][ix['bufferView']]
 assert ix.get('byteOffset',0)==0 and faces.nbytes==iv['byteLength']
 assert sum(a['bufferView']==ix['bufferView']for a in j['accessors'])==1
 faces[:len(keep)]=keep
 faces[len(keep):]=0
 ix['count']=int(keep.size)
 for name,fun in [('min',np.min),('max',np.max)]:
  if name in ix:ix[name]=[int(fun(keep))]
  j['accessors'][pos][name]=fun(pts,axis=0).astype(float).tolist()
 iv['byteLength']=int(keep.nbytes)
 enc=json.dumps(j,ensure_ascii=False,separators=(',',':')).encode()
 enc+=b' '*(-len(enc)%4)
 b=struct.pack('<4sIII4s',b'glTF',2,28+len(enc)+len(body),len(enc),b'JSON')+enc+struct.pack('<I4s',len(body),b'BIN\0')+body
 dest=QA/'Candidates'/'Quayside-precision'/Path(x['source'].split('/GLB/')[1])
 dest.parent.mkdir(exist_ok=True,parents=True)
 if dest.exists():assert sha(dest.read_bytes())==sha(b)
 else:dest.write_bytes(b)
 return dict(original=x['source'],file=dest.relative_to(QA).as_posix(),initialTriangles=x['faces'],originalZero=x['zero'],originalHash=x['sha256'],newHash=sha(b),before=4538,after=int(len(keep)),maxVertexTravelMetres=delta,uniqueWeldEdges=len(neighbors),skippedTriangles=24)
if __name__=='__main__':
 rows=[repair(x)for x in data('assets')if x['zero']or '03-Ferry-Inn.glb'in x['source']]
 assert len(rows)==4
 (QA/'Candidates/Quayside-precision/Changes.json').write_text(json.dumps(rows,indent=1)+'\n')
 print('Welded',[(r['file'],r['maxVertexTravelMetres'],r['uniqueWeldEdges'])for r in rows])
