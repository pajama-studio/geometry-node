"""Measure inter-object contacts in the five vignettes after reopening. Adjacent faces share floor planes."""
from scenes import *
from mathutils.bvhtree import BVHTree
from collections import defaultdict
class Geo:
 def __init__(self,o):
    self.o=o;self.faces=[q.vertices[:] for q in o.data.loop_triangles];self.xyz=None;self.tree=None;self.refresh()
 def refresh(self):
    o=self.o;me=o.evaluated_get(ctx.evaluated_depsgraph_get()).data
    vs=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',vs)
    m=np.asarray(o.matrix_world)
    a=vs.reshape(-1,3)@m[:3,:3].T+m[:3,3]
    self.xyz=a;self.mi=a.min(0);self.ma=a.max(0);self.tree=None
 def bvh(self):
    if self.tree is None:self.tree=BVHTree.FromPolygons(self.xyz.tolist(),self.faces,all_triangles=True)
    return self.tree
 def check(self,b,tol=.000025):
    penetration=np.minimum(self.ma,b.ma)-np.maximum(self.mi,b.mi)
    if np.min(penetration)<tol:return []
    cuts=self.bvh().overlap(b.bvh())
    if not cuts:return []
    # A few inlaid fasteners project above a deck. Shared plane contacts elsewhere are intended.
    tops={'Bread-counter':.88,'Studio-floor':.06,'Reading-mat':.0084,'Serving-board':.021,'Cake-stand':.10,'Shipping-box':.00572,'Round-bed':.056,'Produce-carton':.00496,'Turntable':.07}
    if self.o.name in tops:
      z=self.o.location.z+tops[self.o.name]*self.o.scale.z
      if b.mi[2]>=z-.000025:
       return [(i,j)for i,j in cuts if np.max(self.xyz[list(self.faces[i]),2])>z+.000025]
    return cuts
def stageaudit(key,all_frames=True,sub=False):
    path=K/'Scenes'/(key+'.blend')
    r,obs=openfile(path);setnames={o.name for o in obs};s=ctx.scene;s.frame_set(1)
    assert s.camera and len(obs)==12
    props=[o for o in s.objects if o.type=='MESH' and o not in obs]
    scene={o.name:Geo(o)for o in props+obs}
    for n,g in scene.items():
     if n in setnames:continue
     print(n,'cm',np.round(g.mi*100,3),np.round(g.ma*100,3))
    active=[o.name for o in props if o.animation_data is not None and o.animation_data.action]
    movers=active+list(setnames)
    audit=defaultdict(list);details={};tot=0
    propnames={o.name for o in props}
    pairs=[(a,b)for a,b in combinations(scene,2)if (a not in setnames or b not in setnames)]
    mug=[]
    ts=[(q,0)for q in range(1,s.frame_end+1)] if all_frames else [(q+1,0)for q in MARKS[key]]
    if sub:ts=sorted(ts+[(q,.5)for q,f in ts[:-1]])
    for i,(t,u) in enumerate(ts):
      s.frame_set(t,subframe=u);tot+=1
      for name in movers:
        scene[name].refresh()
      for a,b in pairs:
        if i and a not in movers and b not in movers:continue
        pa,pb=scene[a],scene[b];hits=pa.check(pb)
        if not hits:continue
        label=a+' + '+b
        audit[label].append([t+u,len(hits)])
        if label not in details:
         aa,bb=hits[0]
         details[label]=[list(np.round(x.xyz[list(x.faces[j])].mean(0)*1000,4))for x,j in [(pa,aa),(pb,bb)]]
      if 'Tea-mug' in scene:
       obj=scene['Tea-mug'];cup=obj.o;center=V3(cup.location)*100
       pt,z=swept(scene['Torso'].xyz,edges,center[0],RADIUS,HEIGHT) if i>0 else (0,0)
       if i==0:
        edges=outline(scene['Torso'].o,profile(1));pt,z=swept(scene['Torso'].xyz,edges,center[0],RADIUS,HEIGHT)
       mug.append([t+u,round(float(center.y)*10,5),round((pt-center.y)*10,5),round(float(z)*10,4)])
    print('SCENEQA',key,'checks',tot,'motion',active,'collisions',[(k,len(v),v[0],v[-1])for k,v in audit.items()],flush=True)
    stats=dict(scene=key,evaluations=tot,moving=active,contacts=audit,firstContactMM=details)
    if mug:
      print('CUP',min(mug,key=lambda a:a[2]),max(mug,key=lambda a:a[2]))
      stats.update(cup=mug)
    put(W/'check'/('scene-'+key+'.json'),json.loads(json.dumps(stats,default=float)))
if __name__=='__main__':
 args=sys.argv[sys.argv.index('--')+1:]
 for key in args[1:] or STAGES:stageaudit(key,args[0]!='pilot',args[0]=='fine')
