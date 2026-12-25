from verify import K,W,D,R,task,shutil,os
def run():
    src=K/'Godot'
    clone=W/'Edited-copy'
    if clone.is_dir():shutil.rmtree(clone)
    shutil.copytree(src,clone,ignore=shutil.ignore_patterns('.godot','*.uid','*.import'))
    p=clone/'Courses'/'06-Workshop-B.tscn'
    content=p.read_text()
    assert content.count('position = Vector3(0, 0, -9)')==1
    p.write_text(content.replace('position = Vector3(0, 0, -9)','position = Vector3(1.75, 0, -9)'))
    p=clone/'experiments.gd'
    content=p.read_text()
    assert content.count('"Centre"')==1
    p.write_text(content.replace('"Centre"','"Right"'))
    godot=['godot','--headless','--path',str(clone)]
    task('workshop-import',godot+['--import'])
    task('workshop-run',godot+['--fixed-fps','60','--script',str(D/'edit.gd')])
    shutil.copyfile(W/'Workshop.json',R/'Workshop.json')
if __name__=='__main__':run()
