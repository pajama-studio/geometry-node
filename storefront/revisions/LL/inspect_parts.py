"""Find detached details. Separate shells may be intentional. All distances are metres."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from catalogue import *
from mathutils.bvhtree import BVHTree
def groups_of(model):
    verts=[]
    faces=[]
    materials=[]
    for c in model.children:
        if c.type!='MESH':continue
        me=c.data
        offset=len(verts)
        verts.extend(v.co.copy() for v in me.vertices)
        for t in me.loop_triangles:
            faces.append(tuple(k+offset for k in t.vertices))
            materials.append(me.materials[t.material_index].name[5:])
    parents=list(range(len(verts)))
    def find(i):
        while parents[i]!=i:
            parents[i]=parents[parents[i]]
            i=parents[i]
        return i
    def join(a,c):
        u,v=find(a),find(c)
        parents[u]=v
    for a,d,c in faces:join(a,d);join(d,c)
    shells=len({find(v) for v in parents})
    tree=BVHTree.FromPolygons(verts,faces,all_triangles=True,epsilon=.00002)
    for i,j in tree.overlap(tree):
        if i<j:join(faces[i][0],faces[j][0])
    parts=defaultdict(set)
    mats=defaultdict(set)
    for i,f in enumerate(faces):
        k=find(f[0])
        parts[k].update(f)
        mats[k].add(materials[i])
    groups=sorted(parts,key=lambda i:-len(parts[i]))
    rows=[]
    for k in groups:
        co=np.array([list(verts[i]) for i in parts[k]])
        rows.append(dict(points=len(parts[k]),materials=sorted(mats[k]),centre=co.mean(0).round(5).tolist(),minimum=co.min(0).round(5).tolist(),maximum=co.max(0).round(5).tolist()))
    return {'groups':rows,'shells':shells}

if __name__=='__main__':
    args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
    clean()
    data={}
    for k,r in PARTS.items():
        if args and k not in args and r.set not in args:continue
        ob=create([rec(k)],lighting=False)[0]
        row=groups_of(ob)
        data[k]=row
        extras=row['groups'][1:]
        print(k,'networks',1+len(extras),' / ',row['shells'],'shells',flush=True)
        if extras:
            print([(t['materials'][:3],t['centre'],t['minimum'][2]) for t in extras[:7]],flush=True)
    (WORK/'networks.json').write_text(json.dumps(data,indent=2))
