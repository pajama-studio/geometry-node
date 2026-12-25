"""Second independent geometry build using only the private snapshot, a temporary directory and existing module portraits."""
from pathlib import Path
import sys,os,shutil,hashlib,tempfile,json,subprocess
sys.dont_write_bytecode=True
from rebuild import environment,digest,locate
from seal_report import copy_source
O=Path(os.environ['O']);K=O/'Bellwater';V=O/'Verification';W=Path(os.environ['W'])
def files(root,pattern):return {p.relative_to(root).as_posix():digest(p) for p in root.glob(pattern)}
def run_it():
    if not (K/'Scenes'/'Modules.blend').is_file() or not (W/'icons').is_dir():
        raise RuntimeError('Finish the models stage before running a second build')
    n=copy_source()
    b=locate(os.environ.get('B','blender'),['/Applications/Blender5.app/Contents/MacOS/Blender','/Applications/Blender.app/Contents/MacOS/Blender'])
    with tempfile.TemporaryDirectory(prefix='Replica-',dir=W/'test') as name:
        test=Path(name)
        src=test/'Source'
        shutil.copytree(V/'Source',src,ignore=shutil.ignore_patterns('.*','__pycache__'))
        independent=test/'Fresh'
        work=test/'Work'
        env=environment(independent,work)
        env.pop('PYTHONPATH',None)
        for k in ('BW_WORK','BW_OUT','T','D','Q','A','F','QF','AF','BASE','C'):env.pop(k,None)
        shutil.copytree(W/'icons',work/'icons')
        for label,prog in [
         ('Archive-source rebuild',[b,'-b','-t','5','--factory-startup','--disable-autoexec','--python-exit-code','1','--python-expr','import sys;sys.dont_write_bytecode=True','-P',str(src/'build.py'),'--']),
         ('Web geometry',[sys.executable,str(src/'web_data.py')])]:
            log=W/'logs'/('Rebuild-'+label.replace(' ','-')+'.log')
            with log.open('w') as f:
                res=subprocess.run(prog,cwd=src,env=env,stdout=f,stderr=subprocess.STDOUT)
            if res.returncode:raise RuntimeError(log.read_text()[-800:])
            print('Passed',label,flush=True)
        kit=independent/'Bellwater'
        groups={}
        for pattern,expected in [('GLB/**/*.glb',74),('Fleet-Studio.html',1),('Add-on/*.*',2),('Plans/*.csv',6)]:
            ref=files(K,pattern)
            ref.pop('Plans/Catalogue.csv',None)
            again=files(kit,pattern)
            assert set(ref)==set(again) and len(again)==expected,(pattern,len(ref),len(again))
            failed=[k for k in ref if ref[k]!=again[k]]
            print(pattern,expected,'changed',len(failed),failed[:3],flush=True)
            groups[pattern]=dict(checked=len(ref),mismatches=failed,original=ref,reconstruction=again)
        initial=json.loads((V/'Build.json').read_text())
        second=json.loads((independent/'Verification'/'Build.json').read_text())
        assert initial.keys()==second.keys()
        checks={}
        for key in initial:
            if key in ('blender','version','library'):continue
            metrics=['world_bounds_m','parts','mesh_count','stored_meshes','placed_triangles','stored_triangles','placements']
            assert all(initial[key][m]==second[key][m] for m in metrics)
            checks[key]=metrics
        assert len(checks)==6
        if any(d['mismatches'] for d in groups.values()):raise RuntimeError('Review independently rebuilt file hashes')
        report=dict(source_files=n,tool_hashes={p.name:digest(p) for p in sorted(src.iterdir()) if p.suffix in ('.py','.vert','.frag') or p.name in ('viewer.js','builder.html')},
          note='Temporary output and fresh profile. Reused the rendered collection thumbnails only. No existing meshes loaded. Native sessions are compared by counts, world bounds and placements rather than by file bytes.',
          checks=checks,file_sets=groups,blender=second['blender'])
        (V/'Reconstruction.json').write_text(json.dumps(report,indent=1))
        print('Independent geometry rebuild passed',len(checks),len(groups))
if __name__=='__main__':run_it()
