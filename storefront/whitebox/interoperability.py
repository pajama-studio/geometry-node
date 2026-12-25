"""Apply the 52-name map to imported copies and sample the buyer's own take viewer."""
from verify import K,W,D,R,task,shutil,os
from pathlib import Path
import json
def test(source_root):
    clone=W/'Fit-test'
    if clone.is_dir():shutil.rmtree(clone)
    clone.mkdir()
    src=source_root/'Godot'
    external=os.getenv('FBX_SAMPLES','')
    try:
        (clone/'project.godot').write_text('config_version=5\n[application]\nconfig/name="Check motion import"\n[rendering]\nrenderer/rendering_method="gl_compatibility"\n')
        files=list((src/'Assets/Runners').glob('*.glb'))+[src/'FirstPlayHumanoid.tres',source_root/'FBX/Runners/Pip-Motion.fbx']+list((source_root/'Transfer').glob('TakeCheck.*'))
        if external:files.extend(Path(external)/(k+'.fbx') for k in ('walk','run','jump','idle'))
        for p in files:shutil.copyfile(p,clone/p.name)
        engine=['godot','--headless','--path',str(clone)]
        task('fbx-in',engine+['--import'])
        for p in clone.glob('*.import'):
            if not p.stem.endswith(('.glb','.fbx')):continue
            name=p.stem.split('.')[0]
            loc=name+'/' if p.stem.endswith('.glb') else 'Pip/' if name=='Pip-Motion' else ''
            node='PATH:'+loc+'Skeleton3D'
            data=p.read_text()
            assert data.count('_subresources={}')==1
            data=data.replace('_subresources={}','_subresources={\n"nodes": {\n"'+node+'": {\n"retarget/bone_map": Resource("res://FirstPlayHumanoid.tres"),\n"retarget/bone_renamer/rename_bones": true\n}\n}\n}')
            if name in ('walk','run','jump','idle'):
                fix='"retarget/rest_fixer/fix_silhouette/enable": true,\n"retarget/rest_fixer/fix_silhouette/filter": [&"LeftFoot", &"RightFoot", &"LeftToes", &"RightToes"]'
                data=data.replace('"retarget/bone_renamer/rename_bones": true','"retarget/bone_renamer/rename_bones": true,\n'+fix)
            p.write_text(data)
        shutil.rmtree(clone/'.godot')
        task('fbx-remap',engine+['--import'])
        task('fbx-compare',engine+['--script',str(D/'crossplay.gd'),'--quit-after','200'],{'WITH_SAMPLES':'1' if external else '0'})
        results=json.loads((W/'Interop.json').read_text())
        assert results['pass'] and len(results['takes'])==(39 if external else 27)
        results['external_silhouette_fix']=bool(external)
        results['filter']=['LeftFoot','RightFoot','LeftToes','RightToes'] if external else []
        (R/'Godot-transfer.json').write_text(json.dumps(results,indent=2)+'\n')
        if os.getenv('RENDER_CHECK'):
            task('take-images',['godot','--path',str(clone),'--audio-driver','Dummy','--disable-vsync','--fixed-fps','60','--resolution','800x750','--script',str(D/'take_view.gd'),'--quit-after','140'],{'WITH_SAMPLES':'1' if external else '0'})
            for n in ('Pip','Pace','Rook'):
                f=W/'proofs'/('Take-'+n+'-Pip-Motion.jpg')
                shutil.copyfile(f,R/'Proofs'/f.name)
    finally:
        if not os.getenv('KEEP_TEST'):shutil.rmtree(clone,ignore_errors=True)
if __name__=='__main__':test(K)
