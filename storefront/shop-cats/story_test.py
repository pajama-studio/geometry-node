from scenes import *
import numpy as np
for arg in sys.argv[sys.argv.index('--')+1:]:
 i,k=map(int,arg.split(','))
 p,root,obs,s=feature(i,k)
 print(p.label,p.build,p.turn,flush=True)
 body=next(o for o in obs if o.name=='Torso')
 head=next(o for o in obs if o.name=='Muzzle')
 for t in range(0,CLIPS[k][1]+1,4):
    s.frame_set(t+1)
    v=deformed(body)*100
    face=deformed(head)*100
    b=v[(v[:,1]<-4)&(v[:,0]*p.turn>0)&(v[:,2]<13)]
    z=b[b[:,2]<=b[:,2].min()+.16]
    ft=b[b[:,1]<b[:,1].min()+.15]
    x=7.34844*p.turn
    d=[b[(np.hypot(b[:,0]-x,b[:,1]+Y)<1.05)] for Y in [24,26,28,29,30,31,32]]
    print(t,'sole',np.round(z.mean(0),2),'toe',np.round(ft.mean(0),2),'nose',np.round(face.mean(0),2),'cap',[round(float(q[:,2].min()),2)if len(q)else None for q in d],flush=True)

