"""Verify the precise buyer payload, seal one archive and independently reread its extracted contents."""
from pathlib import Path
from collections import Counter
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import compression.zstd as zstd
import os,sys,json,hashlib,re,struct,zipfile,wave,csv,base64,gzip,shutil
sys.path.insert(0,str(Path(__file__).resolve().parent))
from prepare import album,root,qa,work,out,data,digest,base_sources
base=data(qa/'Baseline.json')
layers=data(qa/'Extended.json')
assert len(layers)==602 and set(layers)>set(base)
changed={k:layers[k]for k in base if layers[k]!=base[k]}
assert set(changed)=={'Town-at-Work/Walk-Cycles.blend','Town-at-Work/SHA256SUMS.txt'}|{'Duets/'+k for k in ('Cast.js','Stage.js','Library.js','START.html','Notes.txt','Supplement.css','SHA256SUMS.txt')}
assert changed['Town-at-Work/Walk-Cycles.blend']==data(qa/'Foot-controls.json')['output']==data(qa/'Stride.json')['studio']
manifest='SHA256SUMS.txt'
def paths():
    extra=set('''Director/town_duets.py Director/Guide.txt Director/GPL-3.0-or-later.txt
    START.html LICENCE.txt OPEN-ME.txt Media/On-the-landing.jpg Media/All-100.jpg Media/Duets.jpg
    In-Motion/Index.html In-Motion/Performance-notes.txt In-Motion/Cues.csv
    Town-at-Work-All-100.mp4 Town-at-Work-16-Duets.mp4'''.split())
    for i in range(1,21):
        for ext in ['jpg','mp4']:extra.add('In-Motion/Clips/Shift-%02d.%s'%(i,ext))
    for i in range(1,17):
        extra.add('In-Motion/Scenes/Scene-%02d.mp4'%i)
        extra.add('In-Motion/Sound/Scene-%02d.wav'%i)
    assert len(extra)==86 and not (extra&set(layers)) and len(base)==532
    return set(layers)|extra
planned=paths()
def portable(rel):
    v=Path(rel)
    assert rel and not v.is_absolute()and str(v)==rel and '..'not in v.parts
    assert len(rel)<190 and all(re.fullmatch(r'[a-zA-Z0-9][a-zA-Z0-9+._-]*',p)for p in v.parts),rel
    return rel
def filelist(folder):
    result=set()
    for p in folder.rglob('*'):
        assert not p.is_symlink(),p
        if not p.is_file()or p.name=='.DS_Store':continue
        result.add(portable(p.relative_to(folder).as_posix()))
    assert len({t.casefold()for t in result})==len(result)
    return result
def checksum_file(path):
    x={}
    for line in path.read_text().splitlines():
        d,rel=line.split('  ',1);portable(rel)
        assert re.fullmatch('[a-f0-9]{64}',d) and rel not in x
        x[rel]=d
    return x
def signed(folder):
    return {rel:digest(folder/rel)for rel in sorted(filelist(folder)-{manifest})}
def compare(table):
    for rel,sha in layers.items():assert table.get(rel)==sha,'unapproved change '+rel
def matches(folder,table):
    for payload in ('Town-at-Work','Duets'):
        check=checksum_file(folder/payload/manifest)
        frame={rel.split('/',1)[1]:md for rel,md in table.items()if rel.startswith(payload+'/') and rel!=payload+'/'+manifest}
        assert check==frame,(payload,len(check),len(frame))
    assert digest(folder/'Director/town_duets.py')==data(qa/'Installer.json')['hash']==data(qa/'Director-match.json')['sha256']
    assert len({digest(f)for f in folder.rglob('*GPL-3.0-or-later.txt')})==1
    return True
class Page(HTMLParser):
    def __init__(self,path):
        super().__init__();self.links=[];self.ids=set();self.en=False;self.src=path;self.feed(path.read_text());self.close()
        assert self.en,path
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='html':self.en=a.get('lang')=='en'
        if a.get('id'):
            assert a['id']not in self.ids,(self.src,a['id'])
            self.ids.add(a['id'])
        for key in ('src','href','poster'):
            if key in a:
                assert a[key],(self.src,key)
                self.links.append(a[key])
def links(folder,table,pilot):
    docs={path:Page(path)for path in folder.rglob('*.html')};result={}
    assert len(docs)==6
    for src,p in docs.items():
        rel=src.relative_to(folder).as_posix()
        for raw in p.links:
            url=urlsplit(raw)
            assert not url.scheme and not url.netloc and not url.path.startswith('/')and '\\' not in url.path,raw
            dest=(src.parent/unquote(url.path)).resolve() if url.path else src
            key=dest.relative_to(folder.resolve()).as_posix()
            assert key in table or pilot and key in planned,(rel,raw,key)
            if url.fragment:assert dest in docs and url.fragment in docs[dest].ids,(rel,raw,key)
        result[rel]=len(p.links)
    return result
def inspect(f):
    ext=f.suffix
    raw=zstd.open(f,'rb').read() if ext=='.blend'else f.read_bytes()
    if ext=='.blend':assert raw.startswith(b'BLENDER')
    if ext=='.glb':
        magic,v,total,n,tag=struct.unpack_from('<4s3I4s',raw)
        assert magic==b'glTF' and v==2 and total==len(raw)and tag==b'JSON'
        doc=json.loads(raw[20:20+n]);assert len(doc['buffers'])==1 and 'uri'not in doc['buffers'][0]
        assert not doc.get('images')
        raw=raw[20:20+n]
    if ext=='.py':compile(raw.decode(),f.name,'exec')
    if ext in {'.html','.txt','.js','.py','.json','.css','.csv','.glb'}:
        text=raw.decode('utf-8-sig')
        assert not re.search(r'[\u3400-\u9fff\u3040-\u30ff]|中文|双语|zh-cn|zh-hans|bilingual',text,re.I),f
    if ext in {'.html','.txt','.js','.py','.json','.css','.csv','.glb','.blend'}:
        for token in (b'/Users/',b'/private/var/',b'.codex/',b'@gmail.com',b'2026-12-13/realtime-',b'drive.google.com',b'files.gumroad.com',b'BEGIN PRIVATE KEY',b'.aws/'):
            assert token not in raw,(token,f)
    if ext=='.wav':
        with wave.open(str(f),'rb')as a:
            assert (a.getframerate(),a.getnchannels(),a.getsampwidth())==(48000,2,2)
            assert a.getnframes()==48000*(9 if 'One-More-Turn'in f.parts else 4)
def crosscheck(folder,entries,pilot):
    native=data(album/'Duet-checks/Native.json')
    assert entries['Duets/Duets.blend']==native['sha256']
    source=data(folder/'Town-at-Work/Catalogue.json')['roles']
    assert len(source)==len(set(r['job'] for r in source))==100
    pairs=data(album/'Duet-checks/Exports.json')['cases'][:16]
    catalogue=list(csv.DictReader((folder/'Town-at-Work/Catalogue.csv').open(encoding='utf-8-sig')))
    for i,(r,row)in enumerate(zip(source,catalogue,strict=True),1):
        assert all(str(r[k])==v for k,v in row.items()),(i,row)
        assert r['number']==i
        for key in ('model','prop','filename','motion_file','icon'):assert 'Town-at-Work/'+r[key]in entries
        model=folder/'Town-at-Work'/r['model']
        assert digest(model)==r['sha256']
        packed=(folder/'Duets/People'/('%03d.js'%i)).read_text()
        prefix='LocalCast.accept(%d,"'%i
        assert packed.startswith(prefix)and packed.endswith('");\n')
        assert gzip.decompress(base64.b64decode(packed[len(prefix):-4],validate=True))==model.read_bytes()
    more=data(qa/'Stories/Native.json')
    assert entries['Duets/Rehearsals.blend']==more['sha256']==data(qa/'Stories/Readback.json')['source']
    stories=list(csv.DictReader((folder/'Duets/Stories.csv').open(encoding='utf-8-sig')))
    fifty=data(qa/'Stories/Exports.json')['cases']
    assert len(stories)==len(fifty)==50 and fifty[:16]==pairs
    assert sorted(int(r[k]) for r in stories for k in ('number_a','number_b'))==list(range(1,101))
    presets=data(qa/'Inputs.json')['presets']
    for i,(r,c,p,d)in enumerate(zip(stories,fifty,native['scenes']+more['scenes'],presets,strict=True),1):
        assert [r['title'],r['code'],r['story']]==d and c['title']==r['title']
        assert r['scene']=='%02d'%i and r['native_scene']==p['scene'] and r['native_file']==('Duets.blend'if i<=16 else 'Rehearsals.blend')
        assert entries['Duets/'+r['glb']]==c['sha256'] and 'Duets/'+r['still']in entries
        assert int(r['mark_a'])==p['actor_a_frame'] and int(r['mark_b'])==p['actor_b_frame']
        for x,k in [('a','left'),('b','right')]:
            a=source[c[k]-1]
            assert int(r['number_'+x])==a['number'] and r['role_'+x]==a['job'] and r['name_'+x]==a['person']
    audio=data(qa/'Duet-sound.json')['scenes']
    cues=list(csv.DictReader((folder/'In-Motion/Cues.csv').open(encoding='utf-8-sig')))
    assert len(cues)==len(audio)==len(pairs)==16
    for i,(row,p,s,b)in enumerate(zip(cues,pairs,native['scenes'],audio,strict=True),1):
        assert row['scene']=='%02d'%i and row['title']==p['title'] and int(row['clip_in_seconds'])==4*(i-1)
        for k in ('mp4','wav','glb','still','native_file'):assert row[k] in entries or pilot and row[k]in planned
        assert digest(folder/row['glb'])==p['sha256']
        assert digest(folder/row['wav'])==b['hash']
        assert [int(row['mark_a']),int(row['mark_b'])]==[s['actor_a_frame'],s['actor_b_frame']]==b['markers']
        assert [int(t)for t in row['director_code'].split('/')]==[p[k]for k in ('left','right','delay','angle','extra')]
        for x,side in [('a','left'),('b','right')]:
            actor=source[p[side]-1]
            assert row['name_'+x]==actor['person'] and row['role_'+x]==actor['job'] and int(row['actor_'+x])==actor['number']
    saved=list(csv.DictReader((folder/'One-More-Turn/Positions.csv').open(encoding='utf-8-sig')))
    assert len(saved)==5 and all('One-More-Turn/'+k['File']in entries for k in saved)
    assert {k.split('/')[-1]for k in entries if k.endswith('.py')}=={'town_at_work.py','town_duets.py'}
    if pilot:return
    screen=data(qa/'Studio.json')
    assert screen['entry']==entries['START.html'] and screen['cues']==100 and screen['animatedPairs']==16
    assert not screen['errors'] and not screen['external']
    movie=data(qa/'Duet-film.json')
    assert movie['source']==entries['Duets/Duets.blend'] and movie['film']['sha256']==entries['Town-at-Work-16-Duets.mp4']
    assert movie['film']['frames']==1536
    for row,scene in zip(cues,movie['scenes'],strict=True):
        assert entries[row['mp4']]==scene['scene']['sha256'] and entries[row['wav']]==scene['source']['sound']
    allcast=data(album/'All-100-motion-checks.json')
    assert entries['Town-at-Work-All-100.mp4']==allcast['film']['sha256'] and allcast['film']['frames']==1920
    for i,r in enumerate(allcast['chapters'],1):
        assert entries['In-Motion/Clips/Shift-%02d.mp4'%i]==r['loop']['sha256']
        assert entries['Town-at-Work/'+r['source']['file']]==r['source']['sha256']
        assert entries['In-Motion/Clips/Shift-%02d.jpg'%i]==digest(album/'In-Motion/Clips'/('Shift-%02d.jpg'%i))
    assert data(qa/'Contacts.json')['flags']==0 and data(qa/'Stories/Contacts.json')['flags']==0
    assert len(data(qa/'Stories/Camera-rays.json')['scenes'])==34 and all(not e['events']for e in data(qa/'Stories/Camera-rays.json')['scenes'])
    stage=data(qa/'Story-viewer.json')
    assert stage['entry']==entries['Duets/START.html'] and stage['downloads']==50 and stage['actors']==100 and stage['passed']
    assert data(qa/'Installer-precision.json')['verified'] and data(qa/'Installer-precision.json')['walk_panel']['source']==entries['Town-at-Work/Walk-Cycles.blend']
    assert data(qa/'Subframes.json')['updated_walks'] and not data(qa/'Subframes.json')['issues']
    assert data(qa/'Soles.json')['passed'] and data(qa/'Stride.json')['exact_count']==100
    frames=data(qa/'Cast-camera.json')
    assert frames['camera_script']==digest(Path(os.environ['D'])/'repair/cast_reel.py')
    assert len(frames['items'])==100 and all(not t['events']for t in frames['items'])
    assert len(data(qa/'Camera-rays.json')['scenes'])==16 and all(not t['events']for t in data(qa/'Camera-rays.json')['scenes'])
    assert data(qa/'Director-match.json')['people']==100
    assert data(qa/'Independent.json')['by_folder']=={'Duets':50,'One-More-Turn':6,'Town-at-Work':200}
def confirm(path,pilot=False):
    entries=signed(path);compare(entries);matches(path,entries)
    extra=set(entries)-planned
    missing=planned-set(entries)
    print('FILES',len(entries),'EXTRA',len(extra),'MISSING',len(missing),flush=True)
    assert not extra,extra
    allowed=lambda p:p.endswith('.mp4')or p.startswith('In-Motion/Clips/')or p=='Media/Duets.jpg'
    assert not missing or pilot and all(allowed(p)for p in missing),missing
    result=links(path,entries,pilot)
    for k in entries:inspect(path/k)
    crosscheck(path,entries,pilot)
    print('HTML',sum(result.values()),'BASE',len(base),'CAST',100,flush=True)
    return entries,result
def verify_sources():
    assets=[]
    for file,prefix,installed,n,tag in base_sources():
        assert digest(file)==tag
        with zipfile.ZipFile(file)as z:
            files=[p for p in z.namelist()if not p.endswith('/')]
            assert len(files)==n
            for key in files:
                rel=Path(key).relative_to(prefix).as_posix()
                assert digest(z.read(key))==base[installed+'/'+rel]
        assets.append(dict(name=file.name,files=n,sha256=tag))
    return assets
def zip_it():
    inputs=verify_sources()
    entries,html=confirm(root)
    lines=''.join(d+'  '+p+'\n'for p,d in entries.items())
    (root/manifest).write_text(lines)
    assert checksum_file(root/manifest)==entries and len(entries)==688
    files=sorted([*entries,manifest])
    total=sum((root/p).stat().st_size for p in files)
    tmp=work/'Town-at-Work-Studio.writing.zip'
    assert len(files)==689 and shutil.disk_usage(work).free>total*3
    with zipfile.ZipFile(tmp,'w',allowZip64=False)as z:
        for key in files:
            path=root/key
            info=zipfile.ZipInfo(root.name+'/'+key,(2026,12,16,0,0,0))
            info.external_attr=0o100644<<16;info.create_system=3
            mode=zipfile.ZIP_STORED if path.suffix in {'.blend','.mp4','.jpg'}else zipfile.ZIP_DEFLATED
            z.writestr(info,path.read_bytes(),compress_type=mode,compresslevel=6)
    folder=work/'extracted'
    folder.mkdir(exist_ok=True)
    extracted=folder/root.name
    if extracted.exists():assert filelist(extracted)<=(planned|{manifest})
    with zipfile.ZipFile(tmp)as z:
        assert len(z.infolist())==len(files) and z.testzip()is None
        assert z.namelist()==[root.name+'/'+p for p in files]
        assert all((p.external_attr>>16)==0o100644 and not p.flag_bits&1 for p in z.infolist())
        assert sum(r.file_size for r in z.infolist())==total
        assert z.read(root.name+'/'+manifest).decode()==lines
        z.extractall(folder)
    assert checksum_file(extracted/manifest)==entries and signed(extracted)==entries
    assert links(extracted,entries,False)==html
    matches(extracted,entries);crosscheck(extracted,entries,False)
    digest_zip=digest(tmp)
    if out.is_file() and digest(out)!=digest_zip:
        raise RuntimeError('A different Studio edition already exists. Use a fresh release directory.')
    os.replace(tmp,out)
    out.with_suffix('.zip.sha256').write_text(digest_zip+'  '+out.name+'\n')
    counts=dict(sorted(Counter(Path(k).suffix for k in files).items()))
    details=dict(file=out.name,bytes=out.stat().st_size,sha256=digest_zip,files=len(files),unpacked_bytes=total,
        locked_inputs=inputs,source_files_unchanged=len(base)-len(changed),studio_revisions=changed,manifest_entries=len(entries),crc='PASS',raw_readback='PASS',
        resources=len(html),static_links=sum(html.values()),references_by_page=html,formats=counts,english_buyer_files=True,
        local_only=True,actors=100,presets=50,sound_cues=16,reused_people_match=100)
    assert counts['.glb']==256 and counts['.blend']==26 and counts['.mp4']==41 and counts['.wav']==20,counts
    (qa/'Archive.json').write_text(json.dumps(details,indent=1))
    print('ARCHIVE',details['files'],details['bytes'],details['sha256'],counts,flush=True)
def recheck():
    saved=data(qa/'Archive.json')
    assert digest(out)==saved['sha256']
    for where in [root,work/'extracted'/root.name]:
        items,r=confirm(where)
        assert items==checksum_file(where/manifest) and sum(r.values())==saved['static_links']
    print('SAME',len(items),saved['sha256'])
if __name__=='__main__':
    for mode in sys.argv[1:]:{'pilot':lambda:confirm(root,True),'zip':zip_it,'check':recheck}[mode]()
