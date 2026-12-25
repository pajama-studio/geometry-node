"""Repeat boundary tests with only files read back from the actual replacement ZIPs."""
from pathlib import Path
import os,sys,subprocess,json,hashlib,zipfile,shutil
D=Path(os.environ['D']);R=Path(os.environ['R']);F=R/'Final'
B=Path(os.environ['B'])
tmp=Path(os.environ['WORKQC'])/'pairings'
proof=F/'Reports'/'Shared-streets';proof.mkdir(parents=True,exist_ok=True)
tmp.mkdir(exist_ok=True)
archives={'QB':F/'QB/Launch/Quayside-Block-v2.0.2.zip','LL':F/'LL/Lakeside-Life-v1.0.2.zip',
          'MD':F/'MD/Market-Day-v1.0.2.zip','MX':F/'MX/Market-Day-v1.1.2.zip'}
files={'QB':['Quayside-Block/Scenes/Block-A.blend'],
       'MD':['Market-Day/Scenes/'+k+'.blend'for k in ['Hall-Square','Open-Street']],
       'LL':['Lakeside-Life/Library/Catalogue.blend','Lakeside-Life/Add-on/lakeside_life.py']}
files['MX']=files['MD']+['Market-Day/Scenes/'+k+'.blend'for k in ['Canal-Market','Honey-Gardens']]
def sha(f):
    with f.open('rb')as h:return hashlib.file_digest(h,'sha256').hexdigest()
def extract(k):
    p=archives[k]
    sig=sha(p)
    facts={'archive':str(p.relative_to(R)),'sha256':sig,'extracted':{}}
    with zipfile.ZipFile(p)as z:
        for key in files[k]:
            data=z.read(key)
            f=tmp/k/key;f.parent.mkdir(parents=True,exist_ok=True)
            f.write_bytes(data);facts['extracted'][key]=sha(f)
    return facts
def stage(k,name):
    work=tmp/(k+'-work');work.mkdir(exist_ok=True)
    env=dict(os.environ,MD_OUT=str(tmp/k),MD_WORK=str(work),MD_CPU=os.environ.get('PAIR_CPU','0'),M1=str(tmp/'MD'),
        Q_ORIGINAL=str(tmp/'QB' if k=='LL' else tmp/'QB/Quayside-Block'),
        OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',BLENDER_USER_CONFIG=str(work/'config'),
        BLENDER_USER_SCRIPTS=str(work/'scripts'),PYTHONDONTWRITEBYTECODE='1')
    source=D/'revisions'/k/(name+'.py')
    print('Checking',k,name,flush=True)
    with (tmp/(k+'-'+name+'.log')).open('w')as log:
        subprocess.run([str(B),'-b','--factory-startup','-t','2','--python-exit-code','1','-P',str(source)],cwd=source.parent,env=env,stdout=log,stderr=subprocess.STDOUT,check=True)
    for f in (tmp/k/'Verification').iterdir():
        if f.name in ['East-append.json','Shared-street.json','Street-joint.png','Shared-street.png']:
            shutil.copy2(f,proof/(k+'-'+f.name))
def read(name):return json.loads((proof/(name+'.json')).read_text())
def test(k):
    facts={code:extract(code)for code in (['QB','MD',k]if k=='LL'else['QB',k])}
    if k=='LL':
        stage(k,'test_neighbours')
        rows=read(k+'-Shared-street')
        assert set(rows)=={'Quayside','Market Day'}
        for x in rows.values():
            assert x['traffic_cells']==178 and x['cells']==420 and x['source_unchanged']and x['west_road_modules_omitted']==13
            assert x['dimensions_m']==[84,45]and x['separation_between_non_ground_parts_m']>0
    else:
        stage(k,'join');stage(k,'test_east')
        rows=read(k+'-Shared-street')
        assert len(rows)==len(files[k]) and all(abs(max(x['road_to_road_difference_m'],key=abs))<.024 and x['shared_cells']==30 for x in rows)
        app=read(k+'-East-append')
        assert len(app)==len(files[k]) and all(x['blend_reopened']and x['source_digests_unchanged']and not x['external_data_libraries'] for x in app.values())
    for code,fact in facts.items():
        assert sha(archives[code])==fact['sha256']
        for name,digest in fact['extracted'].items():assert sha(tmp/code/name)==digest
    (proof/(k+'-Inputs.json')).write_text(json.dumps(facts,indent=2))
    print('PASS',k,flush=True)
if __name__=='__main__':
    for k in sys.argv[1:]or ['MD','MX','LL']:test(k)

