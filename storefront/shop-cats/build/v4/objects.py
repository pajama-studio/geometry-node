from things import *
from mathutils.bvhtree import BVHTree
def inspect(o,g=None,wait=False):
 me=o.data;vs=[q.co[:]for q in me.vertices]
 parts=[i for i in range(len(vs))]
 def leader(i):
    q=i
    while q!=parts[q]:q=parts[q]
    while parts[i]!=i:i,parts[i]=parts[i],q
    return q
 for e in me.edges:
    u,v=e.vertices[:];a=leader(u);b=leader(v)
    if a!=b:parts[b]=a
 ids=sorted({leader(i)for i in range(len(vs))})
 def title(a):
    if g is not None:return next((q for q,start,end,_,_ in g.pieces if start<=a<end),'?')+' '+str(a)
    return str(a)
 fs=[tuple(q.vertices)for q in me.loop_triangles]
 zero=sum(q.area<1e-15 for q in me.loop_triangles)
 ts=BVHTree.FromPolygons(vs,fs,all_triangles=True)
 between=set();inside={};components={idx:set()for idx in ids}
 for u,v in ts.overlap(ts):
    if v<=u:continue
    a=leader(fs[u][0]);b=leader(fs[v][0])
    if a==b:
       if not set(fs[u]).intersection(fs[v]):
          inside[title(a)]=inside.get(title(a),0)+1
    else:
        between.add(tuple(sorted([a,b])))
        components[a].add(b);components[b].add(a)
 clusters=[]
 for i in ids:
    if any(i in c for c in clusters):continue
    group={i};stack=[i]
    while stack:
      a=stack.pop()
      for b in components[a]:
       if b not in group:stack.append(b);group.add(b)
    clusters.append(group)
 clusters.sort(key=len,reverse=True)
 disconnected=[[title(t) for t in sorted(c)][:4]for c in clusters[1:]]
 mm=np.array(vs)*1000
 row=dict(n=len(vs),triangles=len(fs),shells=len(ids),zero=zero,intersections=inside,free=disconnected,minMM=mm.min(axis=0).round(4).tolist(),maxMM=mm.max(axis=0).round(4).tolist())
 print(o.name,'shells',len(ids),'subs',inside,'zero',zero,'free',disconnected,'floor',row['minMM'][2],flush=True)
 return row
def front(g):
    fresh();s=ctx.scene
    o=g.item(col('Prop'),rough=ASSETS[g.name][1]);stat=inspect(o,g)
    lights(color='ecdfcf')
    mi,ma=g.bounds()
    a=(.48,-1,.51)
    fit([o],a,.136,515,480)
    photo(W/'art'/('test-'+g.name+'.png'),9)
    return stat
def fit(obs,angle,margin=.087,w=480,h=480,manual=None):
    view=(-V3(angle)).to_track_quat('-Z','Y').to_matrix()
    gather=[]
    dep=ctx.evaluated_depsgraph_get()
    for ob in obs:
     m=np.asarray(ob.matrix_world);gather.append(deformed(ob,dep)@m[:3,:3].T+m[:3,3])
    vs=np.vstack(gather)
    if manual is not None:vs=manual
    ax=vs@np.asarray(view)
    mn=ax.min(0);mx=ax.max(0)
    center=V3((mn+mx)*.5)
    pp=1+margin*2;limit=max(w,h)
    scale=max((mx[0]-mn[0])/w,(mx[1]-mn[1])/h)*limit*pp
    cam(view@center,angle,scale,w,h)
    return scale
if __name__=='__main__':
 args=sys.argv[sys.argv.index('--')+1:]
 for k in args[1:] or list(ASSETS):
    g=asset(k)
    if args[0]=='render':front(g)
    else:fresh();o=g.item(col('Asset'));inspect(o,g)
