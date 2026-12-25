"""Local, optional interoperability tests. Numerical summaries only go in QA."""
from common import *
sys.path.insert(0,str(K/'Transfer'))
import first_play_transfer as fp
assert Path(fp.__file__).resolve()==(K/'Transfer/first_play_transfer.py').resolve()
def test(target,src_file,crop=False,shots=False,with_motion=False,check_op=False):
    bpy.ops.wm.open_mainfile(filepath=str(B/'Runners'/(target+'.blend')),use_scripts=False)
    sc=bpy.context.scene;runner=bpy.data.objects[target]
    assert runner.type=='ARMATURE'
    old=set(bpy.data.objects)
    bpy.ops.import_scene.fbx(filepath=str(src_file))
    additional=set(bpy.data.objects)-old
    source=next(o for o in additional if o.type=='ARMATURE')
    for o in additional:o.hide_render=True
    host=next(o for o in runner.children if o.type=='MESH')
    act=source.animation_data.action
    print('Source',src_file.stem,len(source.data.bones),len(sc.objects),act.name,tuple(act.frame_range),flush=True)
    assert len(runner.data.bones)==65
    if not src_file.name.endswith('-Motion.fbx'):assert 'mixamo.com' in act.name.lower()
    before=set(bpy.data.actions)
    try:fp.transfer(bpy.context,runner,runner);assert False
    except ValueError:pass
    assert before==set(bpy.data.actions)
    if check_op:
        fp.register()
        cfg=sc.first_play;cfg.src=source;cfg.dst=runner;cfg.label='Fitting';cfg.travel=with_motion
        assert bpy.ops.firstplay.transfer()=={'FINISHED'}
        n=len({f.data_path for ly in runner.animation_data.action.layers for st in ly.strips for bag in st.channelbags for f in bag.fcurves if f.data_path.endswith('rotation_quaternion')})
        result=dict(action=runner.animation_data.action.name,joints=n,frames=sc.frame_end)
        fp.unregister()
    else:
        result=fp.transfer(bpy.context,source,runner,keep_travel=with_motion,sample_limit=20 if crop else None,label='Fitting')
    assert source.animation_data.action==act and set(bpy.data.actions)==before|{runner.animation_data.action}
    assert result['joints']==52
    positions=[];touches=[];floor=[];head=[];raw=[]
    from mathutils.bvhtree import BVHTree
    crossed=[]
    host.data.calc_loop_triangles()
    faces=[tuple(t.vertices) for t in host.data.loop_triangles]
    for f in range(1,sc.frame_end+1):
        sc.frame_set(f)
        r=runner.pose.bones
        poses=[r['mixamorig:'+bn].head.copy() for bn in ['Hips','Head','LeftHand','RightHand','LeftFoot','RightFoot']]
        assert all(math.isfinite(y) for pos in poses for y in pos)
        positions.append(poses)
        me=host.evaluated_get(bpy.context.evaluated_depsgraph_get()).data
        bvh=BVHTree.FromPolygons([v.co for v in me.vertices],faces,all_triangles=True)
        cuts=[(i,j) for i,j in bvh.overlap(bvh) if i<j and not set(faces[i])&set(faces[j])]
        if cuts:
            if len(crossed)<2:
                a,b=cuts[0]
                print('Overlap',target,src_file.stem,f,len(cuts),[tuple(round(x,3) for x in host.data.vertices[i].co) for i in (faces[a][0],faces[b][0])])
            crossed.append(f)
        low=min(v.co.z for v in me.vertices)
        assert low>-.0005,(src_file.name,f,low)
        floor.append(low);head.append(max(v.co.z for v in me.vertices))
    span=max((p[j]-positions[0][j]).length for j in (2,3,4,5) for p in positions)
    assert span>.001,(src_file.name,span)
    if shots:
        for i in ([len(positions)//3] if shots==1 else [0,len(positions)//3,len(positions)*2//3]):
            sc.frame_set(i+1)
            center=positions[i][0].copy()
            center.z=.5*head[i]
            frame(center,2.8,(.57,-1,.13))
            render(W/'proofs'/('test-'+target+'-'+src_file.stem+'-'+str(i)+'.jpg'),480,480,5)
    result.update(crossing_frames=len(crossed),type='FBX',test=src_file.stem,runner=target,source_bones=len(source.data.bones),lowest=round(min(floor),6),highest_sole=round(max(floor),5),max_travel=round(span,6),min_height=round(min(head),5),max_height=round(max(head),5),operator=check_op)
    print('Transfer',result,flush=True)
    if not crop:assert not crossed,(target,src_file.name,crossed[:4])
    return result
if __name__=='__main__':
    folder=os.getenv('FBX_SAMPLES','')
    results=[]
    if folder:
        for t in (('Pace',) if '--short' in sys.argv else ('Pace','Pip','Rook')):
            for f in ('walk','run','jump','idle') if not '--short' in sys.argv else ('run','idle'):
                results.append(test(t,Path(folder)/(f+'.fbx'),crop='--short' in sys.argv,shots=2 if t=='Pace' and f!='idle' else 1,check_op=t=='Pip' and f=='run'))
    else:
        results.append(test('Pace',K/'FBX'/'Runners'/'Pip-Motion.fbx',check_op=True))
    dump((W if '--short' in sys.argv else R)/('Transfer-FBX.json' if folder else 'Transfer-roundtrip.json'),results)

