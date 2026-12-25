import bpy,os
bpy.ops.wm.read_factory_settings(use_empty=True)
f=os.path.expanduser('~/Documents/pajama-studio/wanderer/assets/anims/idle.fbx')
bpy.ops.import_scene.fbx(filepath=f)
for o in bpy.context.scene.objects:
 if o.type=='ARMATURE':
  print(o.name,o.scale,list(o.rotation_euler))
  bs=o.data.bones
  print(len(bs),[b.name for b in bs])
  for b in bs:
   if 'Right' not in b.name and not any(n in b.name for n in ('Ring','Pinky','Middle','Index','Thumb')):
    print(b.name,b.parent.name if b.parent else '',*(tuple(round(n,4) for n in v) for v in (o.matrix_world@b.head_local,o.matrix_world@b.tail_local,(o.matrix_world@b.matrix_local).to_quaternion())))
for a in bpy.data.actions:print('action',a.name,list(a.frame_range))
