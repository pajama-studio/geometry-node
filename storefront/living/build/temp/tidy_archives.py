"""Compare the miniature catalogue's earlier, inactive ZIP copies with private Drive readback.
Keep all unpacked library paths. Never touch games, build code, other projects or the Drive."""
from pathlib import Path
import datetime,os,re,zipfile,json,hashlib
from collections import defaultdict
base=Path(os.environ['PRE']);index=Path(os.environ['BELL'])/'Receipts';downloads=Path.home()/'Downloads'
assert index==base/'Living-Bellwater'/'Receipts' and base==base.resolve() and base.name=='outputs'
report=json.load((index/'Earlier-ZIP-recheck.json').open())
when=datetime.datetime.strptime(report['time'],'%Y-%m-%d %H:%M:%S UTC').replace(tzinfo=datetime.timezone.utc)
assert 0<=(datetime.datetime.now(datetime.timezone.utc)-when).total_seconds()<3600
batches=defaultdict(dict)
for a in report['files']:
 m=re.fullmatch(r'(.+\.zip)(?:\.(?:part)?([0-9]+))?',a['title'])
 if not m:continue
 name=m[1];i=int(m[2])if m[2] else 0
 assert i not in batches[name,a['parent']]
 batches[name,a['parent']][i]=a
sources=defaultdict(list)
for (n,p),b in batches.items():
 keys=sorted(b)
 if keys!=[0]and keys!=list(range(1,len(keys)+1)):continue
 seq=[b[k]for k in keys];sources[n,sum(x['bytes']for x in seq)].append(seq)
assert downloads==downloads.resolve()
def regular(p):
 return p.is_file()and not p.is_symlink()and p.resolve()==p and p.stat().st_nlink==1
def verify(p,chain):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for entry in chain:
   size=entry['bytes'];sha=hashlib.sha256()
   while size>0:
    a=f.read(min(size,1<<20))
    if not a:return
    sha.update(a);h.update(a);size-=len(a)
   if sha.hexdigest()!=entry['sha256']:return
  if f.read(1):return
 return h.hexdigest()
def candidate(p):
 if p.suffix!='.zip' or not regular(p) or p.stat().st_size<3_000_000:return
 if p.parent==downloads:
  when=datetime.datetime.fromtimestamp(p.stat().st_birthtime,datetime.timezone.utc)
  if not (datetime.date(2026,12,13)<=when.date()<=datetime.date(2026,12,24)):return
  name=re.sub(r' \([1-9]\d?\)\.zip$','.zip',p.name)
 else:
  if not p.is_relative_to(base):return
  key=p.relative_to(base).parts[0]
  if not re.match(r'^(0\d\d-|Market-|Lighthouse-|Town-at-Work|Quayside-|Lakeside-Life-|Room-to-Talk|Quality-|Release-|Storefront$)',key):return
  name=p.name
 size=p.stat().st_size
 for chain in sources[name,size]:
  sha=verify(p,chain)
  if not sha:continue
  with zipfile.ZipFile(p)as z:
   assert z.testzip() is None
   count=len(z.infolist())
  return dict(group='Downloads'if p.parent==downloads else 'outputs',path=p.name if p.parent==downloads else str(p.relative_to(base)),bytes=size,sha256=sha,entries=count,verifiedParts=[e['id']for e in chain],folder='https://drive.google.com/drive/folders/'+chain[0]['parent'])
def scan():
 rows=[]
 for p in sorted(base.rglob('*.zip'))+sorted(downloads.glob('*.zip')):
  item=candidate(p)
  if item:
   print(item['group'],item['path'],len(item['verifiedParts']),item['bytes'],flush=True)
   rows.append(item)
 return dict(bytes=sum(d['bytes']for d in rows),archives=rows,items=len(rows),checkUTC=report['time'])
def validate(plan):
 assert plan['checkUTC']==report['time']
 files={}
 for row in plan['archives']:
  p=(downloads if row['group']=='Downloads' else base)/row['path']
  assert candidate(p)==row
  files[p]=row
 return files
if __name__=='__main__':
 import sys
 target=index/'Earlier-synced-ZIPs.json'
 if sys.argv[1]=='scan':
  p=scan()
  target.write_text(json.dumps(p,indent=1))
  print('Totals',p['items'],p['bytes'])
 elif sys.argv[1]=='apply':
  plan=json.loads(target.read_text())
  files=validate(plan)
  assert len(files)==plan['items']==int(sys.argv[2])and plan['bytes']==int(sys.argv[3])
  for p,r in files.items():
   assert regular(p)and p.suffix=='.zip'and (p.parent==downloads or p.is_relative_to(base))
   with p.open('rb')as f:assert hashlib.file_digest(f,'sha256').hexdigest()==r['sha256']
   p.unlink()
  plan['removedAt']=datetime.datetime.now(datetime.timezone.utc).isoformat()
  plan['remainingCopies']=sum(int(p.exists())for p in files)
  target.write_text(json.dumps(plan,indent=1))
  print('Remaining',plan['remainingCopies'], 'files',len(files),'total',plan['bytes'])

