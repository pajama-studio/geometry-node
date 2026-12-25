from pathlib import Path
import sys,os,bpy
src=Path(os.environ['ARENA'])/'Director'
sys.path.insert(0,str(src))
import town_duets as app
kit=Path(os.environ['TW'])/'Readback/Town-at-Work'
app.register()
scene=bpy.context.scene
print('OPTIONS',app.read_choices(app.settings(bpy.context)),scene.bl_rna.properties['frame_start'].hard_min)
assert bpy.ops.pjduet.choose(filepath=str(kit/'Catalogue.json'))=={'FINISHED'}
for k in (1,7,1):
    pg=app.settings(bpy.context);pg.preset=str(k);pg.timing=True;pg.markers=True
    assert bpy.ops.pjduet.set(task='IDEA')=={'FINISHED'}
    assert bpy.ops.pjduet.stage()=={'FINISHED'}
    print('ROOT',bpy.context.active_object.name,bpy.context.active_object['Cue code'],len(bpy.context.active_object.children),len(bpy.data.actions))
    print('LIBRARY',[(a.name,a.users)for a in bpy.data.libraries]);scene.frame_set(39)
app.unregister()
print('COMPLETE',len(scene.objects),len(scene.timeline_markers))

