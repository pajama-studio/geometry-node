from studio import *
clean()
ctx.scene.render.fps=24
bpy.ops.import_scene.gltf(filepath=str(K/'GLB'/'Tidemarch.glb'))
print('Actions',[[e.name,len(e.slots),min(e.frame_range),max(e.frame_range)] for e in bpy.data.actions][:12])
for name in ('Hull','Footway_01_Gimbal','Footway_01_Shoe','Beacon_motor','Drive_01'):
 o=bpy.data.objects[name];a=o.animation_data
 print(name,'slot',a and a.action_slot,'tracks',a and [(n.name,n.mute,[(s.action.name,s.action_slot.name_display) for s in n.strips]) for n in a.nla_tracks],o.type,len(o.children))
for frm in (0,1,10,23,49,72,96,97):
 ctx.scene.frame_set(frm)
 print('Pose',frm,list(bpy.data.objects['Footway_01_Shoe'].matrix_world.translation),list(bpy.data.objects['Hull'].location))
