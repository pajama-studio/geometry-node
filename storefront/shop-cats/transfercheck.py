"""An independent loader and numeric checks on the binary payload."""
from cats import *
import numpy as np,struct,subprocess,re
NAMES=FRAMESETS
VEC={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}
FMT={5126:'<f4',5123:'<u2',5122:'<i2',5125:'<u4',5121:'u1',5120:'i1'}
def gltf(file):
 b=file.read_bytes();n=struct.unpack_from('<I',b,12)[0];g=json.loads(b[20:20+n]);data=memoryview(b)[28+n:]
 arrays=[]
 for a in g['accessors']:
   bv=g['bufferViews'][a['bufferView']];fmt=np.dtype(FMT[a['componentType']]);start=bv.get('byteOffset',0)+a.get('byteOffset',0)
   size=VEC[a['type']];step=bv.get('byteStride',fmt.itemsize*size)
   q=np.ndarray((a['count'],size),dtype=fmt,buffer=data,offset=start,strides=(step,fmt.itemsize))
   assert np.isfinite(q).all(),(file.name,len(arrays))
   if a.get('normalized'):q=q/np.iinfo(fmt).max
   arrays.append(q)
 bones=g['skins'][0]['joints'] if g.get('skins')else []
 if bones:assert len(set(bones))==46 and len(set(g['nodes'][a]['name']for a in bones))==46
 tris=0;norms=0;worst=0;areas=1.;weight=0;peak=0;bad=0
 for m in g['meshes']:
    for p in m['primitives']:
       a=p['attributes'];pos=arrays[a['POSITION']];norm=arrays[a['NORMAL']]
       idx=arrays[p['indices']].reshape(-1,3)
       assert idx.min()>=0 and idx.max()<len(pos)
       lens=np.linalg.norm(norm,axis=1);norms+=len(norm);worst=max(worst,float(abs(lens-1).max()))
       pts=pos[idx].astype(float)
       area=np.linalg.norm(np.cross(pts[:,1]-pts[:,0],pts[:,2]-pts[:,0]),axis=1)*.5
       areas=min(float(area.min()),areas);tris+=len(idx);bad+=int((area<1e-16).sum())
       if 'JOINTS_0'in a:
         joints=arrays[a['JOINTS_0']];w=arrays[a['WEIGHTS_0']]
         assert joints.max()<len(bones) and joints.min()>=0 and w.min()>=0 and w.max()<=1
         assert 'JOINTS_1'not in a and 'WEIGHTS_1'not in a
         weight=max(weight,float(abs(w.sum(1)-1).max()));peak=max(peak,int((w>0).sum(1).max()))
 loops=0;err=0.;tracks=0
 for action in g.get('animations',[]):
    loop=action['name']in ['Window watch','Counter walk','Sitting']
    if loop:loops+=1
    for ch in action['channels']:
       samp=action['samplers'][ch['sampler']];ts=arrays[samp['input']].ravel();v=arrays[samp['output']]
       assert ts[0]>=0 and np.all(np.diff(ts)>0)
       assert v.shape[0]==ts.shape[0]
       if ch['target']['path']=='rotation':
          assert np.max(np.abs(np.linalg.norm(v,axis=1)-1))<2e-5
          delta=min(np.linalg.norm(v[0]-v[-1]),np.linalg.norm(v[0]+v[-1]))
       else:delta=np.linalg.norm(v[0]-v[-1])
       if loop:err=max(err,float(delta))
       tracks+=1
 return dict(triangles=tris,degenerates=bad,smallestAreaM2=areas,vertices=norms,normalDeviation=worst,worstWeight=weight,influences=peak,joints=len(bones),tracks=tracks,loops=loops,loopError=err)
def independent(f,raw=False):
 res=subprocess.run(['assimp','info',str(f),'-s']+(['-r'] if raw else []),check=True,capture_output=True,text=True)
 info={k:int(v) for k,v in re.findall(r'^(Meshes|Animations|Vertices|Faces):\s+(\d+)\s*$',res.stdout,re.M)}
 assert 'Faces'in info and 'Animations'in info and info['Meshes']>0
 return info
def run(root):
    data={}
    for f in sorted(list(root.rglob('*.glb'))+list(root.rglob('*.fbx'))):
       file=f.relative_to(root).as_posix();row=data[file]=dict(assimp=independent(f))
       iv=row['assimp']
       assert iv['Animations']==(1 if file.startswith('Scenes/')else 0 if file.startswith('Props/')else 12)
       if f.suffix=='.glb':
          q=row['glb']=gltf(f)
          if q['triangles']!=iv['Faces']:
             # The default viewer can share repeated croissants and library books. Check raw import too.
             row['assimpRaw']=independent(f,True)
             assert row['assimpRaw']['Faces']==q['triangles'],file
          if q['degenerates'] or q['worstWeight']>.0001 or q['normalDeviation']>.001 or q['loopError']>.00003:print('CHECK',file,q)
          if file.startswith('GLB/'):assert q['joints']==46 and q['loops']==3 and q['influences']<=4
       if len(data)%25==0:print('verified',len(data),flush=True)
    put(W/'check'/('independent-'+root.name+'.json'),data)
    print(root.name,len(data),flush=True)
if __name__=='__main__':
 for label in ('Free-Pip','Shop-Cats'):run(W/'unpacked'/label)
