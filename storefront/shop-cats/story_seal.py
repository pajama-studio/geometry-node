"""Private export manifests. Requires completed presentation and QA, operates on this gallery only."""
from story_source import digest,st,sg,s,v,w,place,c,prepare
from pathlib import Path
import zipfile,hashlib,json,os
def archive(folder,path,files,root):
    path.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(path,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=7) as z:
        for f in files:
            z.write(f,root+'/'+f.relative_to(folder).as_posix(),zipfile.ZIP_STORED if f.suffix in ['.jpg','.gif','.blend','.mp4']else zipfile.ZIP_DEFLATED)
    with zipfile.ZipFile(path) as z:
        assert z.testzip() is None
        assert len(z.namelist())==len(files)
        for f in files:
            assert hashlib.sha256(z.read(root+'/'+f.relative_to(folder).as_posix())).hexdigest()==digest(f)
def include(f):
    return f.is_file() and not f.is_symlink() and f.suffix not in ['.pyc','.blend1'] and not f.name.startswith('.')
def info(f):
    return dict(name=f.name,path=str(f),sha256=digest(f),bytes=f.stat().st_size)
if __name__=='__main__':
    prepare()
    pack=v/'Packages'
    for frm,to in [('cardsAll.jpg','Story-cards.jpg'),('motion-check.jpg','Film-and-action-samples.jpg')]:place(w/'study'/frm,v/'Proof'/to)
    sf=[f for f in sorted(s.rglob('*')) if include(f)]
    assert len(list((s/'Scenes').glob('*.blend')))==7
    assert len(list((s/'Inputs'/'Blender').glob('*.blend')))==11
    a=pack/'Shop-Cats-Stories-Private-Master.zip'
    archive(s,a,sf,'Shop-Cats-Stories-Private-Master')
    (v/'Private-master.sha256').write_text(''.join(digest(f)+'  '+f.relative_to(s).as_posix()+'\n'for f in sf))
    vf=[f for f in sorted(v.rglob('*')) if include(f)and f.relative_to(v).parts[0] in ['Proof','Measurements','Original-actors.json','Rebuilt-set-checks.json','Media-inspection.json','Checks.md','Public-files.sha256','Private-master.sha256','Gallery-notes.md']]
    assert (v/'Checks.md')in vf and (v/'Media-inspection.json')in vf
    b=pack/'Shop-Cats-Stories-Verification.zip'
    archive(v,b,vf,'Verification')
    public=sg/'Shop-Cats-A-Day-in-Pictures.zip'
    media=sg/'Media'
    previews=[media/'Boards'/'00-A-Day-with-Shop-Cats.jpg',media/'A-Day-with-Shop-Cats.mp4',media/'Boards'/'03-Window.jpg',media/'GIF'/'05-Play.gif',*sorted((media/'Close-ups').glob('*.gif'))]
    records=[info(f)for f in [public,a,b,*previews]]
    assert all(o['bytes']<100*1024**2 for o in records)
    hashes=v/'Master-checksums.sha256'
    hashes.write_text(''.join(r['sha256']+'  '+r['name']+'\n'for r in records))
    records.append(info(hashes))
    (w/'storiesUp.json').write_text(json.dumps(records,indent=2))
    print('Private master',len(sf),'report files',len(vf))
    for r in records:print(r['name'],r['bytes'])

