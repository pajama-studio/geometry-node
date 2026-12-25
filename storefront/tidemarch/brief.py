from assemble import *
bpy.ops.wm.open_mainfile(filepath=str(K/'Blender/Assembly-Studies.blend'),load_ui=False,use_scripts=False)
for s in bpy.data.scenes:
 print(s.name,s.camera.data.ortho_scale,[ob.name for ob in s.objects if 'Paper floor' in ob.name])
