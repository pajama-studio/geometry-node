"""Read the exported binaries. Validate buffers and matrices. KHR compression is not required."""
from craft import *
import struct, numpy as np, collections
class Model:
 def __init__(self,p):
  self.name=p.name;raw=p.read_bytes()
  sig,ver,ln,z,key=struct.unpack_from('<4sIII4s',raw,0);assert (sig,ver,ln,key)==(b'glTF',2,len(raw),b'JSON')
  self.doc=g=json.loads(raw[20:20+z]);bl,ty=struct.unpack_from('<I4s',raw,20+z)
  self.binary=memoryview(raw)[28+z:]
  assert ty==b'BIN\x00' and bl==len(self.binary)
  assert len(g['buffers'])==1 and 'uri' not in g['buffers'][0]
  assert 0<=len(self.binary)-g['buffers'][0]['byteLength']<=3 and not g.get('images') and not g.get('skins')
  assert g['asset']['version']=='2.0';self.arr={}
  for k in ('cameras','lights','animations','textures'):assert not g.get(k)
  for v in g['bufferViews']:assert v['buffer']==0 and v.get('byteOffset',0)+v['byteLength']<=len(self.binary)
  self.trans=[];self.roots=[];self.materials=[]
  for m in g['materials']:
   self.materials.append(m['name'].split(' | ')[-1])
  seen=set()
  def visit(i,top,mat):
   assert i not in seen;seen.add(i)
   n=g['nodes'][i];q=np.eye(4,dtype=float)
   assert not n.get('matrix')
   if 'rotation' in n:
    x,y,z,w=n['rotation'];assert abs(x*x+y*y+z*z+w*w-1)<1e-5
    q[:3,:3]=[[1-2*y*y-2*z*z,2*x*y-2*z*w,2*x*z+2*y*w],[2*x*y+2*z*w,1-2*x*x-2*z*z,2*y*z-2*x*w],[2*x*z-2*y*w,2*y*z+2*x*w,1-2*x*x-2*y*y]]
   if 'translation' in n:q[:3,3]=n['translation']
   if 'scale' in n:q[:3,:3]*=n['scale']
   f=mat@q
   if 'mesh' in n:
    self.trans.append((i,n['mesh'],top,f))
   for c in n.get('children',()):visit(c,top,f)
  blender=np.array([[1,0,0,0],[0,0,-1,0],[0,1,0,0],[0,0,0,1]],dtype=float)
  for i in g['scenes'][g.get('scene',0)]['nodes']:
   self.roots.append(g['nodes'][i]);visit(i,g['nodes'][i],blender)
  assert len(seen)==len(g['nodes'])
 def accessor(self,i):
  if i in self.arr:return self.arr[i]
  d=self.doc['accessors'][i];b=self.doc['bufferViews'][d['bufferView']]
  nn={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[d['type']]
  dtype=np.dtype({5121:'u1',5123:'<u2',5125:'<u4',5126:'<f4'}[d['componentType']])
  offset=b.get('byteOffset',0)+d.get('byteOffset',0)
  st=b.get('byteStride',nn*dtype.itemsize)
  assert d.get('byteOffset',0)+(d['count']-1)*st+nn*dtype.itemsize<=b['byteLength']
  data=np.ndarray((d['count'],nn),dtype=dtype,buffer=self.binary,offset=offset,strides=(st,dtype.itemsize))
  assert data.size and np.isfinite(data).all()
  for prop,fn in [('min',np.min),('max',np.max)]:
   if prop in d:assert np.allclose(fn(data,axis=0),d[prop],rtol=2e-6,atol=.000002)
  self.arr[i]=data
  return data
 def streams(self):
  for node,mid,root,tr in self.trans:
   m=self.doc['meshes'][mid];nm=m['name']
   for g in m['primitives']:
    assert g.get('mode',4)==4
    vs=self.accessor(g['attributes']['POSITION'])
    ix=self.accessor(g['indices']).reshape(-1,3)
    yield root,nm,vs@tr[:3,:3].T+tr[:3,3],ix,self.materials[g['material']]
 def check(self):
  g=self.doc;low=1e20;triangles=0;vertices=0;primitives=0;bad=[];maxdiff=0
  counts=[]
  for m in g['meshes']:
   tris=0
   for p in m['primitives']:
    primitives+=1
    a=p['attributes'];xyz=self.accessor(a['POSITION']);indices=self.accessor(p['indices']).reshape(-1,3)
    assert indices.max()<len(xyz) and indices.min()>=0
    nrm=self.accessor(a['NORMAL'])
    assert xyz.shape==nrm.shape
    maxdiff=max(maxdiff,float(abs(np.linalg.norm(nrm,axis=1)-1).max()))
    triangles+=len(indices);vertices+=len(xyz);tris+=len(indices)
    pts=xyz[indices].astype('f8')
    area=np.linalg.norm(np.cross(pts[:,1]-pts[:,0],pts[:,2]-pts[:,0]),axis=1)*.5
    if area.min()<1e-11:bad.append((m['name'],len(area[area<1e-11])))
    low=min(low,float(area.min()))
   counts.append(tris)
  angles=sum(counts[m] for _,m,_,_ in self.trans)
  trans=[]
  for i,n in enumerate(self.materials):
   if n in ('Glass','Clear'):
    assert g['materials'][i].get('alphaMode')=='BLEND'
    value=g['materials'][i]['pbrMetallicRoughness']['baseColorFactor'][3]
    assert .1<value<.6
    trans.append(n)
  return dict(file=self.name,meshes=len(g['meshes']),nodes=len(g['nodes']),roots=len(self.roots),instances=len(self.trans),primitives=primitives,materials=len(self.materials),vertices=vertices,unique_triangles=triangles,drawn_triangles=angles,min_area=low,degenerate=bad,max_normal_length_error=maxdiff,glass=trans)
def all_files(folder=K):
 mains=json.loads((W/'models.json').read_text());extras=json.loads((W/'harbour.json').read_text())
 for i,b in enumerate(mains+extras):
  yield i+1,b,folder/('Lighthouses' if i<100 else 'Harbour')/(b['label']+'.glb')
def validate(folder=K):
 results=[];hashes=set();shapes=set();spots={r['id']:r for r in json.loads((W/'map.json').read_text())['lots']}
 block=Model(folder/'Beacon-Hill.glb');r=block.check()
 print(r);results.append(r)
 assert len(block.roots)>100
 towers={n['extras']['id']:n for n in block.roots if n.get('extras',{}).get('id')}
 assert sorted(towers)==list(range(1,101))
 for i,t in towers.items():
  tr=t['translation'];s=spots[i]['anchor']
  assert np.max(abs(np.array([tr[0],-tr[2],tr[1]])-s))<.000024
 for i,spec,p in all_files(folder):
  b=Model(p);r=b.check()
  assert len(b.roots)==1 and not b.roots[0].get('translation') and not b.roots[0].get('rotation')
  assert r['drawn_triangles']==spec['triangles'] and len(b.trans)==len(spec['layers'])
  ps=np.concatenate([pts for root,nm,pts,ix,mat in b.streams()])
  diff=max(float(np.max(np.abs(pts))) for pts in (np.min(ps,axis=0)-spec['min'],np.max(ps,axis=0)-spec['max']))
  assert diff<.00001,(r['file'],diff)
  assert not r['degenerate'] and r['max_normal_length_error']<.0001,r
  r['bounds_error']=diff
  if i<=100:
   assert 'Clear' in r['glass'] and 'Flame' in b.materials and abs(np.min(ps,axis=0)[2])<.00001
   assert towers[i]['name']==p.stem
   assert b.roots[0]['extras']['id']==i
   shape=np.unique(np.rint(ps*1000).astype('i4'),axis=0)
   shapes.add(hashlib.sha256(shape.tobytes()).hexdigest())
  results.append(r);hashes.add(hashlib.sha256(p.read_bytes()).hexdigest())
 assert len(hashes)==150 and len(shapes)==100
 print('Unique tower position clouds at 1 mm',len(shapes),'single GLBs',len(hashes))
 (W/'gltf-tests.json').write_text(json.dumps(results,indent=1))
 assert not results[0]['degenerate'] and results[0]['max_normal_length_error']<.0001
if __name__=='__main__':validate(Path(sys.argv[1]) if len(sys.argv)>1 else K)
