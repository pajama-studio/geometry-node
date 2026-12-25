"""Build a single clean buyer download and extract a totally independent verification copy."""
from craft import *
import hashlib,zipfile,re,os,csv,shutil,io,urllib.parse
from html.parser import HTMLParser
from PIL import Image
import zstandard as zstd
output=OUT/'Beacon-Atlas-v1.0.0.zip'
review=W/'verify'
def sha(file):
 p=hashlib.sha256()
 with file.open('rb') as f:
  for t in iter(lambda:f.read(1<<20),b''):p.update(t)
 return p.hexdigest()
def unpacked(data,p):
 if p.suffix=='.blend':
  with zstd.ZstdDecompressor().stream_reader(io.BytesIO(data),read_across_frames=True) as f:data=f.read()
  assert data.startswith(b'BLENDER')
 return data
def clean(data,p):
 denied=[b'/Users/',b'/private/var/',b'/Volumes/',b'/tmp/',b'/home/',b'/var/folders/',b'.codex/',b'gmail.com',b'file:///',b'authorization:',b'Bearer ',b'api_key=',b'BLENDER_USER_CONFIG',b'utm_source=',b'api_token=',b'Verification/']
 if p.suffix=='.js' and p.name=='geometry.js':denied=[k for k in denied if len(k)>10]
 contents=unpacked(data,p)
 forbidden=[v.decode() for v in denied if v.lower() in contents.lower()]
 assert not forbidden,(str(p),forbidden)
 if p.suffix in ('.txt','.js','.html','.css','.csv') and p.name!='geometry.js':
  text=contents.decode('utf-8')
  assert not re.search(r'[\u3400-\u9fff\u3040-\u30ff]|lang="zh|bilingual|language toggle|switch language',text,re.I),p
 if p.suffix=='.jpg':
  with Image.open(io.BytesIO(data)) as im:
   assert not im.getexif()
   im.verify()
class Links(HTMLParser):
 def __init__(self):
  super().__init__();self.refs=[];self.ids=set();self.external=0;self.imgs=0
 def handle_starttag(self,tag,attrs):
  r=dict(attrs)
  if tag=='html':assert r['lang']=='en'
  if 'id'in r:
   assert r['id']not in self.ids
   self.ids.add(r['id'])
  if tag=='img':
   assert r['alt'] and r['src'] and int(r['width'])>0 and int(r['height'])>0
   self.imgs+=1
  for k in ('href','src'):
   v=r.get(k,'')
   if not v:continue
   q=urllib.parse.urlsplit(v)
   if q.scheme:
    assert q.scheme=='https' and q.netloc=='commons.wikimedia.org' and tag=='a'
    self.external+=1
   else:self.refs.append((q.path,q.fragment))
def inspect(root):
 paths=sorted(str(p.relative_to(root)) for p in root.rglob('*') if p.is_file() and not p.name.startswith('.'))
 listed=(root/'Files.txt').read_text().split('\n\n',1)[1].strip().splitlines()
 assert paths==sorted(listed),set(paths).symmetric_difference(listed)
 assert len(paths)==len(set(q.lower() for q in paths))
 assert len([x for x in paths if x.endswith('.blend')])==3
 assert len([x for x in paths if x.endswith('.glb')])==151
 assert len([x for x in paths if x.startswith('Guide/Cards/')])==150
 out={};docs={};allowed={'.html','.txt','.js','.csv','.css','.glb','.blend','.jpg'}
 for rel in paths:
  p=root/rel
  assert all(not part.startswith('.') for part in p.relative_to(root).parts)
  assert not p.is_symlink() and p.suffix in allowed and p.stat().st_size>0,p
  clean(p.read_bytes(),p);out[rel]=dict(bytes=p.stat().st_size,sha256=sha(p))
  if p.suffix=='.html':
   a=Links();a.feed(p.read_text());docs[rel]=a
 assert docs['Guide/Gallery.html'].external==100
 total=0
 for rel,t in docs.items():
  for u,fragment in t.refs:
   dest=((root/rel).parent/u if u else root/rel).resolve()
   key=str(dest.relative_to(root.resolve()));assert key in out,(rel,u)
   if fragment and key in docs:
    assert fragment in docs[key].ids or key=='START.html' and re.fullmatch(r'(solo|town)/(H\d\d|\d{3})|map',fragment),fragment
   total+=1
 for m in json.loads((W/'atlas-index.json').read_text())['catalog']:
  assert out[m['file']]['bytes']==m['size']
  assert 'Guide/Cards/'+m['code']+'.jpg' in out
 assert len(list(csv.DictReader((root/'Models.csv').open())))==150
 assert len(list(csv.DictReader((root/'Placements.csv').open())))==100
 for f in json.loads((W/'atlas-index.json').read_text())['catalog']:
  if f['id']<=100:assert f['photo'].startswith('https://commons.wikimedia.org/wiki/File:')
 return dict(paths=out,local_references=total,html=len(docs),photo_links=docs['Guide/Gallery.html'].external)
def build():
 details=inspect(K);print('Verified',len(details['paths']),'files with',details['local_references'],'local paths.',flush=True)
 (W/'buyer.lst').write_text('\n'.join(details['paths']))
 target=output.with_suffix('.zip.part')
 with zipfile.ZipFile(target,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=7,allowZip64=True) as arc:
  for nm in sorted(details['paths']):
   p=K/nm
   info=zipfile.ZipInfo(K.name+'/'+nm,(2026,12,21,0,0,0));info.external_attr=0o100644<<16;info.create_system=3
   keep=p.suffix in ('.blend','.jpg')
   arc.writestr(info,p.read_bytes(),compress_type=zipfile.ZIP_STORED if keep else zipfile.ZIP_DEFLATED,compresslevel=None if keep else 7)
 if review.exists():
  assert review.parent==W and review.name=='verify'
  shutil.rmtree(review)
 review.mkdir()
 with zipfile.ZipFile(target) as arc:
  assert arc.testzip() is None
  assert all(not p.startswith('/') and '..' not in Path(p).parts and '\\' not in p for p in arc.namelist())
  arc.extractall(review)
 actual=inspect(review/K.name);assert actual==details
 target.replace(output)
 record=dict(zip=output.name,bytes=output.stat().st_size,sha256=sha(output),files=len(details['paths']),uncompressed=sum(v['bytes'] for v in details['paths'].values()),local_links=details['local_references'],photo_links=details['photo_links'],pages=details['html'],native_files=3,standalone_glbs=150,city_glb=1,loose_equals_extracted=True,crc_errors=0)
 print(record,flush=True)
 (R/'Archive.json').write_text(json.dumps(record,indent=2)+'\n')
 (R/'Manifest.json').write_text(json.dumps(details,indent=2)+'\n')
 (R/'SHA256SUMS.txt').write_text(record['sha256']+'  '+output.name+'\n')
if __name__=='__main__':
 if 'pre' in sys.argv:
  a=inspect(K);print(len(a['paths']),a['local_references'])
 else:build()
