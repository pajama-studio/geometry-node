from report import *
import shutil,hashlib,zipfile,tempfile,subprocess,re
from urllib.parse import unquote,urlparse
from html.parser import HTMLParser
DR=QA/'Evidence'/'Breakdown';source=QA/'Source';studio=source/'Studio'
def hash_file(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for blk in iter(lambda:f.read(2**20),b''):h.update(blk)
 return h.hexdigest()
def makecopy():
 source.mkdir(exist_ok=True);studio.mkdir(exist_ok=True)
 for fn in ['inspect-glb.cjs','repeat.cpp','find.cpp','test.py','README.md']:
  shutil.copyfile(fn,source/fn)
 for p in Path('.').glob('*'):
  if not p.is_file() or p.suffix not in ('.py','.cjs','.mjs','.sh','.cpp','.c','.html','.js')or p.name in ['style_update.py','bundle.py']:continue
  if (source/p.name).exists():continue
  assert b'/Users/' not in p.read_bytes()
  shutil.copyfile(p,studio/p.name)
 pkg={'name':'miniature-surface-check','private':True,'version':'1.0.0','dependencies':{'three':'0.180.0','gltf-validator':'2.0.0-dev.3.10'}}
 (source/'package.json').write_text(json.dumps(pkg,indent=2)+'\n')
 for f,g in [('review.html','START.html'),('Review.md','Review.md'),('inspect.js','Evidence/inspect.js'),('prepare-review.py','prepare-review.py'),('build/smoke/Report.json','Evidence/Breakdown/Smoke-test.json')]:shutil.copyfile(f,QA/g)
def compress(files,name):
 target=QA/name
 inputs={p.relative_to(QA).as_posix():hash_file(p)for p in files if p.is_file()and not p.is_symlink()and not p.name.startswith('.')}
 assert not any('build/'in k for k in inputs)
 with zipfile.ZipFile(target,'w')as z:
  for k in sorted(inputs):
   info=zipfile.ZipInfo(k,(2026,12,21,22,0,0));info.external_attr=0o100644<<16
   z.writestr(info,(QA/k).read_bytes(),compress_type=zipfile.ZIP_DEFLATED if (QA/k).suffix in ['.json','.md','.py','.cpp','.cjs','.patch']else zipfile.ZIP_STORED,compresslevel=6)
 with zipfile.ZipFile(target)as z:
  assert sorted(z.namelist())==sorted(inputs)and z.testzip()is None
  assert all(hashlib.sha256(z.read(k)).hexdigest()==d for k,d in inputs.items())
  if name=='Game-overlay.zip':
   with tempfile.TemporaryDirectory(dir=W)as root:
    base=Path(root);z.extractall(base)
    subprocess.run([sys.executable,str(base/'prepare-review.py'),os.environ['MW'],str(base/'review')],check=True)
    assert json.loads((base/'review/STAGED.json').read_bytes())==json.loads((DR/'Isolated-overlay.json').read_bytes())
    # Existing output and the game folder must both be refused before writing anything.
    for target0 in [base/'review',Path(os.environ['MW'])/'nonexistent-overlay-test']:
     proc=subprocess.run([sys.executable,str(base/'prepare-review.py'),os.environ['MW'],str(target0)],capture_output=True)
     assert proc.returncode!=0 and (b'already exist'in proc.stderr or b'outside the repository'in proc.stderr)
 print(name,len(inputs),target.stat().st_size,hash_file(target))
def archives():
 r=QA/'Candidates'
 items=[QA/'prepare-review.py',DR/'Isolated-overlay.json',DR/'Decoder-refresh.json',DR/'Terrain-refresh.json']
 for f in ['Mini-World','Harbour','Longwind']:items.extend((r/f).rglob('*'))
 compact=QA/'README-overlay.md'
 compact.write_text('''# Bellwater | Internal review overlay

This is a private candidate for testing on a separate review copy. It is not the buyer product or a deployment. This folder contains only changed scene packets, exact registry edits and patches to the quay and country layouts. It includes no credentials, production build or game data service.

Run `python3 prepare-review.py /path/to/mini-world /outside/project/new-review` with Python 3.10+. The input project remains read-only. The second path must not exist and its parent must exist. This command verifies the read-only reference inputs, builds 212 files and a local STAGED.json beside them, and will stop on any unexpected input. Review the results on an isolated copy. The original project, all sealed products and live services must stay untouched. The vegetation adapter is a separate optional integration.

The harbour changes resize the stone base and relocate an arch. The former tea-lane patch addresses the same arch. Never apply both. Review opposite-facing contact surfaces and retained partials independently. Full-coplanar pairs were eliminated in the 479 visual levels of the candidate set. Some partial contacts, level silhouette changes and raster differences remain.
''')
 items.append(compact)
 compress(items,'Game-overlay.zip')
 compress([p for p in source.iterdir()if p.is_file()],'Surface-check.zip')
def check():
 links=[]
 class Test(HTMLParser):
  def handle_starttag(self,t,a):
   for k,v in a:
    if k in ('href','src')and v and not v.startswith('#'):links.append((QA,v))
 t=Test();t.feed((QA/'START.html').read_text())
 for q in [QA/'Review.md',QA/'README-overlay.md',source/'README.md']:
  for v in re.findall(r'\]\(([^)]+)\)',q.read_text()):links.append((q.parent,v))
 for base,v in links:
  assert not urlparse(v).scheme and (base/v).is_file(),v
 files=[p for p in sorted(QA.rglob('*'))if p.is_file() and not p.name.startswith('.')and p!=QA/'SHA256SUMS']
 assert not any(p.is_symlink()for p in files)
 for p in files:
  if p.suffix in ['.txt','.json','.md','.html','.cjs','.csv','.py','.sh','.js','.patch','.mjs']:
   assert b'/Users/' not in p.read_bytes(),p
 hashes={str(f.relative_to(QA)):hash_file(f)for f in files}
 (QA/'SHA256SUMS').write_text(''.join(d+'  '+k+'\n'for k,d in hashes.items()))
 print('Hashed',len(hashes),'files',len(links),'references')
if __name__=='__main__':
 if 'check'not in sys.argv:makecopy();archives()
 check()
