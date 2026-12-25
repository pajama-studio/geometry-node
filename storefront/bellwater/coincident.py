"""Look for positive-area overlap between co-facing faces. Opposed bearing faces are allowed."""
from pathlib import Path
import os,sys,math,json
sys.path.insert(0,str(Path(__file__).resolve().parent))
from opened import *
from mathutils.bvhtree import BVHTree
from collections import defaultdict
def cross(a,b,p):return (b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0])
def intersect(S,T):
    path=list(S)
    sign=1 if cross(*T)>0 else -1
    for k in range(3):
        if not path:return None
        a,b=T[k],T[k-2]
        last=path[-1]
        before=sign*cross(a,b,last)
        K=[]
        for v in path:
            after=sign*cross(a,b,v)
            if (after>0)!=(before>0):
                frac=before/(before-after)
                K.append((last[0]+(v[0]-last[0])*frac,last[1]+(v[1]-last[1])*frac))
            if after>=0:K.append(v)
            before=after;last=v
        path=K
    if len(path)<3:return None
    return abs(sum(cross(path[0],path[i],path[i+1]) for i in range(1,len(path)-1)))*.5,path
def survey(source,show=False):
    xyz=[];faces=[];tags=[]
    for name,mesh,tr in source:
        begin=len(xyz)
        xyz.extend([tr@v.co for v in mesh.vertices])
        names=[m.name.split(' | ')[-1].split('.')[0] for m in mesh.materials]
        for tri in mesh.loop_triangles:
            faces.append(tuple(k+begin for k in tri.vertices))
            tags.append(name+' / '+names[tri.material_index])
    pts=np.asarray(xyz,dtype=np.float64)
    idx=np.asarray(faces,dtype=np.int32)
    shapes=pts[idx]
    norm=np.cross(shapes[:,1]-shapes[:,0],shapes[:,2]-shapes[:,0])
    norm=norm/np.maximum(np.linalg.norm(norm,axis=1,keepdims=True),1e-20)
    bv=BVHTree.FromPolygons(xyz,faces,all_triangles=True,epsilon=0.000002)
    # Blender's triangle overlap test deliberately drops coplanar pairs.
    # Bucket by direction and distance, then sweep across each projected plane.
    mins=shapes.min(1);maxs=shapes.max(1)
    live=np.flatnonzero(np.linalg.norm(np.cross(shapes[:,1]-shapes[:,0],shapes[:,2]-shapes[:,0]),axis=1)>1.99e-6)
    keys=np.round(np.column_stack([norm*800,np.einsum('ij,ij->i',norm,shapes[:,0])*1000])).astype(np.int32)
    coords=defaultdict(list)
    for u in live:coords[keys[u].tobytes()].append(int(u))
    pairs=[]
    for row in coords.values():
        if len(row)<2:continue
        d=int(np.argmax(abs(norm[row[0]])))
        x=(d+1)%3;y=(d+2)%3
        row.sort(key=lambda u:mins[u,x])
        for ix,a in enumerate(row):
            high=maxs[a,x]-3e-7
            for jx in range(ix+1,len(row)):
                b=row[jx]
                if mins[b,x]>=high:break
                if maxs[b,y]<mins[a,y]+3.e-7 or maxs[a,y]<mins[b,y]+3.e-7:continue
                pairs.append((a,b))
    if not pairs:return []
    i,j=np.asarray(pairs,dtype=np.int32).T
    co=np.einsum('ij,ij->i',norm[i],norm[j])>.99999995
    i,j=i[co],j[co]
    close=np.max(abs(np.einsum('ijk,ik->ij',shapes[i]-shapes[j][:,0:1,:],norm[j])),axis=1)<.0000024
    i,j=i[close],j[close]
    buckets=defaultdict(list)
    for a,b in zip(i,j):
        if not set(faces[a]).isdisjoint(faces[b]):continue
        n=norm[a]
        d=int(np.argmax(np.abs(n)))
        ix=[k for k in [0,1,2] if k!=d]
        res=intersect(shapes[a][:,ix],shapes[b][:,ix])
        if not res:continue
        area,path=res
        area=area/abs(n[d])*1.e6
        if area<1.:continue
        o=shapes[a][0].copy()
        o[ix]=np.mean(path,axis=0)
        o[d]-=np.dot(o-shapes[a][0],n)/n[d]
        direct=not bv.ray_cast(o+n*.00003,n,18.)[0]
        p,q=sorted([tags[a],tags[b]])
        buckets[(p,q)].append((float(area),[round(float(k),5) for k in o],[round(float(k),4) for k in n],direct))
    out=[]
    for (p,q),samples in buckets.items():
        area=sum(v[0] for v in samples)
        # Keep the strongest exposed sample, or the largest internal joint if fully covered.
        largest=max(samples,key=lambda v:(v[-1],v[0]))
        direct=sum(s[0] for s in samples if s[-1])
        out.append(dict(pair=[p,q],samples=len(samples),area_mm2=round(area,4),freely_visible_mm2=round(direct,4),
                        position=largest[1],normal=largest[2]))
    return sorted(out,key=lambda z:-z['area_mm2'])
def regression():
    from shells import rawdata
    def plates(z):
        b=Builder()
        b.box('Poppy',0,0,0,.565,.364,.13)
        b.box('Brass',.142,.125,z,.09,.147,.13)
        return survey(rawdata(b.pack('Regression')))
    first=plates(0);second=plates(.0025)
    assert first and first[0]['area_mm2']>1000
    assert not second
    return dict(flush_caps_detected=len(first),raised_caps_detected=len(second))

def check(name,sources):
    rows=survey(sources)
    strong=[r for r in rows if r['freely_visible_mm2']>0]
    if strong:print('EXPOSED',name,len(strong),strong[:2],flush=True)
    return dict(screened_pairs=len(rows),internal_pairs=sum(t['freely_visible_mm2']==0 for t in rows),
                exposed=strong,covered=[r for r in rows if not r['freely_visible_mm2']])
def presets():
    from shells import rawdata
    runs={}
    clean()
    for model in MODELS:
        for base in BASES:
            for beacon,guard in [(0,0),(0,1),(1,0),(1,1)]:
                s=replace(Spec.preset(model),base=base,bullbar=bool(guard),beacon=bool(beacon))
                b,_=compose(s)
                name='-'.join((model,base,str(beacon),str(guard)))
                meshes=anchored(b,name)
                row=check(name,rawdata(meshes))
                del row['covered']
                for m in meshes.values():bpy.data.meshes.remove(m)
                runs[name]=row
        print('Examined',model,len(runs),flush=True)
    return runs
def main():
    result=dict(controls=regression(),
        method='Nonadjacent surface triangles, nearly parallel, normals aligned, the same rounded orientation and plane bucket, no common vertex. Positive projected overlap at least 1 square mm per pair and depth deviation below 0.0024 mm. Probe from the intersection centroid for 18 metres along the outer normal. Buried joinery and opposite bearing planes are separate from this test. It cannot exclude every grazing-angle artifact.',
        variants=presets())
    if 'pilot' in sys.argv:
        (WORK/'test'/'vehicle-planes.json').write_text(json.dumps(result,indent=1))
        return
    for glb in [False,True]:
        key='GLB' if glb else 'Blend'
        samples={}
        for obj in opened('Modules',glb):
            name=obj['bw_code']
            samples[name]=check(name,surfaces(obj,local=True))
        result[key]=dict(sha256=sha(path_for('Modules',glb)),samples=samples)
    out=[t for mode in ['Blend','GLB'] for t in result[mode]['samples'].values()]+list(result['variants'].values())
    result['exposed']=sum(len(item['exposed']) for item in out)
    print('Co-facing areas',len(out),'tests.',result['exposed'],'unobstructed conflicts.')
    save_json('Co-facing.json',result)
    assert len(out)==208 and result['exposed']==0
if __name__=='__main__':main()
