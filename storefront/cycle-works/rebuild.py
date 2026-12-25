"""Rebuild Wheelhouse in a genuinely fresh work area. Never use an existing output as the destination."""
from __future__ import annotations
import argparse,os,shutil,subprocess,sys,time
from pathlib import Path
HERE=Path(__file__).resolve().parent
PHOTOS='Bell-front|Title-square|Bell-wide|Bell-portrait|Workshop-front|Hero-square|Gate|Tea-stop|Hire-desk|Paint-shop|Racks|Kerb|Worktable|Bench-wear|Gallery|Campus-.*|Map-.*|Fleet|Day-Bell-tow|First-Ring|Service-[1-5]|Detail-.*|Figure-.*|.*-(Street|Back|Open|Left|Top|Entry|Drive|Brake|Hero)|Refit-.*|Haul-.*|Breakdown|Open-Bay.*|Return-.*|.*-Room|Trailer'
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('destination',type=Path,help='A NEW directory. The build never writes to previous products.')
    parser.add_argument('--through',choices=['geometry','buyer','stills','all'],default='all')
    parser.add_argument('--cpu',action='store_true',help='Use CPU rendering even when Metal is available')
    parser.add_argument('--threads',default='4')
    opt=parser.parse_args()
    location=opt.destination.expanduser().resolve()
    if location.exists():parser.error('Please supply an unused output directory.')
    if sys.version_info[:2]<(3,14):parser.error('Use Python 3.14+ for zstd archives.')
    env=os.environ.copy()
    for key in list(env):
        if key.startswith('WH_') or key in ('TOUR_TRIAL','INSPECT_TRIAL','PYTHONPATH','PYTHONHOME'):del env[key]
    o=location/'Product';w=location/'Work';k=o/'Wheelhouse';v=o/'Verification';m=o/'Listing'/'Media'
    b=env.get('B') or shutil.which('blender')
    y=env.get('Y',sys.executable)
    if not b or not Path(b).is_file():parser.error('Set B to the path to Blender 5.0.1')
    if not env.get('CW_CHROME') and opt.through!='geometry':parser.error('Set CW_CHROME to the Chrome executable.')
    for p in [k,v,m,w/'config',w/'scripts',w/'logs',w/'checks',w/'test',w/'pics',w/'renders']:
        p.mkdir(exist_ok=True,parents=True)
    env.update(PYTHONDONTWRITEBYTECODE='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',WH_CPU=str(int(opt.cpu)),B=b,
        BLENDER_USER_CONFIG=str(w/'config'),BLENDER_USER_SCRIPTS=str(w/'scripts'),
        O=str(o),W=str(w),K=str(k),V=str(v),M=str(m))
    clock=time.monotonic()
    def run(name,*cmd,**choices):
        print(round(time.monotonic()-clock,2),'s',name,flush=True)
        log=w/'logs'/name
        with log.open('wb') as f:
            done=subprocess.run([str(t) for t in cmd],cwd=HERE,env={**env,**choices},stdout=f,stderr=subprocess.STDOUT)
        if done.returncode:
            print(log.read_text(errors='replace')[-1800:],file=sys.stderr)
            raise SystemExit(done.returncode)
    def blender(path,*args,**choices):
        run(path,b,'-b','--factory-startup','-t',opt.threads,'--python-exit-code','1','--python-expr','import sys; sys.dont_write_bytecode=True','-P',HERE/(path+'.py'),'--',*args,**choices)
    def python(path,*args,exe=sys.executable):
        run(path,exe,HERE/(path+'.py'),*args)
    def node(path,*args):
        run('-'.join([path,*args]),'node',HERE/(path+'.cjs'),*args)
    blender('icons')
    blender('build')
    python('web_data')
    blender('map_pick')
    python('guide')
    if opt.through=='geometry':
        blender('verify')
        python('glb_audit',exe=y)
        print('Complete geometry preflight. Guide images, FILES.csv and packaging are later stages.',flush=True)
        return
    node('test_viewer')
    blender('photos','places','feature','parameters','cast','houses','frames',WH_CHOOSE=PHOTOS,WH_REPEAT='1')
    node('media','guide')
    python('pack')
    env['WH_TEST_KIT']=str(w/'unpacked'/'Wheelhouse')
    for job in ('test_install','verify','form_review','fittings'):blender(job)
    blender('mechanics','full')
    node('test_viewer')
    blender('test_generated')
    node('test_pages')
    python('glb_audit',exe=y)
    python('pack','verify')
    if opt.through=='buyer':return
    if env.get('Q') and env.get('A'):
        blender('join','render')
        blender('manual_join')
    blender('compare')
    blender('inspection')
    node('media','proof')
    node('media','listing')
    if opt.through=='all':
        node('tour_browser')
        blender('tour')
        node('tour_movie')
    python('pack','verify')
    python('release','rebuild')
    print('Complete. See',o,flush=True)
if __name__=='__main__':main()

