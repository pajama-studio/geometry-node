# SPDX-License-Identifier: GPL-3.0-or-later
"""Render both edits from the saved cameras. Do not alter the authored files."""
from pathlib import Path
import sys,os,json,hashlib,time
sys.path.insert(0,str(Path(__file__).resolve().parent))
from play import *
def shotdir(tag):
    return WORKING/'shots'/tag
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def run(keys):
    bpy.ops.wm.open_mainfile(filepath=str(BLEND),load_ui=False,use_scripts=False)
    w=int(os.getenv('WIDTH','1920'));h=int(os.getenv('HEIGHT','1080'));samples=int(os.getenv('SAMPLES','12'))
    identity=digest(BLEND)
    tags=['cut','wide']if 'both'in keys else ['wide'if 'wide'in keys else 'cut']
    frames=[int(k)for k in keys if k.isnumeric()]or list(range(1,DUR+1))
    for tag in tags:
        ctx.window.scene=bpy.data.scenes['01 | The Landing'if tag=='wide'else'02 | One More Turn']
        s=ctx.scene
        root=shotdir(tag)
        root.mkdir(exist_ok=True,parents=True)
        fixed=dict(source_sha256=identity,version=bpy.app.version_string,width=w,height=h,samples=samples,fps=24,scene=s.name)
        contract=root/'settings.json'
        if contract.exists():assert json.loads(contract.read_text())==fixed,(contract,fixed)
        else:contract.write_text(json.dumps(fixed,indent=2))
        s.render.engine='CYCLES'
        s.cycles.max_bounces=5
        s.cycles.diffuse_bounces=3
        s.render.use_persistent_data=True
        s.render.image_settings.compression=12
        s.render.use_file_extension=True
        for f in frames:
            s.frame_set(f)
            lens=s.camera.name[0]
            assert lens==('A'if tag=='wide'else shot(f)),(f,lens)
            label='%03d'%f
            file=root/(label+'.png')
            info=root/(label+'.json')
            if info.is_file()and file.is_file()and file.stat().st_size>35000:
                m=json.loads(info.read_text())
                if digest(file)==m.get('sha256')and m['source_sha256']==identity and m['frame']==f and m['camera']==lens:continue
            # Shared wide exposures in both edits use the same photons.
            other=shotdir('wide' if tag=='cut' else 'cut')
            repeated=False
            if lens=='A'and (other/info.name).exists()and (other/file.name).exists():
                m=json.loads((other/info.name).read_text())
                if m['source_sha256']==identity and m['camera']==lens and m['frame']==f and m['samples']==samples and m['width']==w and m['height']==h and m['sha256']==digest(other/file.name):
                    import shutil
                    shutil.copyfile(other/file.name,file);repeated=True
            if not repeated:render(label,samples,root,w,h)
            meta=dict(**fixed,camera=lens,frame=f,sha256=digest(file),from_same_exposure=repeated)
            info.write_text(json.dumps(meta,indent=2))
        print('FINISHED',tag,len(frames),flush=True)
    assert digest(BLEND)==identity
if __name__=='__main__':run(sys.argv[sys.argv.index('--')+1:])

