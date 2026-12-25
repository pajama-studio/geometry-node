from common import *
for fmt,path in [('GLB',G/'Assets/Runners/Pace.glb'),('FBX',K/'FBX/Runners/Pace-Motion.fbx'),('GLB',K/'Bind/Pace-Bind.glb'),('FBX',K/'FBX/Runners/Pace-Bind.fbx')]:
    reset()
    if fmt=='GLB':bpy.ops.import_scene.gltf(filepath=str(path))
    else:bpy.ops.import_scene.fbx(filepath=str(path))
    for o in bpy.data.objects:
        if o.type=='ARMATURE':
            print('Armature',o.name,len(o.data.bones),o.scale,tuple(o.rotation_euler),o.data.bones[0].name,list(o.matrix_world@o.data.bones[0].head_local))
        elif o.type=='MESH':
            print('Mesh',o.name,len(o.data.vertices),len(o.data.loop_triangles),len(o.vertex_groups),o.scale,tuple(o.rotation_euler),tuple(o.dimensions))
        else:print('Node',o.name)
    print('Actions',[(ac.name,tuple(ac.frame_range)) for ac in bpy.data.actions])
