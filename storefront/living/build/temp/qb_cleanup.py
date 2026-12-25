from pathlib import Path
import os,json,zipfile,hashlib,sys,datetime
r=Path(os.environ['BELL'])/'Receipts';p=Path(os.environ['PRE']);prev=p/'Quayside-Block'
assert r.parent.parent==p and prev.resolve()==prev and prev.is_dir()
doc=json.load((r/'QB-200-recheck.json').open());old=json.load((r/'Earlier-ZIP-recheck.json').open())
assert doc['ownerOnly'] and all(x in old['files'] for x in doc['parts'])
assert len(doc['parts'])==6 and all(x['parent']==doc['folder'].split('/')[-1]for x in doc['parts'])
rt=datetime.datetime.strptime(doc['time'],'%Y-%m-%d %H:%M:%S UTC').replace(tzinfo=datetime.timezone.utc)
now=lambda:datetime.datetime.now(datetime.timezone.utc)
assert 0<=(now()-rt).total_seconds()<3600
scr=json.load((prev/'Launch'/'Archive-check.json').open())
def good(f):
 assert f.is_file() and not f.is_symlink() and f.resolve()==f and f.stat().st_nlink==1
def probe(place,name,key):
 good(place)
 chain=sorted((x for x in doc['parts']if x['title'].startswith(name+'.')),key=lambda x:x['title'])
 assert [a['title']for a in chain]==[name+'.00'+str(i) for i in range(1,4)]
 assert sum(a['bytes']for a in chain)==place.stat().st_size
 all=hashlib.sha256()
 with place.open('rb')as fp:
  for part in chain:
   h=hashlib.sha256();left=part['bytes']
   while left:
    b=fp.read(min(1048576,left));assert len(b);h.update(b);all.update(b);left-=len(b)
   assert h.hexdigest()==part['sha256']
  assert fp.read(1)==b''
 assert all.hexdigest()==scr[key]
 with zipfile.ZipFile(place)as z:
  assert z.testzip() is None
  files={n:(z.getinfo(n).CRC,z.getinfo(n).file_size)for n in z.namelist()}
  assert len(z.namelist())==len(files)
  if key=='sha256':
   assert z.read('Quayside-Block/ART-LICENCE.txt')==(prev/'Launch'/'ART-LICENCE.txt').read_bytes()
  else:assert not 'Quayside-Block/ART-LICENCE.txt'in files
 print(name,place.stat().st_size,len(files),all.hexdigest(),flush=True)
 return dict(group='outputs',path=str(place.relative_to(p)),cloudArchive=name,sha256=all.hexdigest(),bytes=place.stat().st_size,entries=len(files),folder=doc['folder'],verifiedParts=[x['id']for x in chain]),files
one,a=probe(prev/'Launch'/'Quayside-Block-v2.0.0.zip','001-Direct-v2.zip','sha256')
two,b=probe(prev/'Quayside-Block-v2.0.0.zip','001-Platform-v2.zip','marketplace_standard_terms_archive_sha256')
assert a.keys()-b.keys()==set(scr['additional_files']) and len(b)==scr['unchanged_files'] and all(a[k]==v for k,v in b.items())
report=dict(bytes=one['bytes']+two['bytes'],archives=[one,two],items=2,checkUTC=doc['time'])
target=r/'QB-200-local.json'
if sys.argv[1]=='scan':
 assert not target.exists()
 target.write_text(json.dumps(report,indent=2))
elif sys.argv[1]=='apply':
 assert json.load(target.open())==report and report['bytes']==398202259
 for item in report['archives']:
  f=p/item['path'];good(f)
  with f.open('rb')as stream:assert hashlib.file_digest(stream,'sha256').hexdigest()==item['sha256']
  f.unlink()
 report.update(remainingCopies=sum(int((p/t['path']).exists())for t in report['archives']),removedAt=now().isoformat())
 target.write_text(json.dumps(report,indent=2))
 print(report['bytes'],report['remainingCopies'])
