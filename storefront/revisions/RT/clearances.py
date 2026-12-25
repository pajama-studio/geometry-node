"""Detect isolated decorations. Report closest skin-to-skin distance, in millimetres."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from editions import *
def networks(root):
    points=[];faces=[];tags=[];layers=[]
    for child in root.children:
        mesh=child.data
        index=len(points)
        points.extend(tuple(child.matrix_world@v.co) for v in mesh.vertices)
        faces.extend([[v+index for v in t.vertices] for t in mesh.loop_triangles])
        tags.extend(mesh.materials[t.material_index].name[5:] for t in mesh.loop_triangles)
        layers.extend([child.get('rt_layer')]*len(mesh.loop_triangles))
    links=list(range(len(points)))
    def find(a):
        while links[a]!=a:
            links[a]=links[links[a]]
            a=links[a]
        return a
    for a,b,c in faces:
        f=find(a)
        links[find(b)]=f
        links[find(c)]=f
    tree=BVHTree.FromPolygons(points,faces,all_triangles=True)
    for i,j in tree.overlap(tree):
        if i<j:
            a=find(faces[i][0]);b=find(faces[j][0]);links[a]=b
    groups=defaultdict(list)
    for i,t in enumerate(faces):
        groups[find(t[0])].append(i)
    groups=sorted(groups.values(),key=len,reverse=True)
    if len(groups)<2:return []
    xyz=np.array(points)
    used=[sorted(set(p for i in ids for p in faces[i])) for ids in groups]
    lower=np.array([xyz[a].min(0) for a in used])
    upper=np.array([xyz[a].max(0) for a in used])
    bvh={}
    for j,ids in enumerate(groups):
        bvh[j]=BVHTree.FromPolygons(points,[faces[i] for i in ids],all_triangles=True)
    result=[]
    for j in range(1,len(groups)):
        lo=lower[j];hi=upper[j]
        best=999.;target=-1
        v=xyz[used[j]]
        distances=np.linalg.norm(np.maximum(0,np.maximum(lower-hi,lo-upper)),axis=1)
        for k in distances.argsort():
            if k==j:continue
            if distances[k]>best:break
            test=min(bvh[k].find_nearest(pt)[3] for pt in v)
            if test<best:best,target=float(test),int(k)
            if best<.00001:break
        fam=Counter(tags[q] for q in groups[j]).most_common(1)[0][0]
        result.append(dict(layer=layers[groups[j][0]],mat=fam,tris=len(groups[j]),distance_mm=round(best*1000,3),
            center=((hi+lo)*.5).round(4).tolist(),size=(hi-lo).round(4).tolist(),near=target))
    return result
if __name__=='__main__':
    clean()
    selected=sys.argv[sys.argv.index('--')+1:]
    existing=json.loads((WORK/'geometry-check.json').read_text())
    todo=[rec(k) for k in PARTS if (not selected and existing[k]['connected_groups']>1) or k in selected]
    rows=create(todo,lighting=False)
    report={}
    for root in rows:
        code=root.get('rt_code')
        data=networks(root)
        report[code]=data
        issues=[(i['mat'],i['distance_mm']) for i in data if i['distance_mm']>3]
        if issues:print(code,len(issues),issues[:4],flush=True)
    (WORK/('clearances'+('-only' if selected else '')+'.json')).write_text(json.dumps(report,indent=2))

