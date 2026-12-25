"""Private local release cleanup. Scan first. Only rechecked exact copies may be unlinked."""
import hashlib,json,sys,zipfile,os,re,stat,datetime
from pathlib import Path
from collections import Counter
now=lambda:datetime.datetime.now(datetime.timezone.utc)
root=Path(os.environ['BELL'])
downloads=Path.home()/'Downloads'
assert root.name=='Living-Bellwater' and not root.is_symlink() and root.resolve()==root and downloads.resolve()==downloads
group=sys.argv[1]
assert group in ('1-9','10-10')
approved=json.loads((root/'Receipts'/('Drive-recheck-'+group+'.json')).read_text())
assert len(approved)==(9 if group=='1-9' else 1)
def fingerprint(p):
 with p.open('rb')as f:
  return hashlib.file_digest(f,'sha256').hexdigest()
def iscopy(p,sha,n):
 return p.is_file() and not p.is_symlink() and p==p.resolve() and p.stat().st_nlink==1 and p.stat().st_size==n and fingerprint(p)==sha
validation=Path.cwd()/'build/check/Windward'
if group=='10-10':
 assert validation.resolve()==validation and validation.is_dir()
 delivery=json.loads((root/'LW10-Windward'/'Verification'/'Delivery.json').read_text())
 assert len(delivery)==170
def name(p):
 if p.is_relative_to(validation):return 'verification/'+str(p.relative_to(validation))
 return ('Downloads/'+p.name)if p.parent==downloads else p.relative_to(root).as_posix()
def add(p,s,n,tag):
 assert p not in files and iscopy(p,s,n),str(p)
 files[p]={'path':name(p),'sha256':s,'bytes':n,'copyType':tag}
def parse(x):
 return datetime.datetime.strptime(x,"%Y-%m-%d %H:%M:%S UTC").replace(tzinfo=datetime.timezone.utc)
files={};notes=[];changed=[]
for row in approved:
 idx,ns=row['id'],row['name'].replace(' ','-')
 assert (idx in ['LW%02d'%x for x in range(1,10)] if group=='1-9' else idx=='LW10')
 ident=idx+'-'+ns
 assert re.fullmatch('LW[0-9]+-[a-zA-Z-]+',ident)
 folder=root/ident
 assert (now()-parse(row['verifiedAt'])).total_seconds()<3600
 (buyer,private,transfer)=row['files']
 assert [x['title']for x in row['files']]==[ns+'-v1.0.0.zip',ident+'-Private-v1.0.0.zip',ident+'-Transfer.json']
 receipt=(root/'Receipts'/(idx+'-Publication.md')).read_text()
 assert buyer['sha256'] in receipt and 'itch.io' in receipt and 'gumroad.com' in receipt
 tfile=root/'Backups'/transfer['title']
 assert iscopy(tfile,transfer['sha256'],transfer['size'])
 rec=json.load(tfile.open())
 assert buyer['sha256']==rec['direct']['sha256'] and private['sha256']==rec['companion']['sha256']
 entered=len(files)
 for item,isBuyer in [(buyer,True),(private,False)]:
  local=(folder if isBuyer else root/'Backups')/item['title']
  add(local,item['sha256'],item['size'],'delivery' if isBuyer else 'privateZip')
  with zipfile.ZipFile(local) as archive:
   current=[k for k in archive.infolist()if not k.is_dir()]
   assert len(current)==len({k.filename for k in current})
   assert len(current)==(rec['direct']['files']if isBuyer else rec['companion']['entries'])
   for z in current:
    assert not z.filename.startswith('/') and '..' not in Path(z.filename).parts
    assert z.filename.startswith((ns+'/',) if isBuyer else ('Listing/','Verification/'))
    p=folder/z.filename
    with archive.open(z)as f:sha=hashlib.file_digest(f,'sha256').hexdigest()
    if group=='10-10' and isBuyer:
     assert delivery[z.filename]['sha256']==sha and delivery[z.filename]['bytes']==z.file_size
     add(validation.parent/z.filename,sha,z.file_size,'checkExtraction')
    if not iscopy(p,sha,z.file_size):changed.append(name(p));continue
    # Retain the illustrated listing, verification records and lightweight reference cards in place.
    if isBuyer and group!='10-10' and not z.filename.endswith(('.jpg','.png','.webp')):add(p,sha,z.file_size,'extracted')
 for tail in ['', ' (1)']:
  path=downloads/(Path(buyer['title']).stem+tail+'.zip')
  if not path.is_file():continue
  # Only exact originals saved in this storefront verification window.
  times=re.findall(r'(\d\d\d\d-\d\d-\d\d \d\d:\d\d:\d\d UTC)',receipt)
  if times and iscopy(path,buyer['sha256'],buyer['size']) and min(abs(path.stat().st_mtime-parse(t).timestamp())for t in times)<900:
   add(path,buyer['sha256'],buyer['size'],'sellerCheck')
 notes.append(dict(id=idx,folder=row['folder'],copies=len(files)-entered,direct=buyer['title'],companion=private['title'],bytes=sum(r['bytes']for r in list(files.values())[entered:])))
 print(idx,notes[-1]['copies'],notes[-1]['bytes'],flush=True)
assert not changed,changed[:7]
counts=Counter(t['copyType'] for t in files.values())
bytesTotal=sum(t['bytes']for t in files.values())
record=dict(files=list(files.values()),count=len(files),types=counts,bytes=bytesTotal,products=notes,scope=('Verified archives, secondary validation extraction and seller downloads. Retain the most recent working folder.' if group=='10-10' else 'Identical release archives, their exact extracted buyer files excluding still images, seller downloads'))
plan=root/'Receipts'/('Local-copies-'+group+'.json')
print('copies',counts,'bytes',bytesTotal)
if sys.argv[2]=='scan':
 plan.write_text(json.dumps(record,indent=1))
elif sys.argv[2]=='apply':
 assert json.loads(plan.read_text())==record
 for path,entry in files.items():assert iscopy(path,entry['sha256'],entry['bytes'])
 # Keep the two archives until all child files have been verified and processed.
 for path in sorted(files,key=lambda p:files[p]['copyType']in ('delivery','privateZip')):
  data=files[path]
  assert iscopy(path,data['sha256'],data['bytes']) and (path.is_relative_to(root)or path.parent==downloads or group=='10-10' and path.is_relative_to(validation))
  path.unlink()
  assert not path.exists()
 for parent in sorted(set(p.parent for p in files if p.is_relative_to(root)),key=lambda p:-len(p.parts)):
  if parent==root or parent==root/'Backups':continue
  if not any(parent.iterdir()):parent.rmdir()
 record['removedAt']=now().isoformat()
 record['remainingCopies']=sum(int(p.exists())for p in files)
 plan.write_text(json.dumps(record,indent=1))
 print('done',record['remainingCopies'])

