"""Direct-download build, independent extraction and buyer-asset verification."""
from manual import *
import shutil,base64,gzip,zipfile,io,zstandard as zstd
from html.parser import HTMLParser
from urllib.parse import unquote
import numpy as np
from collections import Counter
extraction=Path('build/check')
pat=re.compile(r'[\u2e80-\u9fff]|bilingual|Chinese version|中文',re.I)
privacy=re.compile(rb'/Users/|/home/|\.codex/|file:///Users|pixclay@|@gmail\.com|localhost:|localdomain|C:\\Users\\|/var/folders/')
class Links(HTMLParser):
 def __init__(self):super().__init__();self.targets=[];self.ids=set()
 def handle_starttag(self,tag,attrs):
  for k,v in attrs:
   if k in ('href','src'):self.targets.append(v)
   if k=='id':
    assert v not in self.ids;self.ids.add(v)
def hyperlinks(job):
 files={p.relative_to(job).as_posix():p for p in job.rglob('*')if p.is_file()}
 pages={}
 for name,f in files.items():
  if f.suffix=='.html':
   l=Links();l.feed(read(f));pages[name]=l
 count=0
 for k,page in pages.items():
  for v in page.targets:
   name,_,idval=unquote(v).partition('#')
   if not name:name=k
   assert name in files,(name,v)
   if idval:assert name in pages and idval in pages[name].ids
   count+=1
 return count
def private_text(name,b):
 assert not privacy.search(b),(name,privacy.search(b))
def inspect_text(f):
 b=f.read_bytes()
 if f.suffix=='.blend':
  if b[:4]==b'\x28\xb5\x2f\xfd':
   with zstd.ZstdDecompressor().stream_reader(io.BytesIO(b),read_across_frames=True)as de:
    b=de.read()
  assert b[:7]==b'BLENDER',b[:8]
  private_text(f.name,b)
  return
 if f.suffix=='.glb':
  s=json.dumps(doc(f),ensure_ascii=False)
 elif f.suffix in ['.js','.html','.csv','.css','.txt','.json','.md','.py']:
  s=b.decode('utf-8')
 else:return
 private_text(f.name,s.encode())
 hit=pat.search(s)
 assert not hit,(f.name,hit,s[max(hit.start()-18,0):hit.start()+18]if hit else '')
def access(d,bin,index):
 a=d['accessors'][index];v=d['bufferViews'][a['bufferView']];w={'VEC3':3,'SCALAR':1,'VEC4':4}[a['type']]
 assert a['componentType']==5126 and not v.get('byteStride')
 pos=v.get('byteOffset',0)+a.get('byteOffset',0)
 z=np.frombuffer(bin,dtype='<f4',count=a['count']*w,offset=pos).reshape(-1,w)
 assert np.isfinite(z).all()
 return z
def checked(f,ref=None):
 blob=f.read_bytes()
 magic,ver,length,k,j=struct.unpack_from('<5I',blob,0)
 assert (magic,ver,length,j)==(0x46546c67,2,len(blob),0x4e4f534a)
 d=json.loads(blob[20:20+k]);bin=blob[28+k:];assert 0<=len(bin)-d['buffers'][0]['byteLength']<=3
 assert len(d['buffers'])==1 and not d['buffers'][0].get('uri') and not any('uri'in i for i in d.get('images',[]))
 roots=d['scenes'][d['scene']]['nodes']
 if len(roots)>1:
  assert len(roots)==1+len(d.get('skins',[])) and 'children' in d['nodes'][roots[0]]
  for j,root in enumerate(roots[1:]):
   sn=d['nodes'][root];assert sn['skin']==j and 'mesh'in sn and not any(t in sn for t in ('matrix','scale','rotation','translation'))
 else:assert len(roots)==1
 if d.get('skins'):
  for sk in d['skins']:
   assert len(sk['joints'])>5 and sk['skeleton']in sk['joints'] and len(sk['joints'])==d['accessors'][sk['inverseBindMatrices']]['count']
  for o in d['nodes']:
   if 'skin'in o:
    assert all('JOINTS_0' in p['attributes'] and 'WEIGHTS_0'in p['attributes']for p in d['meshes'][o['mesh']]['primitives'])
 assert len(d.get('animations',[]))>=1,(f,'missing animation')
 if ref:
  assert len(d['nodes'])==ref['nodes']and sha(f)==ref['sha256'] and count_tri(d)==ref['triangles']
 targets=set();closure=0.;nt=0;duration=0.;channel=0
 for a in d['animations']:
  active=0
  for track in a['channels']:
   sample=a['samplers'][track['sampler']];key=track['target']['path'];node=track['target']['node']
   keys=access(d,bin,sample['input'])[:,0];v=access(d,bin,sample['output'])
   assert len(v)==len(keys)and keys[0]==0 and (np.diff(keys)>0).all()and node not in roots,(f,key)
   x=np.linalg.norm(v-v[0],axis=1)
   if key=='rotation':
    assert np.max(np.abs(1-np.linalg.norm(v,axis=1)))<.0001
    x=np.minimum(x,np.linalg.norm(v+v[0],axis=1))
   elif key=='scale':assert (v>0).all()
   if x.max()>1e-6:active+=1;targets.add(node)
   closure=max(closure,float(x[-1]));duration=max(duration,float(keys[-1]));nt+=len(keys);channel+=1
  assert active>0,(f,'still clip')
 assert closure<.0001,(f,closure)
 if ref:assert abs(duration-ref['seconds'])<.00001
 return dict(path=str(f.name),maxEndGap=closure,keys=nt,channels=channel,seconds=duration,animatedNodes=len(targets),triangles=count_tri(d))
def build(n):
 out,job=paths(n);files=sorted(p for p in job.rglob('*')if p.is_file()and not any(x.startswith('.')for x in p.relative_to(job).parts))
 zipfile1=out/(job.name+'-v1.0.0.zip');q=out/'Verification'
 assert files
 for f in files:
  assert f.suffix in {'.html','.txt','.css','.js','.glb','.blend','.jpg','.json','.csv','.png','.webp','.woff2'},f.name
  inspect_text(f)
 print('Checked language and privacy',len(files),flush=True)
 with zipfile.ZipFile(zipfile1,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6)as z:
  for f in files:
   z.write(f,f.relative_to(out).as_posix(),compress_type=zipfile.ZIP_STORED if f.suffix in ['.blend','.jpg','.png']else zipfile.ZIP_DEFLATED)
 print('ZIP',zipfile1.name,zipfile1.stat().st_size,flush=True)
 dst=extraction/job.name
 if dst.exists():shutil.rmtree(dst)
 with zipfile.ZipFile(zipfile1,'r')as z:
  assert len(z.namelist())==len(set(z.namelist()))==len(files)
  z.extractall(extraction)
 v=inspect(n,zipfile1,dst,files,q)
 print(v['sha256'],v['glbs'],v['files'],v['links'])
def inspect(n,z,dst,files,q):
 src=q.parent
 m=load(q/'Index.json');native=load(q/'Native.json')
 h=hyperlinks(dst);sizes={}
 for f in files:
  p=f.relative_to(src)
  assert sha(f)==sha(extraction/p)
  sizes[str(p)]=dict(bytes=f.stat().st_size,sha256=sha(f))
 assert native['sha256']==sha(dst/native['file'])
 assert len(m['items'])==len(native['assets'])
 assert [r['id']for r in m['items']]==list(range(1,len(m['items'])+1))
 assert len(set(r['title']for r in m['items']))==len(m['items'])
 obj=[];geo=Counter();geomap={};missing=[]
 for r in m['items']:
  i=r['id'];assert native['assets'][i-1]['sourceSHA']==r['files']['0']['sha256']
  assert len(r['files'])==m['levels']
  for l,b in r['files'].items():
   f=dst/b['path'];data=read(dst/f'Tool/Data/{i:03}-{l}.js')
   assert gzip.decompress(base64.b64decode(data.split('="',1)[1].split('"')[0],validate=True))==f.read_bytes()
   a=checked(f,b);a['path']=b['path'];obj.append(a)
   g=q/f'Geometry/{i:03}--{l}.json'
   if not g.exists():missing.append(g.name);continue
   rec=load(g)
   assert rec['sha256']==b['sha256'],(i,l)
   for t in rec['samples']:
    geo['poses']+=1
    for label in ['zeroArea','openOrReversed','selfContacts','separate']:
     if t[label]:
      geo[label]+=1
      geomap.setdefault(str(i)+'-'+l,{})[label]=t[label]
 assert not missing,missing[:15]
 assert not(geo['zeroArea']or geo['openOrReversed']or geo['selfContacts']),geomap
 assert len({sizes[dst.name+'/'+r['path']]['sha256']for r in obj})==len(obj)
 still=load(q/'State-Models.json')if n==9 else []
 if n==9:
  assert len(still)==300 and len(set(r['sha256']for r in still))==300
  for r in still:
   f=dst/r['path'];d=doc(f)
   assert len(d['nodes'])==r['nodes']and sha(f)==r['sha256']and count_tri(d)==r['triangles']
   assert not d.get('animations') and d['nodes'][0]['extras']['repairPose']==r['label']
   assert not (r['errors']or r['warnings'])
  rest=load(q/'Resting.json')
  assert len(rest)==600 and not any(r['review'] for r in rest)
 assert len(list(dst.rglob('*.glb')))==len(obj)+len(load(q/'Examples.json'))+len(still)
 for rec in load(q/'Examples.json'):
  f=dst/rec['file'];assert sha(f)==rec['sha256']
  a=checked(f);a['path']=rec['file'];obj.append(a)
 v=dict(name=z.name,sha256=sha(z),bytes=z.stat().st_size,files=len(files),items=len(m['items']),glbs=len(obj)+len(still),stills=len(still),animated=len(obj),examples=len(load(q/'Examples.json')),embedded=len(m['items'])*m['levels'],links=h,originalMatches=True,privacy=True,english=True,geometry=dict(geo),maxEndGap=max(x['maxEndGap']for x in obj),detailStats=price_cost(m))
 dump(q/'QA.json',v);dump(q/'Delivery.json',sizes);dump(q/'Animation.json',obj);dump(q/'Separations.json',geomap)
 return v
if __name__=='__main__':build(int(sys.argv[1]))

