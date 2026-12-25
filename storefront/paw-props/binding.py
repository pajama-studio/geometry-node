"""Stage the portable archive with a strict file allowlist and check an independent unpack."""
from delivery import *
from collections import Counter
import tempfile,stat,struct,zstandard
WIP=W/'sealed'
CONTENT=('GLB','Lite','Blender','Rig','Preview','Sheets','index.json')+EXTRA
OUTLINE=dict(GLB=100,Lite=100,Blender=100,Rig=100,Preview=100,Reverse=100,Guide=106,Generator=29,Library=2,Sheets=10)
def auditfile(p,body):
 if p.suffix=='.blend':
  body=zstandard.ZstdDecompressor().stream_reader(io.BytesIO(body),read_across_frames=True).read()
  assert body[:7]==b'BLENDER'
 if p.suffix=='.glb':
  assert body[:4]==b'glTF'
  body=body[20:20+struct.unpack_from('<I',body,12)[0]]
 for forbidden in (b'/Users/',b'/private/var/',b'.codex',b'/Applications/',b'/tmp/',b'@gmail.com',b'file:///',b'Paw-Island-Anatomy',b'/Volumes/',b'/var/folders/',b'Paw-Island-2535fe5',b'lighthouse-town',b'pajama-server'):
  assert forbidden.lower()not in body.lower(),(p,forbidden)
 if p.suffix not in ['.jpg','.blend']:
  txt=body.decode('utf-8')
  assert not re.search('[\u3400-\u9fff]',txt),p
  if p.suffix in ['.json','.glb']:json.loads(txt)
  if p.suffix=='.py':compile(txt,p.as_posix(),'exec')
 else:
  if p.suffix=='.jpg':
   assert body.startswith(b'\xff\xd8')and body.endswith(b'\xff\xd9')
   assert b'Exif\0'not in body
def package():
 assert DATA.name=='Paw-Island'
 for photo in (W/'paper').glob('Sheet-*.jpg'):copy(photo,DATA/'Sheets'/photo.name)
 chosen=list(files(DATA,CONTENT))
 counts=Counter(rel.parts[0] for rel in chosen)
 assert {n:counts[n]for n in OUTLINE}==OUTLINE and len(chosen)==753,counts
 assert not any((set(rel.parts)&{'Rebuilt','Verification','__pycache__'}) for rel in chosen)
 content={}
 for rel in chosen:
  body=(DATA/rel).read_bytes();auditfile(rel,body)
  content[rel.as_posix()]=hashlib.sha256(body).hexdigest()
  if str(rel)!='index.json':
   assert digest(ROOT/rel)==content[rel.as_posix()],str(rel)
 stamps=''.join(h+'  '+name+'\n'for name,h in content.items())
 writefile(DATA/'SHA256SUMS.txt',stamps)
 chosen.append(Path('SHA256SUMS.txt'))
 WIP.mkdir(parents=True,exist_ok=True)
 stamp=datetime.datetime.now().date()
 target=WIP/PACK
 interim=target.with_suffix('.part')
 with zipfile.ZipFile(interim,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=7)as z:
  for rel in chosen:
   arc=(Path(DATA.name)/rel).as_posix()
   item=zipfile.ZipInfo(arc,(stamp.year,stamp.month,stamp.day,0,0,0))
   item.create_system=3;item.external_attr=(stat.S_IFREG|0o644)<<16
   z.writestr(item,(DATA/rel).read_bytes(),compress_type=zipfile.ZIP_DEFLATED,compresslevel=7)
 interim.replace(target)
 print('SEALED',len(chosen),target.stat().st_size,digest(target),flush=True)
 review=Path(tempfile.mkdtemp(prefix='Open-',dir=WIP))
 with zipfile.ZipFile(target)as z:
  archive=z.namelist()
  assert z.testzip()is None
  assert len(archive)==len(set(s.lower()for s in archive))==len(chosen)
  assert [str(Path(DATA.name)/r)for r in chosen]==archive
  assert all(not Path(n).is_absolute()and '\\'not in n and '..'not in Path(n).parts and n.split('/')[0]==DATA.name for n in archive)
  z.extractall(review)
 folder=review/DATA.name
 manifest=(folder/'SHA256SUMS.txt').read_text()
 assert manifest==stamps
 for record in manifest.splitlines():
  h,n=record.split('  ',1);assert h==content[n]==digest(folder/n)
 assert digest(folder/'SHA256SUMS.txt')==digest(DATA/'SHA256SUMS.txt')
 expanded=sum((folder/f).stat().st_size for f in chosen)
 writefile(WIP/'local-unpack.txt',str(folder)+'\n')
 writefile(WIP/'Archive.json',json.dumps(dict(name=PACK,sha256=digest(target),bytes=target.stat().st_size,expandedBytes=expanded,files=len(chosen),inventory=counts,hashes=len(content),checksum='SHA256SUMS.txt',root=DATA.name,crc='pass',scope='The handoff index is bilingual. The portable archive uses an English index. Other included files match the handoff assets.'),indent=2)+'\n')
 print('DECODED',len(chosen),expanded,'bytes verified',flush=True)
if __name__=='__main__':package()
