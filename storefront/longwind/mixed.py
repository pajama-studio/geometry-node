"""Test all pairs of local LOD choices from the 15 actual GLBs in the ZIP."""
import os,subprocess,json,csv
import numpy as np
from reassemble import layouts,Model,W,csvrows,digest
from collections import defaultdict,Counter
scratch=W/'mixed'
scratch.mkdir(parents=True,exist_ok=True)
levels=['Near','Mid','Far']
fmt=np.dtype([('vertices','<f4',(3,3)),('item','<u4')])
assert fmt.itemsize==40
def array(m,k):
 a=m.doc['accessors'][k];v=m.doc['bufferViews'][a['bufferView']]
 assert 'byteStride'not in v and not a.get('normalized',False)
 n={'SCALAR':1,'VEC3':3,'VEC4':4}[a['type']]
 return np.frombuffer(m.data,{5123:'<u2',5125:'<u4',5126:'<f4'}[a['componentType']],
  count=n*a['count'],offset=v.get('byteOffset',0)+a.get('byteOffset',0)).reshape(-1,n)
def transform(node,quat=None):
 assert not ('scale'in node or 'matrix'in node)
 x,y,z,w=(float(v)for v in (node.get('rotation',(0,0,0,1))if quat is None else quat))
 assert abs(x*x+y*y+z*z+w*w-1)<1e-6
 mat=np.eye(4)
 mat[:3,:3]=[[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],
              [2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],
              [2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]]
 mat[:3,3]=node.get('translation',[0,0,0])
 return mat
def triangles(m,child):
 assert not child.get('children')
 ret=[]
 for prim in m.doc['meshes'][child['mesh']]['primitives']:
  indices=array(m,prim['indices']).reshape(-1,3)
  vertices=array(m,prim['attributes']['POSITION']).astype(np.float64)
  ret.append(vertices[indices])
 return np.concatenate(ret)
def record(p,faces,code):
 d=np.empty(len(faces),dtype=fmt)
 d['vertices']=faces;d['item']=code
 d.tofile(scratch/(str(p)+'.flat'))
def capture(board,tags):
 files=[]
 spin={}
 for level,tag in enumerate(levels):
  m=Model('GLB/Displays/'+tag+'/'+board['scene']+'.glb')
  roots={('Ground'if key.startswith('Ground ')else key):m.node(index) for key,index in m.roots.items()}
  assert len(roots)==len(tags) and set(roots)==set(tags)
  actions={}
  for clip in m.doc.get('animations',[]):
   for channel in clip['channels']:
    sample=clip['samplers'][channel['sampler']]
    t=channel['target'];assert t['path']=='rotation'and t['node']not in actions
    time=array(m,sample['input'])[:,0]
    assert len(time)==193 and np.max(np.abs(time-np.arange(193)/24))<1e-6
    actions[t['node']]=array(m,sample['output'])
  count=0
  for i,key in enumerate(tags):
   code=i*3+level
   root=roots[key];top=transform(root);chunks=[]
   for k in root['children']:
    child=m.node(k)
    f=triangles(m,child)
    mat=top@transform(child)
    chunks.append(f@mat[:3,:3].T+mat[:3,3])
    if k in actions:
     assert code not in spin
     spin[code]=np.array([(top@transform(child,q))[:3,:]for q in actions[k]])
     record('r'+str(code),f,code)
   faces=np.concatenate(chunks)
   count+=len(faces)
   record(code,faces,code)
  files.append(dict(file=m.f,sha256=m.hash,triangles=count))
 assert len(spin)%3==0
 fields=[str(len(tags)),str(len(spin))]
 for code,poses in spin.items():
  fields.extend([str(code),str(len(poses))])
  fields.append(' '.join(format(v,'.17g')for v in poses.flat))
 subprocess.run([str(scratch/'pairs'),str(scratch)],input=' '.join(fields),text=True,check=True)
 return files,spin
def components(n,edges):
 connected={0}
 for _ in range(n):
  before=len(connected)
  for a,b in edges:
   if a in connected or b in connected:connected.update([a,b])
  if len(connected)==before:break
 return sorted(set(range(n))-connected)
def test(board):
 tags=['Ground']+[p['tag']for p in board['placements']]
 count=len(tags)
 def label(code):return [tags[code//3],levels[code%3]]
 source,spin=capture(board,tags)
 pairs=defaultdict(list);moving=[];arcs=[]
 totals=Counter();touch=[];arc_count=0
 with (scratch/'pairs.csv').open()as s:
  for key,ai,bi,fi,*raw in csv.reader(s):
   a,b,t=int(ai),int(bi),int(fi)
   assert a//3!=b//3
   if key=='arcs':
    arc_count+=1
    if int(raw[0]):arcs.append([label(a),label(b)])
    continue
   yes,*types=map(int,raw)
   if key=='move':
    moving.append([label(a),label(b),t,yes,types]);continue
   assert key=='rest'
   pairs[a//3,b//3].append((a%3,b%3,yes))
   totals['restChecks']+=1
   if a%3!=b%3:totals['mixedChecks']+=1
   for name,num in zip(('same','opposite','partialSame','partialOpposite','nearSame','nearOpposite'),types):
    totals[name]+=num
    if a%3!=b%3:totals['mixed'+name[0].upper()+name[1:]]+=num
   if any(types):touch.append([label(a),label(b),types])
 assert len(pairs)==count*(count-1)//2
 for choices in pairs.values():
  assert len(choices)==len({(x,y)for x,y,c in choices})==9
 links=[key for key,choices in pairs.items()if all(v for x,y,v in choices)]
 changed={f'{tags[a]} / {tags[b]}':choices for (a,b),choices in pairs.items()if 0<sum(v for x,y,v in choices)<9}
 unreachable=[tags[i]for i in components(count,links)]
 totals['universalLinks']=len(links)
 totals['varyingLinks']=len(changed)
 totals['unreachable']=len(unreachable)
 totals['movingLayers']=len(spin)
 totals['movingPairs']=len(spin)*(count-1)*3*193
 totals['mixedMovingPairs']=len(spin)*(count-1)*2*193
 totals['motionHits']=len(moving)
 totals['independentEnvelopePairs']=arc_count
 totals['overlappingEnvelopes']=len(arcs)
 assert arc_count==len(spin)*(len(spin)-3)//2
 print(board['scene'],totals['mixedChecks'],'mixed pairs',totals['mixedMovingPairs'],'moving',
       'unreachable',unreachable,'varying',len(changed),'new hits',len(moving),arcs,flush=True)
 return dict(scene=board['scene'],files=source,tags=tags,totals=dict(totals),
  universalLinks=[[tags[a],tags[b]]for a,b in links],variableLinks=changed,unreachable=unreachable,
  surfaceContacts=touch,motionHits=moving,unresolvedMotionEnvelopes=arcs)
def registry(paths):
 samples=[]
 for path in paths:
  m=Model(path)
  nodes={}
  for node in m.doc['nodes']:
   name=node['name']
   assert name not in nodes
   nodes[name]=dict(local=transform(node).tolist(),children=[m.node(k)['name'] for k in node.get('children',[])])
  tracks={}
  for clip in m.doc.get('animations',[]):
   for channel in clip['channels']:
    spec=channel['target']
    name=m.node(spec['node'])['name']
    assert name not in tracks
    sampler=clip['samplers'][channel['sampler']]
    tracks[name]=dict(path=spec['path'],mode=sampler.get('interpolation','LINEAR'),
      input=m.signature(sampler['input']),output=m.signature(sampler['output']))
  samples.append(dict(nodes=nodes,tracks=tracks))
 assert samples[0]==samples[1]==samples[2],paths
 return dict(files=paths,nodes=len(nodes),tracks=len(tracks),jointSHA256=digest(json.dumps(samples[0],sort_keys=True).encode()))
def pivots():
 parts=[registry([r[k+' file'] for k in levels]) for r in csvrows.values()]
 stages=[registry(['GLB/Displays/'+k+'/'+b['scene']+'.glb' for k in levels]) for b in layouts]
 assert len(parts)==100 and len(stages)==5
 assert sum(d['tracks']for d in parts)==sum(d['tracks']for d in stages)==7
 return parts+stages
def main():
 binary=scratch/'pairs'
 subprocess.run(['c++','-O3','-std=c++17','-I',os.environ['SD'],'mixed.cpp','-o',str(binary)],check=True)
 rows=[test(b)for b in layouts]
 totals=Counter()
 for row in rows:totals.update(row['totals'])
 joints=pivots()
 totals['levelSets']=len(joints)
 totals['matchingNodes']=sum(q['nodes']for q in joints)
 totals['matchingTracks']=sum(q['tracks']for q in joints)
 results=dict(anchorChecks=joints,method='All top-level GLB placements, including each ground layer. Each distinct pair appears under all nine detail assignments. Only links present in all nine feed the support path check. Own variants are mutually exclusive. Motion samples use the exported rotation keys, one part against every foreign placement held at rest. Independent sampled envelope checks also cover different start phases of nearby moving pieces.',levels=levels,contactMetres=2e-5,proximityMetres=2e-4,
  keyOrder=['fullSame','fullOpposite','partialSame','partialOpposite','nearSame','nearOpposite'],
  totals=dict(totals),scenes=rows)
 (W/'mixed.json').write_text(json.dumps(results,indent=1)+'\n')
 print(dict(totals))
 assert totals['movingLayers']==21
 for name in ('same','opposite','partialSame','nearSame','nearOpposite','unreachable','motionHits','overlappingEnvelopes'):
  assert totals[name]==0,name
if __name__=='__main__':main()
