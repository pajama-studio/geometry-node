"""Check the actual skinned cage on its action tracks. No ray-test proxies."""
from proof import *
from book import *
import time
anchors={0:[0,16,24,36,55,87,94,99,101,114],1:[21,47],2:[0,4,8,11,13,19,22],3:[4,10,14],4:[9,16,22,29,33,36],5:[0,36,54],6:[9,12,19,24],
  7:[7,13,19,24,37],8:[41],9:[12,21,42,66],10:[28,33,39,51,56],11:[16,26,30,48,56,62]}
def mesh_cross(o,graph):
 t=BVHTree.FromObject(o,graph,deform=True)
 return sum(1 for a,b in t.overlap(t) if a<b)
def sample_all(p,root,obs,mode,writer=True):
    ts=time.perf_counter()
    torso=obs[0];tail=obs[1]
    raw=np.array([v.co[:] for v in torso.data.vertices])
    soles=[np.where((raw[:,2]<.000002)&(raw[:,1]*(1 if rear else -1)>0)&(raw[:,0]*side>0))[0] for rear in (False,True) for side in (-1,1)]
    seat=np.where((raw[:,1]>.08*p.L)&(raw[:,2]>.07*p.h))[0]
    assert all(len(q)>=8 for q in soles)
    rows=[];total=0;worst=0;support=0;errors=[];lo=100;first=0
    for k,(name,n,loop) in enumerate(CLIPS):
      if mode=='sit' and k not in [4,5,6]:continue
      switch(root,k)
      tlist=range(n+1) if mode in ('full','floor','sit') else anchors[k]
      for t in tlist:
       ctx.scene.frame_set(1+t);graph=ctx.evaluated_depsgraph_get()
       vs=deformed(torso,graph);tt=deformed(tail,graph)
       floor=vs[:,2].min()*1000;low=tt[:,2].min()*1000
       feet=[float(vs[ids,2].min()*1000) for ids in soles]
       sit=vs[seat,2].min()*1000 if k==5 else None
       hits=0
       if mode!='floor':
        hits=mesh_cross(torso,graph)
        if hits:
         hits=len(detect(torso,vs.tolist()))
        if mesh_cross(tail,graph):
         c=len(detect(tail,tt.tolist()))
         if c:hits+=10000+c
       total+=1;worst=min(worst,float(floor));support=max(support,abs(sorted(feet)[1]))
       lo=min(lo,float(low))
       if hits or min(floor,low)<-.022 or abs(sorted(feet)[1])>.022 or (sit is not None and abs(sit)>.05):
        errors.append([k,t,hits,round(float(floor),4),round(float(low),3),np.round(feet,3).tolist()])
    row=dict(cat=p.label,mode=mode,poses=total,worstMM=round(worst,6),twoPadsMM=round(support,6),tailMM=round(lo,3),problems=errors,seconds=round(time.perf_counter()-ts,1))
    if writer:put(W/'check'/(mode+'-'+p.code+'.json'),row)
    print(p.label,mode,total,round(worst,4),round(support,4),round(lo,3),'issues',len(errors),errors[:2],row['seconds'],flush=True)
    return row
if __name__=='__main__':
 args=sys.argv[sys.argv.index('--')+1:];mode=args[0]
 for ix in args[1:]:
    p=profile(int(ix));root,obs=make(p,False)
    sample_all(p,root,obs,mode)
