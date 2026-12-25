"""Local production only. No upload, seller or backup operations."""
import argparse,shutil,subprocess,os,sys,time,json,platform
from pathlib import Path
HERE=Path(__file__).resolve().parent
stages=['source','native','motion','bake','clips','portraits','stills','film','catalogue','builder','media','guide','seal','readback','finish']
def main():
    a=argparse.ArgumentParser(description=__doc__)
    for arg in ('out','work','blender'):a.add_argument('--'+arg,required=True,type=Path)
    a.add_argument('--browser',type=Path)
    a.add_argument('--threads',type=int,default=5)
    a.add_argument('--begin',choices=stages,default='source')
    a.add_argument('--through',choices=stages,default='finish')
    a.add_argument('--plan',action='store_true')
    args=a.parse_args()
    out=args.out.resolve();work=args.work.resolve();kit=out/'Town-at-Work';vf=out/'Verification'
    if not args.plan:
        assert args.blender.is_file()
        assert not (out/'Town-at-Work-v1.0.0.zip').exists() or stages.index(args.begin)>stages.index('seal'),'Use a fresh output folder for a new build.'
        if args.begin=='source':assert not (kit/'Catalogue.json').exists()and not (out/'Verification/Source').exists()
        assert out!=work and not out.is_relative_to(HERE) and not HERE.is_relative_to(out)
        for d in [work/'config',work/'scripts',work/'proof',work/'logs',vf,kit/'Add-on',out/'Listing/Media']:
            d.mkdir(parents=True,exist_ok=True)
    env=dict(os.environ,PYTHONUNBUFFERED='1',PYTHONDONTWRITEBYTECODE='1',MD_OUT=str(out),MD_WORK=str(work),BLENDER_USER_CONFIG=str(work/'config'),BLENDER_USER_SCRIPTS=str(work/'scripts'))
    if args.browser:env['MD_CHROMIUM']=str(args.browser.resolve())
    for key in 'PICK ONLY TRIAL CASES RUN GAP LAST FIRST STRIDE SHOTS UNPACKED REST BACK INDEX_ONLY'.split():env.pop(key,None)
    b=[args.blender.resolve(),'-b','--factory-startup','-t',str(args.threads),'--python-exit-code','1','-P']
    def blender(file,*args):return [*b,file+'.py','--',*args]
    def run(cmd,**extra):
        if args.plan:
            print(stage,' '.join(map(str,cmd)),extra);return
        log=work/'logs'/(stage+'.log')
        with log.open('ab')as f:
            subprocess.run(list(map(str,cmd)),stdout=f,stderr=subprocess.STDOUT,env=dict(env,**extra),cwd=HERE,check=True)
    def copy(src,dst):
        if not args.plan:shutil.copy2(src,dst)
    for stage in stages[stages.index(args.begin):stages.index(args.through)+1]:
        t=time.monotonic()
        if not args.plan:print('Starting',stage,flush=True)
        if stage=='source':
            for s in ('town_at_work.py','GPL-3.0-or-later.txt'):copy(HERE/s,kit/'Add-on')
            run(blender('production','source',*range(11)))
        elif stage=='native':
            run(blender('production','glb'))
            run(blender('rig_check',*sorted((kit/'Teams').glob('*.blend')),kit/'First-Shift.blend'))
            run(blender('interchange_test'))
            run(blender('match_test'))
            if not args.plan:shutil.copytree(kit/'Characters',work/'static/Characters',dirs_exist_ok=True)
        elif stage=='motion':
            run(blender('timeline'));run(blender('walk','collect'));run(blender('walk','build'));run(blender('crossing','save'))
        elif stage=='bake':
            run(blender('bank'));run(blender('bank_test'));run(blender('interchange_test'))
        elif stage=='clips':
            run(blender('motion_test'));run(blender('walk_test'),FULL='1')
            run(blender('compatibility'));run(blender('mixer_test'))
        elif stage=='portraits':
            run(blender('production','portraits'));run(['node','studies.cjs'])
        elif stage=='stills':
            run(blender('stills','cover','story','makeup','edit','walk','strips',*range(1,11)))
            run(blender('rig_photos'))
        elif stage=='film':
            run(blender('crossing','open','film'),WIDTH='1536',HEIGHT='864',SAMPLES='16')
            run(['ffmpeg','-hide_banner','-v','error','-y','-framerate','24','-start_number','1','-i',work/'towpath/Take-%03d.png','-c:v','libx264','-pix_fmt','yuv420p','-crf','16','-preset','slow','-movflags','+faststart','-an',out/'Listing/Media/Duck-Crossing.mp4'])
            run(['node','filmstrip.cjs'])
        elif stage=='catalogue':
            run([sys.executable,'catalogue.py','test']);run(blender('test_addon'))
        elif stage=='builder':
            run(['node','cast_test.cjs']);run(blender('cast_test'))
            run(['node','fit_test.cjs']);run(blender('cast_test'),CASES='clicks')
        elif stage=='media':
            run(['node','media.cjs'])
            for s in ('Listing-EN.md','Seller-notes.md'):copy(HERE/s,out/'Listing')
        elif stage=='guide':
            run([sys.executable,'guide.py']);run(['node','guide_test.cjs'])
        elif stage=='seal':
            run([sys.executable,'seal.py'])
        elif stage=='readback':
            run(blender('unpack_check'));run(blender('glb_contract'))
            for script in ('guide_test','fit_test'):run(['node',script+'.cjs'],UNPACKED=str(work/'Readback/Town-at-Work'))
            run(blender('cast_test'),CASES='clicks')
        elif stage=='finish':
            run([sys.executable,'finish.py'])
        if not args.plan:print('Verified',stage,round(time.monotonic()-t,2),'seconds',flush=True)
if __name__=='__main__':main()

