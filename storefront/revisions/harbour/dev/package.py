"""Assemble a clean offline download and a separate seller gallery."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import sys,hashlib,shutil,json,re
from PIL import Image
from html.parser import HTMLParser
from urllib.parse import unquote, urlsplit
import html, unicodedata, io, struct

def require(ok, reason):
    if not ok: raise ValueError(reason)

def check_text(text,file):
    decoded=html.unescape(unicodedata.normalize('NFKC',text))
    for c in decoded:
        if c.isalpha() and 'LATIN' not in unicodedata.name(c,''):
            raise ValueError(f'Unexpected alphabet in {file} at {c!r}')
    banned=r'(?i)\b(?:chinese|bilingual|multilingual|dual[ -]language|zh(?:[-_][a-z]+)?|songti)\b'
    require(not re.search(banned,decoded),f'Language mismatch in {file}')

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls=[]
        self.images=[]
        self.anchors=set()
        self.languages=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:self.anchors.add(a['id'])
        if 'lang' in a:self.languages.append(a['lang'])
        if 'href' in a:self.urls.append(a['href'])
        if tag=='img':
            require(a.get('alt') and a.get('src'),'Missing image attribute')
            self.images.append(a['src'])
        require(tag not in ('button','select','script') and 'hreflang' not in a,'Unexpected guide control')


P=Path(__file__).resolve().parents[1]
D=P/'build'
out=Path(sys.argv[1])
buyer=out/'Quayside'
seller=out/'Listing'
media=seller/'Media'
qa=out/'Verification'
for d in (buyer,seller,media,qa):
    d.mkdir(exist_ok=True,parents=True)
buyer_files=set()
def put(file,to):
    to.parent.mkdir(exist_ok=True,parents=True)
    if to.is_relative_to(buyer):
        buyer_files.add(to)
    if not to.is_file() or file.read_bytes()!=to.read_bytes():
        shutil.copy2(file,to)
    return to

def sha(f):
    return hashlib.sha256(f.read_bytes()).hexdigest()

for template in ('START.html','Listing-EN.md','Seller-notes.md'):
    check_text((P/template).read_text(encoding='utf-8'),template)
put(P/'START.html',buyer/'START.html')
put(P/'quayside.py',buyer/'Add-on/quayside.py')
put(Path('/Applications/Blender5.app/Contents/Resources/text/license/spdx/GPL-3.0-or-later.txt'),buyer/'Add-on/GPL-3.0-or-later.txt')
for name in ('Quayside','Parts'):put(D/(name+'.blend'),buyer/'Scenes'/(name+'.blend'))
for name in ('Street-A','Street-B','Modules'):put(D/'Street'/(name+'.blend'),buyer/'Street'/(name+'.blend'))
original=json.loads((D/'Reimport.json').read_text())
street=json.loads((D/'Street/Street-tests.json').read_text())
files={k+'.glb':v for k,v in original['GLB'].items()}
files.update({k:v for k,v in street.items() if k.endswith('.glb')})
assert len(files)==22
for page in ['START.html','Listing-EN.md']:
    require(format(files['Quayside.glb']['triangles'],',') in (P/page).read_text(),'Check triangle count in '+page)
for name,stats in files.items():
    to=buyer/'GLB'
    if name in street:to=to/'Street'
    f=put(D/'GLB'/name,to/name)
    assert sha(f)==stats['sha256']
for name in ('Marina','Parts','Presets','Portable','Street-A','Assembly','Kit'):
    put(D/(name+'.jpg'),buyer/'Preview'/(name+'.jpg'))
listing={
    'MARINA01.png':'01-Marina.png','Street/Street-A.png':'02-Street-A.png',
    'Assembly.png':'03-Assembly.png','Kit.png':'04-Kit.png','Compare.png':'05-Presets.png',
    'Parts.png':'06-Parts.png','Windows.png':'07-Windows.png','MARINA07.png':'08-Jules.png',
    'MARINA08.png':'09-Nell.png','Portable.png':'10-Portable-GLB.png','Street/Street-B.png':'11-Street-B.png',
    'Street/Modules.png':'12-Exploded-modules.png','Street/Street-A-Rear.png':'13-Rear-closure.png',
    'BARE01.png':'14-Shop-without-figures.png','BARE03.png':'15-Cutter.png',
    'MARINA04.png':'16-Workbench.png','BARE05.png':'17-Entry.png','MARINA09.png':'18-Eye-level.png',
    'FEN01.png':'19-Fen.png','TIDAL01.png':'20-Tidal.png',
    'ITCH01.png':'Cover-itch-1260x1000.png','Cover-square.jpg':'Cover-square-1600.jpg','Cover-wide.jpg':'Cover-wide-1280x720.jpg'
}
inventory=[]
for src,name in listing.items():
    f=put(D/src,media/name)
    with Image.open(f) as im:
        inventory.append(f"{name}    {im.width} × {im.height}")
        if name.startswith("Cover-itch"):assert im.size==(1260,1000)
        im.verify()
for name in ['Listing-EN.md','Seller-notes.md']:put(P/name,seller/name)
(seller/'Media-index.txt').write_text('\n'.join(inventory)+'\n')
for f in ('Tests-3.6.4.json','Tests-5.0.1.json','Reimport.json','Street/Street-tests.json'):
    put(D/f,qa/Path(f).name)
for version in ('3.6.4','5.0.1'):
    test=json.loads((D/('Tests-'+version+'.json')).read_text())
    assert len(test["cases"])==9 and test["cases"][0]["triangles"]==files['Quayside.glb']['triangles']
    assert (D/('scripts'+version[0])/'addons/quayside.py').read_bytes()==(buyer/'Add-on/quayside.py').read_bytes()
for f in buyer.rglob('*.jpg'):
    with Image.open(f) as im:im.verify()
summary=['QUAYSIDE  /  MODEL BOAT WORKS     1.0.2','','Open START.html in your browser after unzipping.',
    'Open Street/Street-A.blend to extend a street. Open Scenes/Quayside.blend for the furnished shop.',
    'All five .blend files were saved in Blender 5.0.1. The optional add-on was also tested in 3.6.4.',
    'GLB sizes below are measured after import to Blender, in XYZ metres. Export is glTF 2.0, Y-up.','',
    'FILES.txt']
items=sorted(buyer_files)
for f in items:
    line=str(f.relative_to(buyer))
    if f.suffix=='.glb':
        row=files[f.name]
        line+='    '+str(row['meshes'])+' mesh(es)    '+str(row['triangles'])+' triangles    '+' × '.join(str(x) for x in row['size_m'])+' m'
    summary.append(line)
manifest=buyer/'FILES.txt'
content='\n'.join(summary)+'\n'
if not manifest.is_file() or manifest.read_text()!=content:
    manifest.write_text(content)
items.append(manifest)
# Only explicitly staged buyer files go into the archive.
pack=out/'Quayside-v1.0.2.zip'
temp=pack.with_suffix('.zip.new')
contents={f.relative_to(out).as_posix():f.read_bytes() for f in items}
require(len(contents)==38,'Buyer file count')
require(sum(n.endswith('.blend') for n in contents)==5,'Scene count')
require(sum(n.endswith('.glb') for n in contents)==22,'GLB count')
require([n for n in contents if n.endswith('.py')]==['Quayside/Add-on/quayside.py'],'Unexpected source file')
entries=contents['Quayside/FILES.txt'].decode().splitlines()
require(set(line.split('    ')[0] for line in entries[entries.index('FILES.txt'):])=={n.split('/',1)[1] for n in contents},'Inventory mismatch')
try:
    with ZipFile(temp,'w',compression=ZIP_DEFLATED,compresslevel=7) as z:
        for f in items:z.write(f,f.relative_to(out).as_posix())
    with ZipFile(temp) as z:
        require(z.testzip() is None and z.namelist()==list(contents),'Archive integrity')
        scanned=[]
        for name,data in contents.items():
            check_text(name,name)
            require(z.read(name)==data,'Byte mismatch '+name)
            if name.endswith(('.html','.txt','.md','.py','.json')):
                check_text(data.decode('utf-8'),name)
                scanned.append(name)
            if name.endswith('.glb'):
                n=struct.unpack_from('<I',data,12)[0]
                meta=json.loads(data[20:20+n])
                check_text(json.dumps(meta,ensure_ascii=False),name)
        guide=Links()
        guide.feed(z.read('Quayside/START.html').decode('utf-8'))
        guide.close()
        require(guide.languages==['en'],'Expected a single English document')
        for url in guide.urls+guide.images:
            u=urlsplit(url)
            require(not u.scheme and not u.netloc and not u.path.startswith('/'),'Nonlocal link '+url)
            if u.path:require('Quayside/'+unquote(u.path) in contents,'Missing file '+url)
            if u.fragment:require(u.fragment in guide.anchors,'Broken anchor '+url)
        require(len(guide.images)==len(set(guide.images))==7,'Expected seven unique illustrations')
        for image in guide.images:
            with Image.open(io.BytesIO(z.read('Quayside/'+image))) as im:im.load()
    temp.replace(pack)
finally:
    temp.unlink(missing_ok=True)
checks=[(pack.name,sha(pack))]+[(str(f.relative_to(out)),sha(f)) for f in items]
(qa/'SHA256.txt').write_text(''.join(f'{value}  {name}\n' for name,value in checks))
for name,expected in checks:
    require(sha(out/name)==expected,'Checksum mismatch '+name)
assets={f.relative_to(out).as_posix():sha(f) for f in items if f.suffix in ('.glb','.blend','.jpg','.png')}
assets.update({(media/name).relative_to(out).as_posix():sha(media/name) for name in listing.values()})
(qa/'Asset-hashes.json').write_text(json.dumps(assets,sort_keys=True,indent=2)+'\n')
result=dict(archive=pack.name,bytes=pack.stat().st_size,sha256=sha(pack),files=len(contents),language='English',
    scanned_text_files=scanned,glb_metadata_checked=22,images_decoded=guide.images,valid_guide_links=len(guide.urls),
    asset_checksums=len(assets),verified_checksums=len(checks),crc_check='passed')
(qa/'English-release.json').write_text(json.dumps(result,indent=2)+'\n')
(qa/'Input.sha256').write_text(sha(pack)+'  '+pack.name+'\n')
for f in [P/n for n in ('README.md','START.html','quayside.py','Listing-EN.md','Seller-notes.md')]+[f for f in (P/'dev').iterdir() if f.suffix in ('.py','.cjs')]:
    put(f,qa/'Source'/f.relative_to(P))
print(pack,pack.stat().st_size,sha(pack))
print('Buyer files',len(items),'Gallery',len(listing),'GLBs',len(files),'Images',len(guide.images),'Links',len(guide.urls))
