from views import *
import os
scene_path=B/'Parts.blend'
def thumbs():
    bpy.ops.wm.open_mainfile(filepath=str(scene_path),use_scripts=False)
    obs=[o for o in bpy.context.scene.objects if o.type=='MESH']
    for o in list(bpy.context.scene.objects):
        if o.type!='MESH':bpy.data.objects.remove(o,do_unlink=True)
        else:o.hide_render=True
    light((0,0,.4),4,(.6,-1,.75),1.9,power=.99)
    pics=K/'Guide'/'Parts'
    photos=[];sc=bpy.context.scene
    for ob in obs:
        ob.hide_render=False
        ob.location=(0,0,0)
        p=V((0,0,(min(v.co.z for v in ob.data.vertices)+max(v.co.z for v in ob.data.vertices))*.5))
        label=ob.name
        vec=(.69,-1,.71)
        if 'Ramp-' in label or 'Fall-' in label or 'Stair-' in label:vec=(.97,-.68,.6)
        if ob['Pivot']=='paint':vec=(0,-.165,1.)
        elif ob['Family'] in ('Decks','Bridges'):vec=(.45,-1,.95)
        frame(p,5.,vec,20.)
        inv=sc.camera.rotation_euler.to_matrix().inverted()
        points=[inv@(v.co-p) for v in ob.data.vertices]
        half=max(max(abs(v.x),abs(v.y)*1.25) for v in points)
        sc.camera.data.ortho_scale=2.34*half
        if label=='Rail':sc.camera.data.ortho_scale*=1.05
        if '--test' not in sys.argv or label in ('Slope','Rail','Ramp-300-400-100','Arrow-Bypass','Height-145','Gap-250','Podium','Deck-8-8','Corner-cut'):
            render(pics/(label+'.jpg'),320,256,5)
            photos.append(label)
        ob.hide_render=True
    print('Rendered',len(photos),'part tiles')
def embed():
    bpy.ops.wm.open_mainfile(filepath=str(scene_path),use_scripts=False)
    bpy.context.preferences.filepaths.save_version=0
    count=0
    for o in bpy.context.scene.objects:
        if o.type!='MESH':continue
        with bpy.context.temp_override(id=o):
            assert bpy.ops.ed.lib_id_load_custom_preview(filepath=str(K/'Guide'/'Parts'/(o.name+'.jpg')))=={'FINISHED'}
        count+=1
    bpy.ops.wm.save_as_mainfile(filepath=str(scene_path),compress=True,relative_remap=False)
    bpy.ops.wm.open_mainfile(filepath=str(scene_path),use_scripts=False)
    all_items=[o for o in bpy.context.scene.objects if o.type=='MESH']
    assert len(all_items)==121 and all(o.preview and o.preview.image_size[0]>0 for o in all_items)
    print('Checked previews',count)
if __name__=='__main__':
    if '--embed' not in sys.argv:thumbs()
    if '--test' not in sys.argv:embed()

