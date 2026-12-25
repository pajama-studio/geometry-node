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
    o=next(c for c in a if c['fw_code']=='Songbirds')
    pieces=[c for c in o.children if c.animation_data and c.animation_data.action]
    assert len(pieces)==7
    assert all(np.allclose(c.animation_data.action.frame_range[:],(start,start+192),atol=.0002) for c in pieces)
    err=0.;heights=[]
    for c in pieces:
        if 'Singer' in c['fw_layer']:
            z=[v.co.z for v in c.data.vertices]
            heights.append([min(z)-.16,max(z)+.16])
    assert min(v[0] for v in heights)>.72 and max(v[1] for v in heights)<2.298,heights
    for f in range(193):
        ctx.scene.frame_set(start+f)
        a0=TAU*f/192
        for c in pieces:
            key=c['fw_layer']
            z=.145*sin(2*a0)*(-1 if int(key[-2:])%2==0 else 1) if 'Singer' in key else 0.
            want=Matrix.Translation((0,0,z))@Matrix.Rotation(a0,4,'Z')
            err=max(err,float(np.max(abs(np.array(c.matrix_local)-np.array(want)))))
    assert err<.00012,(err,name)
    return dict(samples=193,moving_parts=7,transform_error=err,max_stroke_extents=heights)
for name in PLANS:
    for glb in (False,True):
        a=opened(name,glb)
        start=int(not glb)
        if name in ANIM:ctx.scene.frame_set(start)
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
                assert len(icon)==len(PARTS)
                part_h={o['fw_code']:v for o,v in zip(a,h)}
        else:
            for i,(r,t) in enumerate(zip(native_h,h)):
                assert r==t,(name,i,r-t,t-r)
        data=dict(instances=len(a),mesh_objects=m.objcount,triangles=m.count,extent=m.extents(),material_groups_matched=sum(map(len,h)))
        if name in ANIM:data.update(motion=check_motion(a,m,name,start))
        evidence[path_for(name,glb).name]=data
        print('SCENE',name,glb,data,flush=True)
for code,v in build['library'].items():
    a=opened(code,True,True);m=Measured(a)
    assert len(a)==1 and a[0]['fw_code']==code and m.count==v['triangles'] and not m.invalid
    assert np.allclose(m.extents(),[v['minimum'],v['maximum']],atol=2e-5)
    assert paints(a[0])==part_h[code]
    evidence[v['path']]=dict(triangles=m.count,extent=m.extents(),material_groups_matched=len(part_h[code]))
assert len(evidence)==2*len(PLANS)+len(PARTS)
save_json('Reopened.json',evidence)
print('PASS',len(evidence))
