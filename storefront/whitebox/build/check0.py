from inspect_rig import *
reset()
a=Animator(*build(0))
gs,part,tri,names=parts(a.mesh.data,a.m.part)
vs=evaluated(a.mesh)
tree=BVHTree.FromPolygons(vs,tri,all_triangles=True)
for i,j in tree.overlap(tree):
    if j<=i:continue
    x,y=tri[i],tri[j];g=part[x[0]]
    if g==part[y[0]] and not any(v in y for v in x):
        print(x,y,vs[list(x)],vs[list(y)])
