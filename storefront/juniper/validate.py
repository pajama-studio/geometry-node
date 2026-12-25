from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).parent))
from opened import *
from collections import Counter
build=json.loads((CHECK/'Build.json').read_text())
evidence={}
def paints(r):
    h=Counter()
    for layer,me,mat in surfaces(r):
        p=np.empty(len(me.loop_triangles),dtype=np.int32)
        me.loop_triangles.foreach_get('material_index',p)
        for i,n in enumerate(np.bincount(p)):
            if n:h[(layer,me.materials[i].name.split('.')[0])]+=int(n)
    return h
def check_motion(a,m,name,start):
    loop,stock,phase,frames=recipe(name=='Evening-Post')
    train=a[-5:]
    assert [p['jl_code'] for p in train]==stock+['Drawbar']*2
    assert all(np.allclose(o.animation_data.action.frame_range[:],(start,start+frames),atol=.0002) for o in train)
    spans=[]
    for o in train[:3]:
        rect=np.array([c.matrix_local@Vector(v) for c in o.children for v in c.bound_box])
        spans.append([abs(rect[:,0]).max(),abs(rect[:,1]).max(),rect[:,2].min(),rect[:,2].max()])
    keep=[i for i,p in enumerate(a[:-5]) if p['jl_code'] not in SURFACES and p['jl_code'] not in ['Straight','Bend-6','Bend-9','Crossing']]
    fixed=np.array([m.boxes[i] for i in keep])
    centres=fixed.mean(axis=1)[:,:2];rad=(fixed[:,1,:2]-fixed[:,0,:2])*.5
    error=0;wheelerr=0;minbar=10;maxbar=0
    narrow=0;closest=20;when=None
    for k in range(frames+1):
        ctx.scene.frame_set(start+k)
        d=loop.distance*k/frames
        T=trainpose(loop,phase+d,3)
        for i,(o,(x,y,z,q,l)) in enumerate(zip(train,T)):
            expected=Matrix.Translation((x,y,z))@Matrix.Rotation(q,4,'Z')@Matrix.Diagonal((l,1.,1.,1.))
            delta=np.max(abs(np.array(o.matrix_world)-np.array(expected)))
            error=max(float(delta),error)
            assert error<.00012,(name,start,k,i,delta,error)
            if i>=3:
                minbar=min(minbar,l);maxbar=max(maxbar,l);continue
            for c in o.children:
                if c.get('jl_layer','').endswith('axle'):
                    want=Matrix.Rotation(TAU*round(loop.distance/(WR*TAU))*k/frames,3,'Y')
                    wheelerr=max(wheelerr,float(np.max(abs(np.array(c.matrix_local.to_3x3())-np.array(want)))))
            lx,ly,bot,top=spans[i];rot=np.array([[cos(q),-sin(q)],[sin(q),cos(q)]])
            offs=centres-[x,y]
            sep=np.max(np.column_stack([abs(offs)-rad-np.abs(rot)@[lx,ly], abs(offs@rot)-rad@abs(rot)-[lx,ly],fixed[:,0,2]-top-z,bot+z-fixed[:,1,2]]),axis=1)
            if np.min(sep)<closest:
                closest=float(np.min(sep));when=[k,i,a[keep[np.argmin(sep)]]['jl_code']]
            for t in np.where(sep<-.00002)[0]:
                narrow+=1
                assert not Measured([o]).tree(0).overlap(m.tree(keep[t])),(k,o.name,a[keep[t]].name)
    assert wheelerr<.0002,wheelerr
    return dict(frames_and_seam=frames+1,transform_error=error,axle_rotation_error=wheelerr,drawbar_range_m=[minbar,maxbar],non_ground_non_track_OBB_gap=closest,nearest=when,narrow_bvh=narrow)
for name in ['Morning-Milk','Evening-Post','Library','Last-Bell','Platform-One']:
    for glb in (False,True):
        a=opened(name,glb)
        start=int(not glb)
        if name in BLOCKS:ctx.scene.frame_set(start)
        d=build[name]
        assert len(a)==d['parts']
        m=Measured(a)
        assert not m.invalid and m.count==d['placed_triangles'] and m.objcount==d['mesh_count'],(m.invalid,m.count,m.objcount)
        assert np.allclose(m.extents(),d['world_bounds_m'],atol=2e-5),(m.extents(),d['world_bounds_m'])
        h=[paints(o) for o in a]
        if not glb:
            native_h=h
            assert not bpy.data.libraries and not bpy.data.texts
            if name=='Library':
                icon=[c for c in bpy.data.collections if c.asset_data and c.preview and c.preview.image_size[0]>0]
                print('icons',len(icon))
                assert len(icon)==43
                part_h={o['jl_code']:v for o,v in zip(a,h)}
        else:
            for i,(r,t) in enumerate(zip(native_h,h)):
                assert r==t,(name,i,r-t,t-r)
        data=dict(instances=len(a),mesh_objects=m.objcount,triangles=m.count,extent=m.extents(),material_groups_matched=sum(map(len,h)))
        if name in BLOCKS:data.update(motion=check_motion(a,m,name,start))
        evidence[path_for(name,glb).name]=data
        print('SCENE',name,glb,data,flush=True)
for code,v in build['library'].items():
    a=opened(code,True,True);m=Measured(a)
    assert len(a)==1 and a[0]['jl_code']==code and m.count==v['triangles'] and not m.invalid
    assert np.allclose(m.extents(),[v['minimum'],v['maximum']],atol=2e-5)
    assert paints(a[0])==part_h[code]
    evidence[v['path']]=dict(triangles=m.count,extent=m.extents(),material_groups_matched=len(part_h[code]))
assert len(evidence)==53
save_json('Reopened.json',evidence)
print('PASS',len(evidence))
