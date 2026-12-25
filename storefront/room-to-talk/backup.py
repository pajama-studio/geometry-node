"""Prepare a private restore set. Never modifies the buyer's file or publishes anything."""
from atlas import *
from zipfile import ZIP_DEFLATED,ZIP_STORED,ZipFile
import shutil,sys
RELEASE=PARENT.parent/'Room-to-Talk-Release'
STAGE=RELEASE/'Backup'
STAGE.mkdir(parents=True,exist_ok=True)
(RELEASE/'Receipts').mkdir(exist_ok=True)
def split(file):
    total=hashlib.sha256()
    result=[]
    with file.open('rb') as fp:
        for j,chunk in enumerate(iter(lambda:fp.read(90*1024*1024),b''),1):
            q=STAGE/(file.name+'.%03d'%j)
            q.write_bytes(chunk)
            total.update(q.read_bytes())
            result.append((q.name,q.stat().st_size,hashfile(q)))
    assert total.hexdigest()==hashfile(file)
    print('Recovery parts',file.name,result,flush=True)
    return result
def zip_set(fname,items):
    out=STAGE/fname
    names=set()
    with ZipFile(out,'w',compression=ZIP_DEFLATED,compresslevel=7) as f:
        for target,name in items:
            assert target.is_file() and not target.is_symlink() and name not in names
            names.add(name)
            f.write(target,name,compress_type=ZIP_STORED if target.suffix in ('.jpg','.png','.zip') else ZIP_DEFLATED)
    with ZipFile(out) as f:
        assert f.testzip() is None and set(f.namelist())==names
        for target,name in items:assert hashlib.sha256(f.read(name)).hexdigest()==hashfile(target)
    assert out.stat().st_size<100*1024*1024
    print('Recovery file',fname,len(items),out.stat().st_size,hashfile(out))
    return out
def begin():
    package=read('Package')
    file=PARENT/package['file']
    assert file.stat().st_size==package['bytes'] and hashfile(file)==package['sha256']
    items=split(file)
    assert len(items)==2
    icons=sorted((WORK/'icons').glob('*.png'))
    assert len(icons)==400
    zip_set('Asset-previews.zip',[(p,'icons/'+p.name) for p in icons])
    pics=sorted((WORK/'shoot').glob('*.png'))
    assert len(pics)>=37
    for i in range(2):zip_set('Studio-renders-%d.zip'%(i+1),[(p,'shoot/'+p.name) for p in pics[i::2]])
def finish():
    zip_set('Store-pages-and-media.zip',[(p,str(p.relative_to(PARENT))) for p in sorted((PARENT/'Listing').rglob('*')) if p.is_file() and not p.name.startswith('.')])
    shutil.copyfile(CHECK/'Source.zip',STAGE/'Source.zip')
    zip_set('Tests-and-checksums.zip',[(p,str(p.relative_to(PARENT))) for p in [*sorted(CHECK.glob('*.json')),*sorted(CHECK.glob('*.md')),PARENT/'Manifest.sha256',PARENT/'Room-to-Talk-v1.0.0.zip.sha256']])
    zip_set('Local-tool-previews.zip',[(p,'UI/'+p.name) for p in sorted((WORK/'UI').glob('*.png'))])
    buyer=read('Package')
    guide='''ROOM TO TALK / PAJAMA MINIATURES
Private recovery set 1.0.0

The buyer archive is split only for private storage. Join .001 followed by .002
in binary mode, verify its length and SHA-256, then extract the combined file.
The art licence and single-file optional add-on are inside.

macOS or Linux
cat Room-to-Talk-v1.0.0.zip.001 Room-to-Talk-v1.0.0.zip.002 > Room-to-Talk-v1.0.0.zip

Windows Command Prompt
copy /b Room-to-Talk-v1.0.0.zip.001+Room-to-Talk-v1.0.0.zip.002 Room-to-Talk-v1.0.0.zip

All other archives are independent. Source.zip contains the production code
and REBUILD.md. Unzip Store-pages-and-media and Tests-and-checksums next to the
buyer archive. Copy Source.zip to Verification for a local release replica.
Asset previews, UI previews and the two render archives contain the original
PNG source photographs. Only the combined buyer ZIP belongs on storefronts.

'''
    guide+=buyer['file']+'   '+str(buyer['bytes'])+' bytes\n'+buyer['sha256']+'\n\n'
    guide+='\n'.join(hashfile(p)+'  '+p.name for p in sorted(STAGE.iterdir()) if p.is_file() and p.name!='RESTORE.txt' and not p.name.startswith('.'))+'\n'
    (STAGE/'RESTORE.txt').write_text(guide)
if __name__=='__main__':
    if 'begin' in sys.argv:begin()
    if 'finish' in sys.argv:finish()

