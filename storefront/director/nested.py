"""Run all four additional offline products directly against the extracted Studio paths."""
from pathlib import Path
import os,sys,subprocess,json,tempfile,shutil
sys.path.insert(0,str(Path(__file__).resolve().parent))
from prepare import root,qa,out,work,data,digest
def main():
    stage=work/'extracted'/root.name
    tag=data(qa/'Archive.json')['sha256']
    assert digest(out)==tag
    rec=qa/'Nested';rec.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=work/'test',prefix='nested-')as rd:
        scratch=Path(rd);suite=Path(__file__).resolve().parents[1]
        folder=scratch/'Verification'
        for d in [folder,scratch/'Review',scratch/'proof',scratch/'reel']:d.mkdir()
        for name,source in [('unpacked',stage),('Readback',stage),('Town-at-Work',stage/'Town-at-Work')]:
            (scratch/name).symlink_to(source,target_is_directory=True)
        env=dict(os.environ,MD_OUT=str(scratch),MD_WORK=str(scratch),EDIR=str(scratch),EWORK=str(scratch),
                 TV=str(scratch),TW=str(scratch),PYTHONDONTWRITEBYTECODE='1')
        def run(*args,**add):
            subprocess.run(list(map(str,args)),check=True,env=env|add)
        def app(stem,**add):
            run(os.environ['B'],'-b','--factory-startup','-t','2','--python-exit-code','1','-P',suite/'town-at-work'/(stem+'.py'),'--',**add)
        if 'players' in sys.argv:
            run('node',suite/'town-at-work/guide_test.cjs',UNPACKED=str(stage/'Town-at-Work'))
            run('node',suite/'town-at-work/fit_test.cjs',UNPACKED=str(stage/'Town-at-Work'))
            run('node',suite/'encore/viewcheck.cjs')
            run('node',suite/'repair/motion_ui.cjs',TEST_PAIR=str(stage/'In-Motion'),ROLLS='20')
            app('cast_test',CASES='clicks')
            items=['Unpacked-guide','Unpacked-builder','Browser-clicks','Offline-player','Motion-interface-extracted']
            shutil.copyfile(scratch/'Review/Motion-interface-extracted.json',folder/'Motion-interface-extracted.json')
            guide=data(folder/'Unpacked-guide.json');builder=data(folder/'Unpacked-builder.json')
            short=data(folder/'Offline-player.json');cast=data(folder/'Motion-interface-extracted.json')
            assert guide['download']and guide['builder']and not guide['issues']and guide['sha256']==digest(stage/'Town-at-Work/START.html')
            assert short['sha256']==digest(stage/'One-More-Turn/START.html')and len(short['layouts'])==12 and len(short['shots'])>=20
            assert builder['unchanged']and builder['rejected_wrong_file']and builder['cast']==100
            assert all(digest(stage/'Town-at-Work/Builder'/k)==v for k,v in builder['hashes'].items())
            assert len(cast['frames'])==100 and len(cast['video'])==20
            for k,v in data(folder/'Browser-clicks.json')['tests'].items():
                assert v['sha256']==builder['files'][k]['sha256']
        else:
            app('mixer_test')
            run('node',suite/'town-at-work/cast_test.cjs')
            app('cast_test')
            items=['Mixed-cast','Builder-assemblies']
            models=data(folder/'Mixed-cast.json')['results']
            assert len(models)==100
            assert all(not r['rest']and not r['trial']and r['return_mm']<.01 for r in models.values())
            examples=data(folder/'Builder-assemblies.json')['tests']
            assert len(examples)==107 and all(e['worst_mm']<.16 for e in examples.values())
        for name in items:shutil.copyfile(folder/(name+'.json'),rec/(name+'.json'))
        print('NESTED',tag,items)
if __name__=='__main__':main()

