"""Build, inspect and read back the single buyer ZIP. This script is not a buyer file."""
import os,io,sys,shutil,json,hashlib,csv,re,zipfile,stat,collections
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import zstandard as zstd
from PIL import Image
O=Path(os.environ['O']);W=Path(os.environ['W']);K=Path(os.environ['K']);R=O/'Verification'
archive=O/'First-Play-v1.0.0.zip'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def private(data,p):
    forbidden=[b'/Users/',b'/private/var/',b'/var/folders/',b'/Volumes/',b'/tmp/',b'.codex/',b'/home/',b'file:///',b'gmail.com',b'FBX_SAMPLES',b'BLENDER_USER_CONFIG',b'api_key=',b'AccessToken']
    assert not [n for n in forbidden if n.lower() in data.lower()],p
class Parse(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs=[];self.ids=set();self.imgs=0;self.scripts=0;self.cards=0
    def handle_starttag(self,t,attrs):
        d=dict(attrs)
        if 'id' in d:assert d['id'] not in self.ids,d['id']
        if 'id' in d:self.ids.add(d['id'])
        if t=='html':assert d['lang']=='en'
        if t=='img':
            assert 'alt' in d and 'src' in d and int(d['width'])>0 and int(d['height'])>0
            self.imgs+=1
        if t=='article' and d.get('class')=='part':self.cards+=1
        if t=='script':self.scripts+=1
        assert not any(k.startswith('on') for k in d)
        for k in ('href','src'):
            if k in d:self.refs.append(d[k])
def paths(kit):
    found=[]
    for p in kit.rglob('*'):
        rel=p.relative_to(kit)
        if p.name in ('.DS_Store','Thumbs.db'):continue
        assert not p.is_symlink() and all(not i.startswith('.') and i.isascii() for i in rel.parts),rel
        if p.is_file():found.append(p)
    return sorted(found)
def check(kit):
    all_files=paths(kit)
    names=[i.relative_to(kit).as_posix() for i in all_files]
    assert len(names)==len(set(i.lower() for i in names))
    n=collections.Counter(p.suffix for p in all_files)
    for ext,num in (('.glb',138),('.fbx',138),('.blend',14),('.tscn',134),('.html',5),('.js',2),('.csv',6),('.jpg',142),('.gd',5),('.py',1)):
        assert n[ext]==num,(ext,n[ext])
    assert set(n)==set('.blend .glb .fbx .tscn .html .js .csv .jpg .py .gd .txt .svg .css .tres .json .godot'.split())
    pages={}; references=0;image_refs=0;godot_refs=0
    for p in all_files:
        data=p.read_bytes()
        assert data,p
        private(data,p)
        if p.suffix=='.blend':
            if not data.startswith(b'BLENDER'):data=zstd.open(io.BytesIO(data),'rb').read()
            assert data.startswith(b'BLENDER')
            private(data,p)
        elif p.suffix=='.jpg':
            with Image.open(p) as im:
                im.verify()
        elif p.suffix not in ('.glb','.fbx'):
            txt=data.decode('utf-8')
            assert not re.search(r'[\u3400-\u9fff\uf900-\ufaff]',txt),p.name
            if p.suffix=='.html':
                tc=Parse();tc.feed(txt);tc.close();pages[p]=tc
                image_refs+=tc.imgs
            if p.suffix=='.json':json.loads(txt)
            if p.suffix in ('.gd','.godot','.tscn','.tres'):
                for item in re.findall(r'"res://([^"\n]+)"',txt):
                    if '%' not in item:
                        assert ('Transfer/' if 'Transfer' in p.parts else 'Godot/')+item in names,(p,item)
                        godot_refs+=1
            if p.suffix in ('.html','.js','.css'):
                assert not re.search(r'(https?://|XMLHttpRequest|fetch\(|WebSocket\(|sendBeacon|localStorage|eval\()',txt),p
    for p,pg in pages.items():
        for link in pg.refs:
            bits=urlsplit(link)
            assert not (bits.scheme or bits.netloc or bits.query or link.startswith('/')),(p,link)
            target=(p.parent/unquote(bits.path)).resolve() if bits.path else p
            assert target.is_file() and target.relative_to(kit).as_posix() in names,(p,link)
            if bits.fragment:assert unquote(bits.fragment) in pages[target].ids,(p,link)
            references+=1
    assert pages[kit/'Guide'/'Parts.html'].cards==121
    with (kit/'FILES.csv').open() as f: rows=list(csv.DictReader(f))
    assert len(rows)==len(names)-1
    assert sorted(r['File'] for r in rows)==sorted(set(names)-{'FILES.csv'})
    for r in rows:
        p=kit/r['File']
        assert p.stat().st_size==int(r['Bytes']) and sha(p)==r['SHA-256'],r['File']
    return dict(files=len(names),manifest_rows=len(rows),by_extension=dict(n),guide_references=references,images_in_pages=image_refs,godot_references=godot_refs,bytes=sum(p.stat().st_size for p in all_files),english_text_scan='pass',paths_and_native_scan='pass')
def pack():
    assert K==O/'First-Play' and K.name=='First-Play'
    files=[p for p in paths(K) if p!=K/'FILES.csv']
    with (K/'FILES.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f);w.writerow(['File','Bytes','SHA-256'])
        for p in files:w.writerow([p.relative_to(K).as_posix(),p.stat().st_size,sha(p)])
    status=check(K)
    with zipfile.ZipFile(W/'buyer.zip','w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as out:
        for p in paths(K):
            z=zipfile.ZipInfo(p.relative_to(O).as_posix(),date_time=(2026,12,20,12,0,0))
            z.external_attr=(stat.S_IFREG|0o644)<<16
            out.writestr(z,p.read_bytes(),compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
    return status
def verify(path):
    dest=W/'Extract'
    assert dest.parent==W and dest.name=='Extract'
    if dest.exists():shutil.rmtree(dest)
    with zipfile.ZipFile(path) as z:
        assert z.testzip() is None
        for r in z.infolist():
            assert not r.is_dir() and r.filename.startswith('First-Play/') and '..' not in r.filename and '\\' not in r.filename
        assert len(z.namelist())==len(set(z.namelist()))
        z.extractall(dest)
    copy=dest/'First-Play'
    status=check(copy)
    assert sha(copy/'FILES.csv')==sha(K/'FILES.csv')
    return status
if __name__=='__main__':
    if '--verify' in sys.argv:
        status=verify(archive)
    else:
        status=pack()
        assert verify(W/'buyer.zip')==status
        shutil.copyfile(W/'buyer.zip',archive)
        assert sha(archive)==sha(W/'buyer.zip')
    status.update(archive=archive.name,archive_bytes=archive.stat().st_size,sha256=sha(archive),crc_and_readback='pass')
    (R/'Archive.json').write_text(json.dumps(status,indent=2)+'\n')
    (R/'Buyer-SHA256.txt').write_text(status['sha256']+'  '+archive.name+'\n')
    print(json.dumps(status))
