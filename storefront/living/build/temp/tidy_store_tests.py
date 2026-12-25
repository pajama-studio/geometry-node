"""Remove exact temporary buyer archive copies only. No sealed projects or current tools."""
from pathlib import Path
import sys,hashlib,zipfile,datetime,json,os,subprocess
base=Path(os.environ['S']);audit=Path(os.environ['BELL'])/'Receipts'
assert base==base.resolve() and base.name=='storefront' and base/'living'==Path.cwd()
def read(p):return json.loads(p.read_text())
data=read(audit/'Storefront-test-recheck.json')
current=lambda:datetime.datetime.now(datetime.timezone.utc)
assert 0<=(current()-datetime.datetime.strptime(data['at'],'%Y-%m-%d %H:%M:%S UTC').replace(tzinfo=datetime.timezone.utc)).total_seconds()<1800
old={x['id']:x for x in read(audit/'Earlier-ZIP-recheck.json')['files']}
releases={x['title']:x for x in data['files']}
assert len(releases)==4 and data['checkedFolders']>=9
paw='Paw-Island-100-Animated-Cat-Props-v1.0.1.zip'
tasks=[('shop-cats/build/stories/preview.zip','Shop-Cats-A-Day-in-Pictures.zip'),
 ('paw-props/build/shops/candidate.zip',paw),
 ('paw-props/build/shops/server-copies/gumroad/'+paw,paw),
 ('paw-props/build/shops/server-copies/itch/'+paw,paw),
 ('build/bellwater-candidate/Bellwater-v1.0.0.zip','Bellwater-v1.0.0.zip'),
 ('boardwalk/build/Boardwalk.check.zip','Boardwalk-v1.0.0.zip')]
assert len(tasks)==len(set(x for x,y in tasks))
def check(p,h,b):
 assert p.is_relative_to(base) and 'build' in p.relative_to(base).parts and p.suffix=='.zip'
 assert p==p.resolve() and not p.is_symlink() and p.is_file() and p.stat().st_nlink==1 and p.stat().st_size==b
 assert subprocess.run(['git','ls-files','--',str(p)],cwd=base,check=True,capture_output=True).stdout==b''
 with p.open('rb')as f:assert hashlib.file_digest(f,'sha256').hexdigest()==h
records=[]
for path,title in tasks:
 p=base/path
 i=releases[title]
 assert i['ownerOnly'] and i==dict(old[i['id']],ownerOnly=True)
 check(p,i['sha256'],i['bytes'])
 with zipfile.ZipFile(p)as z:
  assert z.testzip()is None
  count=len(z.infolist())
 records.append(dict(group='storefront',path=path,cloudArchive=title,verifiedParts=[i['id']],folder='https://drive.google.com/drive/folders/'+i['parent'],sha256=i['sha256'],bytes=i['bytes'],entries=count))
 print(path,title,i['bytes'],count)
plan=audit/'Storefront-test-copies.json'
record=dict(archives=records,bytes=sum(r['bytes'] for r in records),items=len(records),verifiedAt=data['at'])
print(record['items'],record['bytes'])
if sys.argv[1]=='scan':
 assert not plan.exists()
 plan.write_text(json.dumps(record,indent=1))
elif sys.argv[1]=='apply':
 assert record==read(plan)
 for item in records:
  p=base/item['path'];check(p,item['sha256'],item['bytes']);p.unlink()
 record['remainingCopies']=sum((base/x['path']).exists() for x in records)
 assert not record['remainingCopies']
 record['removedAt']=current().isoformat()
 plan.write_text(json.dumps(record,indent=1))
 print('Verified',record['items'],'untracked check copies removed')

