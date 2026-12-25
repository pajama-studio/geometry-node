"""Prepare the direct-sale and public sampler downloads using only their intended payloads."""
from cats import *
from collections import Counter
import pathlib,sys,hashlib,zipfile,io,zstandard,re,os,shutil,csv
from html.parser import HTMLParser
from urllib.parse import urlsplit
from PIL import Image
VER='1.0.0'
SUM='SHA256SUMS.txt'
names={'full':('Shop-Cats',K),'free':('Free-Pip',F)}
valid={'.html','.txt','.js','.svg','.css','.csv','.webp','.blend','.glb','.fbx'}
def sha(b):return hashlib.sha256(b).hexdigest()
def digest(f):
 with f.open('rb')as fd:return hashlib.file_digest(fd,'sha256').hexdigest()
def tree(root):
 return {f.relative_to(root).as_posix():f for f in sorted(root.rglob('*')) if f.is_file()}
def rawdata(f):
 b=f.read_bytes()
 if f.suffix=='.blend':
    b=zstandard.ZstdDecompressor().stream_reader(io.BytesIO(b),read_across_frames=True).read()
    assert b.startswith(b'BLENDER')
 return b
class Links(HTMLParser):
 def __init__(self):
    super().__init__();self.rel=[];self.ids=set();self.lang=''
 def handle_starttag(self,tag,attrs):
    data=dict(attrs)
    if tag=='html':self.lang=data.get('lang')
    if 'id'in data:
       assert data['id']not in self.ids,('Duplicate id',data['id']);self.ids.add(data['id'])
    for key in ['src','href']:
       if key in data:self.rel.append(data[key])
def check(root,full,online=False):
 links=json.loads((D/'links.json').read_text())
 files=tree(root);counts=Counter();refs=0;scans=0;images=0;catcheck={}
 for name,f in files.items():
    assert (f.suffix in valid or online and name=='Free-Pip-v1.0.0.zip') and f.stem!='.DS_Store' and not f.is_symlink() and f.stat().st_size>0,name
    assert not any(n.startswith('.') or n=='__MACOSX'for n in f.relative_to(root).parts)
    counts[f.suffix]+=1
    if f.suffix=='.zip':continue
    b=rawdata(f);scans+=1
    for sig in [b'/Users/',b'/private/var/',b'/opt/homebrew/',b'\\Users\\',b'/home/clay/',b'.codex/',b'geometry-node/',b'127.0.0.1:',b'localhost:',b'file:///',b'@gmail',b'@gmail.com',b'Documents/Codex/',b'drive.google.com/']:
       assert sig not in b,(name,sig)
    if f.suffix in ('.txt','.html','.js','.csv','.css','.svg'):
       src=b.decode('utf8')
       if not src.isascii():assert not re.search(r'[\u3400-\u9fff\uf900-\ufaff]',src),name
       assert 'bilingual' not in src.lower() and 'english / chinese'not in src.lower()
    if f.suffix=='.webp':
       with Image.open(f)as img:assert min(img.size)>32;img.verify();images+=1
    if f.suffix=='.html':
       parser=Links();parser.feed(src);assert parser.lang=='en'
       for link in parser.rel:
          uri=urlsplit(link);refs+=1
          if uri.scheme:assert (not full and link in (links['itch'],links['gum'])),link
          elif uri.path:
            assert not uri.path.startswith('/') and '..'not in pathlib.Path(uri.path).parts and (f.parent/uri.path).is_file(),(name,link)
            if uri.query:
             assert re.fullmatch('cat=[0-9]{3}',uri.query) and (root/'Studio'/'Cats'/(uri.query[-3:]+'.js')).is_file()
          elif uri.fragment:assert uri.fragment in parser.ids,(name,link)
    if f.suffix=='.glb':
       assert b.startswith(b'glTF');d=json.loads(b[20:20+int.from_bytes(b[12:16],'little')])
       assert all('uri'not in v for k in ['buffers','images']for v in d.get(k,[]))
       if name.startswith('GLB/'):assert len(d['animations'])==12 and len(d['skins'][0]['joints'])==46
       if name.startswith('Scenes/'):assert len(d['animations'])==1
    if f.suffix=='.fbx':assert b.startswith(b'Kaydara FBX') and b'\x89PNG' in b
    if name=='Studio/catalogue.js':
       catcheck=json.loads(src.split('=',1)[1].strip()[:-1]);assert len(catcheck['cats'])==(100 if full else 1)
       if not full:
          assert [q['label']for q in catcheck['cats']]==['001-Pip']
          assert catcheck['gum']==links['gum'] and catcheck['itch']==links['itch']
 n=100 if full else 1
 assert len([f for f in files if f.startswith('Studio/Cats/')])==n
 assert len([f for f in files if f.startswith('Studio/Actions/')])==n*12
 assert len([f for f in files if f.startswith('Studio/Faces/')])==(n if full else 0)
 for q in catcheck['cats']:
   ident=q['id']
   assert f'Studio/Cats/{ident}.js'in files
   if full:assert f'Studio/Faces/{ident}.webp'in files
   for j in range(12):assert f'Studio/Actions/{ident}/{j}.webp'in files
 if online:
   assert len(files)==22+int('Free-Pip-v1.0.0.zip'in files) or len(files)<31
   assert catcheck['mode']=='online'
   assert set(files)=={'Studio/'+f for f in ('Actions/001/'+str(j)+'.webp' for j in range(12))}|{'index.html','Free-Pip-v1.0.0.zip','ART-LICENCE.txt','SOFTWARE-LICENCE.txt','Studio/Cats/001.js','Studio/FONT-LICENCES.txt','Studio/Pajama.css','Studio/Pip.webp','Studio/catalogue.js','Studio/mark.svg','Studio/player.js','Studio/style.css'},sorted(files)
 else:
   assert catcheck['mode']==('full' if full else 'free')
   assert (counts['.blend'],counts['.glb'],counts['.fbx'])==((106,137,100)if full else (1,2,1))
   for name,nr in [('Forward-travel',n*50),('Characters',n),('Actions',12),('Props',32 if full else 1)]:
      rows=list(csv.DictReader((root/'Guide'/(name+'.csv')).open()))
      assert len(rows)==nr
      for row in rows:
         for k in ('Blender','FBX','GLB'):
            if k in row:assert row[k]in files;refs+=1
   if not full:
     assert {k for k in files if k.endswith(('.blend','.glb','.fbx'))}=={'Blender/001-Pip.blend','GLB/001-Pip.glb','FBX/001-Pip.fbx','Props/GLB/Tea-mug.glb'}
     for k in files:
       if k.endswith(('.blend','.glb','.fbx')):assert digest(root/k)==digest(K/k)
 return dict(files=len(files),counts=dict(counts),uncompressed=sum(f.stat().st_size for f in files.values()),relativeAndExternalReferences=refs,imagesDecoded=images,bytesInspectedInFiles=scans,english=True,privatePaths=0,actors=n)
def manifest(root):
 allfiles=tree(root)
 (root/SUM).write_text(''.join(digest(f)+'  '+name+'\n'for name,f in allfiles.items() if name!=SUM),encoding='utf-8')
def compare(root,info):
 expected={}
 for ln in (root/SUM).read_text().splitlines():
    hsh,key=ln.split('  ',1);assert key not in expected;expected[key]=hsh
 files=tree(root)
 assert set(files)==set(expected)|{SUM}
 for n,h in expected.items():assert digest(files[n])==h,n
 info.update(covered=len(expected),manifestSHA256=digest(root/SUM))
def pack(kind):
 label,root=names[kind];manifest(root)
 print('SCANNING',label,flush=True)
 record=check(root,kind=='full');print(record,flush=True)
 work=W/'unpacked';work.mkdir(parents=True,exist_ok=True)
 zipname=label+'-v'+VER+'.zip';tmp=W/('stage-'+zipname)
 # Normalize archive names, dates and Unix permissions. Only the branded folder is present.
 with zipfile.ZipFile(tmp,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=7) as z:
   for i,(key,f)in enumerate(tree(root).items()):
      desc=zipfile.ZipInfo(label+'/'+key,(2026,12,21,12,0,0));desc.external_attr=0o100644 << 16
      z.writestr(desc,f.read_bytes(),compress_type=zipfile.ZIP_DEFLATED,compresslevel=7)
      if i%200==0:print(label,i,'files',flush=True)
 print('EXTRACT',tmp.stat().st_size,flush=True)
 dest=work/label
 if dest.exists():dest.rename(W/'recover'/(label+'-'+str(os.stat(dest).st_mtime_ns)))
 with zipfile.ZipFile(tmp)as z:
   keys=z.namelist();assert len(keys)==len(set(n.casefold() for n in keys))==record['files']
   assert all(k.startswith(label+'/') and '..'not in k for k in keys);z.extractall(work)
 compare(dest,record)
 assert digest(root/SUM)==digest(dest/SUM)
 sealed=OUT/zipname
 if sealed.exists() and digest(tmp)!=digest(sealed):
   sealed.rename(W/'recover'/(label+'-draft-'+str(sealed.stat().st_mtime_ns)+'.zip'))
 os.replace(tmp,sealed)
 record.update(archive=zipname,bytes=sealed.stat().st_size,sha256=digest(sealed),crc=True,extracted=True)
 put(W/'check'/('download-'+kind+'.json'),record)
 print('SEALED',zipname,record['bytes'],record['sha256'],flush=True)
 if kind=='free':
    website=W/'pip-site'/'dist'
    shutil.copyfile(sealed,website/zipname)
    assert digest(website/zipname)==record['sha256']
    put(W/'check'/'sitefiles.json',check(website,False,True))
if __name__=='__main__':
 for k in sys.argv[1:]:pack(k)
