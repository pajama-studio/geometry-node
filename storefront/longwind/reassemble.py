"""Independent check. Only ZIP customer files are read.
Construct every instance from the placement list and individual glTF primitives.
Compare each original element, origin, pivot, material and animation to the display.
"""
from pathlib import Path
import os,sys,json,struct,math,hashlib,csv,functools
from collections import Counter
W=Path(os.environ['W']);K=Path(os.environ.get('UNPACK',os.environ['K']))
layouts=json.loads((K/'Route-layouts.json').read_text())
with (K/'Parts.csv').open()as f:csvrows={int(a['ID']):a for a in csv.DictReader(f)}
def digest(q):return hashlib.sha256(q).hexdigest()
def near(a,b):
 return max([abs(x-y)for x,y in zip(a,b,strict=True)]or[0])
class Model:
 def __init__(self,path):
  self.f=path;b=(K/path).read_bytes()
  magic,version,length,jlen,jtype=struct.unpack_from('<5I',b)
  assert magic==0x46546c67 and version==2 and length==len(b) and jtype==0x4e4f534a
  self.doc=json.loads(b[20:20+jlen])
  size,kind=struct.unpack_from('<II',b,20+jlen)
  assert kind==0x004e4942 and size==len(b)-jlen-28
  self.data=memoryview(b)[jlen+28:]
  self.roots={self.node(k)['name']:k for k in self.doc['scenes'][0]['nodes']}
  self.motion={}
  for clip in self.doc.get('animations',[]):
   for ch in clip['channels']:
    track=clip['samplers'][ch['sampler']]
    self.motion[ch['target']['node']]=(clip['name'],ch['target']['path'],track.get('interpolation','LINEAR'),self.signature(track['input']),self.signature(track['output']))
  self.hash=digest(b)
 def node(self,index):return self.doc['nodes'][index]
 def signature(self,idx):
  a=self.doc['accessors'][idx];bv=self.doc['bufferViews'][a['bufferView']]
  assert 'byteStride'not in bv
  size={'SCALAR':1,'VEC3':3,'VEC4':4}[a['type']]*{5123:2,5125:4,5126:4}[a['componentType']]*a['count']
  start=bv.get('byteOffset',0)+a.get('byteOffset',0)
  assert a.get('byteOffset',0)+size<=bv['byteLength']
  return (a['type'],a['count'],a['componentType'],a.get('normalized',False),digest(self.data[start:start+size]))
 def layer(self,idx):
  p=self.node(idx);mesh=self.doc['meshes'][p['mesh']]
  source=[]
  for row in mesh['primitives']:
   attrs={s:self.signature(k)for s,k in row['attributes'].items()}
   indices=self.signature(row['indices'])
   material=self.doc['materials'][row['material']]
   source.append(dict(attrs=attrs,indices=indices,material=material))
  return {k:v for k,v in p.items()if k not in ('name','mesh')},source,self.motion.get(idx)
@functools.lru_cache(None)
def own(n,detail):
 q=Model(csvrows[n][detail+' file'])
 assert len(q.roots)==1
 r=q.node(next(iter(q.roots.values())))
 assert r['translation']==[0,0,0]and r['rotation']==[0,0,0,1]
 return q,r
def test(tab,version):
 scene=Model('GLB/Displays/'+version+'/'+tab['scene']+'.glb')
 ground=[name for name in scene.roots if name.startswith('Ground ')]
 assert len(ground)==1
 assert set(scene.roots)-set(ground)==set(p['tag']for p in tab['placements'])
 changed=0;meshes=set();layers=primitives=tris=clips=0
 for p in tab['placements']:
  o=scene.node(scene.roots[p['tag']])
  q,parent=own(p['id'],version)
  assert o['extras']==parent['extras'] and parent['name']==p['key']
  x,y,z=p['xyz'];a=math.radians(p['azimuth'])/2
  changed=max(changed,near(o['translation'],[x,z,-y]),near(o['rotation'],[0,math.sin(a),0,math.cos(a)]))
  for one,two in zip(parent['children'],o['children'],strict=True):
   assert q.node(one)['name'].replace(p['key'],p['tag'],1)==scene.node(two)['name']
   A=q.layer(one);B=scene.layer(two)
   assert A==B,(version,p['tag'],one)
   meshes.add(scene.node(two)['mesh'])
   layers+=1;primitives+=len(A[1]);tris+=sum(k['indices'][1]//3 for k in A[1]);clips+=int(A[2] is not None)
 assert changed<1e-7 and clips==len(scene.motion)
 terrain=scene.node(scene.roots[ground[0]])
 lawn=sum(sum(k['indices'][1]//3 for k in scene.layer(gi)[1])for gi in terrain['children'])
 return dict(file=scene.f,sha256=scene.hash,placements=len(tab['placements']),meshInstances=layers,uniqueMeshes=len(meshes),primitives=primitives,trianglesOnModels=tris,boardTriangles=lawn,mechanisms=clips,componentError=changed)
def main():
 records=[test(scene,k)for scene in layouts for k in('Near','Mid','Far')]
 assert len(records)==15 and own.cache_info().currsize==300
 fields=('placements','meshInstances','uniqueMeshes','primitives','trianglesOnModels','boardTriangles','mechanisms')
 report=dict(method='Rebuilt all placement signatures from customer colours, positions, normals, topology, pivot transforms, materials and key samples. Terrain is kept separately. Rotation component error compares the XY placement convention to the glTF translation and quaternion.',sourceFiles=own.cache_info().currsize,displayFiles=len(records),maxComponentError=max(k['componentError']for k in records),totals={v:sum(k[v]for k in records)for v in fields},rows=records)
 (W/'reassembled.json').write_text(json.dumps(report,indent=1))
 print(report['totals'],report['maxComponentError'])
if __name__=='__main__':main()
