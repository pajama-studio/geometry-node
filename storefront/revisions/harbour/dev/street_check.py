"""Physical layout tests, using the actual reopened triangles in both formats."""
import bpy,math,sys,json,hashlib,struct
from pathlib import Path
from mathutils import Vector
from mathutils.bvhtree import BVHTree
base=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(base),str(base/'dev')]
from street import LAYOUTS,layout,dimensions,R,D,LEFT,RIGHT,CORNER,TYPES
ctx=bpy.context
expected=json.loads((R/'modules.json').read_text())
report={}
def examine(name,objects):
    stats=dimensions(objects)
    assert expected[name]==stats,(name,stats,expected[name])
    if name not in LAYOUTS:return stats
    groups={}
    left,right=LAYOUTS[name]
    for obj in objects:
        code=next(n for n in TYPES if obj.name.startswith(n))
        assert (Vector(obj.scale)-Vector((1,1,1))).length<1e-5
        key=(code,round(obj.matrix_world.translation.x,3),round(obj.matrix_world.translation.y,3))
        assert key not in groups
        groups[key]=obj
    bounds={}
    positions=[]
    faces=[]
    for code,pos,angle in layout(left,right):
        ob=groups[(code,pos[0],pos[1])]
        assert (ob.matrix_world.to_3x3() @ Vector((1,0,0))-Vector((math.cos(angle),math.sin(angle),0))).length<.00001
        points=[ob.matrix_world @ v.co for v in ob.data.vertices]
        bounds[(code,pos[0],pos[1])]=[(min(axis),max(axis)) for axis in zip(*points)]
        off=len(positions)
        positions.extend(points)
        faces.extend([tuple(i+off for i in f.vertices) for f in ob.data.polygons])
    tree=BVHTree.FromPolygons(positions,faces)
    seams=[]
    checks=0
    count=0
    low=1
    high=-2
    def walk(x,y):
        nonlocal count,low,high
        hit=tree.ray_cast(Vector((x,y,2.10)),Vector((0,0,-1)),2.18)[0]
        assert hit is not None and -.064<=hit.z<=.012,('walk gap or obstruction',x,y,hit)
        low=min(low,hit.z)
        high=max(high,hit.z)
        count+=1
    for ax,names,cap in [(0,right,RIGHT),(1,left,LEFT)]:
        matching=[bounds[(CORNER,0,0)]]
        for i,n in enumerate(names):
            val=6+3*(i+ax)
            matching.append(bounds[(n,val if not ax else 0,val if ax else 0)])
        stop=6+3*len(names)
        matching.append(bounds[(cap,0 if ax else stop,stop if ax else 0)])
        for i,(a,b) in enumerate(zip(matching,matching[1:])):
            delta=b[ax][0]-a[ax][1]
            assert abs(delta)<.00001,('plane',delta)
            val=6+3*i
            assert abs(a[ax][1]-val)<.00001
            seams.append({'axis':'XY'[ax],'plane_m':val,'gap_m':round(delta,8)})
            for step in (-.024,-.004,.004,.024):
                for depth in (-1.704,-1.412,-.648,.312,.984):
                    pt=(val+step,depth,5) if not ax else (depth,val+step,5)
                    hit=tree.ray_cast(pt,(0,0,-1),5.1)[0]
                    assert hit and (abs(hit.z)<.05 if depth<0 else hit.z>4.07),('slab',pt,hit)
                    checks+=1
                for z in (.168,1.79,2.911,3.723,4.112):
                    for side in (-1,1):
                        pt=(val+step,2*side,z) if not ax else (2*side,val+step,z)
                        vec=(0,-side,0) if not ax else (-side,0,0)
                        hit=tree.ray_cast(pt,vec,2.27 if side<0 else 1.)[0]
                        assert hit is not None,('wall or back',pt)
                        checks+=1
        # Constant width sweep, including the mitred transitions.
        for d in range(41):
            distance=.54+d*.025
            start=math.sqrt(2)*1.46-distance*math.tan(math.pi/8)
            for k in range(math.ceil((stop+.282-start)/.025)):
                along=start+.006+k*.025
                walk(along,-distance) if not ax else walk(-distance,along)
    for d in range(41):
        dist=.54+d*.025
        span=1.46+dist*math.tan(math.pi/8)
        for k in range(1,math.ceil(2*span/.025)):
            u=-span+k*.025
            walk((1.46+u-dist)/math.sqrt(2),(1.46-u-dist)/math.sqrt(2))
    stats.update(seams=seams,interface_rays=checks,walk_rays=count,
        walk_band_from_facade_m=[.54,1.54],ray_start_z_m=2.1,walk_hits_z_m=[round(low,6),round(high,6)])
    return stats

for view in [*LAYOUTS,'Modules']:
    bpy.ops.wm.open_mainfile(filepath=str(R/(view+'.blend')))
    ctx.view_layer.update()
    obs=[ob for ob in ctx.scene.objects if ob.type=='MESH' and ob.name!='Infinite paper']
    report[view+'.blend']=examine(view,obs)
    print('OPEN',view,report[view+'.blend'],flush=True)
for key in expected:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    f=D/'GLB'/(key+'.glb')
    assert 'FINISHED' in bpy.ops.import_scene.gltf(filepath=str(f))
    ctx.view_layer.update()
    obs=[ob for ob in ctx.scene.objects if ob.type=='MESH']
    if key in TYPES:assert len(obs)==1 and obs[0].matrix_world.translation.length<.00001
    report[key+'.glb']=examine(key,obs)
    report[key+'.glb']['sha256']=hashlib.sha256(f.read_bytes()).hexdigest()
    print('PASS',key,flush=True)
(R/'Street-tests.json').write_text(json.dumps(report,indent=2))
print('ALL PASSED')

