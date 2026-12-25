"""Regenerate the kit, store media and tests from an empty working directory."""
import argparse,sys,os,shutil,subprocess,time,hashlib
from pathlib import Path
D=Path(__file__).resolve().parent
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('destination',type=Path,help='Empty directory for a separate build')
    parser.add_argument('--blender',default=os.environ.get('BL') or shutil.which('blender') or '/Applications/Blender.app/Contents/MacOS/Blender')
    parser.add_argument('--preview',action='store_true',help='Also build a locally signed macOS preview using installed templates')
    parser.add_argument('--external',type=Path,help='Optional directory of four authorised external test clips')
    parser.add_argument('--resume',action='store_true',help='Continue an interrupted scratch build without replacing completed stages')
    args=parser.parse_args()
    root=args.destination.expanduser().resolve()
    if root==D or root in D.parents:raise SystemExit('Choose an empty scratch destination outside the production source.')
    O=root/'Output'; W=root/'Work'; K=O/'First-Play'; G=K/'Godot'; R=O/'Verification'; M=O/'Listing/Media'
    marker=W/'rebuilding'
    if root.exists() and any(root.iterdir()) and not (args.resume and marker.exists()):
        raise SystemExit('Use a fresh directory. Do not overwrite a release.')
    if not Path(args.blender).is_file():raise SystemExit('Set --blender to the Blender executable.')
    for exe in ('godot','assimp','node','ffmpeg','ffprobe','jpegtran'):
        if not shutil.which(exe):raise SystemExit('Missing executable '+exe)
    from PIL import Image
    import numpy,zstandard
    for p in (W/'logs',W/'proofs',W/'user',W/'scripts',G,R,M,K/'Transfer'):
        p.mkdir(exist_ok=True,parents=True)
    marker.write_text('First Play\n')
    env=os.environ.copy()
    env.update({name:str(value) for name,value in dict(O=O,K=K,D=D,G=G,R=R,M=M,W=W,BL=args.blender,BLENDER_USER_CONFIG=W/'user',BLENDER_USER_SCRIPTS=W/'scripts',PYTHONDONTWRITEBYTECODE=1,OPENBLAS_NUM_THREADS=1,FBX_SAMPLES=args.external.resolve() if args.external else '',STILLS=0,WRITE_MAP=0,KEEP_TEST='',RENDER_CHECK=1).items()})
    blender=[args.blender,'-b','-t','8','--factory-startup','--disable-autoexec','--python-exit-code','1','--python-expr','import sys,os;sys.path.insert(0,os.getcwd());sys.dont_write_bytecode=True','-P']
    engine=['godot','--headless','--path',str(W/'Test')]
    def run(tag,argv,**more):
        stamp=W/'logs'/(tag+'.ok')
        if args.resume and stamp.exists():return
        log=W/'logs'/(tag+'.log')
        t=time.monotonic()
        print('Running',tag,flush=True)
        with log.open('w') as f:
            r=subprocess.run(argv,cwd=D,env={**env,**more},stdout=f,stderr=subprocess.STDOUT,timeout=4800)
        lines=log.read_text(errors='ignore')
        if r.returncode or 'SCRIPT ERROR:' in lines or '\nERROR:' in lines:
            print(lines[-1350:]);raise RuntimeError('See '+str(log))
        stamp.write_text('%.1f s\n'%(time.monotonic()-t))
    def py(name,*extra):run(name,[sys.executable,name+'.py',*extra])
    for name in ('blocks','export_levels','export_runners','icons'):run(name,blender+[name+'.py'])
    py('assemble','--test')
    run('import',engine+['--import'])
    run('mapping',engine+['--script',str(D/'profile.gd')],WRITE_MAP='1')
    run('with-map',[sys.executable,'assemble.py','--test'])
    run('replay',engine+['--fixed-fps','60','--script',str(D/'replay.gd')])
    for name in ('plates','gallery'):run(name,blender+[name+'.py'])
    run('game-capture',['godot','--path',str(W/'Test'),'--audio-driver','Dummy','--fixed-fps','60','--disable-vsync','--disable-render-loop','--resolution','1440x900','--script',str(D/'movie.gd'),'--quit-after','3220'])
    py('encode')
    py('clean_media')
    py('guide')
    py('package')
    py('verify')
    py('edit_test')
    py('map_check')
    py('interoperability')
    run('guide-check',['node','test_guide.js'])
    for f in (D/'store').glob('*.md'):shutil.copyfile(f,O/'Listing'/f.name)
    if args.preview:run('mac-preview',['sh','local_preview.sh'])
    if (D/'report.py').exists():py('report')
    marker.unlink()
    print('Complete',O,flush=True)
if __name__=='__main__':main()
