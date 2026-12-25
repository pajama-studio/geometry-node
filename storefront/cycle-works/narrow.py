import os,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from mechanics import *
for k in MODELS:
 s=replace(Spec.preset(k),fenders=True,rubber=1.05,reach=-.048)
 b,c=compose(s)
 g=Audit(rawdata(anchored(b,'Test')))
 others=[i for i,l in enumerate(g.lay) if l in ('Centre stand','Rack','Rear load','Basket','Cargo box','Cargo deck','Front guard','Rear guard','Steerer','Lamp')]
 gg=tree(g.pts,[g.fs[i] for i in others])
 arm='Crankset'
 pts={idx for i,n in enumerate(g.lay) if n==arm for idx in g.fs[i]}
 origin=Vector(c.origins[arm])
 vs=sorted(pts);table={p:i for i,p in enumerate(vs)}
 idxs=[i for i,n in enumerate(g.lay) if n==arm]
 pts=g.world[vs];fs=[tuple(table[q] for q in g.fs[i]) for i in idxs]
 for i in range(36):
    rot=np.array(Matrix.Rotation(i*TAU/36,3,'Y'))
    ps=(pts-np.array(origin))@rot.T+np.array(origin)
    inter=tree(ps.tolist(),fs).overlap(gg)
    if inter:
        ii,jj=inter[0]
        print(k,i*10,'crank',g.mat[idxs[ii]],at(ps[fs[inter[0][0]][0]]),g.desc(others[jj]))
        break
 for h,ls in g.hits.items():
    if h==('Front guard','Chassis'):
        print(k,g.desc(ls[0][0]),g.desc(ls[0][1]))

