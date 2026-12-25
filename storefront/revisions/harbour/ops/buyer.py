from pathlib import Path
from zipfile import ZipFile,ZipInfo,ZIP_DEFLATED
from html.parser import HTMLParser
from urllib.parse import urlparse,unquote
import os, json, hashlib, re
D=Path(os.environ['LAUNCH'])/'Quayside'
class Refs(HTMLParser):
    def __init__(self,root):super().__init__();self.root=root;self.seen=0
    def handle_starttag(self,tag,attrs):
        for k,v in attrs:
            if k not in ('src','href') or not v:continue
            link=urlparse(v)
            if link.scheme=='https':continue
            assert not link.scheme and not link.netloc and (self.root/unquote(link.path)).exists(),(self.root,v)
            self.seen+=1
def pack(root,archive,allowed,scope):
    src=root.resolve()
    assert allowed and len(allowed)==len(set(allowed))
    rels=0
    tmp=archive.with_suffix('.partial')
    with ZipFile(tmp,'w',compression=ZIP_DEFLATED,compresslevel=7) as z:
        for name in sorted(allowed):
            f=root/name
            assert f.resolve().is_relative_to(src) and not f.is_symlink() and f.is_file() and f.stat().st_size,name
            assert not any(s.startswith('.') for s in f.relative_to(root).parts)
            data=f.read_bytes()
            if f.suffix in ['.html','.txt','.gd','.csv','.json','.md','.godot','.tscn','.js','.css','.tres','.uid','.svg']:
                text=data.decode()
                assert not re.search(r'[\u3400-\u9fff]|/Users/|@gmail\.com|127\.0\.0\.1|file:///',text),f
                if f.suffix=='.html':
                    h=Refs(f.parent);h.feed(text);h.close();rels+=h.seen
            i=ZipInfo((root.name+'/'+name),(2026,12,15,0,0,0));i.compress_type=ZIP_DEFLATED;i.external_attr=0o100644<<16
            z.writestr(i,data)
    with ZipFile(tmp,'r') as z:
        assert z.testzip() is None and len(z.namelist())==len(allowed)
        for name in allowed:assert z.read(root.name+'/'+name)==(root/name).read_bytes()
    tmp.replace(archive)
    res=dict(archive=archive.name,sha256=hashlib.sha256(archive.read_bytes()).hexdigest(),bytes=archive.stat().st_size,files=len(allowed),links=rels,crc=True,scope=scope)
    print(res)
    (D/'Studio'/(archive.stem+'-audit.json')).write_text(json.dumps(res,indent=2))
    return res
def art(title):
    return 'QUAYSIDE   /   '+title.upper()+'\nART ASSET LICENCE\n\nYou may use the included art assets in finished personal and commercial\nprojects, including rendered images, animation and games.\n\nYou may not resell the assets on their own or share the source assets.\nThis includes distributing the source models or the source sprites in\nanother asset pack.\n'
if __name__=='__main__':
    root=D/'Ferry-Stop'
    (root/'START.html').write_bytes((Path(__file__).resolve().parents[1]/'ferry/START.html').read_bytes())
    (root/'ART-LICENCE.txt').write_text(art('Ferry Stop'))
    frames=json.loads((root/'Sprites/index.json').read_text())
    assert len(frames)==16 and all((r['width'],r['height'],r['pivot'])==(224,296,[112,240]) for r in frames)
    glb=json.loads((D/'Studio/Ferry-check.json').read_text())
    assert hashlib.sha256((root/'Ferry-Stop.glb').read_bytes()).hexdigest()==glb['glb_sha256']
    assert json.loads((D/'Studio/Sprite-check.json').read_text())['demo']['failures']==[]
    pack(root,D/'Quayside-Ferry-Stop.zip',['Ferry-Stop.glb','Ferry-Stop.blend','START.html','ART-LICENCE.txt','Sprites/index.json']+['Sprites/'+r['filename'] for r in frames],'One independent kiosk, 16 sprites. Public sampler, no paid content.')
