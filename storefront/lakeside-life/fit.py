"""Test candidate translations and turns on the complete triangles of a composed set."""
from pathlib import Path
import sys,os
sys.path.insert(0,str(Path(__file__).resolve().parent))
from measure import *
def fit(m,p,i,xs=(0,),ys=(0,),rot=(0,)):
    row=p[i]
    other=[j for j,t in enumerate(p) if j!=i and t.code not in SURF]
    xyz=np.concatenate([v for v,t in m.parts[i]])
    tri=np.concatenate([t+sum(len(v) for v,q in m.parts[i][:k]) for k,(v,t) in enumerate(m.parts[i])])
    for j in other:
        a,c=m.boxes[j];d,e=m.boxes[i]
        if any((np.minimum(c,e)-np.maximum(a,d))<.0002):continue
        hits=m.tree(i).overlap(m.inward(j))
        if hits:
            points=xyz[tri[[t for t,q in hits]]].mean(axis=1)
            print(row.code,i,'vs',p[j].code,j,np.round(points.mean(axis=0),3),'hits',len(hits))
    valid=[]
    for a in rot:
        theta=radians(a)
        orig=(xyz-np.array([row.x,row.y,0]))@np.array([[cos(theta),sin(theta),0],[-sin(theta),cos(theta),0],[0,0,1]])
        for x in xs:
            for y in ys:
                points=orig+np.array([row.x+x,row.y+y,0])
                lo,hi=points.min(axis=0),points.max(axis=0)
                tree=BVHTree.FromPolygons(points.tolist(),tri.tolist(),all_triangles=True)
                for j in other:
                    l,h=m.boxes[j]
                    if any(np.minimum(hi,h)-np.maximum(lo,l)<.0001):continue
                    if tree.overlap(m.inward(j)):break
                else:valid.append((round(abs(x)+abs(y)+.001*abs(a),3),row.x+x,row.y+y,row.yaw+a))
    print(i,row.code,sorted(valid)[:4],flush=True)
if __name__=='__main__':
    args=sys.argv[sys.argv.index('--')+1:]
    clean()
    p=LOTS[args[0]]()
    m=Measured(create(p))
    for i in args[1:]:
        fit(m,p,int(i),[0,.164,-.168],[0,.164,-.166],range(-180,180,20))
