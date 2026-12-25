"""Test each whisker and freckle individually, using the head as the host."""
from shipcheck import *
from mathutils.bvhtree import BVHTree
def islands(ob):
 from collections import defaultdict
 v=list(range(len(ob.data.vertices)))
 def head(x):
    while v[x]!=x:
     v[x]=v[v[x]];x=v[x]
    return x
 for e in ob.data.edges:
    a,b=map(head,e.vertices);v[a]=b
 by=defaultdict(list)
 for tri in ob.data.loop_triangles:by[head(tri.vertices[0])].append(tuple(tri.vertices))
 return list(by.values())
def checkface(i):
 p=profile(i)
 root,obs=openfile(K/'Blender'/(p.label+'.blend'))
 select_move(root,1,0)
 g=ctx.evaluated_depsgraph_get();by={x.name:x for x in obs}
 base=by['Head']
 host=BVHTree.FromObject(base,g,deform=True)
 rows={}
 for name in ['Muzzle','Whiskers','Eye.L','Eye.R']:
    ob=by[name];points=deformed(ob,g).tolist()
    parts=[BVHTree.FromPolygons(points,fs,all_triangles=True) for fs in islands(ob)]
    direct=[i for i,b in enumerate(parts) if b.overlap(host)]
    seen=set(direct);standing=list(direct)
    while standing:
        k=standing.pop()
        for j,t in enumerate(parts):
            if j not in seen and t.overlap(parts[k]):
                seen.add(j);standing.append(j)
    rows[name]=dict(shells=len(parts),direct=len(direct),anchored=len(seen),floating=sorted(set(range(len(parts)))-seen))
 put(W/'check'/('face-'+p.code+'.json'),rows)
 if not all(v['anchored']==v['shells'] for v in rows.values()):print('REVIEW',i,rows,flush=True)
if __name__=='__main__':
 for key in sys.argv[sys.argv.index('--')+1:]:checkface(int(key))
