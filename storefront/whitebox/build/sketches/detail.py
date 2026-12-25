from inspect_rig import *
reset()
a=Animator(*build(int(arg('--pilot',1))))
gs,part,tri,names=parts(a.mesh.data,a.m.part)
studio((0,0,.85),2.28,(.57,-1,.12),ground=0)
for name,t,which,span,direction in [('Ready',.25,'Left sleeve',.52,(.95,-1,.1)),('Run',.1,'Right sleeve',.51,(1,-1,.3)),('Crouch',0,'Left trousers',.89,(1,-.13,.1)),
                  ('Sneak',0,'Right shoe',.53,(-1,-.5,.27)),('Run',.03,'Right palm',.33,(-.4,-1,.45)),
                  ('Ready',0,'Left shoe',.46,(.9,-1,.66)),('Run',.65,'Left trousers',.8,(.8,.25,.1))]:
    a.pose(name,t);bpy.context.view_layer.update()
    vs=evaluated(a.mesh)
    tree=BVHTree.FromPolygons(vs,tri,all_triangles=True)
    crossings=defaultdict(list)
    for i,j in tree.overlap(tree):
        if j<=i:continue
        x,y=tri[i],tri[j];g=part[x[0]]
        if g==part[y[0]] and not any(v in y for v in x):crossings[names[g]].extend(x+y)
    for key,ids in crossings.items():
        print(name,t,key,np.array(a.m.xyz)[ids].min(axis=0).round(3).tolist(),np.array(a.m.xyz)[ids].max(axis=0).round(3).tolist(),flush=True)
    loc=vs[gs[names.index(which)]].mean(axis=0)
    if which.endswith('sleeve'):loc=vs[gs[names.index(which)][48 if name=='Ready' else 16*17:16*7 if name=='Ready' else 16*20]].mean(axis=0)
    if which.endswith('palm'):loc=vs[gs[names.index('Right Index')]].mean(axis=0)*.5+loc*.5
    frame(loc,span,direction)
    render(W/'proofs'/(name+'-'+which+'.jpg'),480,480,5)

