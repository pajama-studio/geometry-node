"""Reopen actual release files on an extracted copy. Set BL to the Blender executable."""
from pathlib import Path
import subprocess,sys,os,shutil,json,csv,re,hashlib
from concurrent.futures import ThreadPoolExecutor
from package import archive,sha,check,verify,paths
D=Path(__file__).resolve().parent; W=Path(os.environ['W']); O=Path(os.environ['O']); R=O/'Verification'
K=W/'Extract'/'First-Play'; G=K/'Godot'
base=os.environ.copy()
base.update(K=str(K),G=str(G),W=str(W),O=str(O),R=str(R),PYTHONDONTWRITEBYTECODE='1',WRITE_MAP='0',FBX_SAMPLES='',OPENBLAS_NUM_THREADS='1')
BL=[base['BL'],'-b','-t','6','--factory-startup','--disable-autoexec','--python-exit-code','1','--python-expr','import sys,os;sys.path.insert(0,os.getcwd());sys.dont_write_bytecode=True','-P']
GODOT=['godot','--headless','--path',str(G)]
def task(name,argv,extra=None):
    log=W/'logs'/('release-'+name+'.txt')
    with log.open('w') as out:
        p=subprocess.run(argv,cwd=D,stderr=subprocess.STDOUT,stdout=out,env={**base,**(extra or {})},timeout=1800)
    lines=log.read_text(errors='ignore')
    if p.returncode or 'SCRIPT ERROR:' in lines or '\nERROR:' in lines:
        print(name,lines[-1050:],flush=True);raise RuntimeError(name)
    print('Passed',name,flush=True)
def godot():
    task('import',GODOT+['--import'])
    task('boot',GODOT+['--fixed-fps','60','--quit-after','70'])
    for name,output in [('profile','humanoid'),('replay','replay'),('practice','trials')]:
        (W/(output+'.json')).unlink(missing_ok=True)
        task(name,GODOT+['--fixed-fps','60','--script',str(D/(name+'.gd'))],{'FULL':'1'})
        shutil.copyfile(W/(output+'.json'),R/(output.title()+'.json'))
    shutil.copyfile(W/'example.csv',R/'Replay.csv')
def assimp():
    data={}
    for path in sorted(list(K.rglob('*.glb'))+list(K.rglob('*.fbx'))):
        if '.godot' in path.parts:continue
        info=subprocess.check_output(['assimp','info',str(path)],stderr=subprocess.STDOUT,text=True,timeout=30)
        stats={k:int(v) for k,v in re.findall(r'^(Meshes|Animations|Faces|Vertices|Bones|Nodes):\s+(\d+)',info,re.M)}
        motion='Runners' in path.parts and '-Bind' not in path.name
        assert stats['Faces']>0 and stats['Meshes']>=1 and stats['Animations']==(9 if motion else 0),(path.name,stats)
        if motion:assert stats['Bones']>=52
        data[path.relative_to(K).as_posix()]=stats
    assert len(data)==276
    (R/'Assimp.json').write_text(json.dumps(data,indent=1)+'\n')
    print('Passed independent import',len(data),flush=True)
def run():
    status=verify(archive)
    assert sha(archive)==json.loads((R/'Archive.json').read_text())['sha256']
    jobs=[]
    with ThreadPoolExecutor(max_workers=4) as pool:
        jobs.append(pool.submit(godot))
        jobs.append(pool.submit(task,'modules',BL+['verify_modules.py']))
        jobs.append(pool.submit(task,'glb',[sys.executable,'glb_audit.py']))
        jobs.append(pool.submit(assimp))
        if os.getenv('FBX_SAMPLES'):
            jobs.append(pool.submit(task,'transfer-external',BL+['test_transfer.py'],{'FBX_SAMPLES':os.environ['FBX_SAMPLES']}))
        for i in range(3):jobs.append(pool.submit(task,'rig-'+str(i),BL+['validate_rig.py','--','--pilot',str(i)]))
        jobs.append(pool.submit(task,'transfer-own',BL+['test_transfer.py']))
        jobs.append(pool.submit(task,'support',BL+['sole_audit.py']))
        if '--skip-images' not in sys.argv:jobs.append(pool.submit(task,'poses',BL+['cast.py']))
        for job in jobs:job.result()
    task('metadata',[sys.executable,'clean_media.py'])
    print('Completed extracted archive checks.',flush=True)
if __name__=='__main__':run()
