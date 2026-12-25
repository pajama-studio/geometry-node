"""Private split copy. No credential handling. This directory never goes into the product."""
from seal import *
BASE=Path(os.environ.get('ROW',W/'release'))
B=BASE/'Recovery';B.mkdir(parents=True,exist_ok=True)
R=BASE/'Receipts';R.mkdir(parents=True,exist_ok=True)
def record(f):
 return dict(name=f.name,path=str(f),bytes=f.stat().st_size,sha256=digest(f))
def request(name,files):
 result=[record(f) for f in files]
 assert max(f['bytes'] for f in result)<=100*1024*1024
 assert len(set(f['name'] for f in result))==len(result)
 put(W/(name+'.json'),result)
 print(name,len(result),sum(r['bytes']for r in result),flush=True)
def zipdir(src,target,exclude=(),prefix=None):
 with zipfile.ZipFile(target,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6)as z:
   for name,file in tree(src).items():
     if set(file.relative_to(src).parts).intersection(exclude)or any(n.startswith('.')and n!='.openai' for n in file.relative_to(src).parts)or file.is_symlink():continue
     z.write(file,(prefix+'/'if prefix else '')+name)
 with zipfile.ZipFile(target)as z:assert z.testzip()is None
 return target
def early():
 full=json.loads((W/'check/download-full.json').read_text())
 free=json.loads((W/'check/download-free.json').read_text())
 filepath=OUT/full['archive']
 assert digest(filepath)==full['sha256'] and digest(OUT/free['archive'])==free['sha256']
 parts=[];step=94*1024*1024
 with filepath.open('rb')as src:
   for i,chunk in enumerate(iter(lambda:src.read(step),b''),1):
      dest=B/(filepath.name+'.%03d'%i);parts.append(dest);dest.write_bytes(chunk)
 overall=hashlib.sha256()
 for dest in parts:overall.update(dest.read_bytes())
 assert overall.hexdigest()==full['sha256']
 site=zipdir(W/'pip-site',B/'Pip-public-files-v1.0.0.zip',exclude=('.git','node_modules','.DS_Store'),prefix='Pip')
 with zipfile.ZipFile(site)as z:
    assert len(z.namelist())==25 and all(n.startswith('Pip/dist/')or n=='Pip/.openai/hosting.json' for n in z.namelist())
    assert sha(z.read('Pip/dist/'+free['archive']))==free['sha256']
 note=B/'Reassemble-Shop-Cats.txt'
 note.write_text('SHOP CATS 1.0.0 | PRIVATE RECOVERY\n\n'+
    'Only the backup is split. Both shops receive a single ZIP. Download all '+str(len(parts))+' numbered parts to one empty folder. Verify the SHA-256 of every part against the private manifest. Do not decompress individual parts.\n\n'+
    'Join in ascending numeric order. With macOS or Linux, run\n\n  cat Shop-Cats-v1.0.0.zip.0?? > Shop-Cats-v1.0.0.zip\n  shasum -a 256 Shop-Cats-v1.0.0.zip\n\n'+
    'On Windows, use the following in Command Prompt\n\n  copy /b '+'+'.join(x.name for x in parts)+' '+filepath.name+'\n  certutil -hashfile '+filepath.name+' SHA256\n\n'+
    'Required length in bytes  '+str(full['bytes'])+'\nRequired SHA-256  '+full['sha256']+'\n\nThe concatenation of the locally re-read volumes reproduced this checksum before upload. A separate backup contains the source, verification records and store artwork. The free ZIP is self-contained.\n')
 shaFile=OUT/'SHA256SUMS.txt'
 shaFile.write_text(''.join(d['sha256']+'  '+d['archive']+'\n' for d in [full,free]))
 request('early',[note,shaFile,OUT/free['archive'],site]+parts)
def finalset():
 earlyrows=json.loads((W/'early.json').read_text());pre=[Path(d['path'])for d in earlyrows]
 for d,f in zip(earlyrows,pre):assert record(f)==d
 files=[zipdir(V/'Source',B/'Build-source-1.0.0.zip',prefix='Source'),zipdir(V/'Evidence',B/'Evidence-1.0.0.zip',prefix='Evidence'),
        zipdir(OUT/'Listing',B/'Storefront-1.0.0.zip',prefix='Listing'),V/'Verification.md',V/'Preflight.md',V/'Contents.json',OUT/'Listing/Listing-EN.md',K/'ART-LICENCE.txt',K/'SOFTWARE-LICENCE.txt',M/'01-Shop-Cats-itch.jpg',M/'02-Shop-Cats-wide.jpg']
 manifest=B/'Recovery-SHA256SUMS.txt';manifest.write_text(''.join(digest(f)+'  '+f.name+'\n'for f in pre+files))
 request('late',files+[manifest]);request('complete',pre+files+[manifest])
if __name__=='__main__':
 if 'early'in sys.argv:early()
 if 'late'in sys.argv:finalset()
