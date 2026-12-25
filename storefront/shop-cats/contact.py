"""A shop mug traced to the active paw. Evaluate the swept profile of the skinned animal, not the joint target."""
from transfers import *
RADIUS=4.20
HEIGHT=11.40
def outline(ob,p):
    mesh=ob.data
    e=np.empty(len(mesh.edges)*2,np.int32);mesh.edges.foreach_get('vertices',e)
    co=np.empty(len(mesh.vertices)*3,np.float32);mesh.vertices.foreach_get('co',co);co=co.reshape(-1,3)
    keep=(co[:,1]<-.049)&(co[:,2]<.214*p.h)&(co[:,0]*p.turn>0)
    e=e.reshape(-1,2);return e[keep[e].any(axis=1)]
def swept(vs,edges,cx,r,h):
    v=vs.astype(float)*100
    m=(v[:,2]<=h)&(v[:,2]>=-.05)&(abs(v[:,0]-cx)<r)
    d=v[m];cut=d[:,1]-np.sqrt(r*r-(d[:,0]-cx)**2)
    hit=int(np.argmin(cut));best=cut[hit];z=d[hit,2]
    e=v[edges];e=e[(e[:,:,2].min(1)<h)&(e[:,:,1].min(1)<best+r+.01)]
    if len(e):
     x,y,height=e[:,0].T
     dx,dy,dz=(e[:,1]-e[:,0]).T
     slope=np.divide(dy,dx,out=np.zeros_like(dx),where=abs(dx)>.000001)
     px=cx-r*slope/np.sqrt(1+slope*slope)
     for q in [np.divide(px-x,dx,out=np.zeros_like(x),where=abs(dx)>.000001),np.divide(h-height,dz,out=np.zeros_like(x),where=abs(dz)>.000001)]:
      vert=height+q*dz
      u=x+q*dx-cx
      valid=(q>=0)&(q<=1)&(abs(u)<r)&(vert<=h+.000001)
      vals=y+dy*q-np.sqrt(np.maximum(0,r*r-u*u))
      vals[~valid]=np.inf
      i=np.argmin(vals)
      if vals[i]<best:best,z=vals[i],vert[i]
    return float(best),float(z)
def cup_path(p,root,obs,detail=False):
    ob=next(q for q in obs if q.name=='Torso')
    edges=outline(ob,p)
    cx=p.turn*(4.87*(.4+.6*p.w)+2.42)
    r=RADIUS*p.L;h=HEIGHT*p.h
    switch(root,0,0)
    path=[]
    for t in range(133):
     ctx.scene.frame_set(t+1)
     path.append(swept(deformed(ob),edges,cx,r,h))
    ys=np.minimum.accumulate(np.minimum(-26.68*p.L,np.array(path)[:,0]-.012))
    points=[round(float(y*.01),7) for y in ys]
    if detail:
     for t in range(133):
      if t%8==0 or ys[t]<ys[max(0,t-1)]-.00001:print('motion',t,*np.round(path[t],4),round(ys[t],4),flush=True)
    ranges=[]
    for t in range(1,len(points)):
     if points[t]>=points[t-1]-.0000005:continue
     if not ranges or ranges[-1][1]<t-1:ranges.append([t,t])
     else:ranges[-1][1]=t
    shifts=[round(ys[a-1]*10-ys[b]*10,2)for a,b in ranges]
    data=dict(x=round(cx*.01,7),y=points,sx=round(p.L,7)*p.turn,sz=round(p.h,7),contact=ranges,moveMM=shifts)
    print(p.label,'MUG',ranges,shifts,'cm',np.round([cx,ys[0],ys[-1]],3),flush=True)
    put(W/'cup'/(p.code+'.json'),data)
    return data
if __name__=='__main__':
 for n in sys.argv[sys.argv.index('--')+1:]:
    p=profile(int(n));root,obs=openfile(K/'Blender'/(p.label+'.blend'));cup_path(p,root,obs,True)

