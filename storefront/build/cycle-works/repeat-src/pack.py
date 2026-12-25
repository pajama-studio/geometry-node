"""Create a single buyer ZIP, re-open every file, then validate the extracted tree."""
from __future__ import annotations
import csv,os,re,json,hashlib,shutil,struct,zipfile,sys,tempfile
from collections import Counter
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
from compression import zstd

T=Path(__file__).resolve().parent
O=Path(os.environ['O']).resolve()
K=O/'Wheelhouse'
V=O/'Verification'
W=Path(os.environ['W']).resolve()
Z=O/'Wheelhouse-v1.0.0.zip'
EK=W/'unpacked'
E=EK/K.name
manifest='FILES.csv'
counts={'.jpg':101,'.html':4,'.css':1,'.blend':6,'.glb':86,'.csv':8,'.py':1,'.txt':4}
private=(b'/Users/',b'/private/var/',b'/home/',b'.codex/',b'@gmail.com',b'C:\\Users\\',b'file:///',b'Google Drive/',b'/Volumes/',b'/opt/homebrew/')
han=re.compile(r'[\u3400-\u9fff\uf900-\ufaff\U00020000-\U0002ffff]')
def sha(data):
    if isinstance(data,Path):data=data.read_bytes()
    return hashlib.sha256(data).hexdigest()
def snapshot(root):
    files={}
    for f in sorted(root.rglob('*')):
        p=f.relative_to(root).as_posix()
        assert not f.is_symlink() and not f.name.startswith('.') and re.fullmatch(r'[a-zA-Z0-9\-/_.]+',p),p
        if f.is_dir():continue
        assert f.is_file() and f.suffix in counts and f.stat().st_size>0,p
        files[p]=f
    assert len(files)==len(set(s.casefold() for s in files))
    return files
class Links(HTMLParser):
    def __init__(self,body):
        super().__init__()
        self.ids=set()
        self.links=[]
        self.lang=''
        self.feed(body)
        self.close()
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        if tag=='html':self.lang=attrs['lang']
        if 'id' in attrs:
            assert attrs['id'] not in self.ids,attrs['id']
            self.ids.add(attrs['id'])
        if tag=='img':assert attrs.get('alt')
        for k in ('href','src','action','poster'):
            if k in attrs:self.links.append(attrs[k])
def validate(root):
    files=snapshot(root)
    assert Counter(x.suffix for x in files.values())==counts
    assert set(p.split('/')[0] for p in files)=={'Add-on','GLB','Guide','Plans','Scenes','START.html','Plans.html','Library.html','Cycle-Studio.html',manifest,'README.txt','ART-LICENCE.txt','STUDIO-SOFTWARE.txt'}
    assert (root/'Add-on/wheelhouse.py').read_bytes()==(T/'wheelhouse.py').read_bytes()
    assert (root/'Add-on/GPL-3.0-or-later.txt').read_bytes()==(T/'GPL-3.0-or-later.txt').read_bytes()
    art=(root/'ART-LICENCE.txt').read_text()
    assert all(a in art for a in ['personal and commercial','resell','source assets','GPL-3.0-or-later'])
    docs={}
    ascii_check=0
    for p,x in files.items():
        raw=x.read_bytes()
        if x.suffix=='.blend':
            raw=zstd.decompress(raw)
            assert raw.startswith(b'BLENDER')
        if x.suffix=='.jpg':
            assert raw.startswith(b'\xff\xd8') and raw.endswith(b'\xff\xd9')
            assert b'Exif\0\0' not in raw
        if x.suffix=='.glb':
            n,mark=struct.unpack_from('<I4s',raw,12)
            assert mark==b'JSON'
            raw=raw[20:20+n]
            data=json.loads(raw)
            assert not any('uri' in d for t in ['buffers','images'] for d in data.get(t,[]))
        assert not any(s in raw for s in private),('private path',p)
        if x.suffix not in ('.blend','.jpg'):
            content=raw.decode('utf-8')
            assert not han.search(content),p
            assert not re.search(r'working copy only|WH_TEST_KIT|bilingual|seller-notes|/Listing/|/Verification/|/Receipts/',content,re.I),p
            if x.suffix=='.html':
                docs[p]=Links(content)
                assert docs[p].lang=='en'
            ascii_check+=1
    with files[manifest].open(newline='',encoding='utf-8') as stream:
        records=list(csv.reader(stream))
    assert records==[['File','Bytes','SHA-256']]+[[p,str(f.stat().st_size),sha(f)] for p,f in files.items() if p!=manifest]
    static=fragments=dynamic=0
    for p,doc in docs.items():
        for uri in doc.links:
            k=urlsplit(uri)
            assert not k.netloc and not k.scheme and not k.query,(p,uri)
            path=unquote(k.path) or p
            assert path in files,(p,path)
            if k.fragment:
                fragments+=1
                if path=='Plans.html' and re.fullmatch(r'(Test-Loop|Hire-Row)(/[0-9]+)?',k.fragment):
                    name,*idx=k.fragment.split('/')
                    if idx:assert 1<=int(idx[0])<=(294 if name=='Test-Loop' else 322)
                    dynamic+=1
                else:assert path in docs and unquote(k.fragment) in docs[path].ids,(p,path,k.fragment)
            static+=1
    with files['Plans/Catalogue.csv'].open(newline='',encoding='utf-8') as stream:
        mods=list(csv.DictReader(stream))
        assert len(mods)==80 and len(set(row['Module'] for row in mods))==80
        assert set(row['File'] for row in mods)=={p for p in files if p.startswith('GLB/Parts/')}
        assert set('Guide/Parts/'+row['Module']+'.jpg' for row in mods)=={p for p in files if p.startswith('Guide/Parts/')}
        for row in mods:
            assert int(row['Bytes'])==files[row['File']].stat().st_size
            assert row['Module'] in docs['Library.html'].ids
    return dict(file_counts=counts,text_and_glb_json_checked=ascii_check,html_documents=sorted(docs),valid_local_references=static,
            valid_fragments=fragments,valid_plan_deep_links=dynamic,external_html_references=0,han_matches_in_text=0,
            private_path_matches=0,file_index_entries=len(records)-1,missing_or_extra_modules=0,case_conflicts=0)
def seal():
    assert K.name=='Wheelhouse' and K.is_dir() and EK!=K
    source=snapshot(K)
    with (K/manifest).open('w',newline='',encoding='utf-8') as stream:
        csv.writer(stream).writerows([['File','Bytes','SHA-256']]+[[a,b.stat().st_size,sha(b)] for a,b in source.items() if a!=manifest])
    validate(K)
    files=snapshot(K)
    with tempfile.TemporaryDirectory(dir=W) as tmp:
        dst=Path(tmp)/Z.name
        with zipfile.ZipFile(dst,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
            for name,f in files.items():
                entry=zipfile.ZipInfo(K.name+'/'+name,(2026,12,17,12,0,0))
                entry.external_attr=0o100644<<16
                entry.create_system=3
                z.writestr(entry,f.read_bytes(),compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
        with zipfile.ZipFile(dst,'r') as z:
            assert z.testzip() is None
            assert z.namelist()==[K.name+'/'+name for name in files]
            for name,f in files.items():assert sha(z.read(K.name+'/'+name))==sha(f)
            z.extractall(tmp)
        validate(Path(tmp)/K.name)
        EK.mkdir(exist_ok=True)
        if E.exists():
            assert not E.is_symlink() and E.resolve().parent==EK and EK.parent==W
            (EK/K.name).rename(Path(tmp)/'previous-extraction')
        (Path(tmp)/K.name).rename(E)
        # On a different device, stage a local temporary copy for the atomic rename.
        temp=O/(Z.name+'.part')
        shutil.copyfile(dst,temp)
        assert sha(temp)==sha(dst)
        os.replace(temp,Z)
def attest():
    assert set(O.glob('*.zip'))=={Z}
    source=snapshot(K);copy=snapshot(E)
    assert set(source)==set(copy)
    assert all(sha(f)==sha(copy[p]) for p,f in source.items())
    report=validate(E)
    with zipfile.ZipFile(Z,'r') as z:
        assert z.testzip() is None
        assert z.namelist()==[K.name+'/'+name for name in source]
        assert all(sha(z.read(K.name+'/'+p))==sha(f) for p,f in source.items())
    report.update(file=Z.name,bytes=Z.stat().st_size,MiB=round(Z.stat().st_size/2**20,3),sha256=sha(Z),entries=len(source),
            expanded_bytes=sum(p.stat().st_size for p in source.values()),catalogue_sha256=sha(E/'Plans/Catalogue.csv'),
            index_sha256=sha(E/manifest),crc_errors=0,staging_extracted_sha_mismatches=0,archive_payload_sha_mismatches=0)
    (V/'Archive.json').write_text(json.dumps(report,indent=2)+'\n')
    (V/'Buyer-SHA256.txt').write_text(sha(Z)+'  '+Z.name+'\n')
    print(report['file'],report['bytes'],report['MiB'],'MiB',report['entries'],'files',report['valid_local_references'],'links')
    print(report['sha256'])
if __name__=='__main__':
    if sys.argv[-1]!='verify':seal()
    attest()

