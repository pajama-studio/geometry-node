"""Detect competing coplanar front faces, then distinguish internal from potentially visible patches."""
from pathlib import Path
import sys,os
sys.path.insert(0,str(Path(__file__).resolve().parent))
from measure import *
def clip(tri,other,n):
    pts=list(tri)
    for a,b in zip(other,other[1:]+other[:1]):
        m=n.cross(b-a)
        p=[];prev=pts[-1]
        f=m.dot(prev-a)
        for v in pts:
            g=m.dot(v-a)
            if (f>0)!=(g>0):p.append(prev.lerp(v,f/(f-g)))
            if g>0:p.append(v)
            prev=v;f=g
        pts=p
        if len(pts)<3:return 0,None
    area=sum((u-pts[0]).cross(v-pts[0]).length*.5 for u,v in zip(pts[1:],pts[2:]))
    return area,sum(pts,Vector())/len(pts)
def plane_pairs(p,norm,area,paints):
    # A self BVH overlap can omit exactly coplanar triangles. Bucket a second
    # time with half-shifted boundaries for tiny floating-point roundoff.
    from collections import defaultdict
    eligible=np.flatnonzero(area>0.000029)
    normal=norm[eligible]
    constants=(normal*p[eligible,0]).sum(axis=1)
    feature=np.column_stack((normal*1e4,constants*5e4))
    low=p.min(1)
    high=p.max(1)
    ids=np.array(paints)
    seen=set()
    for delta in (0.5,0.0):
        index=defaultdict(list)
        for i,row in zip(eligible,np.floor(feature+delta).astype(np.int32).tolist()):
            index[tuple(row)].append(i)
        for ix in index.values():
            if len(ix)<2:continue
            anchor=np.array(ix)
            if np.all(ids[anchor]==ids[ix[0]]):continue
            left=low[anchor];right=high[anchor]
            materials=ids[anchor]
            for k in range(0,len(ix),192):
                cut=slice(k,k+192)
                test=(materials[cut,None]!=materials[None,:])&(anchor[cut,None]<anchor[None,:])
                for dim in range(3):
                    test&=left[cut,None,dim]<=right[None,:,dim]+.000006
                    test&=right[cut,None,dim]>=left[None,:,dim]-.000006
                a,b=np.nonzero(test)
                seen.update(zip(anchor[a+k].tolist(),anchor[b].tolist()))
    return sorted(seen)

def audit(root):
    verts=[];ts=[];paints=[];labels=[]
    for child in root.children:
        if child.type!='MESH':continue
        m=child.data
        f=len(verts)
        verts.extend([v.co.copy() for v in m.vertices])
        for t in m.loop_triangles:
            ts.append(tuple(i+f for i in t.vertices))
            paints.append(m.materials[t.material_index].name[5:])
            labels.append(child['ll_layer'])
    tree=BVHTree.FromPolygons(verts,ts,all_triangles=True,epsilon=.000012)
    hits=[]
    V=np.array(verts)
    T=np.array(ts)
    p=V[T]
    norm=np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0])
    A=np.linalg.norm(norm,axis=1)
    norm/=np.maximum(A,1e-12)[:,None]
    hits.extend(plane_pairs(p,norm,A,paints))
    pair=np.array(hits,dtype=np.int32).reshape(-1,2)
    pair=pair[(pair[:,0]<pair[:,1])]
    pair=pair[((norm[pair[:,0]]*norm[pair[:,1]]).sum(1)>.99999997)]
    pair=pair[abs(np.sum((p[pair[:,0],0]-p[pair[:,1],0])*norm[pair[:,0]],axis=1))<.000006]
    delta=np.abs(((p[pair[:,1]]-p[pair[:,0],:1])*norm[pair[:,0],None,:]).sum(axis=-1))
    pair=pair[delta.max(axis=1,initial=0)<.000006]
    warnings=[]
    for i,j in pair:
        if paints[i]==paints[j] or not set(ts[i]).isdisjoint(ts[j]):continue
        n=Vector(norm[i])
        area,centre=clip([verts[t] for t in ts[i]],[verts[t] for t in ts[j]],n)
        if area<.000015:continue
        origin=centre+n*.000069
        hit=tree.ray_cast(origin,n,.000013)
        if hit[1]!=None and hit[1].dot(n)<0:continue
        # A ray leaving the solid travels toward a backfacing triangle from inside.
        # Test the reverse direction as well to catch faces embedded in joints.
        candidates=[]
        tangent=n.orthogonal().normalized()
        for r in (n,n+tangent*.163,n-tangent*.129):
            hit=tree.ray_cast(origin,r,2.5)
            candidates.append(hit[1] is None or hit[1].dot(r)<0)
        if not any(candidates):continue
        if centre.z<.0002 and n.z<-.999:continue
        warnings.append([round(area,7),paints[i],paints[j],[round(v,4) for v in centre],[round(v,3) for v in n],labels[i],labels[j]])
    return sorted(warnings,reverse=True)
if __name__=='__main__':
    args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
    clean()
    data={}
    for k,r in PARTS.items():
        if args and k not in args and r.set not in args:continue
        root=create([rec(k)],lighting=False)[0]
        result=audit(root)
        if result:
            print(k,len(result),round(sum(t[0] for t in result),6),result[0],flush=True)
        data[k]=result
    (WORK/'paint-{}.json'.format('-'.join(args) or 'all')).write_text(json.dumps(data,indent=1))
