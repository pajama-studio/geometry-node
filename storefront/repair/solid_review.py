"""Independent non-adjacent triangle check. Compare native component topology before glTF welding."""
import bpy,bmesh,sys,json,os,hashlib,zipfile
from pathlib import Path
from collections import Counter
from mathutils.bvhtree import BVHTree
import numpy as np
R=Path(os.environ['R']); W=Path(os.environ['WORKQC'])/'bonus'
PRIOR=Path(os.environ['PRIOR'])
def native(me):
    bm=bmesh.new()
    bm.from_mesh(me)
    holes=sum(e.is_boundary for e in bm.edges)
    ngon=sum(not e.is_boundary and not e.is_manifold for e in bm.edges)
    flipped=sum(e.is_manifold and not e.is_contiguous for e in bm.edges)
    bm.free()
    points=[v.co for v in me.vertices]
    tris=[tuple(t.vertices) for t in me.loop_triangles]
    par=list(range(len(points)))
    def up(p):
        while par[p]!=p:
            par[p]=par[par[p]];p=par[p]
        return p
    def merge(p,q):
        a=up(p);b=up(q)
        if a!=b:par[b]=a
    for a,b,c in tris:merge(a,b);merge(a,c)
    groups=[up(t[0]) for t in tris]
    tree=BVHTree.FromPolygons(points,tris,all_triangles=True)
    hits=Counter()
    tags={}
    for i,j in tree.overlap(tree):
        if i>=j or groups[i]!=groups[j] or not set(tris[i]).isdisjoint(tris[j]):continue
        k=me.materials[me.loop_triangles[i].material_index].name
        hits[k]+=1
        if len(tags)<20 and groups[i] not in tags:tags[groups[i]]=[k,list(points[tris[i][0]]),list(points[tris[j][0]])]
    area=sum(t.area<1e-14 for t in me.loop_triangles)
    return dict(shells=len(set(groups)),triangles=len(tris),flat=area,boundary=holes,nonmanifold=ngon,winding=flipped,folds=dict(hits),examples=tags)
def signature(me):
    m=hashlib.sha256()
    for arr,k,d,t in [(me.vertices,'co',3,'<f4'), (me.loops,'vertex_index',1,'<i4'),(me.polygons,'material_index',1,'<i4')]:
        buf=np.empty(d*len(arr),dtype=t);arr.foreach_get(k,buf)
        m.update(buf.tobytes())
    return m.hexdigest()
def source(path):
    file,sep,subpath=path.partition('::')
    if not sep:return Path(file)
    with zipfile.ZipFile(file) as z:
        tmp=W/(Path(file).stem+'-'+Path(subpath).name)
        tmp.write_bytes(z.read(subpath))
    return tmp
def inspect(key,path):
    p=source(path)
    bpy.ops.wm.open_mainfile(filepath=str(p),load_ui=False,use_scripts=False)
    scene=bpy.context.scene
    res={};ids={};geo=[]
    for o in sorted(scene.objects,key=lambda o:o.name):
        if o.type!='MESH':continue
        me=o.data
        if me not in ids:
            ids[me]=signature(me)
            if 'QH' not in key:
                info=res[me.name]=native(me)
                info['sha']=ids[me]
                if info['folds'] or info['flat'] or info['nonmanifold'] or info['winding']:
                    print('WATCH',key,me.name,info['flat'],info['winding'],info['nonmanifold'],info['folds'],flush=True)
        geo.append((o.name,ids[me],[[round(float(v),7)for v in x]for x in o.matrix_world]))
    totals={k:sum(a[k] for a in res.values()) for k in ['shells','triangles','boundary','flat','nonmanifold','winding']}
    totals['folds']=sum(sum(x['folds'].values())for x in res.values())
    totals['meshes']=len(ids)
    if 'QH' in key:totals['triangles']=sum(len(me.loop_triangles) for me in ids)
    roots=[o.get('part_code')for o in scene.objects if o.get('part_code')]
    report=dict(key=key,filename=Path(path).name,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),totals=totals,geometry_sha256=hashlib.sha256(json.dumps(geo).encode()).hexdigest(),links=len(bpy.data.libraries),materials=len(bpy.data.materials),opened=True,roots=dict(Counter(roots)),cameras=[o.name for o in scene.objects if o.type=='CAMERA'],mesh=res)
    if 'QH' in key:report['totals']={'meshes':len(ids),'triangles':totals['triangles']}
    (R/'Reports'/(key+'-solid.json')).write_text(json.dumps(report,indent=1))
    print('REVIEW',key,report['totals'],flush=True)
    return report
if __name__=='__main__':
    for arg in sys.argv[sys.argv.index('--')+1:]:
        key,v=arg.split('=',1)
        inspect(key,v)

