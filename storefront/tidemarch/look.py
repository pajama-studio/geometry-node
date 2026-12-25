from studio import *
p=Path(sys.argv[-1]);clean()
bpy.ops.import_scene.gltf(filepath=str(p))
studio((0,0,18),(54,-65,32),85,w=1300,h=1000)
s=ctx.scene
s.frame_set(1)
render(p.stem+'-sample',5)
print('objects',len(s.objects),'import',len(bpy.data.actions))
