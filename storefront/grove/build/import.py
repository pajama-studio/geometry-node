import bpy,os
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=os.path.abspath("build/test.glb"))
print([(a.name,a.data_type) for a in bpy.context.object.data.attributes])
