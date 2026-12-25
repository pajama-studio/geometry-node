"""Build one deterministic buyer archive. Extract and compare every byte with the staged tree."""
from pathlib import Path, PurePosixPath
from html.parser import HTMLParser
import os,sys,json,zipfile,hashlib,csv,tempfile,unicodedata,re,io,struct
import urllib.parse as url
import zstandard as zstd
W=Path(os.environ['W']);H=Path(os.environ['H']);K=H/'Grove';V=H/'Verification';D=V/'Tests'
name='Bellwater-Grove-v1.0.0.zip'
def hash_file(p):
 d=hashlib.sha256()
 with p.open('rb')as f:
  for block in iter(lambda:f.read(2**20),b''):d.update(block)
 return d.hexdigest()
def files(root):
 assert all(not v.is_symlink()for v in root.rglob('*'))
 return sorted(v for v in root.rglob('*')if v.is_file())
def index(base):
 return {v.relative_to(base).as_posix():hash_file(v) for v in files(base) if v.name!='Files.sha256'}
def text_index(i):return ''.join(h+'  '+f+'\n'for f,h in i.items())
def contents(f):
 if f.suffix=='.blend':
  with f.open('rb')as raw:
   header=raw.read(7);raw.seek(0)
   if header==b'BLENDER': yield raw.read()
   else:
    with zstd.ZstdDecompressor().stream_reader(raw,read_across_frames=True) as stream:
     last=b'';count=0
     for b in iter(lambda:stream.read(4*2**20),b''):
      yield last+b;count+=len(b)
      last=b[-128:]
    assert count>=f.stat().st_size
 elif f.suffix=='.glb':
  with f.open('rb') as raw:
   head=raw.read(20);magic,vers,size,j,jsonTag=struct.unpack('<4sIII4s',head)
   assert magic==b'glTF' and vers==2 and size==f.stat().st_size and jsonTag==b'JSON'
   txt=raw.read(j)
   data=json.loads(txt)
   assert not data.get('extensionsRequired')
   assert not any(x.get('uri')for name in ['buffers','images']for x in data.get(name,[]))
   yield txt
 else:yield f.read_bytes()
class Links(HTMLParser):
 def __init__(self):
  super().__init__();self.targets=[];self.ids=set();self.images=0
 def handle_starttag(self,t,attrs):
  d=dict(attrs)
  if 'id'in d:
   assert d['id'] not in self.ids;self.ids.add(d['id'])
  if t=='img':assert 'alt'in d;self.images+=1
  if t=='html':assert d.get('lang')=='en'
  self.targets.extend(v for k,v in attrs if k in ('href','src')and v)
def check(base):
 tree=files(base);paths=set(p.relative_to(base).as_posix()for p in tree)
 assert 'Files.sha256'in paths
 assert len(set(s.lower()for s in paths))==len(paths)
 kinds={k:sum(v.endswith(k)for v in paths)for k in ['.glb','.blend','.html','.txt','.webp','.js','.csv','.css','.svg','.sha256']}
 assert len(tree)==sum(kinds.values()) and (kinds['.glb'],kinds['.blend'],kinds['.html'])==(301,1,2),kinds
 raw=['%03d'%n for n in range(1,101)]
 assert {p.stem for p in (base/'Guide'/'Trees').glob('*.js')}==set(raw)
 assert {p.stem for p in (base/'Guide'/'Portraits').glob('*.webp')}==set(raw)
 bad=[b'/Users/',b'/home/',b'/private/var/',b'file:///',b'\\Users\\',b'@gmail',b'google.com/drive/',b'drive.google.com',b'.codex/worktrees',b'PIN_CODE',b'BEGIN PRIVATE KEY']
 docs={};total=0
 for p in tree:
  rel=p.relative_to(base).as_posix();total+=p.stat().st_size
  assert rel.isascii()and not any(x.startswith('.') for x in rel.split('/'))
  assert not re.search(r'(^|/)(Seller|Verification|Listing|build|src|Source|Integration|Tests)(/|$)',rel)
  for b in contents(p):
   for needle in bad:
    # Absolute paths in shader source and file metadata must not be shipped.
    if needle in b:raise ValueError((rel,needle))
   if p.suffix in {'.blend','.webp'}:continue
   text=b.decode('utf-8')
   assert not re.search('[\u3400-\u9fff\uf900-\ufaff]|中文|bilingual|FAMILY_LINKS|MID_COUNT|FAR_COUNT',text,re.I),rel
   if p.suffix=='.html':
    doc=Links();doc.feed(text);doc.close();docs[rel]=doc
   if p.suffix=='.css':
    for t in re.findall(r'url\((.*?)\)',text):assert t.lstrip(' "\'').startswith('data:'),t[:40]
 found=[]
 for r,o in docs.items():
  for q in o.targets:
   href=url.urlsplit(q);assert not any([href.scheme,href.netloc,href.query])
   target=((base/r).parent/url.unquote(href.path)).resolve() if href.path else (base/r).resolve()
   f=target.relative_to(base.resolve()).as_posix()
   assert f in paths,(q,r)
   if href.fragment:
    assert f in docs and (href.fragment in docs[f].ids or (f=='START.html' and href.fragment in raw)),(f,q)
   found.append([r,q,f])
 assert docs['Guide/Guide.html'].images>=9
 data=list(csv.DictReader((base/'Tree-list.csv').open()))
 assert [r['ID']for r in data]==raw
 counts=[]
 for r in data:
  cost=[]
  for lev in ['Near','Mid','Far']:
   glb=r[lev+'_file'];assert glb in paths
   model=json.loads(next(contents(base/glb)))
   primitive=model['meshes'][0]['primitives'][0]
   action=model['accessors'][primitive['indices']]['count'];assert action==3*int(r[lev+'_triangles'])
   cost.append(action//3)
  assert cost[0]>cost[1]>cost[2]>0,(r['ID'],cost)
  counts.append(cost)
 expected=index(base)
 assert text_index(expected)==(base/'Files.sha256').read_text()
 return {'counts':kinds,'allFiles':len(tree),'hashed':len(expected),'uncompressed':total,'language':'en','externalReferences':0,'pathsScanned':len(tree),'illustrations':docs['Guide/Guide.html'].images,'links':found,'trianglesPerTier':list(map(sum,zip(*counts)))}
def pack():
 D.mkdir(exist_ok=True,parents=True)
 (K/'Files.sha256').write_text(text_index(index(K)))
 m=check(K);print('Checked',m['allFiles'],'files,',len(m['links']),'links',flush=True)
 path=H/name;temp=W/(name+'.building')
 with zipfile.ZipFile(temp,'w',allowZip64=True,compresslevel=6)as z:
  for p in files(K):
   f=p.relative_to(K.parent).as_posix()
   q=zipfile.ZipInfo(f,(2026,12,21,12,0,0));q.create_system=3;q.external_attr=0o100644<<16
   z.writestr(q,p.read_bytes(),compress_type=zipfile.ZIP_STORED if p.suffix in ['.webp','.blend']else zipfile.ZIP_DEFLATED,compresslevel=6)
 temp.replace(path)
 print(name,path.stat().st_size,hash_file(path),flush=True)
def verify():
 D.mkdir(exist_ok=True,parents=True)
 path=H/name;root=W/'unpacked';ext=root/'Grove';root.mkdir(exist_ok=True)
 with zipfile.ZipFile(path)as z:
  assert len(z.namelist())==len(set(z.namelist()))
  assert all(PurePosixPath(n).parts[0]=='Grove'and'..' not in PurePosixPath(n).parts and'\\' not in n for n in z.namelist())
  assert sorted(z.namelist())==sorted(p.relative_to(K.parent).as_posix()for p in files(K))
  z.extractall(root)
 report=check(ext)
 assert (K/'Files.sha256').read_bytes()==(ext/'Files.sha256').read_bytes()
 assert text_index(index(K))==(K/'Files.sha256').read_text()
 report.update({'name':name,'archiveBytes':path.stat().st_size,'sha256':hash_file(path),'identicalFiles':True,'crcRead':True})
 (D/'Package.json').write_text(json.dumps(report,indent=2)+'\n')
 (V/'Release.sha256').write_text(report['sha256']+'  '+name+'\n')
 print('Extracted and verified',report['allFiles'],'members',report['sha256'],flush=True)
if __name__=='__main__':
 if 'check'in sys.argv:check(K)
 elif 'verify'in sys.argv:verify()
 elif 'privacy'in sys.argv:
  (K/'Files.sha256').write_text(text_index(index(K)));check(K)
 else:pack();verify()
