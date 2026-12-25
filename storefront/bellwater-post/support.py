"""Blender-only checks on the extra staging. The gallery never modifies saved originals."""
from shoot import *
from mathutils.bvhtree import BVHTree
import numpy as np
from collections import defaultdict

def vertices(ob):
    v=np.empty(len(ob.data.vertices)*3,dtype=np.float32)
    ob.data.vertices.foreach_get('co',v)
    m=np.array(ob.matrix_world)
    return v.reshape((-1,3))@m[:3,:3].T+m[:3,3]
def geo(obj):
    v=vertices(obj)
    return BVHTree.FromPolygons(v.tolist(),[list(p.vertices) for p in obj.data.polygons],all_triangles=False)
def ready(i):
    d=allshots[i]
    bpy.ops.wm.open_mainfile(filepath=str(file(d['k'])),load_ui=False,use_scripts=False)
    s=ctx.scene
    s.frame_set(d.get('frame')or s.frame_current)
    for ob in s.objects:
        if d.get('hide') and re.search(d['hide'],ob.name):ob.hide_render=True
        if any(o.name.split('.')[0]in d.get('skip',[])for o in [ob,ob.parent]if o):ob.hide_render=True
    if d.get('extend'):extend_paving(s,d['extend'])
    roots=[place_module(s,*spec) for spec in d.get('borrow',[])]
    roots.extend(reposition(s,*spec) for spec in d.get('move',[]))
    ctx.view_layer.update()
    subjects=[]
    other=[]
    for ob in s.objects:
        if ob.type!='MESH' or ob.hide_render:continue
        if ob.parent and ob.parent.hide_render:continue
        vs=vertices(ob);low,high=vs.min(0),vs.max(0)
        if high[2]<.008:continue
        other.append((ob,low,high))
    paving=[o for o in s.objects if o.type=='MESH' and o.parent and o.parent.name.startswith('Market-stone-3x3') and not o.hide_render]
    tree=[geo(o) for o in paving]
    output=[]
    for root in roots:
        children=[child for child in root.children_recursive if child.type=='MESH' and not child.hide_render]
        assert len(children)>0
        vs=np.concatenate([vertices(ob) for ob in children])
        z=float(vs[:,2].min())
        feet=vs[vs[:,2]<=z+.00055]
        assert abs(z)<.00071,(i,root.name,'base',z)
        raytests=[]
        testpoints=feet[::max(1,len(feet)//240)]
        for p in testpoints:
            loc=Vector((p[0],p[1],z+.018))
            candidates=[b.ray_cast(loc,Vector((0,0,-1)),.05)[0]for b in tree]
            heights=[q.z for q in candidates if q is not None]
            if heights:raytests.append(p[2]-max(heights))
        assert len(raytests)>=1,(i,root.name,'no support')
        assert min(abs(q)for q in raytests)<.0015,(i,root.name,min(raytests))
        if root.name=='Lina-Sundae':
            # Two separate shoes. Require hits on the stone under each foot.
            x=root.matrix_world.translation.x
            for side in [-1,1]:
                pts=[q for q in feet if (q[0]-x)*side>.04]
                assert pts and any(b.ray_cast(Vector(q)+Vector((0,0,.014)),Vector((0,0,-1)),.018)[0] is not None for q in pts for b in tree),(i,'shoe',side)
        collisions=[]
        broad=0
        for ob in children:
            v=vertices(ob);lo,up=v.min(0),v.max(0)
            own=None
            for candidate,low,high in other:
                if candidate in children:continue
                if np.any(np.minimum(up,high)-np.maximum(lo,low)<1e-5):continue
                broad+=1
                if own is None:own=geo(ob)
                overlaps=own.overlap(geo(candidate))
                if overlaps:collisions.append([ob.name,candidate.name,len(overlaps)])
        data=dict(name=root.name,meshes=len(children),baseZMetres=round(z,6),sampleCount=len(testpoints),pavingRays=len(raytests),nearestClearanceMm=round(float(min(abs(q)for q in raytests))*1000,3),broadPhase=broad,intersections=collisions)
        print(i, data,flush=True)
        output.append(data)
        assert not collisions,collisions
    return dict(id=i,pavingAdded=len(d.get('extend',[])),modules=output)
if __name__=='__main__':
    final=[ready(i)for i in sorted(allshots) if allshots[i].get('borrow') or allshots[i].get('move')]
    store(BW/'placement.json',final)
