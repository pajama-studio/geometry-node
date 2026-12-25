"""Test actual Advanced Import settings on independent copies without renaming the demo."""
from verify import K,W,D,R,task,shutil
def run():
    src=K/'Godot'
    clone=W/'Bone-map-check'
    if clone.is_dir():shutil.rmtree(clone)
    clone.mkdir()
    (clone/'project.godot').write_text('config_version=5\n[application]\nconfig/name="Bone map check"\n[rendering]\nrenderer/rendering_method="gl_compatibility"\n')
    for file in list((src/'Assets/Runners').glob('*.glb'))+[src/'FirstPlayHumanoid.tres']:
        shutil.copyfile(file,clone/file.name)
    engine=['godot','--headless','--path',str(clone)]
    task('map-in',engine+['--import'])
    task('map-config',engine+['--script',str(D/'map_check.gd')],{'PREPARE':'1'})
    shutil.rmtree(clone/'.godot')
    task('map-reimport',engine+['--import'])
    task('map-audit',engine+['--script',str(D/'map_check.gd')])
    shutil.copyfile(W/'Map-probe.json',R/'Humanoid-remap.json')
if __name__=='__main__':run()
