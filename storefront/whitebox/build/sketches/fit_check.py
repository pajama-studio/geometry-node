"""Private optional checks on locally held source animation. Only aggregate metrics are retained."""
from common import *
import first_play_transfer as fp
from mathutils.bvhtree import BVHTree
from collections import Counter
import numpy as np
def region(p):
    x,y,z=p
    side='L' if x>0 else 'R'
    if z<.18:return side+'foot'
    if z<.515:return side+'shin'
    if z<.93:return side+'thigh'
    if z>=1.516:return 'head'
    if abs(x)>.77:return side+'digits'
    if abs(x)>.38:return side+'arm'
    if abs(x)>.124 and z>1.2:return side+'deltoid'
    return 'trunk'
def run(source_name,who):
    bpy.ops.wm.open_mainfile(filepath=str(B/'Runners'/(who+'.blend')),use_scripts=False)
    sc=bpy.context.scene;runner=bpy.data.objects[who]
    old=set(sc.objects)
    bpy.ops.import_scene.fbx(filepath=str(Path(os.environ['FBX_SAMPLES'])/(source_name+'.fbx')))
    source=next(o for o in set(sc.objects)-old if o.type=='ARMATURE')
    mesh=next(o for o in runner.children if o.type=='MESH')
    result=fp.transfer(bpy.context,source,runner,sample_limit=int(arg('--limit','999')),lift_soles=False)
    mesh.data.calc_loop_triangles()
    faces=[tuple(t.vertices) for t in mesh.data.loop_triangles]
    scale=1.8/{'Pip':1.6,'Pace':1.8,'Rook':2}[who]
    labels=[region(tuple(v.co*scale)) for v in mesh.data.vertices]
    angles={};hits=Counter();cross=Counter();samples={}
    for k in range(1,sc.frame_end+1,int(arg('--skip','1'))):
        sc.frame_set(k);dg=bpy.context.evaluated_depsgraph_get()
        x=mesh.evaluated_get(dg).data
        bvh=BVHTree.FromPolygons([v.co for v in x.vertices],faces,all_triangles=True)
        cur=set()
        for i,j in bvh.overlap(bvh):
            if i>=j or set(faces[i])&set(faces[j]):continue
            u,v=faces[i][0],faces[j][0]
            key='/'.join(sorted((labels[u],labels[v])))
            hits[key]+=1;cur.add(key)
            if key not in samples:samples[key]=[k]+[tuple(round(n,4) for n in mesh.data.vertices[l].co) for l in (u,v)]
        for key in cur:cross[key]+=1
        for bone in runner.pose.bones:
            if not bone.bone.use_deform:continue
            rest=bone.bone.matrix_local.to_quaternion()
            q=rest@bone.rotation_quaternion@rest.inverted()
            angles.setdefault(fp.canonical(bone.name),[]).append([math.degrees(a) for a in q.to_euler('XYZ')]+[math.degrees(q.angle)])
    print('Report',who,source_name,sc.frame_end,dict(cross),dict(hits),flush=True)
    print('Examples',samples,flush=True)
    for key,values in angles.items():
        if key.startswith('spine') or key.startswith('left') and ('hand' not in key or key.endswith(('thumb1','middle1','middle2','middle3','index1','ring1','pinky1','hand'))):
            data=np.asarray(values)
            print(key,' / '.join(str(tuple(map(round,v))) for v in [data.min(axis=0),data.mean(axis=0),data.max(axis=0)]),flush=True)
if __name__=='__main__':
    for take in arg('--test','walk,run,jump,idle').split(','):run(take,arg('--runner','Pace'))

