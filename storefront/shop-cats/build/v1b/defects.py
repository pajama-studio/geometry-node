from studio import *
from mathutils.bvhtree import BVHTree
def cross(points,faces):
    b=BVHTree.FromPolygons(points,faces,all_triangles=True,epsilon=0)
    return [(a,c) for a,c in b.overlap(b) if a<c and not set(faces[a]).intersection(faces[c])]
def detect(o,coords=None):
    fs=[tuple(q.vertices) for q in o.data.loop_triangles];vs=coords if coords is not None else [v.co for v in o.data.vertices]
    return cross(vs,fs)
def native(o):
    fs=[tuple(q.vertices) for q in o.data.loop_triangles];vs=[v.co for v in o.data.vertices]
    return BVHTree.FromPolygons(vs,fs,all_triangles=True)
if __name__=='__main__':
 for n in sys.argv[sys.argv.index('--')+1:]:
    fresh();p=profile(int(n));oset=make_cat(p);print('TEST',p.name)
    for o in oset:
     bad=detect(o)
     if bad:
      print(o.name,len(bad),[tuple(round(a*100,2) for a in o.data.vertices[o.data.loop_triangles[i].vertices[0]].co) for i,j in bad[:3]])
    trees=[native(o) for o in oset]
    for i,o in enumerate(oset):print(o.name,'attached to',[obj.name for j,obj in enumerate(oset) if j!=i and trees[i].overlap(trees[j])])

