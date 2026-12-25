"""Closed shells, self-crossings and support. Checked on evaluated geometry."""
from motion import *
from collections import Counter,defaultdict
from mathutils.bvhtree import BVHTree
from itertools import combinations
def groups(me):
    total=len(me.vertices)
    p=list(range(total))
    def find(i):
        while p[i]!=i:
            p[i]=p[p[i]]
            i=p[i]
        return i
    for e in me.edges:
        a,b=e.vertices
        a=find(a);b=find(b);p[b]=a
    m=defaultdict(list)
    for i in range(total):m[find(i)].append(i)
    return list(m.values())
def parts(me,labels):
    gs=groups(me);part={v:i for i,g in enumerate(gs) for v in g}
    tri=[tuple(t.vertices) for t in me.loop_triangles]
    names=[labels[g[0]] for g in gs]
    return gs,part,tri,names
def inspect(verts,gs,part,tri,names):
    tree=BVHTree.FromPolygons(verts,tri,all_triangles=True)
    crossings=Counter();contact=Counter()
    for i,j in tree.overlap(tree):
        if j<=i:continue
        a=tri[i];b=tri[j]
        ga=part[a[0]];gb=part[b[0]]
        if ga==gb:
            if not any(v in b for v in a):crossings[names[ga]]+=1
        else:contact[tuple(sorted([ga,gb]))]+=1
    adj=defaultdict(set)
    for a,b in contact:adj[a].add(b);adj[b].add(a)
    main=set([0])
    while True:
        add=set().union(*(adj[x] for x in main))-main
        if not add:break
        main.update(add)
    loose=[(i,names[i]) for i in range(len(gs)) if i not in main]
    return crossings,contact,loose
def evaluated(ob):
    dg=bpy.context.evaluated_depsgraph_get()
    obj=ob.evaluated_get(dg)
    vs=np.empty(len(obj.data.vertices)*3,'f')
    obj.data.vertices.foreach_get('co',vs)
    return vs.reshape(-1,3)
def run(index):
    reset()
    a=Animator(*build(index))
    data=parts(a.mesh.data,a.m.part)
    gs,part,tri,names=data
    print(len(gs),len(a.m.xyz),len(tri),flush=True)
    selfints=defaultdict(list)
    detached=defaultdict(list);interactions=defaultdict(list)
    stat={};info={}
    for name,total in [('Bind',1)]+[(k,v[0]) for k,v in CLIPS.items()]:
        stat[name]=[]
        for t in range(0,total,int(arg('--step',4))):
            if name!='Bind':a.pose(name,t/total)
            bpy.context.view_layer.update()
            vs=evaluated(a.mesh)
            xs,con,loose=inspect(vs,*data)
            if xs:selfints[name].append((t,dict(xs)))
            if loose:detached[name].append((t,loose))
            for i,j in con:
                if name=='Bind':info[i,j]=True
                if (i,j) not in info:interactions[(i,names[i],j,names[j])].append((name,t))
            stat[name].append((t,round(float(vs[:,2].min()),5),round(float(vs[:,2].max()),4)))
            if name=='Bind':print({i:k for i,k in enumerate(names)},flush=True)
        print(name,'bottom',min(v[1] for v in stat[name]),'height',max(v[2] for v in stat[name]),'loose',detached[name][:2],'self',selfints[name][:2],flush=True)
    print('Other contacts',[(k,v[:2]) for k,v in interactions.items()][:60])
    dump(W/(a.p.name+'-inspect.json'),dict(stat=stat,selfints=selfints,detached=detached,interactions={str(k):v for k,v in interactions.items()}))
if __name__=='__main__':run(int(arg('--pilot',1)))

