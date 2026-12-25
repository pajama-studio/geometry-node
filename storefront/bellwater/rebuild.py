"""Rebuild the offline pack into fresh directories. No web access or seller operations."""
from pathlib import Path
import os,sys,subprocess,shutil,hashlib,json,datetime,argparse
from shutil import which
SOURCE=Path(__file__).resolve().parent
CHAPTERS=('models','guide','archive','verify','joins','photographs','preview','report')
def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def environment(dst,work):
    env=dict(os.environ)
    env.update(W=str(work),O=str(dst),K=str(dst/'Bellwater'),M=str(dst/'Listing'/'Media'),V=str(dst/'Verification'),
               BLENDER_USER_CONFIG=str(work/'config'),BLENDER_USER_SCRIPTS=str(work/'scripts'),
               PYTHONDONTWRITEBYTECODE='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1')
    env.pop('BW_TEST_KIT',None);env.pop('TOUR_TRIAL',None)
    for folder in [work/'config',work/'scripts',work/'logs',work/'checks',work/'test',work/'pics',work/'renders',
                   dst/'Bellwater',dst/'Verification',dst/'Listing'/'Media']:
        folder.mkdir(parents=True,exist_ok=True)
    return env
def locate(value,fallback):
    item=which(value) or next((str(x) for x in fallback if Path(x).is_file()),None)
    if not item:raise RuntimeError('Missing executable '+value)
    return item
def run(argv,env,tag):
    work=Path(env['W'])
    logfile=work/'logs'/(tag+'.log')
    print('Running',tag,'→',logfile.name,flush=True)
    with logfile.open('w',encoding='utf8') as f:
        res=subprocess.run(argv,env=env,cwd=SOURCE,stdout=f,stderr=subprocess.STDOUT)
    if res.returncode:
        print(logfile.read_text(errors='replace')[-3200:],file=sys.stderr)
        raise RuntimeError(tag+' failed. See '+str(logfile))
    print('Passed',tag,flush=True)
def build(args):
    if sys.version_info<(3,14):raise RuntimeError('Use Python 3.14 or later with compression.zstd')
    if not __debug__:raise RuntimeError('Run with Python assertions enabled')
    dst=args.destination.expanduser().resolve()
    work=(args.work or dst.with_name(dst.name+'.work')).expanduser().resolve()
    if dst==work or dst in work.parents or work in dst.parents or any(v==SOURCE or v in SOURCE.parents or SOURCE in v.parents for v in [dst,work]):
        raise ValueError('Supply two distinct fresh folders outside the source folder')
    stamp=work/'Rebuild.json'
    fresh=args.phase in ('all','models')
    if fresh:
        for p in [dst,work]:
            if p.exists() and any(p.iterdir()):raise ValueError('Refusing to overwrite '+str(p))
    elif not (stamp.is_file() and json.loads(stamp.read_text()).get('destination')==str(dst)):
        raise RuntimeError('Run models first. Resuming requires its matching work folder.')
    env=environment(dst,work)
    if fresh:stamp.write_text(json.dumps(dict(destination=str(dst),created=datetime.datetime.now().isoformat())))
    b=locate(env.get('B','blender'),['/Applications/Blender5.app/Contents/MacOS/Blender','/Applications/Blender.app/Contents/MacOS/Blender'])
    e=locate(env.get('NODE','node'),[])
    chrome=locate(env.get('CW_CHROME','google-chrome'),['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'])
    env['CW_CHROME']=chrome
    python=sys.executable
    np=env.get('Y',python)
    unzipped=work/'unpacked'/'Bellwater'
    def blender(tool,*params):
        run([b,'-b','-t',str(args.threads),'--factory-startup','--disable-autoexec','--python-exit-code','1',
           '--python-expr','import sys;sys.dont_write_bytecode=True','-P',str(SOURCE/(tool+'.py')),'--',*params],env,tool)
    def js(name,*params):run([e,str(SOURCE/(name+'.cjs')),*params],env,name+('-'+'-'.join(params) if params else ''))
    def py(name,*params):run([np if name=='glb_audit' else python,str(SOURCE/(name+'.py')),*params],env,name)
    phs=CHAPTERS if args.phase=='all' else [args.phase]
    for phase in phs:
        if phase=='joins' and args.skip_joins:continue
        if phase=='preview' and args.skip_preview:continue
        print('Section',phase,flush=True)
        if phase in ('verify','joins','photographs','preview','report'):
            if not (unzipped/'FILES.csv').is_file():raise RuntimeError('Create the local archive first')
            env['BW_TEST_KIT']=str(unzipped)
        if phase=='models':
            env['BW_FORCE']='1'
            blender('icons');blender('build');py('web_data');blender('map_pick')
        if phase=='guide':
            py('guide')
            js('test_viewer');blender('tutorial','render')
            blender('photos')
            js('media','guide')
            for f in ('Listing-EN.md','Seller-notes.md'):shutil.copyfile(SOURCE/f,dst/'Listing'/f)
        if phase=='archive':py('pack')
        if phase=='verify':
            js('test_pages');js('test_viewer');js('portable')
            for f in ['test_generated','test_install','in_place','verify','compare','triangles','form_review','coincident','fit_tests','tutorial','native_lesson','eaves']:
                blender(f)
            py('glb_audit');py('assimp_check')
        if phase=='joins':
            for key in ('F','Q','QF','A','AF'):
                if not env.get(key) or not (Path(env[key])/'Scenes').is_dir():
                    raise RuntimeError('Supply the older extracted block folder in '+key+' or use --skip-joins')
            blender('manual_join');blender('join','render')
        if phase=='photographs':
            blender('first_frame');blender('proof_views');blender('cradle','render');blender('transom');blender('joins_detail','saved');blender('roof_detail')
            js('review')
            # Use the fresh extraction for the store's editor screenshot.
            js('media','listing')
        if phase=='preview':
            js('tour_browser');blender('tour');js('tour_movie')
        if phase=='report':
            py('pack','verify')
            py('seal_report','rebuild')
    print('Output ready in',dst)
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('destination',type=Path,help='An empty output folder')
    parser.add_argument('--work',type=Path,help='Separate empty scratch folder, defaults to the output name plus .work')
    parser.add_argument('--phase',default='all',choices=('all',)+CHAPTERS)
    parser.add_argument('--threads',type=int,default=7)
    parser.add_argument('--skip-joins',action='store_true')
    parser.add_argument('--skip-preview',action='store_true')
    build(parser.parse_args())
