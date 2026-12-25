"""Local viewing fixtures. Serve only the public media, fonts and the demo HTML."""
import json, os, zipfile, shutil
from pathlib import Path
root=Path(os.environ['SG'])
work=Path(os.environ['ST'])
sandbox=work/'public'
sandbox.mkdir(parents=True,exist_ok=True)
def seal(p):
    with zipfile.ZipFile(p,'w',zipfile.ZIP_DEFLATED,compresslevel=8) as z:
        for key in ['START.html','Media','Gallery']:
            src=root/key
            for f in ([src] if src.is_file() else sorted(src.glob('**/*'))):
                if f.is_file() and not f.name.startswith('.'):
                    assert not f.is_symlink()
                    arc='A-Day-with-Shop-Cats/'+f.relative_to(root).as_posix()
                    z.write(f,arc,zipfile.ZIP_STORED if f.suffix in ['.mp4','.jpg','.gif'] else zipfile.ZIP_DEFLATED)
    with zipfile.ZipFile(p)as z:
        assert z.testzip() is None
        print(len(z.namelist()),p.name,p.stat().st_size)
        z.extractall(sandbox)
def fixture(w,h):
    (sandbox/('test-'+str(w)+'.html')).write_text('<!doctype html><html lang="en"><head><title>'+str(w)+'px story test</title><style>body{margin:0;background:#4e4b55}iframe{width:'+str(w)+'px;height:'+str(h)+'px;border:0}</style></head><body><iframe title="Shop Cats" src="A-Day-with-Shop-Cats/START.html"></iframe></body></html>')
if __name__=='__main__':
    seal(work/'preview.zip')
    for w,h in [(390,844),(320,680),(850,1130),(1366,768),(768,1024),(1060,840)]:
        fixture(w,h)

