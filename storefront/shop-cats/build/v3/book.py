"""Action library with derived auxiliary bones. All curves are independent of runtime scripts."""
from acting import *
def assign(root,action):
    ad=root.animation_data_create()
    ad.action=action
    if action:
      ad.action_slot=action.slots[0]
    return ad
def switch(root,k,t=0):
    a=bpy.data.actions[CLIPS[k][0]]
    assign(root,a);s=ctx.scene
    s.frame_start=1;s.frame_end=1+CLIPS[k][1]
    s.frame_set(1+t)
    return a
def curves(p,root,info,rests,k):
    name,dur,loop=CLIPS[k];frames=dur+1
    tracks=np.empty((len(rests),10,frames),'f')
    for j in range(frames):
     mat=local(rests,frame(p,k,j,info))
     for ii,(bone,transform) in enumerate(mat.items()):
      a,b,c=transform.decompose()
      if j and sum(b[i]*float(tracks[ii,3+i,j-1]) for i in range(4))<0:b.negate()
      tracks[ii,:,j]=[*a,*b,*c]
    return tracks
def actions(p,root):
    rests=FKbind(root);info=rest(p)
    tracks=[curves(p,root,info,rests,k) for k in range(len(CLIPS))]
    names=list(rests)
    allval=np.concatenate(tracks,axis=2)
    fixed=np.array([0,0,0,1,0,0,0,1,1,1],dtype='f')
    eps=np.array([.00000032]*3+[.000002]*7)
    delta=np.abs(allval-fixed[None,:,None])
    used=(delta.max(axis=2)>eps[None,:]);used[:,3:7]=np.any(used[:,3:7],axis=1)[:,None]
    seq={}
    for k,(name,dur,loop) in enumerate(CLIPS):
     ac=bpy.data.actions.new(name);ac.use_fake_user=True
     slot=ac.slots.new(id_type='OBJECT',name=root.name)
     lay=ac.layers.new('Pose');strip=lay.strips.new(type='KEYFRAME');bag=strip.channelbag(slot,ensure=True)
     arr=tracks[k];times=np.arange(1,dur+2,dtype='f')
     for i,bone in enumerate(names):
      group=None
      for j in range(10):
       if not used[i,j]:continue
       if group is None:group=bag.groups.new(bone)
       field,index=('location',j) if j<3 else ('rotation_quaternion',j-3) if j<7 else ('scale',j-7)
       fc=bag.fcurves.new('pose.bones["'+bone+'"].'+field,index=index)
       fc.group=group;v=arr[i,j]
       keep=np.ones(dur+1,dtype=bool)
       keep[1:-1]=np.maximum(abs(v[1:-1]-v[:-2]),abs(v[1:-1]-v[2:]))>eps[j]*.28
       if np.ptp(v)<eps[j]:keep[1:-1]=False
       ns=keep.sum();fc.keyframe_points.add(ns)
       fc.keyframe_points.foreach_set('co',np.column_stack((times[keep],v[keep])).ravel())
       fc.keyframe_points.foreach_set('interpolation',np.full(ns,1,dtype=np.int32))
       fc.update()
     assert fc.keyframe_points[0].interpolation=='LINEAR'
     ac.use_cyclic=loop
     seq[k]=ac
     if loop:assert np.max(np.abs(arr[:,:,0]-arr[:,:,-1]))<.00002,(name,np.max(np.abs(arr[:,:,0]-arr[:,:,-1])))
    for a,b in [(0,1),(1,4),(4,5),(5,6),(6,7),(2,3),(3,0),(9,10),(10,11),(11,1)]:
      assert np.max(np.abs(tracks[a][:,:,-1]-tracks[b][:,:,0]))<.00002,(a,b)
    switch(root,0)
    print('MOTIONS',root.name,len(seq),int(used.sum()),len(names),'bones',flush=True)
    return seq
def make(p,texture=True,repaint=False):
    fresh()
    obs=cat_objects(p,force=repaint) if texture else make_cat(p)
    root=bind(p,obs);fitted(p,root,obs)
    actions(p,root)
    return root,obs
if __name__=='__main__':
 p=profile(int(sys.argv[-1]));ts=time.perf_counter()
 r,obs=make(p)
 print('Made',time.perf_counter()-ts)
 for k,(name,n,loop) in enumerate(CLIPS):
  switch(r,k,n//2)
  print('Action range',k,name,[round(a,3)for a in r.animation_data.action.frame_range])

