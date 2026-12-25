"""Lakeside Life 1.0.2. Local build and acceptance runner, with no network operations."""
import os,sys,shutil,json,subprocess,argparse,time,re
from pathlib import Path
here=Path(__file__).resolve().parent
def command_line():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--work',type=Path,required=True,help='An empty scratch folder on first use')
    p.add_argument('--out',type=Path,required=True,help='An empty delivery folder on first use')
    p.add_argument('--blender',default=shutil.which('blender') or 'blender')
    p.add_argument('--node',default=shutil.which('node') or 'node')
    p.add_argument('--browser',help='Path to the Chromium binary for Playwright')
    p.add_argument('--ffmpeg',default=shutil.which('ffmpeg') or 'ffmpeg')
    p.add_argument('--quayside',type=Path,help='Optional parent of Quayside-Block, for the joint test')
    p.add_argument('--market',type=Path,help='Optional parent of Market-Day, for the joint test')
    p.add_argument('--threads',type=int,default=6)
    p.add_argument('--begin',default='icons',help='First stage for a resumed run')
    p.add_argument('--end',default='finish',help='Last stage to run')
    p.add_argument('--cpu',action='store_true',help='Do not request Metal for Cycles')
    p.add_argument('--show-stages',action='store_true',help='Show stage names without running anything')
    return p.parse_args()
def run():
    opt=command_line()
    out,work=opt.out.expanduser().resolve(),opt.work.expanduser().resolve()
    assert not (out==work or out in work.parents or work in out.parents)
    assert not (here in (out,work) or out in here.parents or work in here.parents)
    env=dict(os.environ,MD_OUT=str(out),MD_WORK=str(work),MD_FORCE='1',MD_CPU='1' if opt.cpu else '0',
      BLENDER_USER_CONFIG=str(work/'config'),BLENDER_USER_SCRIPTS=str(work/'scripts'),
      PYTHONDONTWRITEBYTECODE='1',PYTHONUNBUFFERED='1',MD_FFMPEG=opt.ffmpeg)
    if opt.browser:env['MD_CHROMIUM']=str(Path(opt.browser).expanduser().resolve())
    for k in ('Q_ORIGINAL','M1'):env.pop(k,None)
    if opt.quayside:
        root=opt.quayside.resolve()
        assert root!=out and (root/'Quayside-Block/Scenes/Block-A.blend').is_file()
        env['Q_ORIGINAL']=str(root)
    if opt.market:
        root=opt.market.resolve()
        assert root!=out and (root/'Market-Day/Scenes/Hall-Square.blend').is_file()
        env['M1']=str(root)
    def blend(name,*args):
        return [opt.blender,'--background','--factory-startup','-t',str(opt.threads),
            '--disable-autoexec','--python-exit-code','1','--python',str(here/(name+'.py'))]+(['--',*args] if args else [])
    def py(name,*args):return [sys.executable,str(here/(name+'.py')),*args]
    def node(name,*args):return [opt.node,str(here/(name+'.cjs')),*args]
    stages=[
      ('icons',blend('icons')),('models',blend('build')),('forms',blend('form_audit','LL')),('tools',blend('kit')),('atlas',py('atlas')),
      ('contacts',blend('shapes')),('paint',blend('overpaint')),('people',blend('castinspect')),('layers',blend('sections')),
      ('main-photos',blend('press','sets','rear','rooms','plots','towns','maps')),
      ('detail-photos',blend('stories','stories','details','hands','cast','workshops','extra')),
      ('harbour-photos',blend('coastshots','coast')),
      ('thumbnails',node('images','thumbs','fresh')),('pictures',node('images','sets','fresh')),
      ('web',node('test_ui')),('outputs',node('test_scene')),('assembly-photos',blend('separate','levels')),
      ('images',node('images','all','fresh')),('guide',py('guide')),('guide-review',node('test_guide')),
      ('listing',node('media')),('demonstration',node('showcase')),('tour',node('tour')),('archive',py('pack')),
      ('unpack-verify',blend('verify')),('unpack-install',blend('test_install')),
      ('unpack-tools',blend('test_builder')),('unpack-web',node('test_ui')),
      ('unpack-output',node('test_scene')),('unpack-exports',blend('test_exports')),
      ('unpack-guide',node('test_guide')),('unpack-inventory',blend('inventory'))]
    if shutil.which('assimp'):stages.append(('unpack-assimp',py('test_assimp',shutil.which('assimp'))))
    if opt.quayside or opt.market:stages.append(('unpack-joints',blend('test_neighbours')))
    if (sys.platform=='darwin' and Path('/usr/bin/ditto').exists()) or shutil.which('unzip'):
        stages.append(('portability',node('portable')))
    stages.append(('finish',py('finish')))
    names=[label for label,cmd in stages]
    if opt.show_stages:
        print(' '.join(names))
        return
    a,b=names.index(opt.begin),names.index(opt.end)+1
    assert a<b
    if 'finish' in names[a:b]:assert here!=(out/'Verification'/'Source').resolve()
    marker=work/'.lakeside-life-1'
    if work.exists() and any(work.iterdir()):
        if not marker.is_file() or marker.read_text().strip()!=str(out):
            raise SystemExit('Choose a clean work folder or a matching Lakeside Life build.')
    if out.exists() and any(out.iterdir()):
        if not marker.is_file() or not (out/'Lakeside-Life').is_dir() or not (out/'Verification').is_dir():
            raise SystemExit('Choose a separate empty output directory.')
        if (out/'Manifest.sha256').exists():raise SystemExit('A release is already sealed. Choose a separate output folder.')
    for folder in [out,out/'Verification',out/'Lakeside-Life',work,work/'logs',work/'config',work/'scripts']:
        folder.mkdir(parents=True,exist_ok=True)
    marker.write_text(str(out)+'\n')
    scratch=work/'Extracted'
    for stage,cmd in stages[a:b]:
        print('Start',stage,flush=True)
        conf=dict(env)
        if stage.startswith('unpack-'):
            # The buyer files in this subtree were extracted from the actual ZIP.
            # Test expectations are copied beside the buyer folder, never into it.
            assert (scratch/'Lakeside-Life/START.html').is_file()
            reports=scratch/'Verification'
            reports.mkdir(exist_ok=True)
            for src in (out/'Verification').glob('*.json'):
                if src.name in ('Items.json','Recipes.json','Build.json') or src.name.startswith('Build-'):
                    shutil.copyfile(src,reports/src.name)
            conf['MD_OUT']=str(scratch)
        log=work/'logs'/('release-'+stage+'.log')
        start=time.monotonic()
        with log.open('w') as f:
            code=subprocess.run(cmd,env=conf,cwd=here,stdout=f,stderr=subprocess.STDOUT).returncode
        if code:
            print(log.read_text(errors='replace')[-2000:],file=sys.stderr)
            raise SystemExit('Stopped at '+stage+'. See '+str(log))
        print('Complete',stage,round(time.monotonic()-start,1),'s',flush=True)
if __name__=='__main__':
    run()
