"""Only inspected files with matching hashes enter the commercial download."""
import os,sys,zipfile,collections,re,hashlib,json,shutil,subprocess
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import unquote,urlsplit
from catalogue import *
ZIP=ROOT/'Town-at-Work-v1.0.0.zip'
manifest='SHA256SUMS.txt'
def load(file):return json.loads(file.read_text(encoding='utf-8'))
def attest():
    roles=load(KIT/'Catalogue.json')['roles'];summary={}
    stats=collections.Counter()
    base=[];switch=[];moment=[];walk=[];party=[];count=[];bones=[];cross=[];arms=[]
    def get(f):return load(CHECK/(f+'.json'))
    def validate(path,record):
        assert path.is_file() and digest(path)==record,(path.name,record)
    version=get('Install')
    validate(KIT/'Add-on/town_at_work.py',version['sha256'])
    assert version['install'] and version['reopened'] and version['library_removed_before_reopen'] and max(version['without_addon'].values())<.12 and len(version['cases'])==8
    opt=get('Mixed-cast')
    assert opt['plugin_sha256']==version['sha256'] and len(opt['results'])==100
    for v in opt['results'].values():assert not v['rest']and not v['trial']and v['return_mm']<.1
    mix=get('Combinations')
    assert not mix['grips']['unavailable'] and not mix['coats']['unavailable']
    assert not mix['hats']['clearance'] and not mix['hats']['detached']
    assert mix['grips']['inspected']==2658 and mix['coats']['inspected']==mix['hats']['inspected']==10000
    for name,expected in [('Builder-assemblies',107),('Browser-clicks',8)]:
        x=get(name)
        validate(KIT/'Builder/cast.js',x['code'])
        assert len(x['tests'])==expected
        assert all(q['worst_mm']<.16 for q in x['tests'].values())
        summary[name]=dict(assemblies=expected,worst_mm=max(q['worst_mm']for q in x['tests'].values()),surface_frames=sum(len(q['frames_mm'])for q in x['tests'].values()))
    ui=get('Fitting-room');guide=get('Guide')
    for a in [ui,guide]:assert a['offline'] and not a['requests'] and not a['failures']
    for f in (KIT/'Builder').glob('*'):
        if not f.name.startswith('.'):validate(f,ui['hashes'][f.name])
    assert ui['files']=={k:{name:q[name]for name in ('recipe','sha256','triangles')} for k,q in get('Browser-clicks')['tests'].items()}
    validate(KIT/'START.html',guide['sha256'])
    assert guide['download'] and guide['pixels']['missing']==0 and not guide['issues']
    other=get('Independent-import')['files']
    assert len(other)==200
    for item in roles:
        assert all((KIT/item[n]).is_file()for n in ('filename','motion_file','model','prop','icon'))
        assert item['number']==len(arms)+1
        key=item['code'];st=Path(item['filename']).stem
        a=get('Interchange/'+st);b=get('Animated-import/read-'+st);c=get('Bakes/'+st);d=get('Matching/'+st);e=get('Snap/'+st)
        file=KIT/item['filename'];motion=KIT/item['motion_file']
        assert digest(file)==a['sha256']==d['sha256']==mix['source_teams'][st],st
        assert digest(motion)==b['sha256']==c['sha256']
        assert digest(KIT/'Walk-Cycles.blend')==b['walks_sha256']==c['walks']
        score=a['exports'][key]
        assert digest(KIT/item['model'])==score['model_sha256']==b['results'][key]['sha256']==b['walking'][key]['sha256']==c['characters'][key]['sha256']==item['sha256']==other[item['model']]['sha256']
        assert digest(KIT/item['prop'])==score['prop_sha256']==other[item['prop']]['sha256']
        assert other[item['model']]['faces']==item['triangles'] and other[item['prop']]['faces']==item['prop_triangles']
        assert score['joints']==57 and max(score['bind_m'],score['posed_m'],score['prop_error_m'])<.00005
        switch.extend(e[key].values());arms.append(score);base.append(d['characters'][key])
        for label,frames in [('results',97),('walking',33)]:
            result=b[label][key]
            assert result['bones']==57 and result['layers']==10 and result['fps']==24 and result['frames']==frames
            assert result['surface_mm']<.15 and result['joint_mm']<.15
            bones.append(result)
    assert len(arms)==100 and len(switch)==500
    for r in base:
        assert r['max_influences']<=4 and r['weight_residual']<1e-5 and r['reset_error']<.00001
        assert not r['rest']['folds'] and not r['rest']['loose'] and r['rest']['connections']==1
        assert all(not t['broken']for t in r['rest']['layers'].values())
        for k in ('squat_folds','squat_gaps','hand_folds','hand_gaps','twist_folds','twist_gaps'):assert not r[k],(k,r[k])
    assert len(get('Matching/First-Shift')['characters'])==4
    validate(KIT/'First-Shift.blend',get('Matching/First-Shift')['sha256'])
    for report in sorted((CHECK/'Playback').glob('*.json')):
        r=load(report);validate(KIT/r['filename'],r['sha256'])
        (party if r['filename']=='Duck-Crossing.blend' else moment).extend(r['actors'].values())
    for report in sorted((CHECK/'Footsteps').glob('*.json')):
        r=load(report);validate(KIT/'Walk-Cycles.blend',r['walk_file_sha256'])
        validate((KIT if r['source']=='Walk-Cycles.blend'else KIT/'Teams')/r['source'],r['sha256'])
        (count if r['source']=='Walk-Cycles.blend'else walk).extend(r['results'].values())
    for label,group,target,n in [('moment',moment,100,97),('walk',walk,100,33),('vignette',party,4,192),('walking_demo',count,4,33)]:
        assert len(group)==target
        assert all(not v['flags'] and v['frames']==n for v in group)
        summary[label]=dict(roles=target,frames=n,actor_frames=n*target,flags=0,worst={k:max(v['mm'].get(k,0)for v in group)for k in group[0]['mm']})
    summary['skin']=dict(max_influences=max(x['max_influences']for x in base),max_weight_error=max(x['weight_residual']for x in base),max_crouch_outsole_mm=max(x['outsole_mm']for x in base),max_load_mm=max(x['gear_mesh_mm']for x in base))
    summary['ik_fk']=dict(changes=len(switch),worst_mm=max(max(x['match']['max_mm'],x['return']['max_mm'])for x in switch))
    assert summary['ik_fk']['worst_mm']<.15
    summary['imported']=dict(character_glbs=100,prop_glbs=100,rigged_clips=len(bones),frames=sum(x['frames']for x in bones),surface_frames=sum(len(x['measurements'])for x in bones),joint_mm=max(x['joint_mm']for x in bones),surface_mm=max(x['surface_mm']for x in bones),
        at_bind_mm=max(x['bind_m']for x in arms)*1000,posed_mm=max(x['posed_m']for x in arms)*1000,props_mm=max(x['prop_error_m']for x in arms)*1000)
    summary['triangles']=dict(minimum=min(x['triangles']for x in roles),maximum=max(x['triangles']for x in roles),equipped=sum(x['triangles']for x in roles),separate_prop=sum(x['prop_triangles']for x in roles))
    summary['modularity']=dict(applied_and_reopened=100,grips=mix['grips']['inspected'],head_hair=mix['hats']['inspected'],coats=mix['coats']['inspected'])
    summary['add_on']=dict(version=version['version'],cases=len(version['cases']),max_after_removal_mm=max(version['without_addon'].values()))
    print('Proof',summary['ik_fk'],summary['imported'],summary['skin'])
    write(CHECK/'Report.json',summary)
class Links(HTMLParser):
    def __init__(self):
        super().__init__();self.urls=[];self.ids=set()
    def handle_starttag(self,t,attrs):
        for k,v in attrs:
            if k in ('src','href','poster')and v:self.urls.append(v)
            if k=='id':
                assert v not in self.ids,v
                self.ids.add(v)
def links(folder):
    files=[f for f in folder.rglob('*')if f.is_file()and not any(t.startswith('.')for t in f.relative_to(folder).parts)]
    exts=collections.Counter(f.suffix for f in files)
    assert exts['.blend']==23 and exts['.glb']==200 and exts['.html']==2
    assert exts['.py']==1 and exts['.mp4']==1
    pages={};total=0
    for f in files:
        if f.suffix in ('.csv','.css','.html','.txt','.js','.py','.json'):
            data=f.read_text(encoding='utf-8-sig')
            assert not re.search(r'[\u3400-\u9fff]|/Users/|/private/var|/home/|@gmail\.com',data),f.name
            if f.suffix=='.html':
                page=Links();page.feed(data);pages[f]=page
        assert f.suffix in {'.csv','.css','.html','.txt','.js','.py','.json','.mp4','.blend','.glb','.jpg'}
    for page,desc in pages.items():
        for u in desc.urls:
            parts=urlsplit(u)
            assert not parts.scheme and not parts.netloc,u
            dest=(page.parent/unquote(parts.path)).resolve() if parts.path else page.resolve()
            assert dest.is_relative_to(folder.resolve()) and dest.is_file(),u
            if parts.fragment:assert parts.fragment in pages[dest].ids
            total+=1
    assert not list(folder.rglob('*.blend1'))
    return dict(files=len(files),links=total,formats=dict(exts))
def seal():
    attest()
    dest=KIT/manifest
    names=sorted([s for s in KIT.rglob('*')if s.is_file()and s!=dest and all(not v.startswith('.')for v in s.relative_to(KIT).parts)])
    dest.write_text(''.join(digest(v)+'  '+v.relative_to(KIT).as_posix()+'\n' for v in names))
    report=links(KIT)
    tmp=ROOT/'_staging.zip'
    with zipfile.ZipFile(tmp,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=7)as z:
        for path in sorted(names+[dest]):
            name='Town-at-Work/'+path.relative_to(KIT).as_posix()
            z.write(path,arcname=name,compress_type=zipfile.ZIP_STORED if path.suffix in ('.jpg','.mp4','.blend')else zipfile.ZIP_DEFLATED)
    with zipfile.ZipFile(tmp)as z:
        assert z.testzip()is None and len(z.namelist())==report['files']
        assert all(f.startswith('Town-at-Work/') and '..' not in Path(f).parts for f in z.namelist())
        for f in z.namelist():assert hashlib.sha256(z.read(f)).hexdigest()==digest(ROOT/f)
    tmp.replace(ZIP)
    report.update(filename=ZIP.name,sha256=digest(ZIP),bytes=ZIP.stat().st_size,crc='pass',verified_against_source=report['files'])
    (ROOT/(ZIP.name+'.sha256')).write_text(report['sha256']+'  '+ZIP.name+'\n')
    write(CHECK/'Archive.json',report)
    print('ARCHIVE',report)
def unpack():
    root=WORK/'Readback'
    folder=root/'Town-at-Work'
    if folder.exists():
        # Never delete an unexpected folder or other content.
        assert (root/'.testing-town').is_file()
        shutil.rmtree(folder)
    root.mkdir(exist_ok=True)
    (root/'.testing-town').write_text('Town at Work test copy')
    report=load(CHECK/'Archive.json')
    assert digest(ZIP)==report['sha256']
    with zipfile.ZipFile(ZIP)as z:
        assert len(z.namelist())==len(set(z.namelist())) and z.testzip()is None
        assert all((root/x).resolve().is_relative_to(folder.resolve()) for x in z.namelist())
        z.extractall(root)
    stats=links(folder)
    checks=(folder/manifest).read_text().splitlines()
    assert len(checks)==stats['files']-1 and stats['files']==report['files']
    for row in checks:
        expected,name=row.split('  ',1)
        assert digest(folder/name)==expected==digest(KIT/name)
    assert digest(folder/manifest)==digest(KIT/manifest)
    stats.update(zip_sha256=report['sha256'],verified_files=len(checks)+1,crc=True)
    write(CHECK/'Readback.json',stats);print('UNPACKED',stats)
if __name__=='__main__':
    for job in sys.argv[1:]or['seal','unpack']:{'test':attest,'seal':seal,'unpack':unpack}[job]()

