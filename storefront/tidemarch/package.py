"""Build and independently extract a single buyer release. No handoff or store files belong here."""
from form import *
import csv,re,shutil,zipfile,subprocess,struct
from html.parser import HTMLParser
from urllib.parse import unquote,urlparse
from collections import Counter
filename='Tidemarch-v1.0.0.zip'
REOPEN=W/'unpacked'/'Tidemarch'
class Links(HTMLParser):
 def __init__(self):
  super().__init__();self.ids=set();self.refs=[]
 def handle_starttag(self,tag,attrs):
  d=dict(attrs)
  if 'id' in d:assert d['id'] not in self.ids;self.ids.add(d['id'])
  self.refs.extend(v for k,v in attrs if k in ['href','src'])
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def inspect(root):
 html=(root/'START.html').read_text()
 tags=Links();tags.feed(html)
 paths=sorted(p for p in root.rglob('*') if p.is_file() and p.name!='.DS_Store')
 assert len(list(root.rglob('*.glb')))==108
 assert len(list(root.rglob('*.blend')))==6
 assert html.count('data-load=')==3 and 'Field guide</p>' not in html
 assert len(list((root/'Guide/Parts').glob('*.webp')))==100
 observed=[]
 for a in tags.refs:
  if a.startswith('#'):assert a[1:] in tags.ids,a
  else:
   assert not urlparse(a).scheme and '..' not in a,a
   assert (root/unquote(a)).is_file(),a
   observed.append(a)
 ids=json.loads((root/'Parts.json').read_text())
 sheet=list(csv.DictReader((root/'Parts.csv').open()))
 assert len(ids)==len(sheet)==100
 assert len({i['title'] for i in ids})==100
 assert len({sha(root/o['path']) for o in ids})==100
 assert sorted(Counter(q['group'] for q in ids).values())==[10]*10
 for i,(p,q) in enumerate(zip(ids,sheet),1):
  f=root/p['path'];assert f.is_file() and f.stat().st_size==p['bytes']
  assert p['id']==int(q['ID'])==i and q['File']==p['path'] and p['title']==q['Part']
  assert (root/'Guide/Parts'/('%03d.webp'%i)).is_file()
 shared=json.loads((root/'Placement.json').read_text())
 used=set()
 for n in ['Tidemarch','Low-Water-Wharf','Walker']:
  have=set()
  for obj in shared[n]['nodes']:
   assert obj['name'] not in have and (not obj['parent'] or obj['parent'] in have)
   have.add(obj['name'])
   if obj['part']:used.add(obj['part'])
 assert used==set(range(1,101))
 assert len(shared['examples'])==3
 count=Counter();scanned=0;compressed=0
 for p in paths:
  assert not p.is_symlink()
  rel=p.relative_to(root).as_posix();assert rel.isascii() and not any(part[0]=='.' for part in p.relative_to(root).parts)
  assert not re.search(r'(?:Seller|Listing|Verification|Integration|\.py$|\.psd|\.zip|[.]blend\d|\.log|\.md$|\.map$)',rel,flags=re.I),rel
  ext=p.suffix;count[ext]+=1
  raw=p.read_bytes();assert raw
  if ext=='.blend':
   raw=subprocess.check_output(['zstd','-d','-c','-q',str(p)])
   assert raw.startswith(b'BLENDER')
   compressed+=len(raw)
  if ext=='.glb':
   assert raw[:4]==b'glTF' and struct.unpack_from('<I',raw,8)[0]==len(raw)
   doc=json.loads(raw[20:20+struct.unpack_from('<I',raw,12)[0]])
   assert all('uri' not in q for q in doc['buffers']+doc.get('images',[]))
   raw=json.dumps(doc,ensure_ascii=False).encode()
  if ext=='.webp':assert raw[:4]==b'RIFF' and raw[8:12]==b'WEBP'
  # Include inactive binary UI buffers, asset properties and all text files.
  low=raw.lower()
  for term in [b'/users/',b'\\users\\',b'/private/var/',b'/private/tmp/',b'/tmp/',b'.codex/',b'radiantclay',b'@gmail.',b'google.com/drive/',b'drive.google.com',b'file:///',b'lighthouse-town',b'mini-world',b'localhost:']:
   assert term not in low,(rel,term)
  if ext not in ['.webp','.blend']:
   text=raw.decode('utf-8')
   assert not re.search(r'[\u3400-\u9fff]|\b(?:bilingual|Chinese|Mandarin|中文)\b',text,re.I),rel
   scanned+=1
 assert not (root/'Guide'/'worktable.js.map').exists()
 return dict(files=len(paths),extensions=dict(count),links=len(tags.refs),localFilesLinked=len(set(observed)),uniqueParts=len(ids),groups=10,usedWithWharf=len(used),bytesInflatedBlends=compressed,pathsAndEnglishChecked=scanned,externalModelURIs=0)
def build():
 manifest=K/'Files.sha256'
 files=sorted(u for u in K.rglob('*') if u.is_file() and u.name not in ['Files.sha256','.DS_Store'])
 manifest.write_text(''.join(sha(u)+'  '+u.relative_to(K).as_posix()+'\n' for u in files))
 check=inspect(K);print('Source inspection:',check)
 pending=W/'bundle.partial'
 with zipfile.ZipFile(pending,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
  for p in sorted(files+[manifest]):
   name='Tidemarch/'+p.relative_to(K).as_posix()
   i=zipfile.ZipInfo(name,(2026,12,21,17,0,0));i.external_attr=0o100644<<16;i.compress_type=zipfile.ZIP_DEFLATED
   z.writestr(i,p.read_bytes(),compresslevel=9)
 if REOPEN.exists():
  assert REOPEN.parent==W/'unpacked' and REOPEN.name=='Tidemarch'
  shutil.rmtree(REOPEN)
 with zipfile.ZipFile(pending) as z:
  assert z.testzip() is None
  assert len(z.namelist())==len(set(z.namelist()))==len(files)+1
  z.extractall(REOPEN.parent)
 assert inspect(REOPEN)==check
 for line in (REOPEN/'Files.sha256').read_text().splitlines():
  h,n=line.split('  ',1);assert sha(REOPEN/n)==h==sha(K/n)
 assert pending.stat().st_size<100*1024**2
 release=H/filename;shutil.copyfile(pending,release)
 assert sha(release)==sha(pending)
 result={**check,'name':filename,'bytes':release.stat().st_size,'sha256':sha(release),'crc':'passed','membersWithSHA256':len(files)}
 (W/'archive-report.json').write_text(json.dumps(result,indent=1)+'\n')
 print('Archive:',result)
if __name__=='__main__':build()
