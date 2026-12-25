import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from district import *
from collections import Counter,defaultdict
from mathutils.bvhtree import BVHTree
import numpy as np, json,os

def data(obj,geometry):
    if obj.data not in geometry:
        me=obj.data
        v=np.empty(3*len(me.vertices),dtype=np.float32)
        me.vertices.foreach_get('co',v)
        faces=np.empty(3*len(me.loop_triangles),dtype=np.int32)
        me.loop_triangles.foreach_get('vertices',faces)
        assert np.isfinite(v).all()
        geometry[obj.data]=(v.reshape(-1,3).astype(np.float64),faces.reshape(-1,3))
    v,fs=geometry[obj.data]
    mat=np.array(obj.matrix_world)
    return v@mat[:3,:3].T+mat[:3,3],fs

def check(filename):
    bpy.ops.wm.open_mainfile(filepath=str(D/(filename+'.blend')))
    ctx.view_layer.update()
    obs=ctx.scene.objects
    assert not bpy.data.libraries
    assert not any(i.filepath and i.source=='FILE' for i in bpy.data.images)
    roots=sorted((ob for ob in obs if ob.get('part_code')),key=lambda ob:ob['layout_id'])
    report=dict(placements=len(roots),pieces=Counter(o['part_code'] for o in roots))
    assert len(roots)==len(plan(filename=='Block-B'))
    tri=meshes=0
    bounds={}
    cache={}
    owners=defaultdict(list)
    trees={}
    for i,r in enumerate(roots):
        assert len(r.children)>0
        lo=np.array([1.e6]*3)
        hi=-lo
        for ob in r.children:
            if ob.type=='LIGHT' and r['part_code'] in HOUSES: continue
            assert ob.type=='MESH' and len(ob.data.materials)
            v,faces=data(ob,cache)
            tri+=len(faces)
            meshes+=1
            lo=np.minimum(lo,v.min(0))
            hi=np.maximum(hi,v.max(0))
            owners[i].append(ob)
        bounds[i]=(lo,hi)
    def tree(i):
        if i not in trees:
            vs=[];fs=[];off=0
            for ob in owners[i]:
                v,f=data(ob,cache)
                vs.append(v)
                fs.append(f+off)
                off+=len(v)
            trees[i]=BVHTree.FromPolygons(np.concatenate(vs).tolist(),np.concatenate(fs).tolist(),all_triangles=True)
        return trees[i]
    report.update(triangles=tri,mesh_nodes=meshes,unique_meshes=len(cache))
    print('STATS',filename,report,flush=True)
    issues=[]
    grid={}
    roads=set()
    land=[]
    buildings=[]
    occupied={}
    for i,o in enumerate(roots):
        code=o['part_code']
        lo,hi=bounds[i]
        if code in SURFACES:
            A=np.round(lo[:2]/3).astype(int)
            B=np.round(hi[:2]/3).astype(int)
            assert np.allclose(lo[:2],A*3,atol=.00001,rtol=0) and np.allclose(hi[:2],B*3,atol=.00001,rtol=0)
            for u in range(A[0],B[0]):
                for v in range(A[1],B[1]):
                    assert (u,v) not in grid
                    grid[(u,v)]=i
                    if code in (ROAD,JUNCTION):roads.add((u,v))
            continue
        land.append(i)
        if code in HOUSES:
            buildings.append(i)
            mat=o.matrix_world
            center=mat @ Vector((3,3,0))
            for u in range(round(center.x)-3,round(center.x)+3,3):
                for v in range(round(center.y)-3,round(center.y)+3,3):
                    assert (u,v) not in occupied
                    occupied[(u,v)]=i
            assert lo[2]<0 and hi[2]>5.35
    assert len(buildings)==12 and len(occupied)==48
    assert set(grid)=={(u,v) for u in range(-3,12) for v in range(-3,12)}
    assert roads==set(grid)-{(u,v) for u in range(-1,10) for v in range(-1,10)}
    reached={(-3,-3)}
    while True:
        expand=reached|({(x+u,y+v) for x,y in reached for u,v in ((0,1),(1,0),(0,-1),(-1,0))}&roads)
        if len(expand)==len(reached):break
        reached=expand
    assert reached==roads
    report.update(lots=12,road_cells=len(roads),ground_cells=len(grid),connected_corners=4)
    for idx,i in enumerate(land):
        lo,hi=bounds[i]
        for j in land[idx+1:]:
            a,b=bounds[j]
            if np.any(a>hi) or np.any(lo>b):continue
            pairs=tree(i).overlap(tree(j))
            if pairs:
                issues.append((roots[i].name,roots[j].name,len(pairs)))
    print('INTERSECTIONS',issues,flush=True)
    def hit(i,x,y,h):
        pt=tree(i).ray_cast((x,y,h),(0,0,-1),h+1.)[0]
        return None if pt is None else pt.z
    bad=[]
    count=Counter()
    heights=defaultdict(list)
    def test(tag,x,y,start=2.14):
        tile=(math.floor(x/3),math.floor(y/3))
        i=grid[tile]
        z=hit(i,x,y,start)
        count[tag]+=1
        if z is None or (not -.164<z<-.104 if tile in roads else not -.041<z<.021):bad.append((tag,x,y,z))
        else:heights[tag].append(z)
        for j in land:
            lo,hi=bounds[j]
            if lo[0]<=x<=hi[0] and lo[1]<=y<=hi[1] and lo[2]<=start:
                high=hit(j,x,y,start)
                if high is not None and high>.032:bad.append((tag,x,y,roots[j].name,high))
    # Rays run inside and on either side of every modular joint.
    for ax in range(2):
        for n in range(-2,12):
            for m in range(-3,12):
                for delta in (-.023,-.002,.002,.023):
                    for t in (.088,.628,1.404,2.392,2.899):
                        x,y=n*3+delta,m*3+t
                        if ax:x,y=y,x
                        i=grid[math.floor(x/3),math.floor(y/3)]
                        z=hit(i,x,y,2.12)
                        assert z is not None and -.165<=z<=.021,(x,y,roots[i].name,z)
                        count['seam']+=1
    for side in range(4):
        for j in range(310):
            x=-1.743+.099*j
            for k in range(11):
                test('pavement',*sidepos(side,x,-.783-k*.1))
        for j in range(116):
            for k in range(16):
                test('entry',*sidepos(side,12.361+.15*k,-1.212+.097*j))
        for j in range(375):
            for k in range(9):
                test('road',*sidepos(side,-8.737+.118*j,-8.351+.585*k),3.681)
        for j in range(151):
            rad=(j/150+side)*pi/2
            for k in (3.343,3.642,3.942):
                test('court',13.5+k*cos(rad),13.5+k*sin(rad))
    report.update(samples=count,vertical_range_m={k:[round(min(v),5),round(max(v),5)] for k,v in heights.items()},
                issues=issues,bad_samples=len(bad),bad_examples=bad[:5])
    print('RAYS',filename,count,len(bad),bad[:4],flush=True)
    return report

if __name__=='__main__':
    reports={x:check(x) for x in ('Block-A','Block-B')}
    (D/'geometry-report.json').write_text(json.dumps(reports,indent=2))
    assert not any(v['issues'] or v['bad_samples'] for v in reports.values())
    print("GEOMETRY OK")

