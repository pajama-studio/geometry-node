from export import *
clean()
bpy.ops.import_scene.gltf(filepath=str(next(BOARDS.glob('090-*.glb'))),import_shading="NORMALS",merge_vertices=False)
for o in ctx.scene.objects:print(o.name,o.type,o.get('Part'),o.get('Number'),len(o.data.polygons) if o.data else '-')
for m in bpy.data.materials:print('mat',m.name,m.use_backface_culling)
print('img',[(i.name,i.filepath,list(i.size),int(i.packed_file.size) if i.packed_file else '-') for i in bpy.data.images])
