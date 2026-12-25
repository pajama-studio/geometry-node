"""Reopen with factory settings and cross-compare every frame in the three formats."""
from inspect_rig import *
from mathutils.kdtree import KDTree
from time import perf_counter
from math import isfinite
import hashlib
def geo(obj,raw=False):
    if not raw:obj=obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    a=np.empty(len(obj.data.vertices)*3,np.float32)
    obj.data.vertices.foreach_get('co',a)
    mat=np.asarray(obj.matrix_world,dtype=np.float32)
    return a.reshape(-1,3)@mat[:3,:3].T+mat[:3,3]
def bpos(arm):
    return np.array([arm.matrix_world@arm.pose.bones[bn].head for bn in sorted(arm.pose.bones.keys())],np.float32)
def normal_area(vs,tri):
    via=vs[tri]
    n=np.cross(via[:,1]-via[:,0],via[:,2]-via[:,0])
    return float(np.linalg.norm(n,axis=1).min()*.5)
def weightcheck(o):
    bone_names={g.index:g.name for g in o.vertex_groups}
    used=set();maxw=0;diff=0
    for pt in o.data.vertices:
        weights=[(bone_names[gr.group],gr.weight) for gr in pt.groups if gr.weight>0]
        assert all(isfinite(w) and 0<w<=1.0001 for _,w in weights)
        maxw=max(maxw,len(weights));diff=max(diff,abs(1-sum(w for _,w in weights)))
        used.update(k for k,_ in weights)
    assert len(used)==52 and diff<.00001 and maxw<=4,(o.name,len(used),maxw,diff)
    return dict(weighted_bones=len(used),max_influences=maxw,max_sum_error=diff)
def check_closed(mesh):
    e=bmesh.new()
    e.from_mesh(mesh)
    bad=[v.index for v in e.edges if not v.is_manifold or not v.is_contiguous]
    e.free();assert not bad,bad[:10]
def evaluate(index):
    p=player(index);start=perf_counter()
    labels=Mesh()
    torso(labels,p)
    for s in (1,-1):arm(labels,p,s);leg(labels,p,s)
    compact(labels)
    bind=skeleton(p)
    report=dict(pilot=p.name,height=p.height,results={},samples=[],unexpected_interfaces=[])
    native={};njoints={}
    contact=json.loads((W/(p.name+'-contacts.json')).read_text())
    for form,path in [('Blender',B/'Runners'/(p.name+'.blend')),
                      ('GLB',G/'Assets/Runners'/(p.name+'.glb')),('FBX',K/'FBX/Runners'/(p.name+'-Motion.fbx')),
                      ('GLB-bind',K/'Bind'/(p.name+'-Bind.glb')),('FBX-bind',K/'FBX/Runners'/(p.name+'-Bind.fbx'))]:
        print('Checking',p.name,form,flush=True)
        reset()
        if form=='Blender':
            bpy.ops.wm.open_mainfile(filepath=str(path),use_scripts=False)
        elif form.startswith('GLB'):bpy.ops.import_scene.gltf(filepath=str(path))
        else:bpy.ops.import_scene.fbx(filepath=str(path))
        sc=bpy.context.scene
        assert not bpy.data.libraries and not any(i.source == "FILE" and i.filepath and not i.packed_file for i in bpy.data.images)
        rig=next(o for o in sc.objects if o.type=='ARMATURE')
        shell=next(o for o in sc.objects if o.type=='MESH' and len(o.vertex_groups)>0)
        if form=='Blender':assert sc.camera is not None
        assert len(rig.data.bones)==65
        for bn,bd in bind.items():
            joint=rig.data.bones[PREFIX+bn]
            parent=joint.parent.name if joint.parent else None
            assert parent==(PREFIX+bd['parent'] if bd['parent'] else None)
            assert (rig.matrix_world@joint.head_local-bd['a']).length<.00003
        val=weightcheck(shell)
        val.update(sha256=hashlib.sha256(path.read_bytes()).hexdigest(),vertices=len(shell.data.vertices),bones=len(rig.data.bones))
        report['results'][form]=val
        rest=geo(shell,True)
        assert abs(float(rest[:,2].min()))<.00001 and abs(float(rest[:,2].max())-p.height)<.00001
        tri=np.array([tuple(t.vertices) for t in shell.data.loop_triangles])
        val['triangles']=len(tri)
        if form=='Blender':
            check_closed(shell.data)
            base=rest.copy()
            valid=parts(shell.data,labels.part)
            gs,part,tri_list,names=valid
            assert len(gs)==1 and len(shell.data.materials)==1
            assert len(shell.data.vertices)-len(shell.data.edges)+len(shell.data.polygons)==2
            kd=KDTree(len(rest))
            for i,point in enumerate(base):kd.insert(point,i)
            kd.balance()
            xs,ref,loose=inspect(rest,*valid)
            assert not loose and not xs,(p.name,loose,xs)
            val.update(closed_shells=len(gs),bind_loose=loose,bind_crossed=dict(xs))
            shoes={}
            for n in ('Left','Right'):
                soles=np.asarray([i for i,tag in enumerate(labels.part) if tag==n+' shoe'])
                shoes[n]=soles[base[soles,2]<.00001]
                assert len(shoes[n])>=8
            print('Rest and links checked',flush=True)
        idx=np.array([kd.find(point)[1] for point in rest])
        assert len(set(idx))==len(base),(len(set(idx)),len(base))
        rest_error=float(np.max(np.linalg.norm(rest-base[idx],axis=1)))
        assert rest_error<.00002
        val['bind_error_m']=rest_error
        clips={a.name.split('|')[-1]:a for a in bpy.data.actions}
        if form.endswith('bind'):
            assert len(clips)==0
            continue
        assert set(clips)==set(CLIPS),list(clips)
        val['clips']={}
        # Remove tracks generated by the importer before isolating a take.
        if rig.animation_data:
            for track in rig.animation_data.nla_tracks:track.mute=True
        for name,(frames,vel,loop) in CLIPS.items():
            act=clips[name];rig.animation_data_create().action=act
            first,last=map(round,act.frame_range)
            assert last-first==frames,(name,first,last,frames)
            sample=dict(frame_count=frames+1,max_joint_error_m=0.,max_surface_error_m=0.,min_triangle_area=1.,bottom_m=9.,max_height_m=0.,max_plant_error_m=0.,flat_samples=0,loop=loop,slip_m=0.,max_applied_ik_error_m=0.)
            previous={}
            val['clips'][name]=sample
            for i in range(frames+1):
                sc.frame_set(first+i)
                vs=geo(shell);heads=bpos(rig)
                assert np.isfinite(vs).all() and np.isfinite(heads).all()
                bottom=float(vs[:,2].min())
                sample['bottom_m']=min(sample['bottom_m'],bottom)
                sample['max_height_m']=max(sample['max_height_m'],float(vs[:,2].max()))
                sample['min_triangle_area']=min(sample['min_triangle_area'],normal_area(vs,tri))
                if i==0:v0=vs.copy()
                if form=='Blender':
                    native[name,i]=vs.copy();njoints[name,i]=heads
                    xs,cons,loose=inspect(vs,*valid)
                    if loose or xs:report['samples'].append(dict(take=name,frame=i,loose=loose,self_intersections=xs))
                    for a,b in cons:
                        if (a,b) not in ref:report['unexpected_interfaces'].append([name,i,a,b,names[a],names[b]])
                    for n in shoes:
                        expected=contact[name][i][n]
                        for point,suffix in [('knee','Leg'),('ankle','Foot')]:
                            err=(rig.pose.bones[PREFIX+n+suffix].head-V(expected[point])).length
                            sample['max_applied_ik_error_m']=max(sample['max_applied_ik_error_m'],err)
                        if expected['contact']=='flat':
                            sample['flat_samples']+=1
                            positions=vs[shoes[n]].copy()
                            sample['max_plant_error_m']=max(sample['max_plant_error_m'],float(np.abs(positions[:,2]).max()))
                            positions[:,1]-=vel*p.k*i/30.
                            if n in previous:
                                err=float(np.linalg.norm(positions-previous[n],axis=1).max())
                                sample['slip_m']=max(sample['slip_m'],err)
                            previous[n]=positions
                        else:previous.pop(n,None)
                else:
                    sample['max_joint_error_m']=max(sample['max_joint_error_m'],float(np.max(np.linalg.norm(njoints[name,i]-heads,axis=1))))
                    sample['max_surface_error_m']=max(sample['max_surface_error_m'],float(np.max(np.linalg.norm(native[name,i][idx]-vs,axis=1))))
            if loop:sample['loop_error_m']=float(np.linalg.norm(vs-v0,axis=1).max())
            print('Take',name,frames+1,'surface',round(sample['max_surface_error_m'],6),'slip',round(sample['slip_m'],6),'knee',round(sample['max_applied_ik_error_m'],6),'area',sample['min_triangle_area'],flush=True)
    records=[u for r in report['results'].values() for u in r.get('clips',{}).values()]
    report['summary']={key:max(x.get(key,0.) for x in records) for key in ('slip_m','max_surface_error_m','loop_error_m','max_joint_error_m','max_plant_error_m','max_applied_ik_error_m')}
    report['summary']['min_triangle_area']=min(x['min_triangle_area'] for x in records)
    report['summary']['min_z']=min(x['bottom_m'] for x in records)
    report['summary']['frames_including_imports']=sum(x['frame_count'] for x in records)
    print('Result',report['summary'],'crossings',report['samples'][:2],'extra',report['unexpected_interfaces'][:2],round(perf_counter()-start,2),flush=True)
    dump(R/('Rig-'+p.name+'.json'),report)
    assert not report['unexpected_interfaces'] and not report['samples']
    assert report['summary']['min_triangle_area']>1e-10 and report['summary']['min_z']>-.00002
    for key in ('max_surface_error_m','max_joint_error_m','max_plant_error_m','max_applied_ik_error_m','loop_error_m','slip_m'):
        assert report['summary'][key]<.00005,(key,report['summary'][key])
if __name__=='__main__':evaluate(int(arg('--pilot',1)))

