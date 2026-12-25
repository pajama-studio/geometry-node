"""A deterministic handoff containing exactly 100 sprites and the requested JSON."""
from library import *
import zipfile,shutil
FILES=[number(k)+'.webp' for k in range(1,101)]+['index.json']
DEST=POST/'Delivery'/'Bellwater-Post-100.zip'
def check_archive(archive,folder):
    folder.mkdir(exist_ok=True,parents=True)
    with zipfile.ZipFile(archive,'r')as pack:
        assert pack.namelist()==FILES
        assert pack.testzip() is None
        for f in FILES:
            assert (POST/f).read_bytes()==pack.read(f)
            path=Path(pack.extract(f,folder))
            assert path.name==f and digest(path)==digest(POST/f)
            assert path.stat().st_size==pack.getinfo(f).file_size
        assert sorted(i.name for i in folder.iterdir())==sorted(FILES)
    print(len(FILES),'exact entries',archive.stat().st_size,'bytes',digest(archive))
def game_zip():
    target=DEST;target.parent.mkdir(exist_ok=True,parents=True)
    tmp=BW/'game.pending'
    with zipfile.ZipFile(tmp,'w')as pack:
        for f in FILES:
            z=zipfile.ZipInfo(f,(2026,12,21,12,0,0))
            z.create_system=3;z.external_attr=0o100644<<16
            z.compress_type=zipfile.ZIP_DEFLATED if f.endswith('json')else zipfile.ZIP_STORED
            pack.writestr(z,(POST/f).read_bytes())
    check_archive(tmp,BW/'game-test')
    shutil.copyfile(tmp,target.with_suffix('.pending'))
    os.replace(target.with_suffix('.pending'),target)
    assert digest(target)==digest(tmp)
    target.with_suffix('.zip.sha256').write_text(digest(target)+'  '+target.name+'\n')
if __name__=='__main__':game_zip()
