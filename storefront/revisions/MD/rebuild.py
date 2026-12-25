"""Rebuild a local Market Day delivery in a dedicated work folder.

All actions are local. No marketplace, Google Drive or other service is used.
"""
from pathlib import Path
import argparse,sys,subprocess,os,shutil,time
HERE=Path(__file__).resolve().parent
def run():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,required=True,help='Dedicated delivery directory')
    parser.add_argument('--work',type=Path,required=True,help='Disposable local work directory')
    parser.add_argument('--quayside',type=Path,help='Optional original Quayside-Block folder for verification')
    parser.add_argument('--blender',default=shutil.which('blender') or 'blender')
    parser.add_argument('--threads',type=int,default=6)
    parser.add_argument('--node',default=shutil.which('node') or 'node')
    parser.add_argument('--begin',default='icons',help='Resume a previously run build at a named stage')
    parser.add_argument('--end',default='finish',help='Stop after a named stage')
    args=parser.parse_args()
    out=args.out.resolve()
    work=args.work.resolve()
    assert out!=work and out not in work.parents and work not in out.parents
    assert out!=HERE and work!=HERE and out not in HERE.parents and work not in HERE.parents
    if out.exists() and any(out.iterdir()):
        assert (out/'Market-Day').is_dir() and (out/'Verification').is_dir(),'Use an empty destination or a dedicated Market Day build.'
    for d in (out,work,work/'config',work/'scripts',work/'logs'):
        d.mkdir(parents=True,exist_ok=True)
    env=dict(os.environ,MD_OUT=str(out),MD_WORK=str(work),MD_FORCE='1',BLENDER_USER_CONFIG=str(work/'config'),
             BLENDER_USER_SCRIPTS=str(work/'scripts'),PYTHONDONTWRITEBYTECODE='1',PYTHONUNBUFFERED='1')
    env.pop('Q_ORIGINAL',None)
    env.pop('MD_HERO',None)
    if args.quayside:
        old=args.quayside.resolve()
        assert old!=out and (old/'Scenes'/'Block-A.blend').is_file()
        env['Q_ORIGINAL']=str(old)
    blender=[args.blender,'--background','--factory-startup','-t',str(args.threads),
             '--disable-autoexec','--python-exit-code','1','--python']
    def command(script,*extra):
        return blender+[str(HERE/(script+'.py'))]+(['--',*extra] if extra else [])
    stages=[
        ('icons',command('icons')),('build',command('build')),('forms',command('form_audit','MD')),
        ('verify',command('verify')),('install',command('test_install')),
        ('generator',command('test_generator')),('rooms',command('test_rooms')),('hands',command('grips','final'))]
    if args.quayside:
        stages.extend([('join',command('join')),('append',command('test_east'))])
    stages.extend([('photos',command('photos')),
        ('media',[args.node,str(HERE/'media.cjs')]),
        ('archive',[sys.executable,str(HERE/'pack.py')]),
        ('guide',[args.node,str(HERE/'test_guide.cjs')]),
        ('unpack',command('verify')),('selection',command('test_hands')),('finish',[sys.executable,str(HERE/'finish.py')])])
    labels=[label for label,_ in stages]
    start=labels.index(args.begin)
    stop=labels.index(args.end)+1
    assert start<stop
    if 'finish' in labels[start:stop]:assert HERE not in (out/'Verification'/'Source',)
    for task,cmd in stages[start:stop]:
        print('Start',task,flush=True)
        log=work/'logs'/(task+'.log')
        per_stage=dict(env)
        if task=='unpack':
            reopened=work/'extracted'
            assert (reopened/'Market-Day'/'START.html').is_file()
            (reopened/'Verification').mkdir(exist_ok=True)
            shutil.copy2(out/'Verification'/'Build.json',reopened/'Verification'/'Build.json')
            per_stage['MD_OUT']=str(reopened)
        t=time.monotonic()
        with log.open('w') as fp:
            result=subprocess.run(cmd,env=per_stage,stdout=fp,stderr=subprocess.STDOUT,cwd=HERE)
        if result.returncode!=0:
            print(log.read_text(errors='replace')[-2500:],file=sys.stderr)
            raise SystemExit('Stopped at '+task+'. See '+str(log))
        if task=='unpack':
            shutil.copy2(reopened/'Verification'/'Reopen-and-import.json',out/'Verification'/'Extracted-reimport.json')
        print('Verified',task,round(time.monotonic()-t,1),'seconds',flush=True)
    print('Local stages finished.',labels[start:stop],flush=True)
if __name__=='__main__':
    run()
