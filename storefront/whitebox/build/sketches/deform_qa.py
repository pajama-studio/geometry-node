"""Read pose failures in terms of their rest coordinates to refine bridge loops."""
from inspect_rig import *
from collections import Counter, defaultdict
reset()
a=Animator(*build(int(arg('--pilot','1'))))
ob=a.mesh;ob.data.calc_loop_triangles()
valid=parts(ob.data,a.m.part)
gs,part,tri,names=valid
e=bmesh.new();e.from_mesh(ob.data)
bad=[x for x in e.edges if not x.is_manifold or not x.is_contiguous]
print('mesh',len(gs),len(ob.data.vertices),len(tri),'bad',len(bad),flush=True)
assert not bad
orig=np.array(a.m.xyz)
def desc(vs):
    return [[round(float(k),4) for k in p] for p in vs]
def check(t,k,vs):
    b=BVHTree.FromPolygons(vs,tri,all_triangles=True)
    xs=[]
    for i,j in b.overlap(b):
        if i>=j:continue
        u=tri[i];v=tri[j]
        if part[u[0]]!=part[v[0]] or set(u)&set(v):continue
        xs.append((u,v))
    if xs and (k==0 or t not in shown or '--detail' in sys.argv):
        shown.add(t)
        print('crossing',t,k,len(xs),flush=True)
        for u,v in xs[:(5 if '--detail' in sys.argv else 1)]:
            print(desc(orig[list(u)+list(v)]))
    return len(xs)
shown=set();result={}
result['rest']=check('rest',0,evaluated(ob))
for t,(frames,vel,loop) in CLIPS.items():
    if arg('--take','all') not in ('all',t):continue
    bad={}
    for k in range(0,frames+1,int(arg('--skip','1'))):
        a.pose(t,k/frames)
        bpy.context.view_layer.update()
        vs=evaluated(ob)
        n=check(t,k,vs)
        if n:bad[k]=n
    result[t]=[len(bad),sum(bad.values())]
print('FAULTS',result,flush=True)

