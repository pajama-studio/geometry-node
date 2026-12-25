"""Reimport a complete level and each runner together. Ray-test the real, unpainted floor."""
from validate_rig import *
from mathutils.bvhtree import BVHTree
def take(index):
    p=player(index);reset()
    bpy.ops.import_scene.gltf(filepath=str(K/'GLB'/'Courses'/'07-Circuit.glb'))
    bpy.context.view_layer.update()
    vertices=[];triangles=[]
    for o in bpy.context.scene.objects:
        if o.type!='MESH':continue
        start=len(vertices)
        vertices.extend(o.matrix_world@v.co for v in o.data.vertices)
        o.data.calc_loop_triangles()
        for tri in o.data.loop_triangles:
            ids=tuple(start+i for i in tri.vertices)
            if all(abs(vertices[j].z)<.00002 for j in ids):triangles.append(ids)
    ground=BVHTree.FromPolygons(vertices,triangles,all_triangles=True)
    before=set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=str(G/'Assets'/'Runners'/(p.name+'.glb')))
    sc=bpy.context.scene;sc.render.fps=30
    rig=next(o for o in bpy.data.objects if o not in before and o.type=='ARMATURE')
    mesh=next(o for o in bpy.data.objects if o not in before and o.type=='MESH' and o.vertex_groups)
    bpy.context.view_layer.update()
    base=geo(mesh,True)
    cuts={side:np.where((base[:,0]*sign>0.)&(base[:,2]<.00001))[0] for side,sign in [('Left',1),('Right',-1)]}
    print(mesh.name,base.shape,base.min(axis=0),base.max(axis=0),[len(x) for x in cuts.values()])
    assert min(map(len,cuts.values()))>12
    ref=json.loads((W/(p.name+'-contacts.json')).read_text())
    reports={}
    for track in rig.animation_data.nla_tracks:track.mute=True
    for clip,(length,speed,loop) in CLIPS.items():
        signed=[];feet=Counter()
        action=next(a for a in bpy.data.actions if a.name.split('|')[-1]==clip)
        rig.animation_data.action=action
        for i in range(length+1):
            sc.frame_set(i+round(action.frame_range[0]))
            shape=geo(mesh);where=1.55+speed*p.k*i/30.
            for n in cuts:
                if ref[clip][i][n]['contact']!='flat':continue
                feet[n]+=1
                for x,y,z in shape[cuts[n]]:
                    hit,normal,idx,dist=ground.ray_cast(V((-x,where-y,z+.12)),V((0,0,-1)),.23)
                    assert hit is not None and normal.z>.99,(n,i,z,where,normal)
                    signed.append(float(z-hit.z))
        if signed:
            assert min(signed)>-.00001 and max(signed)<.00001
            reports[clip]=dict(rays=len(signed),feet=feet,minimum=min(signed),maximum=max(signed))
    return reports
if __name__=='__main__':
    data={player(i).name:take(i) for i in range(3)}
    print('Sole rays',sum(c['rays'] for p in data.values() for c in p.values()))
    dump(R/'Ground-support.json',data)

