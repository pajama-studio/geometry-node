"""Assemble a single direct-sale archive and verify a clean extracted copy."""
import os,re,csv,json,zipfile,sys,hashlib,shutil,tempfile
from pathlib import Path
from html.parser import HTMLParser
from compression import zstd
from urllib.parse import unquote,urlsplit
from collections import Counter
from guide import HERE,BASE,KIT,build_guide,info,version
WORK=Path(os.environ.get('MD_WORK',HERE.parent/'build'/'market-1.1')).resolve()
CHECK=BASE/'Verification'
SHA=lambda b:hashlib.sha256(b).hexdigest()
def digest(p):return SHA(p.read_bytes())

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.paths=[]
        self.fragments=[]
        self.ids=set()
        self.tag_count=Counter()
    def handle_starttag(self,tag,attrs):
        vals=dict(attrs)
        self.tag_count[tag]+=1
        if 'id' in vals:
            assert vals['id'] not in self.ids,vals['id']
            self.ids.add(vals['id'])
        if tag=='html':assert vals['lang']=='en'
        if tag=='img':
            assert 'alt' in vals
            self.paths.append(vals['src'])
        if tag=='a':
            val=vals['href']
            if val.startswith('#'):self.fragments.append(val[1:])
            else:self.paths.append(val)
        if tag=='script':assert 'src' not in vals

def listing(folder):
    return sorted(p.relative_to(folder).as_posix() for p in folder.rglob('*') if p.is_file())

def files_and_sha():
    files=sorted(set(listing(KIT))|{'FILES.txt','SHA256SUMS.txt'})
    (KIT/'FILES.txt').write_text(
        'MARKET DAY   /   002   /   1.1.0\n\nStart with START.html after extracting this folder.\n'
        'All paths below are relative to Market-Day.\n'
        'SHA256SUMS.txt covers every file except the checksum list itself.\n\n'+'\n'.join(files)+'\n')
    (KIT/'SHA256SUMS.txt').write_text(''.join(digest(KIT/q)+'  '+q+'\n' for q in files if q!='SHA256SUMS.txt'))
    return files

def private_paths(p):
    blob=p.read_bytes()
    if p.suffix=='.blend':
        blob=zstd.decompress(blob)
        assert blob.startswith(b'BLENDER'),p
    assert not any(needle in blob for needle in [b'/Users/',b'/home/',b'/private/var/',b'@gmail.',b'.codex/worktrees']),p
    if p.suffix=='.png':
        pos=8
        while pos<len(blob):
            length=int.from_bytes(blob[pos:pos+4],'big')
            assert blob[pos+4:pos+8] not in (b'tEXt',b'iTXt',b'zTXt',b'eXIf'),p
            pos+=length+12
        assert pos==len(blob),p

def sanity(folder):
    files=listing(folder)
    suffixes=Counter(Path(q).suffix for q in files)
    assert suffixes['.blend']==12 and suffixes['.glb']==268 and suffixes['.py']==1
    assert suffixes['.csv']==13 and suffixes['.html']==1 and suffixes['.jpg']==314,suffixes
    assert suffixes['.txt']==4 and sum(suffixes.values())==613,suffixes
    assert len(set(f.casefold() for f in files))==len(files)
    text_count=0
    for q in files:
        p=folder/q
        assert p.stat().st_size>0 and q.isascii() and all(not f.startswith('.') for f in p.parts[-len(Path(q).parts):])
        assert not any(s in q for s in ['Verification/','Listing/','Seller','Study','__pycache__','.blend1','Source/'])
        if p.suffix in ('.html','.txt','.py','.csv'):
            text=p.read_text()
            assert not re.search(r'[\u3000-\u303f\u3400-\u9fff\uf900-\ufaff]|bilingual|chinese|/Users/|/private/|@gmail',text,re.I),q
            text_count+=1
        if p.suffix in ('.glb','.blend','.jpg'):
            private_paths(p)
    assert (folder/'FILES.txt').read_text().strip().split('\n')[-len(files):]==files
    checked=[]
    for s in (folder/'SHA256SUMS.txt').read_text().splitlines():
        sha,q=s.split('  ',1)
        assert digest(folder/q)==sha
        checked.append(q)
    assert set(checked)==set(files)-{'SHA256SUMS.txt'}
    html=(folder/'START.html').read_text()
    assert '[[INDEX]]' not in html and 'https://' not in html and 'http://' not in html
    links=Links()
    links.feed(html)
    for path in links.paths:
        parsed=urlsplit(path)
        assert not parsed.scheme and not parsed.netloc and not path.startswith('/')
        assert unquote(parsed.path) in files,path
    assert all(target in links.ids for target in links.fragments)
    missing=[n for n in files if n not in links.paths and n.endswith(('.jpg','.glb','.blend','.csv','.py','.txt'))]
    assert not missing,missing[:24]
    with (folder/'PARTS.csv').open(newline='') as f:
        records=list(csv.DictReader(f))
    assert len(records)==256
    assert len({r['Module'] for r in records})==256
    assert len({r['Family'] for r in records})==18
    assert sorted(p.stem for p in (folder/'Scenes').glob('*.blend'))==sorted(p.stem for p in (folder/'GLB').glob('*.glb'))==sorted(p.stem for p in (folder/'Plans').glob('*.csv'))
    for r in records:
        p=folder/r['Standalone GLB']
        assert p.stem==r['Module'] and p.stat().st_size==int(r['GLB bytes'])
        assert int(r['Triangles'])==info['library'][r['Module']]['triangles']
    art=(folder/'ART-LICENCE.txt').read_text()
    assert 'commercial' in art and 'may not resell' in art and 'GPL-3.0-or-later' in art
    return dict(counts=dict(suffixes),files=len(files),checked_texts=text_count,
        media_and_file_links=len(links.paths),internal_anchors=len(links.fragments),
        missing_links=0,verified_checksums=len(checked),language='English',inventory_entries=len(records))

def build_zip():
    build_guide()
    files=files_and_sha()
    reference=sanity(KIT)
    publication=[p for p in (BASE/'Listing').rglob('*') if p.is_file()]
    assert len(publication)==42
    for file in publication:
        private_paths(file)
        if file.suffix=='.md':
            assert not re.search(r'[\u3000-\u303f\u3400-\u9fff\uf900-\ufaff]|bilingual|chinese|@gmail|\$18\b',file.read_text(),re.I)
            for link in re.findall(r'\]\(([^)]+)\)',file.read_text()):
                if not link.startswith('https://'):assert (file.parent/link).is_file(),link
    zipname='Market-Day-v'+version+'.zip'
    zipfile_path=BASE/zipname
    WORK.mkdir(exist_ok=True,parents=True)
    with tempfile.TemporaryDirectory(dir=WORK) as tmp:
        z=Path(tmp)/zipname
        with zipfile.ZipFile(z,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=7) as f:
            for q in files:
                data=(KIT/q).read_bytes()
                zinfo=zipfile.ZipInfo('Market-Day/'+q,(2026,12,15,12,0,0))
                zinfo.create_system=3
                zinfo.external_attr=0o100644<<16
                f.writestr(zinfo,data,compress_type=zipfile.ZIP_DEFLATED,compresslevel=7)
        with zipfile.ZipFile(z) as f:
            assert f.testzip() is None and len(f.namelist())==len(files)
            assert all(n.startswith('Market-Day/') and '..' not in n for n in f.namelist())
            f.extractall(tmp)
        unpacked=Path(tmp)/'Market-Day'
        assert sanity(unpacked)==reference
        assert all(digest(unpacked/q)==digest(KIT/q) for q in files)
        staged=WORK/'extracted'
        staged.mkdir(exist_ok=True)
        clean_copy=staged/'Market-Day'
        if clean_copy.exists():
            assert clean_copy.is_dir() and not clean_copy.is_symlink()
            assert (clean_copy/'FILES.txt').read_text().startswith('MARKET DAY   /   002')
            shutil.rmtree(clean_copy)
        unpacked.rename(clean_copy)
        shutil.copy2(z,zipfile_path)
    reference.update(portability_check=dict(files_in_archive=len(files),listing_files=len(publication),decompressed_blend_files=12,
                    absolute_home_paths_found=0),zip=zipname,zip_bytes=zipfile_path.stat().st_size,
                    expanded_bytes=sum((KIT/q).stat().st_size for q in files),
                    sha256=digest(zipfile_path),zip_crc='PASS',extracted_copy_matches=True,
                    under_100_MiB=zipfile_path.stat().st_size<100*1024*1024)
    (BASE/(zipname+'.sha256')).write_text(reference['sha256']+'  '+zipname+'\n')
    (CHECK/'Archive.json').write_text(json.dumps(reference,indent=2))
    print(json.dumps(reference,indent=2))

if __name__=='__main__':build_zip()
