"""Make separate static example copies. Preserve all node transformations, art and vertex streams.
Remove bit-identical triangles within one indexed primitive only when winding agrees.
Never apply changes to catalogue originals.
"""
from report import *
import hashlib,struct
OUT=Path(os.environ['OUT'])
folder=QA/'Candidates'/'Static'
def sha(b):return hashlib.sha256(b).hexdigest()
def by_id(row,save=False):
 b=(OUT/row['source']).read_bytes()
 assert sha(b)==row['sha256']
 index=struct.unpack_from('<I',b,12)[0];j=json.loads(b[20:20+index]);body=bytearray(b[28+index:])
 assert len(j['buffers'])==1 and not j.get('animations') and not j.get('skins'),row['source']
 def view(ix):
  a=j['accessors'][ix];v=j['bufferViews'][a['bufferView']]
  assert 'byteStride'not in v and not a.get('sparse')
  offset=v.get('byteOffset',0)+a.get('byteOffset',0)
  dt={5126:'<f4',5123:'<u2',5125:'<u4',5121:'u1'}[a['componentType']]
  n={'VEC3':3,'SCALAR':1}[a['type']]
  return np.frombuffer(body,dtype=dt,count=a['count']*n,offset=offset).reshape(-1,3).copy()
 stats=[];seen={}
 for m in j['meshes']:
  for p in m['primitives']:
   if p.get('mode',4)!=4 or 'indices' not in p:continue
   key=p['attributes']['POSITION'],p['indices']
   if key in seen:
    if seen[key]!=key[1]:p['indices']=seen[key]
    continue
   seen[key]=key[1]
   v=view(key[0]);f=view(key[1])
   assert np.isfinite(v).all()
   v[v==0]=0
   # Reuse position identities while leaving hard edges, UV seams and colours intact.
   _,ids=np.unique(v.view('V12').reshape(-1),return_inverse=True)
   labels=ids[f];pos=labels.argmin(1)
   k=np.take_along_axis(labels,(np.arange(3)[None,:]+pos[:,None])%3,axis=1)
   tags=k.copy().view(('V',24))[:,0]
   _,keep,freq=np.unique(tags,return_index=True,return_counts=True)
   if len(keep)==len(f):continue
   count=int((freq*(freq-1)).sum()//2)
   if 'Gallery' in m.get('name',''):
    # A square gallery contains freestanding six-face uprights. The end posts
    # may have a different face diagonal even when the eight corners agree.
    extra=np.flatnonzero(~np.isin(np.arange(len(tags)),keep))
    runs=np.split(extra,1+np.flatnonzero(np.diff(extra)>1))
    assert sorted(map(len,runs))==[8]*4
    skip=set()
    for run in runs:
     options=[k for k in range(int(run[0])-4,int(run[0])+1) if k>=0 and k+12<=len(f)and len(np.unique(labels[k:k+12]))==8]
     if len(options)!=1:
      raise RuntimeError((m['name'],run,options,labels[int(run[0])-4:int(run[0])+12]))
     start=options[0]
     # Each duplicate corner post has six quads and eight unique corners.
     # Side indices are identical, cap diagonals may run in the other direction.
     # Check the complete 12 triangle box before removing it.
     cube=set(map(int,np.unique(labels[start:start+12])))
     assert len(cube)==8
     related=np.flatnonzero(np.isin(labels,list(cube)).all(1))
     if len(related)!=24:
      raise RuntimeError((m['name'],start,len(related)))
     later=set(range(start,start+12))
     if not later.issubset(set(related)):raise RuntimeError('alignment differs')
     # Match the support plane and orientation of both triangles of every face.
     def limits(group):
      triangles=v[f[sorted(group)]].astype('f8')
      ns=np.cross(triangles[:,1]-triangles[:,0],triangles[:,2]-triangles[:,0])
      return sorted(tuple(q.round(7).tolist())for q in ns)
     other=set(related)-later
     if limits(other)!=limits(later):raise RuntimeError('normal or size differs')
     skip.update(later)
    keep=np.array(sorted(set(range(len(f)))-skip))
   stats.append([m.get('name',''),key[1],int(len(f)-len(keep)),count])
   keep=np.sort(keep)
   idx=f[keep]
   a=j['accessors'][key[1]];bv=j['bufferViews'][a['bufferView']]
   assert not a.get('byteOffset',0)
   assert sum(x.get('bufferView')==a['bufferView']for x in j['accessors'])==1
   start=bv.get('byteOffset',0)
   assert bv['byteLength']==f.nbytes
   # Reuse the original range and clear the now unused tail.
   body[start:start+f.nbytes]=idx.tobytes()+bytes(f.nbytes-idx.nbytes)
   bv.update(byteLength=idx.nbytes)
   a.update(count=idx.size,min=[int(idx.min())],max=[int(idx.max())])
 print(Path(row['source']).name,'before',int(row['tot'][0,0]),'local',sum(e[3] for e in stats),'removed',sum(e[2]for e in stats),len(stats),flush=True)
 if not stats or not save:return
 j['buffers'][0]['byteLength']=len(body)
 txt=json.dumps(j,ensure_ascii=True,separators=(',',':')).encode()
 txt+=b' '*(-len(txt)%4)
 packet=struct.pack('<4sIII4s',b'glTF',2,28+len(txt)+len(body),len(txt),b'JSON')+txt+struct.pack('<I4s',len(body),b'BIN\0')+body
 path=folder/Path(row['source']).name
 path.parent.mkdir(exist_ok=True,parents=True)
 path.write_bytes(packet)
 return dict(source=row['source'],candidate=path.relative_to(QA).as_posix(),replaced=stats,beforeSHA256=row['sha256'],afterSHA256=sha(packet))
def main():
 if 'survey'in sys.argv:
  by_id(next(r for r in data('assets')if r['source'].endswith('Beacon-Hill.glb')));return
 jobs=[by_id(r,'prepare' in sys.argv)for r in data('assets')if r['tot'][0,0] and '/Lighthouses/'not in r['source']and 'Boardwalk-Shop.glb'not in r['source']]
 if all(jobs):(folder/'Changes.json').write_text(json.dumps(jobs,indent=1)+'\n')
if __name__=='__main__':main()
