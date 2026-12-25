"""Independent audit of delivered GLBs. Geometry evaluated after glTF split normals are rejoined by position."""
from pathlib import Path
import sys,os,json,math
from collections import Counter,defaultdict
sys.path.insert(0,str(Path(os.environ['D'])/'room-to-talk'))
from studio import *
from mathutils.bvhtree import BVHTree
import numpy as np
W=Path(os.environ['WORKQC']);R=Path(os.environ['R'])
def treecount(nodes):
    vertices=[];faces=[];labels=[];mats=[];roots=[]
    for o in nodes:
        if o.type!='MESH':continue
        m=o.data
        off=len(vertices)
        vertices.extend([o.matrix_world@v.co for v in m.vertices])
        lay=o.name.split(' | ')[-1].split(' / ')[-1]
        for t in m.loop_triangles:
            faces.append(tuple(off+i for i in t.vertices))
            labels.append(lay)
            mats.append(m.materials[t.material_index].name.split('/')[-1].strip())
    mapping={};V=[];index=[]
    for p in vertices:
        k=tuple(p)
        q=mapping.setdefault(k,len(mapping))
        if q==len(V):V.append(p)
        index.append(q)
    F=[tuple(index[i] for i in t) for t in faces]
    par=list(range(len(V)))
    def root(i):
        while par[i]!=i:
            par[i]=par[par[i]]
            i=par[i]
        return i
    def merge(i,j):
        a,b=root(i),root(j)
        if a!=b:par[b]=a
    for a,b,c in F:
        merge(a,b);merge(a,c)
    island=[root(q[0]) for q in F]
    pts=defaultdict(set)
    for i,r in enumerate(island):pts[r].update(F[i])
    names={r:(labels[i],mats[i]) for i,r in enumerate(island)}
    grid=BVHTree.FromPolygons(V,F,all_triangles=True)
    xing=Counter();records=defaultdict(list);joins=Counter()
    for a,b in grid.overlap(grid):
        if a>=b or not set(F[a]).isdisjoint(F[b]):continue
        r,s=island[a],island[b]
        if r!=s:
            merge(r,s)
            if labels[a]==labels[b] and mats[a]==mats[b]:
                joins[' '.join(names[r])]+=1
            continue
        label=' '.join(names[r])
        xing[label]+=1;records[label].extend([tuple(V[i]) for i in F[a]+F[b]])
    def box(ps):
        arr=np.array(ps);return [a.round(5).tolist() for a in (np.min(arr,0),np.max(arr,0))]
    behind=defaultdict(list)
    for r in pts:behind[root(r)].append(r)
    groups=sorted(behind.values(),key=lambda zz:-sum(len(pts[r]) for r in zz))
    def isolate(g):
        info=dict(shells=len(g),names=list(dict.fromkeys(' '.join(names[k]) for k in g))[:6],bounds=box([tuple(V[i]) for k in g for i in pts[k]]))
        if len(groups)>1 and os.getenv('NEAR')=='1':
            sample={v for k in g for v in pts[k]}
            ds=[]
            limit=.15
            for v in sorted(sample)[::max(1,len(sample)//96)]:
                p=V[v]
                for at,normal,idx,dist in grid.find_nearest_range(p,min(limit,.045)):
                    k=island[idx]
                    if root(k)==root(g[0]):continue
                    label=' '.join(names[k])
                    ds.append((dist,label,tuple(p),tuple(at)))
                    limit=min(limit,dist)
            if ds:
                d,l,a,b=min(ds)
                info.update(nearest=l,distance_mm=round(d*1000,3),p=list(a),q=list(b))
        return info
    islands=[isolate(g) for g in groups]
    return dict(triangles=len(F),welded=len(V),shells=len(pts),crossings=dict(xing),regions={k:box(v) for k,v in records.items()},same_material_joins=dict(joins),contact_groups=len(groups),isolates=islands[1:])
def read(path):
    clean()
    bpy.ops.import_scene.gltf(filepath=str(path),import_shading='NORMALS')
    ctx.view_layer.update()
    return list(ctx.scene.objects)
def portraits(path,out,extra=False):
    clean()
    views=[(23.,.65),(-138.,-.65)] if not extra else [(79.,.65),(-33.,-.65)]
    moments=[]
    for bearing,pos in views:
        before=set(ctx.scene.objects)
        bpy.ops.import_scene.gltf(filepath=str(path),import_shading='NORMALS')
        now=[o for o in ctx.scene.objects if o not in before and not o.parent]
        for o in now:
            o.matrix_world=Matrix.Translation((-pos,0,0))@Matrix.Rotation(-radians(bearing),4,'Z')@o.matrix_world
        ctx.view_layer.update()
        coords=[o.matrix_world@v.co for o in ctx.scene.objects if o not in before and o.type=='MESH' for v in o.data.vertices]
        moments.append((now,min(v.x for v in coords),max(v.x for v in coords),coords))
    gap=.1
    length=sum(hi-lo for _,lo,hi,_ in moments)+gap
    u=-length*.5
    proj=[]
    for roots,lo,hi,coords in moments:
        for o in roots:o.matrix_world=Matrix.Translation((u-lo,0,0))@o.matrix_world
        u+=hi-lo+gap
        proj.extend((v.z*7+v.y*1.49)/math.hypot(7,1.49) for v in coords)
    ctx.view_layer.update()
    focus=(max(proj)+min(proj))*.5*math.hypot(7,1.49)/7
    span=max(length,(max(proj)-min(proj))*1250/970)*1.105
    studio((0,0,focus),(0,-7,1.49),span,-.0004,'Parchment',1250,970,5.14)
    render(path.stem+('-side' if extra else ''),7,out)
def knees(path,out):
    read(path)
    for name,bearing,elev,x,y,z,span in [
            ('Knee',74,17.7,.08,-.474,.482,.56),
            ('Front',15,17,.031,-.411,.436,.782),
            ('Rear',119,13,.07,-.349,.429,.721),
            ('Sleeve',109,23,.271,-.081,.815,.509)]:
        delta=Vector((sin(radians(bearing)),-cos(radians(bearing)),math.tan(radians(elev)))).normalized()*8
        if name=='Knee':studio((x,y,z),delta,span,-.0005,'Parchment',1040,872,6.57)
        else:camera((x,y,z),delta,span,1040,872)
        render(name,18,out)
def main():
    ed=sys.argv[sys.argv.index('--')+1]
    keys=sys.argv[sys.argv.index('--')+2:] or ['RT','LL','MX','MD','QB','Q1']
    for k in keys:
        dr=W/ed/'actors'/k
        out=W/ed/'portraits'/k
        out.mkdir(parents=True,exist_ok=True)
        files=sorted(dr.glob('*.glb'))
        if os.getenv('ONLY'):files=[f for f in files if f.stem in os.environ['ONLY'].split(',')]
        assert files,k
        if os.environ.get('CHECK','1')=='1':
            res={}
            for f in files:
                nodes=read(f)
                d=treecount(nodes)
                res[f.stem]=d
                print(ed,k,f.stem,d['crossings'],d['contact_groups'],flush=True)
            (R/'Reports'/f'{ed}-{k}-people.json').write_text(json.dumps(res,indent=2))
        if os.getenv('PHOTO','1')=='1':
            if k=='RT' and (dr/'Ben-Reflecting.glb').exists():knees(dr/'Ben-Reflecting.glb',out)
            if os.environ.get('DETAIL')=='1':continue
            for f in files:
                stamp=out/(f.stem+'.sha256')
                key=__import__('hashlib').sha256(f.read_bytes()+Path(__file__).read_bytes()).hexdigest()
                if not (out/(f.stem+'.png')).exists() or os.environ.get('ONLY') or not stamp.is_file() or stamp.read_text()!=key:
                    portraits(f,out)
                    stamp.write_text(key)
                if 'SIDE' in os.environ:portraits(f,out,True)
if __name__=='__main__':main()
