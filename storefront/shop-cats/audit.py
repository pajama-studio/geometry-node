"""Open shipped native files, verify closed shells, skin & keyframe contacts and exercise subframes."""
from scan import *
from transfers import openfile
from objects import inspect
def subs(p,root,torso):
    raw=np.array([v.co[:] for v in torso.data.vertices])
    sheets=[(h,s,np.where((raw[:,2]<.000002)&(raw[:,1]*(1 if h else -1)>0)&(raw[:,0]*s>0))[0])for h in [False,True]for s in [-1,1]]
    lo=(0,None);hi=(0,None);stride_mm=0;checks=0;bounds=[];count=0
    for k,(name,dur,loop) in enumerate(CLIPS):
      switch(root,k)
      if k not in [0,2,3,4,5,6,7,9,11]:continue
      previous={}
      for tt in range(0,2*dur+1,1):
        if k!=2 and not tt%2:continue
        ctx.scene.frame_set(1+tt//2,subframe=.5*(tt%2))
        vs=deformed(torso)*1000;clear=sorted([float(vs[ids,2].min()) for _,_,ids in sheets])
        a=float(vs[:,2].min());b=clear[1]
        if a<lo[0]:lo=(a,[k,tt/2])
        if b>hi[0]:hi=(b,[k,tt/2])
        if k==2:
         for h,s,ids in sheets:
          phase=(tt/48+.12+( .19 if h else 0)+(.5 if s<0 else 0))%1
          key=h,s
          if .035<phase<.575:
           # All the flat contacts, after adding the documented travel.
           pts=vs[ids].astype(float)
           pts[:,1]-=180.*p.L*tt/48
           if key in previous:
            val=float(np.linalg.norm(pts-previous[key],axis=1).max())
            stride_mm=max(stride_mm,val);checks+=1
           else:previous[key]=pts
          else:previous.pop(key,None)
        count+=1
    if k==11:switch(root,1)
    return dict(checked=count,heelLowMM=[round(lo[0],6),lo[1]],secondHighMM=[round(hi[0],6),hi[1]],flatWalkSlipMM=round(stride_mm,6),strideChecks=checks)
def verify(p):
    source=K/'Blender'/(p.label+'.blend')
    root,obs=openfile(source)
    switch(root,1)
    byname={ob.name:ob for ob in obs}
    ordered=[byname['Torso'],byname['Tail']]
    row=sample_all(p,root,ordered,'full')
    row['halves']=subs(p,root,ordered[0])
    topology={}
    for ob in obs:
      vb=ob.data.vertices
      assert all(0<len(v.groups)<=4 and abs(sum(q.weight for q in v.groups)-1)<.0001 for v in vb)
      bm=bmesh.new();bm.from_mesh(ob.data);bad=sum(not q.is_manifold for q in bm.edges);bm.free()
      info=inspect(ob)
      info['openEdges']=bad
      topology[ob.name]=info
    row['topology']=topology
    graph=ctx.evaluated_depsgraph_get()
    trees={o.name:BVHTree.FromObject(o,graph,deform=True)for o in obs}
    pairs={n:[q for q,t in trees.items()if q!=n and b.overlap(t)] for n,b in trees.items()}
    row['partOverlaps']=pairs
    print('SUBS',p.label,row['halves'],'Unattached',[n for n,a in pairs.items()if not a],flush=True)
    put(W/'check'/('full-'+p.code+'.json'),row)
if __name__=='__main__':
 ids=sys.argv[sys.argv.index('--')+1:]
 if len(ids)==1 and ids[0].startswith('quarter'):
   ix=int(ids[0][-1])-1
   ids=list(range(1+ix%2+50*(ix//2),51+50*(ix//2),2))
 for q in ids:verify(profile(int(q)))

