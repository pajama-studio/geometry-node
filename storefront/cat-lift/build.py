"""Bellwater lift geometry, interoperable GLB export and a compact anchor register."""
from rig import *
from frame import build_frame
from carrier import carrier
from tackle import mechanics
from ladder import roll,hang
import struct
from collections import defaultdict
from functools import lru_cache
import numpy as np
def create():
 lift=Studio()
 build_frame(lift);carrier(lift);mechanics(lift);roll(lift)
 ladder=Studio('LadderDown')
 hang(ladder)
 return lift,ladder
def encoded_positions(m):
 v=np.asarray(m.v,dtype='float64');j=np.array([p[:3]for p in m.f])
 f=np.cross(v[j[:,1]]-v[j[:,0]],v[j[:,2]]-v[j[:,0]])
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
def chunk(m):
 normals,smoothed=encoded_positions(m)
 groups={}
 for q,k,s,n in zip(m.f,m.codes,m.smooth,normals):
  substance='Bronze'if k in METAL else'Timber'
  if substance not in groups:groups[substance]=([],[],[],[],{})
  ps,ds,cs,ix,cache=groups[substance]
  face=[]
  for v in q:
   d=smoothed[v]if s and dot(smoothed[v],n)>.025 else n
   key=(v,k,tuple(round(x,7)for x in d));idx=cache.get(key)
   if idx is None:
    idx=len(ps);cache[key]=idx;ps.append(gl(m.v[v]));ds.append(gl(d));cs.append(color(k))
   face.append(idx)
  for i in range(2,len(q)):ix.extend([face[0],face[i-1],face[i]])
 return groups
class Export:
 def __init__(self,b):
  self.b=b
  self.bin=bytearray()
  self.doc=dict(asset=dict(version='2.0',generator='Pajama Miniatures',copyright='Pajama Miniatures'),scenes=[dict(name=b.root+'Assembly',nodes=[0])],scene=0,nodes=[],meshes=[],accessors=[],bufferViews=[],buffers=[],materials=[])
  self.index={key:i for i,key in enumerate(b.nodes)}
  self.mat_index={}
 def field(self,data,d,component=5126,norm=False,bounds=False,target=None):
  box=np.array(data,dtype={5123:'<u2',5126:'<f4'}[component]).reshape(-1,d)
  v=dict(buffer=0,byteOffset=len(self.bin),byteLength=box.nbytes)
  if target:v['target']=target
  self.bin.extend(box.tobytes());self.bin.extend(bytes((-len(self.bin))%4))
  rec=dict(componentType=component,count=len(box),type=['','SCALAR','VEC2','VEC3','VEC4'][d],bufferView=len(self.doc['bufferViews']))
  if norm:rec['normalized']=True
  if bounds:rec.update(min=box.min(axis=0).tolist(),max=box.max(axis=0).tolist())
  self.doc['bufferViews'].append(v);self.doc['accessors'].append(rec)
  return len(self.doc['accessors'])-1
 def material(self,kind):
  if kind not in self.mat_index:
   metal=kind=='Bronze'
   self.mat_index[kind]=len(self.doc['materials'])
   self.doc['materials'].append(dict(name=kind,pbrMetallicRoughness=dict(metallicFactor=.415 if metal else 0.,roughnessFactor=.368 if metal else .725)))
  return self.mat_index[kind]
 def mesh(self,l):
  primitives=[]
  for kind,(points,normals,colors,ix,_)in chunk(self.b.layers[l]).items():
   assert len(points)<65536
   attrs=dict(POSITION=self.field(points,3,bounds=True,target=34962),NORMAL=self.field(normals,3,target=34962),COLOR_0=self.field(colors,4,5123,norm=True,target=34962))
   primitives.append(dict(attributes=attrs,indices=self.field(ix,1,5123,target=34963),material=self.material(kind)))
  self.doc['meshes'].append(dict(name=l+'Geometry',primitives=primitives))
  return len(self.doc['meshes'])-1
 def export(self,dest):
  idle=motion()
  share={}
  for k,node in self.b.nodes.items():
   props=idle.get(k,{})
   a=dict(name=k,translation=gl(props.get('p',node['p'])))
   if 'z'in props:a['scale']=[1,props['z'],1]
   if node['note']:a['extras']=dict(use=node['note'])
   if node['par']:
    self.doc['nodes'][self.index[node['par']]].setdefault('children',[]).append(self.index[k])
   if k in self.b.layers:
    prototype='PulleyLoad' if k=='PulleyReturn' else k
    if prototype!=k:
     assert chunk(self.b.layers[k])==chunk(self.b.layers[prototype])
     assert prototype in share
    else:share[k]=self.mesh(k)
    a['mesh']=share[prototype]
   self.doc['nodes'].append(a)
  if self.b.root=='BellwaterLift':
   samples=[motion(*sample(i))for i in range(FRAMES+1)]
   clock=self.field([i/FPS for i in range(FRAMES+1)],1,bounds=True)
   clip=dict(name='LiftOnce',samplers=[],channels=[])
   for node,params in idle.items():
    for tag in params:
     vals=[]
     for trial in samples:
      v=trial[node][tag]
      vals.append(gl(v)if tag=='p'else (1.,v,1.)if tag=='z'else (0.,0.,-sin(v*.5),cos(v*.5)))
     clip['channels'].append(dict(target=dict(node=self.index[node],path=dict(p='translation',a='rotation',z='scale')[tag]),sampler=len(clip['samplers'])))
     clip['samplers'].append(dict(input=clock,output=self.field(vals,len(vals[0])),interpolation='LINEAR'))
   self.doc['animations']=[clip]
  self.doc['buffers']=[dict(byteLength=len(self.bin))]
  h=json.dumps(self.doc,separators=(',',':'),ensure_ascii=True).encode()
  h+=b' '*((-len(h))%4)
  raw=struct.pack('<5I',0x46546c67,2,28+len(h)+len(self.bin),len(h),0x4e4f534a)+h+struct.pack('<2I',len(self.bin),0x004e4942)+self.bin
  dest.write_bytes(raw)
  return dict(file=dest.name,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest(),triangles=self.b.ntri(),nodes=len(self.doc['nodes']),meshes=len(self.doc['meshes']),primitives=sum(len(a['primitives'])for a in self.doc['meshes']),drawPrimitives=sum(len(self.doc['meshes'][n['mesh']]['primitives'])for n in self.doc['nodes'] if 'mesh'in n))
def build():
 a,b=create()
 files=[Export(a).export(M/'Bellwater-Cat-Lift.glb'),Export(b).export(M/'Ladder-Down.glb')]
 print(files)
 specs={}
 for k,d in a.nodes.items():
  info=dict(parent=d['par'],atRest=gl(a.table()[k]['at']),atLoft=gl(a.table(RISE)[k]['at']))
  if d['note']:info['use']=d['note']
  specs[k]=info
 specs['PawTarget'].update(suggestedRadius=.125)
 for k,d in b.nodes.items():
  x=gl(plus(LADDER,b.table()[k]['at']))
  specs[k]=dict(parent=d['par'] or 'LadderSocket',atRest=x,atLoft=x,use=d['note'],file=files[1]['file'])
 reg=dict(space='Positions in lift-root coordinates, not node-local. LadderDown is shown mounted. Both stops have the brake seated.',version='prototype.1',axes='metres, GLB right-handed +Y up, +Z yard, -Z loft',root='BellwaterLift',files=files,nodes=specs,
          travel=dict(default=RISE,limits=[0.,MAX_LIFT],floorAtRest=FLOOR,ropePitchRadius=PR,
           pulleyAxis=[0.,0.,1.],top=PC,loadPinAtRest=LOW_PIN,weightPinAtRest=HIGH_PIN,tripMax=STROKE,
           brakePivot=gl(PIVOT),brakeRadius=ARM),
          action=dict(take='LiftOnce',seconds=FRAMES/FPS,rate=FPS,startLift=14/FPS,stopLift=93/FPS),
          ladder=dict(socket='LadderSocket',remove='LadderRolled',attach='Ladder-Down.glb',offset=[0,0,0],rungs=11,pitch=.215))
 (M/'anchors.json').write_text(json.dumps(reg,indent=2)+'\n')
if __name__=='__main__':build()
