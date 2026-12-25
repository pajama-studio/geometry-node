"""Package the complete collection. Only the public directory enters the buyer ZIP."""
import os,re,csv,json,zipfile,sys,hashlib,shutil,tempfile,struct
from pathlib import Path
from collections import Counter
from compression import zstd
from urllib.parse import unquote,urlsplit
from html.parser import HTMLParser
from atlas import *
from guide import make_guide
VERSION=read('Build')['version']

ZIPNAME='Room-to-Talk-v'+VERSION+'.zip'
PLAIN='Room-to-Talk'
ZFILE=PARENT/ZIPNAME
EXTRACT=WORK/'Extracted'
STAGED=EXTRACT/PLAIN
COUNTS={'.glb':413,'.blend':13,'.html':2,'.csv':14,'.jpg':430,'.js':6,'.css':2,'.txt':6,'.py':1}
DENY=re.compile(r'[\u3000-\u303f\u3400-\u9fff\uf900-\ufaff]|bilingual|chinese|/Users/|/private/var/|@gmail|\$18\b',re.I)
def paths(root):
    return sorted(p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file())
def digest(b):return hashlib.sha256(b).hexdigest()
def clean():
    cache=ADDON/'__pycache__'
    if cache.is_dir():
        for f in cache.glob('room_to_talk.cpython-*.pyc'):f.unlink()
        cache.rmdir()
    for f in KIT.rglob('.DS_Store'):f.unlink()
def manifest():
    files=sorted(set(paths(KIT))|{'FILES.txt','SHA256SUMS.txt'})
    (KIT/'FILES.txt').write_text(
        'ROOM TO TALK   /   PAJAMA MINIATURES   /   '+VERSION+'\n\n'
        'Extract the entire Room-to-Talk folder and open START.html.\n'
        'For a first render open Practice/First-Visit.blend and press F12.\n'
        'For individual models use the Parts folders or Library/Index.csv.\n'
        'The browser and Blender tools are both optional.\n\n'
        'This list is relative to the Room-to-Talk folder.\n'
        'SHA256SUMS.txt covers each file except the checksum list itself.\n\n'+'\n'.join(files)+'\n')
    (KIT/'SHA256SUMS.txt').write_text(''.join(hashfile(KIT/q)+'  '+q+'\n' for q in files if q!='SHA256SUMS.txt'))
    return files
class Pages(HTMLParser):
    def __init__(self,source):
        super().__init__()
        self.urls=[];self.ids=set();self.source=source
    def handle_starttag(self,t,attrs):
        a=dict(attrs)
        if 'id' in a:
            assert a['id'] not in self.ids,(self.source,a['id'])
            self.ids.add(a['id'])
        if t=='html':assert a.get('lang')=='en'
        if t=='img':assert 'alt' in a
        for key in ('src','href','poster','action'):
            if key in a and a[key]:self.urls.append(a[key])
def check_links(root,files):
    pages={}
    for title in ('START.html','Builder/index.html'):
        doc=Pages(title)
        doc.feed((root/title).read_text())
        pages[title]=doc
    seen={'START.html','Builder/Models/library.js'}
    assert 'Models/library.js' in (root/'Builder/studio.js').read_text()
    allparts=set()
    recipes=read('Recipes')
    visited=Counter()
    anchors=[]
    for title,page in pages.items():
        for address in page.urls:
            u=urlsplit(address)
            assert not u.scheme and not u.netloc and not u.query and not address.startswith('/'),address
            target=(root/title).parent/unquote(u.path) if u.path else root/title
            norm=target.resolve().relative_to(root.resolve()).as_posix()
            assert norm in files,(address,norm)
            seen.add(norm)
            if not u.fragment:continue
            ref=unquote(u.fragment)
            if norm=='Builder/index.html' and '=' in ref:
                kind,arg=ref.split('=',1)
                if kind=='room':assert arg in recipes['themes']
                elif kind=='practice':assert arg in recipes['presets'] or arg in ['Row1','Row2','Row3','Row4']
                elif kind=='part':
                    assert arg in recipes['parts']
                    allparts.add(arg)
                else:raise AssertionError(address)
                visited[kind]+=1
            else:
                assert norm in pages and ref in pages[norm].ids,(norm,ref)
                anchors.append(address)
    missing=sorted(set(files)-seen)
    assert not missing,missing[:12]
    assert len(allparts)==400 and visited['room']>=8 and visited['practice']>=4,visited
    return dict(urls=sum(len(p.urls) for p in pages.values()),files_reached=len(seen),broken=0,anchors=len(anchors),routes=dict(visited))
def file_check(p):
    b=p.read_bytes()
    if p.suffix=='.blend':
        b=zstd.decompress(b)
        assert b.startswith(b'BLENDER'),p
    if p.suffix=='.jpg':
        assert b[:2]==b'\xff\xd8' and b[-2:]==b'\xff\xd9' and b'Exif\x00\x00' not in b and b'http://ns.adobe.com/' not in b,p
    if p.suffix=='.glb':
        magic,version,total,chunk,kind=struct.unpack('<4sIII4s',b[:20])
        assert magic==b'glTF' and version==2 and total==len(b) and kind==b'JSON'
        doc=json.loads(b[20:20+chunk])
        assert len(doc['buffers'])==1 and 'uri' not in doc['buffers'][0]
        assert doc.get('meshes') and not any(doc.get(k) for k in ['animations','skins','cameras','images','textures']),p
        assert not DENY.search(json.dumps(doc,ensure_ascii=False)),p
    if p.suffix in ('.html','.txt','.csv','.js','.css','.py','.md'):
        text=b.decode('utf-8')
        assert not DENY.search(text),p
        if p.suffix in ('.js','.html','.css'):
            assert not re.search(r'https?://(?!www\.w3\.org/2000/svg)',text),p
    assert not any(term in b for term in (b'/Users/',b'/home/',b'/private/var/',b'@gmail.',b'.codex/worktrees')),p
def compare(root):
    files=paths(root)
    sums=(root/'SHA256SUMS.txt').read_text().splitlines()
    listed=(root/'FILES.txt').read_text().splitlines()[-len(files):]
    assert listed==files
    assert len(sums)==len(files)-1
    checks={}
    for line in sums:
        h,q=line.split('  ',1)
        assert q not in checks and q in listed,q
        checks[q]=h
    assert set(checks)==set(files)-{'SHA256SUMS.txt'}
    for q in files:
        if q in checks:assert hashfile(root/q)==checks[q],q
    return len(checks)
def validate(root,ready=True):
    files=paths(root)
    hist=Counter(Path(q).suffix for q in files)
    assert hist==COUNTS,hist
    assert len(set(q.casefold() for q in files))==len(files)
    for q in files:
        p=root/q
        assert not p.is_symlink() and p.stat().st_size and q.isascii() and 0<len(q)<160 and not any(t.startswith('.') for t in Path(q).parts)
        assert not any(n in q for n in ('Source/','__pycache__','Listing/','Studies/','Verification/','.blend1','Seller'))
        file_check(p)
    links=check_links(root,files)
    book=read('Build')
    parts=book['library']
    entries=list(csv.DictReader((root/'Library/Index.csv').open(newline='')))
    assert len(entries)==400==len({r['Module'] for r in entries})==len({p['signature'] for p in parts.values()})
    themes=Counter(r['Set'] for r in entries)
    assert sorted(themes.values())==[40]*8+[80]
    expected=set()
    for item in entries:
        key=item['Module'];row=parts[key]
        src=item['GLB path from START']
        assert src==row['path'] and Path(src).stem==key and (root/src).stat().st_size==int(item['GLB bytes'])==row['bytes']
        assert row['triangles']==int(item['Triangles'])
        assert row['description']==item['Description'] and row['theme']==item['Set'] and row['category']==item['Category']
        expected.add(src)
        icon='Guide/Parts/'+key+'.jpg'
        assert icon in files,icon
        if ready:assert (WORK/'icons'/(key+'.png')).is_file()
    for key,stem in book['path'].items():
        record=book[key]
        with (root/(stem+'.csv')).open(newline='') as fp:
            rows=list(csv.DictReader(fp))
        assert len(rows)==record['parts'] and Counter(r['Module'] for r in rows)==record['placements'],key
        assert sum(int(r['Triangles']) for r in rows)==record['placed_triangles']
        for ext in ('blend','glb'):
            src=stem+'.'+ext
            assert (root/src).stat().st_size==record[ext+'_bytes']
        expected.add(stem+'.glb')
    assert expected=={n for n in files if n.endswith('.glb')}
    app=json.loads((root/'Builder/atlas.js').read_text().split('globalThis.RT_DATA = ')[1].strip().removesuffix(';'))
    assert app['catalogueSHA']==hashfile(root/'Library/Catalogue.glb') and set(app['items'])==set(parts)
    assert app['catalogueBytes']==(root/'Library/Catalogue.glb').stat().st_size
    for fn in ('Builder','Add-on'):
        assert hashfile(root/fn/'GPL-3.0-or-later.txt')==hashfile(ROOT/'GPL-3.0-or-later.txt')
    art=(root/'ART-LICENCE.txt').read_text()
    assert 'commercial' in art and 'may not resell' in art and 'GPL-3.0-or-later' in art
    if ready:
        guide_images={p.stem for p in (root/'Guide/Photos').glob('*.jpg')}
        press={p.stem for p in (WORK/'shoot').glob('*.png') if p.stem in guide_images}
        assert len(guide_images)==22 and guide_images-press=={'Studio','Plan'}
        assert all((WORK/'UI'/(key+'.png')).exists() for key in guide_images-press)
    assert hashfile(ADDON/'room_to_talk.py')==read('Install-test')['source_sha256']
    assert hashfile(root/'ART-LICENCE.txt')==hashfile(ROOT/'ART-LICENCE.txt')
    assert len(read('Reopen-and-import')['glb'])==len(read('Independent-import')['shipped'])==413
    assert not any(hashfile(root/q)!=record['sha256'] for q,record in read('Independent-import')['shipped'].items())
    assert all(not read(k)['errors'] for k in ('Studio-interface','Guide-interface'))
    return dict(counts=dict(hist),files=len(files),unpacked_bytes=sum((root/f).stat().st_size for f in files),
                links=links,sha256_matches=compare(root),standalone=len(parts),unique_geometry_signatures=400,sets=dict(themes),language='English')
def build_archive():
    clean()
    make_guide()
    files=manifest()
    info=validate(KIT,ready='--preflight' not in sys.argv)
    print('Verified',info,flush=True)
    if '--preflight' in sys.argv:return
    WORK.mkdir(parents=True,exist_ok=True)
    EXTRACT.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=WORK) as temp:
        ziptemp=Path(temp)/ZIPNAME
        with zipfile.ZipFile(ziptemp,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=7) as f:
            for q in files:
                store=q.endswith(('.blend','.jpg'))
                f.write(KIT/q,PLAIN+'/'+q,compress_type=zipfile.ZIP_STORED if store else zipfile.ZIP_DEFLATED,compresslevel=None if store else 7)
        with zipfile.ZipFile(ziptemp) as f:
            assert f.namelist()==[PLAIN+'/'+q for q in files]
            assert f.testzip() is None
            f.extractall(temp)
        unzipped=Path(temp)/PLAIN
        assert validate(unzipped)==info
        assert hashfile(unzipped/'SHA256SUMS.txt')==hashfile(KIT/'SHA256SUMS.txt')
        info.update(file=ZIPNAME,bytes=ziptemp.stat().st_size,sha256=hashfile(ziptemp),crc_failures=0,clean_extraction=True)
        if STAGED.exists():
            assert STAGED.parent==WORK/'Extracted' and STAGED.name=='Room-to-Talk' and not STAGED.is_symlink()
            shutil.rmtree(STAGED)
        os.replace(unzipped,STAGED)
        shutil.copyfile(ziptemp,ZFILE)
        assert hashfile(ZFILE)==info['sha256']
        (PARENT/(ZIPNAME+'.sha256')).write_text(info['sha256']+'  '+ZIPNAME+'\n')
    save('Package',info)
    print('Archive',info['bytes'],info['sha256'],flush=True)
if __name__=='__main__':build_archive()

