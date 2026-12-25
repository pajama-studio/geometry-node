import bpy,sys,os,numpy as np
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=os.path.abspath(sys.argv[-1]),disable_bone_shape=True,merge_vertices=False,import_pack_images=True,import_select_created_objects=False,loglevel=50,import_scene_as_collection=False)
s=bpy.context.scene
for o in s.objects:
 print('Node',o.name,o.type,o.parent and o.parent.name,list(o.location),[m.type for m in o.modifiers])
 if o.type=='ARMATURE':
  print('Bones',[(v.name,tuple(round(x,3)for x in v.head_local),round(v.length,3))for v in list(o.data.bones)[:8]])
  print('Animation',o.animation_data and o.animation_data.action)
for k in [0,6,12,24,72,144]:
 s.frame_set(k)
 dg=bpy.context.evaluated_depsgraph_get()
 for o in s.objects:
  if o.type=='MESH':
   a=o.evaluated_get(dg);vs=np.asarray([a.matrix_world@v.co for v in a.data.vertices]);print('Frame',k,vs.shape,np.round(vs.min(axis=0),4),np.round(vs.max(axis=0),4))

