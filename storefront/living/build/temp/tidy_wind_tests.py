"""Only the transient Windward GLBs actually reconstructed from the verified uploaded archive.
Keep all creative iterations, staging photographs and the live working copy unmodified."""
from pathlib import Path
import os,sys,datetime,json,hashlib,re
d=Path(os.environ['BELL']);audit=d/'Receipts';m=Path.cwd()/'build'/'temp';p=d/'LW10-Windward'
assert d.name=='Living-Bellwater' and d.resolve()==d and m.resolve()==m and p.resolve()==p and Path.cwd().name=='living'
def data(f):return json.loads(f.read_text())
def member(file):
 assert file.resolve()==file and file.is_file() and not file.is_symlink() and file.stat().st_nlink==1
 with file.open('rb')as f:return file.stat().st_size,hashlib.file_digest(f,'sha256').hexdigest()
now=lambda: datetime.datetime.now(datetime.timezone.utc)
verified,=data(audit/'Drive-recheck-10-10.json')
bundle=verified['files'][0]
assert bundle['ownerOnly'] and bundle['title']=='Windward-v1.0.0.zip'
assert 0<=(now()-datetime.datetime.strptime(verified['verifiedAt'],'%Y-%m-%d %H:%M:%S UTC').replace(tzinfo=datetime.timezone.utc)).total_seconds()<3600
received=data(audit/'Local-copies-10-10.json')
assert received['remainingCopies']==0 and received['files'][0]['sha256']==bundle['sha256']
delivered=data(p/'Verification/Delivery.json')
source={}
for file in received['files']:
 if file['copyType']!='checkExtraction' or not file['path'].endswith('.glb'):continue
 key='Windward/'+file['path'].removeprefix('verification/')
 pair=(file['bytes'],file['sha256'])
 assert delivered[key]==dict(zip(('bytes','sha256'),pair))
 assert member(p/key)==pair and pair not in source
 source[pair]=key
assert len(source)==54
rows=[]
for f in sorted(m.rglob('*.glb')):
 k=f.relative_to(m).as_posix()
 if not re.fullmatch(r'(?:[A-Za-z]+10[a-z]*/[01]|tool10)/[\w.-]+\.glb',k):continue
 if f.resolve()!=f or not f.is_file() or f.stat().st_nlink!=1:continue
 key=source.get(member(f))
 if key:
  rows.append(dict(copy=k,source=key,**delivered[key]))
report=dict(archive=bundle['title'],archiveSha256=bundle['sha256'],count=len(rows),bytes=sum(r['bytes']for r in rows),files=rows)
record=audit/'Windward-scratch.json'
print(sorted(set(x['copy'].split('/')[0]for x in rows)),len(rows),report['bytes'])
if sys.argv[1]=='scan':
 assert not record.exists() and len(rows)>0
 record.write_text(json.dumps(report,indent=1))
elif sys.argv[1]=='apply':
 assert report==data(record)
 for r in rows:
  f=m/r['copy']
  assert f.is_relative_to(m) and member(f)==member(p/r['source'])==(r['bytes'],r['sha256'])
  f.unlink()
 report['remainingCopies']=sum((m/r['copy']).exists()for r in rows)
 report['removedAt']=now().isoformat()
 assert report['remainingCopies']==0
 record.write_text(json.dumps(report,indent=1))
 print('Verified',len(source),'sources. Remaining copied tests',report['remainingCopies'])

