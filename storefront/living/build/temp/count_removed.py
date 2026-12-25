"""Read-only independent disk cross-check. It never removes any files."""
from pathlib import Path
import os,json,hashlib,re,collections,datetime
lib=Path(os.environ['BELL']);out=Path(os.environ['PRE']);src=Path(os.environ['S'])
assert lib==out/'Living-Bellwater' and src/'living'==Path.cwd()
proof=lib/'Receipts'
def read(n):return json.load((proof/(n+'.json')).open())
def measure(p):
 with p.open('rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()
web=lib/'Library.html';verified=read('Local-library-test')
assert measure(web)==verified['sha256'] and verified['verified']
doc=json.loads(re.search('<script type="application/json" id="manifest">(.*?)</script>',web.read_text()).group(1))
paths={};counts={};files=collections.Counter()
home=Path.home()/'Downloads'
def item(p,n,key):
 assert p not in paths and '..'not in p.parts and any(p.is_relative_to(root)for root in [src,lib,out,home]),str(p)
 assert not p.is_symlink() and not p.exists(),str(p)
 paths[p]=n
 files[key]+=n;counts[key]=counts.get(key,0)+1
for key in ['Local-copies-1-9','Local-copies-10-10']:
 data=read(key);assert data['remainingCopies']==0
 for k in data['files']:
  s=k['path']
  p=home/s[10:]if s.startswith('Downloads/')else Path.cwd()/'build'/'check'/s[13:] if s.startswith('verification/')else lib/s
  item(p,k['bytes'],k['copyType'])
for key in ['Earlier-synced-ZIPs','QB-200-local','Storefront-test-copies']:
 data=read(key);assert data['remainingCopies']==0
 for k in data['archives']:
  p=dict(Downloads=home,outputs=out,storefront=src)[k['group']]/k['path']
  item(p,k['bytes'],'earlierZip')
for k in read('Windward-scratch')['files']:item(Path.cwd()/'build/temp'/k['copy'],k['bytes'],'draftGLB')
for block in read('Verified-extractions')['products']:
 for k in block['files']:
  for path in block['checkFolders']:item(src/path/block['pack']/k['file'],k['bytes'],'extractedOld')
  origin=out/block['source']/k['file']
  assert origin.stat().st_size==k['bytes'] and measure(origin)==k['sha256']
assert len(paths)==doc['n'] and sum(paths.values())==doc['bytes']
assert len(doc['rows'])==10 and len({u for i in doc['rows']for u in i['urls']})==20
n=0;glb=0;total=0
for r in doc['rows']:
 folder=lib/r['slug']
 assert all((folder/e).exists()for e in ['Verification/Source/README.md','Listing/Media/01-Itch-cover.jpg','Listing/Listing-EN.md'])
 d=json.loads((folder/'Verification/Delivery.json').read_text());assert len(d)==r['files']
 total+=len(d);glb+=r['glbs']
 for k,i in d.items():
  p=folder/k
  if r['id']=='LW10':
   assert p.is_file() and p.stat().st_size==i['bytes'] and measure(p)==i['sha256']
   n+=1
  else:
   assert p in paths or (p.is_file()and measure(p)==i['sha256'])
 assert all(u in (lib/'清单.md').read_text() for u in r['urls'])
assert n==170
summary=dict(timestamp=datetime.datetime.now(datetime.timezone.utc).isoformat(),archives=len(doc['archive']),series=len(doc['rows']),listings=20,items=sum(r['count']for r in doc['rows']),glbs=glb,buyerMembers=total,workingLatest=n,verifyByFolder=read('Verified-extractions')['retainedFiles'],removed=len(paths),removedBytes=sum(paths.values()),remaining=0,distinctPaths=True,groups={k:{'count':counts[k],'bytes':files[k]}for k in counts},indexSHA256=verified['sha256'])
print(json.dumps(summary,indent=1))
(proof/'Cleanup-confirmation.json').write_text(json.dumps(summary,indent=2)+'\n')

