"""Collect three approved local payloads unchanged and add a studio navigation layer."""
from pathlib import Path
from urllib.parse import urlsplit,unquote
from html.parser import HTMLParser
import os,json,hashlib,re,sys,shutil,zipfile,subprocess
from collections import Counter
from itertools import chain
here=Path(__file__).resolve().parent
previous=Path(os.environ['TX'])
album=Path(os.environ['TV'])/'Review'
extra=Path(os.environ['EDIR'])
reel=Path(os.environ['TW'])/'reel'
root=Path(os.environ['ARENA'])
work=Path(os.environ['SW'])
qa=Path(os.environ['SQA'])
out=root.parent/'Town-at-Work-Studio.zip'
def digest(file):
    if isinstance(file,bytes):return hashlib.sha256(file).hexdigest()
    with open(file,'rb')as fd:return hashlib.file_digest(fd,'sha256').hexdigest()
def data(p):return json.loads(Path(p).read_text())
def base_sources():
    return [
        (previous/'Town-at-Work-v1.0.0.zip','Town-at-Work','Town-at-Work',362,'833d1208014f09ff0d9a90b5387c2f75d954739c52fb2393b52e1ffaf5e38e91'),
        (album/'Town-at-Work-Duets-v1.0.0.zip','Town-at-Work-Duets','Duets',146,data(album/'Duet-checks/Pack.json')['sha256']),
        (extra/'One-More-Turn-v1.0.0.zip','One-More-Turn','One-More-Turn',24,data(extra/'Verification/Archive.json')['sha256'])]
def collect():
    rows={}
    for zpath,folder,target,expected,hash_ in base_sources():
        assert digest(zpath)==hash_,zpath
        with zipfile.ZipFile(zpath)as z:
            members=[p for p in z.infolist()if not p.is_dir()]
            assert len(members)==expected and len(set(p.filename for p in members))==expected and not z.testzip()
            for file in members:
                p=Path(file.filename)
                assert p.parts[0]==folder and '..'not in p.parts
                dest=root/target/p.relative_to(folder)
                dest.parent.mkdir(parents=True,exist_ok=True)
                b=z.read(file)
                if not dest.is_file()or digest(dest)!=digest(b):dest.write_bytes(b)
                assert dest.read_bytes()==b
                rows[str(dest.relative_to(root))]=digest(b)
        print('COLLECTED',target,len(members),flush=True)
    assert len(rows)==532
    (qa/'Baseline.json').write_text(json.dumps(rows,indent=1))
    assert data(qa/'Inputs.json')['addon_sha256']==digest(root/'Director/town_duets.py')
    shutil.copyfile(here/'Director.txt',root/'Director/Guide.txt')
def precision():
    """Install the foot handle revision only in Studio. Keep all input archives immutable."""
    source=work/'feet/Walk-Cycles.blend'
    target=root/'Town-at-Work/Walk-Cycles.blend'
    from compression import zstd
    with zstd.open(source,'rb')as stream:raw=stream.read()
    assert raw.startswith(b'BLENDER')and all(item not in raw for item in (b'/Users/',b'/private/var/',b'/home/',b'.codex/',b'@gmail.com'))
    record=data(qa/'Foot-controls.json')
    results=data(qa/'Soles.json')
    frame=data(qa/'Stride.json')
    assert digest(source)==record['output']==results['results']['after']['source']==frame['studio']
    assert record['input']==results['results']['before']['source']==frame['reference']
    assert record['actors']==100 and record['controls']==1400 and frame['exact_count']==100
    assert results['passed']and frame['peak_mm']==0. and frame['frames']==3300
    old=data(qa/'Baseline.json')
    name='Town-at-Work/Walk-Cycles.blend';sums='Town-at-Work/SHA256SUMS.txt'
    assert old[name]==record['input']
    assert digest(target)in (record['input'],record['output'])
    folder=root/'Town-at-Work'
    path=folder/'SHA256SUMS.txt'
    updated=path.read_text()
    key='  Walk-Cycles.blend\n'
    assert updated.count(key)==1
    unchanged=updated.replace(record['output']+key,record['input']+key)
    assert digest(unchanged.encode())==old[sums]
    shutil.copyfile(source,target)
    path.write_text(unchanged.replace(record['input']+key,record['output']+key))
    revised={name:digest(target),sums:digest(path)}
    assert all(old[k]!=v for k,v in revised.items())
    approved=old|revised
    assert all(digest(root/k)==v for k,v in approved.items())
    (qa/'Studio-layers.json').write_text(json.dumps(approved,indent=1))
    print('PRECISION',len(old)-2,'original',len(revised),'revised',revised[name])
def extras():
    media=root/'Media';media.mkdir(exist_ok=True)
    shot=Path(os.environ['TW'])/'bonus/shots/wide/144.png'
    metadata=data(shot.with_suffix('.json'))
    assert digest(shot)==metadata['sha256'] and metadata['source_sha256']==digest(root/'One-More-Turn/One-More-Turn.blend')
    cmd="""const sharp=require('sharp');sharp(process.argv[1]).resize(1600,900).jpeg({quality:95,chromaSubsampling:'4:4:4',mozjpeg:true}).toFile(process.argv[2]).catch(e=>{console.error(e);process.exitCode=1});"""
    subprocess.run(['node','-e',cmd,str(shot),str(media/'On-the-landing.jpg')],check=True)
    shutil.copyfile(reel/'01/sample.jpg',media/'All-100.jpg')
def index():
    d=root/'In-Motion';d.mkdir(exist_ok=True)
    source=(album/'In-Motion/Index.html').read_text()
    assert source.count('Duets/Duets.html')==2
    adapted=source.replace('Duets/Duets.html','../Duets/START.html')
    (d/'Index.html').write_text(adapted)
def film():
    doc=data(album/'All-100-motion-checks.json')
    assert len(doc['chapters'])==20 and doc['film']['frames']==1920 and doc['cast']==100
    f=album/'Town-at-Work-All-100.mp4'
    assert digest(f)==doc['film']['sha256']
    shutil.copyfile(f,root/f.name)
    dest=root/'In-Motion/Clips';dest.mkdir(parents=True,exist_ok=True)
    for i in range(1,21):
        for ext in ['mp4','jpg']:
            p=album/'In-Motion/Clips'/('Shift-%02d.%s'%(i,ext))
            if ext=='mp4':assert digest(p)==doc['chapters'][i-1]['loop']['sha256']
            shutil.copyfile(p,dest/p.name)
def sheet():
    import csv
    cast=data(root/'Town-at-Work/Catalogue.json')['roles']
    rows=data(album/'Duet-checks/Exports.json')['cases'][:16]
    tabs=data(qa/'Duet-cards.json')
    info=data(qa/'Duet-sound.json')['scenes']
    parts=data(album/'Duet-checks/Native.json')['scenes']
    assert len(rows)==len(tabs)==len(info)==len(parts)==16
    cols='scene title one_line actor_a name_a role_a mark_a actor_b name_b role_b mark_b director_code clip_in_seconds mp4 wav glb still native_file'.split()
    with (root/'In-Motion/Cues.csv').open('w',encoding='utf-8-sig',newline='')as f:
        table=csv.writer(f);table.writerow(cols)
        for n,(r,t,m,p) in enumerate(zip(rows,tabs,info,parts),1):
            a,b=(cast[r[k]-1]for k in ('left','right'))
            af=a['frame'];bf=(b['frame']+r['delay']-1)%96+1
            assert [af,bf]==[p['actor_a_frame'],p['actor_b_frame']]==m['markers']==[t['frame_a'],t['frame_b']]
            assert r['title']==t['title']==p['scene'].split(' | ',1)[1]
            assert t['actors']==[r['left'],r['right']]
            assert digest(root/'In-Motion/Sound'/m['file'])==m['hash']
            code='%03d/%03d/%s/%d/%d'%(r['left'],r['right'],('+'if r['delay']>0 else '')+str(r['delay']),r['angle'],r['extra'])
            table.writerow(['%02d'%n,r['title'],t['caption'],a['number'],a['person'],a['job'],af,b['number'],b['person'],b['job'],bf,code,
              4*(n-1),'In-Motion/Scenes/Scene-%02d.mp4'%n,'In-Motion/Sound/'+m['file'],'Duets/'+r['name'],'Duets/Stills/Duet-%02d.jpg'%n,'Duets/Duets.blend'])
    shutil.copyfile(here/'Performance-notes.txt',root/'In-Motion/Performance-notes.txt')
def page():
    fields='number person job team kit moment note frame code icon model prop motion_file filename'.split()
    roles=[{k:r[k]for k in fields} for r in data(root/'Town-at-Work/Catalogue.json')['roles']]
    assert len(roles)==100
    from story_list import records
    cases=data(album/'Duet-checks/Exports.json')['cases'][:16]
    additions=records(roles)
    all_cases=cases+additions
    assert len(all_cases)==50
    for i,take in enumerate(all_cases,1):
        for slot,other in [('left','right'),('right','left')]:
            who=roles[take[slot]-1]
            assert 'duet'not in who
            who.update(duet=i,partner=roles[take[other]-1]['person'],sceneTitle=take['title'])
    assert len({r['number']for r in roles if 'duet'in r})==100
    choices=[]
    for i,c in enumerate(cases,1):
        row={key:c[key] for key in 'left right title story delay angle extra name'.split()}
        row['still']='Duets/Stills/Duet-%02d.jpg'%i
        assert digest(root/'Duets'/c['name'])==c['sha256']
        assert (root/row['still']).is_file()
        choices.append(row)
    assert len(choices)==16
    interface=(here/'studio.html').read_text()
    for key,filename in [('__STYLE__','studio.css'),('__SCRIPT__','studio.js')]:
        assert interface.count(key)==1
        interface=interface.replace(key,(here/filename).read_text())
    assert interface.count('__ROLES__')==interface.count('__PAIRS__')==1
    interface=interface.replace('__PAIRS__',json.dumps(choices,separators=(',',':'),ensure_ascii=True).replace('</','<\\/'))
    interface=interface.replace('__ROLES__',json.dumps(roles,separators=(',',':'),ensure_ascii=True).replace('</','<\\/'))
    (root/'START.html').write_text(interface)
    for a,b in [('First-steps.txt','OPEN-ME.txt'),('Licence.txt','LICENCE.txt')]:shutil.copyfile(here/a,root/b)
    shutil.copyfile(here/'Director.txt',root/'Director/Guide.txt')
if __name__=='__main__':
    for key in sys.argv[1:]:{'base':collect,'precision':precision,'posters':extras,'film':film,'page':page,'index':index,'sheet':sheet}[key]()

