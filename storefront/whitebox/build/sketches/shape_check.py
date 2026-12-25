"""Construction-stage lookdev. No precomputed images influence skin or render."""
from views import *
from motion import Animator,build
reset()
who=int(arg('--pilot',1))
a=Animator(*build(who))
a.mesh.hide_render=True
light((0,0,1.65),6,(0,-1,.03),3)
poses=[('Ready',.5,0),('Ready',.25,180),('Crouch',.56,25),('Run',.0,48),('Jump',.5,95),('Signal',.48,-20),('Sneak',.16,145),('Walk',.78,190)]
for i,(name,t,heading) in enumerate(poses):
    a.pose(name,t)
    bpy.context.view_layer.update()
    ob=a.mesh.evaluated_get(bpy.context.evaluated_depsgraph_get())
    me=bpy.data.meshes.new_from_object(ob)
    frozen=bpy.data.objects.new(name,me)
    bpy.context.scene.collection.objects.link(frozen)
    frozen.matrix_world=Mat.Translation(((i%4-1.5)*1.41,0,2.22*(1-i//4)))@Mat.Rotation(radians(heading),4,'Z')@ob.matrix_world.copy()
frame((0,0,2.02),5.9,(0,-1,.03),13,0)
render(W/'proofs'/('silhouette'+str(who)+'.jpg'),1090,869,7)
