from acting import *
from defects import cross
from scan import anchors
def test(p):
    tail=cat_tail(p);info=rest(p);vs=np.array(tail.v)
    faces=[(a[0],a[i],a[i+1]) for a in tail.f for i in range(1,len(a)-1)]
    keys=list(q for q in info if q.startswith('Tail.'))
    a=[];b=[];w=[]
    for j in range(len(vs)//16):
     t=tail.block[16*j];u=t*8-.5;ix=min(6,max(0,int(u)));a.append(ix);b.append(ix+1);w.append(S(-.17,1.17,u-ix))
    vs=np.column_stack((vs,np.ones(len(vs)))).reshape(-1,16,4)
    w=np.array(w)[:,None,None];errors=[];minimum=1e3
    for k,frames in anchors.items():
     for t in frames:
      pose=frame(p,k,t,info)
      m=np.array([pose[key] for key in keys])
      T=m[a]*(1-w)+m[b]*w
      co=np.einsum('ijk,ibk->ibj',T[:,:3,:],vs).reshape(-1,3)
      crosses=cross(co.tolist(),faces);minimum=min(minimum,co[:,2].min())
      if crosses:errors.append((k,t,len(crosses)))
    print('TAIL',p.i,round(minimum,2),len(errors),errors[:3],flush=True)
if __name__=='__main__':
 for i in range(1,101):test(profile(i))

