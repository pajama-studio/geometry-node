"""Build the complete Room to Talk release locally with an isolated Blender profile."""
import subprocess,os,sys,shutil,argparse
from pathlib import Path
root=Path(__file__).resolve().parent
photos=["Listening","Conversation","Palm","Hand","Welcome","Individual","Couples","Family","Play","Art","Group","Remote","First-Visit","Willow-House","Willow-House@Inside","Garden-Practice","Garden-Practice@Top","Kit","Individual@Parts","Individual@Front","Individual@Open","Individual@Lift","Individual@Case","Signal","Blocks","Speaker","Village","Brush","Together","Foyer","Palette","Entrance","Gallery","GardenEntry","Willow-House@Top","Garden-Practice@Inside","Individual@NoPeople","Individual@Cut"]
room_names='Welcome Individual Couples Family Play Art Group Remote'.split()
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--blender',default=shutil.which('blender') or 'blender')
    p.add_argument('--node',default=shutil.which('node') or 'node')
    p.add_argument('--browser',help='Executable for local Chromium tests')
    p.add_argument('--cpu',action='store_true')
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--work',type=Path,required=True)
    p.add_argument('--previous',help='Optional comparison JSON from another edition')
    p.add_argument('--resume',help='Resume at a named step of a managed build')
    p.add_argument('--list',action='store_true')
    o=p.parse_args()
    out,work=o.out.resolve(),o.work.resolve()
    assert out!=work and out not in work.parents and work not in out.parents
    assert all(f!=root and f not in root.parents and root not in f.parents for f in (work,out))
    logs=work/'logs'
    env=dict(os.environ,MD_OUT=str(out),MD_WORK=str(work),BLENDER_USER_CONFIG=str(work/'config'),
        BLENDER_USER_SCRIPTS=str(work/'scripts'),PYTHONDONTWRITEBYTECODE='1',PYTHONUNBUFFERED='1',NETWORK='1',MD_CPU='1' if o.cpu else '0')
    for key in ('PREVIOUS','SKIP','PROOF','MD_FORCE','MD_KIT'):env.pop(key,None)
    if o.previous:env['PREVIOUS']=str(Path(o.previous).resolve())
    if o.browser:env['MD_CHROMIUM']=str(Path(o.browser).resolve())
    def b(module,*args):return [o.blender,'--background','--factory-startup','--threads','6','--python-exit-code','1','-P',module+'.py','--',*args]
    def py(module,*args):return [sys.executable,module+'.py',*args]
    def n(module,*args):return [o.node,module+'.cjs',*args]
    tasks=dict(parts=b('build','Parts'),icons=b('icons'),locations=b('build','First-Visit','Willow-House','Garden-Practice',*room_names,'Kit','Catalogue','Join'),
        forms=b('form_audit','RT'),recipes=b('recipes'),reopen=b('verify'),hands=b('grips'),enclosures=b('boxaudit'),structure=b('audit',*room_names,'First-Visit','Kit','Willow-House','Garden-Practice'),
        navigation=b('navigation'),individual=b('check_assets'),atlas=py('atlas'),addon=n('addon'),engine=n('test_scene'),verify_exports=b('verify_exports'),
        assimp=py('test_assimp'),install=b('test_install'),shoot=b('photography',*photos),details=b('photography','Individual@Case','Individual@Cut','Individual@Lift','Individual@Parts'),
        thumbs=n('thumbs'),ui=n('test_ui'),explain=n('guidepics'),guide=py('guide'),preflight=n('test_guide'),press=n('media'),pack=py('pack'),
        test_after_extract=n('test_guide'),finish=py('finish'))
    if o.list:print(' '.join(tasks));return
    marker=work/'managed-rt-build.txt'
    if o.resume:
        assert o.resume in tasks and marker.is_file() and marker.read_text()==str(out)
    else:
        for path in (work,out):assert not path.exists() or not any(path.iterdir()),'Start with empty build folders'
    for f in (logs,work/'scripts',work/'config',out/'Verification',out/'Listing'/'Media'):f.mkdir(exist_ok=True,parents=True)
    marker.write_text(str(out))
    todo=False
    for name,cmd in tasks.items():
        todo=todo or not o.resume or name==o.resume
        if not todo:continue
        print('Running',name,flush=True)
        now=dict(env)
        if name=='details':now['SAMPLES']='24'
        if name=='shoot':now.update(SKIP='1',SAMPLES='18')
        if name=='test_after_extract':now['MD_KIT']=str(work/'Extracted'/'Room-to-Talk')
        with (logs/(name+'.log')).open('w') as log:
            result=subprocess.run(cmd,cwd=root,env=now,stdout=log,stderr=subprocess.STDOUT)
        if result.returncode:raise SystemExit('Stopped at '+name+'. Read the corresponding log before using --resume.')
    print('Finished',out)
if __name__=='__main__':main()

