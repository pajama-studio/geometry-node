"""Verify disposable tests by reproducing the previously uploaded ZIPs, including split archives.
Operate exclusively on the ignored verification folders in this project's storefront.
Never remove output deliverables, original iterations, user files, symlinks, or dependencies."""
from pathlib import Path
from datetime import datetime,timezone
import os,zipfile,sys,json,hashlib,tempfile,subprocess
S=Path(os.environ['S']);O=Path(os.environ['PRE']);A=Path(os.environ['BELL'])/'Receipts'
assert S.name=='storefront' and O.name=='outputs' and S.resolve()==S and O.resolve()==O and S/'living'==Path.cwd()
now=lambda:datetime.now(timezone.utc)
disk=A/'Verified-extractions.json'
latest=json.loads((A/'Extraction-recheck.json').read_text())
assert 0<=(now()-datetime.strptime(latest['at'],'%Y-%m-%d %H:%M:%S UTC').replace(tzinfo=timezone.utc)).total_seconds()<3000
proof=json.loads((A/'Earlier-ZIP-recheck.json').read_text())
refs={q['id']:q for q in proof['files']}
assert len(latest['files'])==16 and all(f['ownerOnly'] and f==dict(refs[f['id']],ownerOnly=True)for f in latest['files'])
packs={
'Shop-Cats':('012-Shop-Cats',21,12,7,['shop-cats/build/unpacked']),
'Free-Pip':('012-Shop-Cats',21,12,7,['shop-cats/build/unpacked']),
'Wheelhouse':('006-Cycle-Works',17,12,9,['build/cycle-works/unpacked']),
'Bellwater':('007-Bellwater',19,12,9,['build/bellwater/unpacked','build/bellwater-candidate.work/unpacked']),
'Boardwalk':('010-Boardwalk',21,0,8,['boardwalk/build/verify']),
'Beacon-Atlas':('Lighthouse-100',21,0,7,['beacon-atlas/build/verify']),
'Tidemarch':('013-Tidemarch',21,17,9,['tidemarch/build/unpacked','tidemarch/build/recovery-check/build/unpacked']),
'Paw-Island':('016-Paw-Island',23,0,7,['paw-props/build/shops/store-check-mc1gwj2z'])}
def safe(p):
 assert p.resolve()==p and p.is_file() and not p.is_symlink() and p.stat().st_nlink==1,str(p)
def digest(p):
 safe(p)
 with p.open('rb')as stream:return hashlib.file_digest(stream,'sha256').hexdigest()
def listed(root):
 assert root.is_dir()and root.resolve()==root
 fs={}
 for a in sorted(root.rglob('*')):
  assert not a.is_symlink() and a.resolve()==a
  if a.is_file()and not any(x.startswith('.')for x in a.relative_to(root).parts):
   safe(a);fs[a.relative_to(root).as_posix()]=a
 return fs
def target(name):
 zname=name+'-v1.0.0.zip'if name!='Paw-Island'else 'Paw-Island-100-Animated-Cat-Props-v1.0.1.zip'
 series=sorted((x for x in latest['files']if x['title']==zname or x['title'].startswith(zname+'.')),key=lambda x:x['title'])
 assert len(series)==(9 if name=='Shop-Cats'else 1)
 assert [x['title']for x in series]==([zname+'.%03d'%i for i in range(1,10)]if len(series)>1 else [zname])
 return zname,series
def safety(src):
 assert src.is_relative_to(S) and src.resolve()==src and 'build' in src.relative_to(S).parts and not src.is_symlink()
 assert not subprocess.check_output(['git','ls-files','--',str(src)],cwd=S).strip()
 subprocess.run(['git','check-ignore','-q',str(src)],cwd=S,check=True)
def reproduce(name):
 d,day,hour,level,copies=packs[name]
 folder=O/d/name;master=listed(folder)
 zname,series=target(name)
 sizes=[f['bytes']for f in series]
 order=list(master)
 if name=='Paw-Island':order=sorted(set(order)-{'SHA256SUMS.txt'})+['SHA256SUMS.txt']
 if name=='Beacon-Atlas':order=sorted(order)
 items=[]
 with tempfile.TemporaryFile(dir=S/'living/build/temp') as clone:
  with zipfile.ZipFile(clone,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=level)as zout:
   for record in order:
    p=master[record];arc=name+'/'+record
    b=p.read_bytes()
    items.append(dict(file=record,bytes=len(b),sha256=hashlib.sha256(b).hexdigest()))
    if name=='Boardwalk':
     zout.write(p,arc)
    else:
     i=zipfile.ZipInfo(arc,(2026,12,day,hour,0,0));i.external_attr=0o100644<<16;i.create_system=3
     keep=name=='Beacon-Atlas' and p.suffix in ['.blend','.jpg']
     zout.writestr(i,b,compress_type=zipfile.ZIP_STORED if keep else zipfile.ZIP_DEFLATED,compresslevel=None if keep else level)
  clone.seek(0,2);n=clone.tell()
  if n!=sum(sizes):raise ValueError('archive size mismatch '+str(n)+' vs '+str(sum(sizes)))
  clone.seek(0);whole=hashlib.sha256()
  for f in series:
   seg=hashlib.sha256();bytesLeft=f['bytes']
   while bytesLeft:
    b=clone.read(min(2**20,bytesLeft));assert b;whole.update(b);seg.update(b);bytesLeft-=len(b)
   if seg.hexdigest()!=f['sha256']:raise ValueError('archive byte mismatch '+f['title'])
  assert not clone.read(1)
  clone.seek(0)
  with zipfile.ZipFile(clone)as z:
   assert len(z.infolist())==len(items) and z.testzip() is None
   for part in items:
    assert hashlib.sha256(z.read(name+'/'+part['file'])).hexdigest()==part['sha256']
 print(name,'Exact uploaded archive',len(series),'verified parts',len(items),'files',n,'bytes',flush=True)
 return dict(pack=name,source=d+'/'+name,cloudArchive=zname,verifiedParts=[s['id']for s in series],archiveSha256=whole.hexdigest(),zipped=n,files=items,count=len(items),bytes=sum(f['bytes']for f in items))
def match(obj,path):
 name=obj['pack'];assert path in packs[name][4]
 src=S/path/name;master=O/packs[name][0]/name
 assert str(master.relative_to(O))==obj['source'] and src.resolve()!=master.resolve()
 safety(src);ls=listed(src);output=listed(master)
 assert len(obj['files'])>0 and len(ls)==len(output)==obj['count']==len(obj['files'])
 assert set(ls)==set(output)=={i['file']for i in obj['files']}
 for i in obj['files']:
  f=i['file'];assert ls[f].stat().st_size==output[f].stat().st_size==i['bytes']
  assert digest(ls[f])==digest(output[f])==i['sha256'],str(f)
 return src,master,ls
def scan():
 assert not disk.exists()
 ready=[];skips=[]
 for k in packs:
  try:r=reproduce(k)
  except Exception as exc:
   print(k,'Retain',str(exc)[:150],flush=True);skips.append(k);continue
  r['checkFolders']=[]
  for path in packs[k][4]:
   try:
    src,master,ls=match(r,path);print('Matched',path,k,len(ls),r['bytes'],flush=True);r['checkFolders'].append(path)
   except Exception as exc:
    print(path,k,'retain',str(exc)[:130],flush=True);skips.append(path+'/'+k)
  if r['checkFolders']:ready.append(r)
 assert ready
 plan=dict(time=latest['at'],products=ready,skips=skips,count=sum(x['count']*len(x['checkFolders'])for x in ready),bytes=sum(x['bytes']*len(x['checkFolders'])for x in ready))
 print(plan['count'],plan['bytes'],'retained',skips,flush=True)
 disk.write_text(json.dumps(plan,indent=1))
 print('Plan digest',digest(disk))
if __name__=='__main__' and sys.argv[1]=='scan':scan()


def applyplan(sha):
 assert digest(disk)==sha
 plan=json.loads(disk.read_text())
 assert plan['time']==latest['at']and'closed'not in plan
 tasks={}
 for obj in plan['products']:
  key=obj['pack']
  title,series=target(key)
  assert obj['cloudArchive']==title and obj['verifiedParts']==[f['id']for f in series]
  assert obj['zipped']==sum(i['bytes']for i in series)
  for case in obj['checkFolders']:
   src,master,files=match(obj,case)
   for row in obj['files']:
    test=files[row['file']]
    assert test.is_relative_to(src) and test not in tasks and not test.is_relative_to(O)
    tasks[test]=(master/row['file'],row['sha256'],row['bytes'])
 assert len(tasks)==plan['count'] and sum(t[2]for t in tasks.values())==plan['bytes']
 for test,(origin,h,n)in tasks.items():
  assert test.is_relative_to(S)and origin.is_relative_to(O)and test!=origin
  assert digest(origin)==h==digest(test)and test.stat().st_size==n
  test.unlink()
  assert not test.exists()
 plan['remainingCopies']=sum(t.exists()for t in tasks)
 assert not plan['remainingCopies']
 for master,h,b in set(tasks.values()):assert digest(master)==h and master.stat().st_size==b
 plan['retainedFiles']=len(set(tasks.values()))
 plan['removedAt']=now().isoformat()
 plan['closed']=True
 plan['scannedPlanSHA256']=sha
 disk.write_text(json.dumps(plan,indent=1))
 print('Done. Copies:',len(tasks),'Bytes:',plan['bytes'],'remaining:',plan['remainingCopies'],'distinct original files rechecked:',plan['retainedFiles'])
if __name__=='__main__' and sys.argv[1]=='apply':applyplan(sys.argv[2])

