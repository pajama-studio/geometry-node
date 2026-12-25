from native import *
bpy.ops.wm.read_factory_settings(use_empty=True)
s=ctx.scene
s.render.fps=24
for name in ['Bellwater-Cat-Lift','Ladder-Down']:
 bpy.ops.import_scene.gltf(filepath=str(M/(name+'.glb')))
print('Action',[(a.name,list(a.frame_range))for a in bpy.data.actions])
print('Objects',[(o.name,o.type)for o in bpy.data.objects])
print('sum',sum(len(o.data.polygons)for o in bpy.data.objects if o.type=='MESH'))
for i in [0,1,8,9,55,107,108,109]:
 s.frame_set(i);ctx.view_layer.update()
 print(i,*[[round(v,6)for v in bpy.data.objects[k].matrix_world.translation]for k in ['Basket','PullKnot','Passenger','FootStep']])

