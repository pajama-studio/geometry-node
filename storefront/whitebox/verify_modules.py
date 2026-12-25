"""Compare geometry and material coverage, including the reopened catalogue."""
from common import *
from collections import defaultdict, Counter
from mathutils.kdtree import KDTree
from mathutils.bvhtree import BVHTree
from itertools import combinations
from layouts import plans
def geo(obj):
    obj.data.calc_loop_triangles()
    pts=[tuple(obj.matrix_world@v.co) for v in obj.data.vertices]
    mats=Counter()
    for t in obj.data.loop_triangles:
        mat=obj.material_slots[t.material_index].material
        mats[mat.name.split('.')[0]]+=t.area
    return pts,dict(mats)
def read(path):
    reset()
    if path.suffix=='.glb':bpy.ops.import_scene.gltf(filepath=str(path))
    elif path.suffix=='.fbx':bpy.ops.import_scene.fbx(filepath=str(path))
    else:
        bpy.ops.wm.open_mainfile(filepath=str(path),use_scripts=False)
        sc=bpy.context.scene
        assert sc.camera and sc.world and not bpy.data.libraries and not bpy.data.texts
    bpy.context.view_layer.update()
    return {o.name:geo(o) for o in bpy.context.scene.objects if o.type=='MESH'}
def check(rest,target,title):
    assert set(rest)==set(target),(title,set(rest)-set(target),set(target)-set(rest))
    worst=0;mat_error=0
    for name,(pts,mats) in rest.items():
        vs,vm=target[name]
        if mats.keys()!=vm.keys():raise AssertionError((title,name,mats,vm))
        for m in mats:
            mat_error=max(mat_error,abs(mats[m]-vm[m]))
        for a,b in [(pts,vs),(vs,pts)]:
            kd=KDTree(len(a))
            for j,x in enumerate(a):kd.insert(x,j)
            kd.balance()
            worst=max(worst,max(kd.find(x)[2] for x in b))
    assert worst<.00004 and mat_error<.0002,(title,worst,mat_error)
    return dict(meshes=len(rest),max_error_m=worst,material_area_error_m2=mat_error)
def solids(ob):
    me=ob.data
    polys=me.polygons
    tris=[tuple(t.vertices) for t in me.loop_triangles]
    co=[v.co for v in me.vertices]
    table=defaultdict(list)
    for f in me.polygons:
        for a,b in f.edge_keys:table[(a,b)].append(f.index)
    solid_faces=set()
    for f in me.polygons:
        closed=[len(table[e]) for e in f.edge_keys]
        assert len(set(closed))==1 and closed[0] in (1,2),(ob.name,f.index,closed)
        if closed[0]==2:solid_faces.add(f.index)
        else:assert f.normal.dot(V((0,-1,1)))>.38,(ob.name,f.index,f.normal)
    st=[tuple(t.vertices) for t in me.loop_triangles if t.polygon_index in solid_faces]
    if not st:return dict(solids=0)
    assert min(t.area for t in me.loop_triangles)>1e-10,ob.name
    # Separate islands before testing. Rail uprights intentionally join their bars.
    parents=list(range(len(co)))
    def root(k):
        while parents[k]!=k:
            parents[k]=parents[parents[k]];k=parents[k]
        return k
    for a,b,c in st:
        parents[root(b)]=root(a);parents[root(c)]=root(a)
    groups=defaultdict(list)
    for t in st:groups[root(t[0])].append(t)
    minvol=9999
    for sub in groups.values():
        volume=sum(co[i].dot(co[j].cross(co[k]))/6 for i,j,k in sub)
        assert volume>1e-7,(ob.name,'winding',volume)
        minvol=min(minvol,volume)
        tree=BVHTree.FromPolygons(co,sub,all_triangles=True)
        for i,j in tree.overlap(tree):
            if i>=j or set(sub[i])&set(sub[j]):continue
            # Reject numerical BVH hits with disjoint triangle bounds.
            if any(min(co[k][axis] for k in sub[j])>max(co[k][axis] for k in sub[i])+1e-6 or min(co[k][axis] for k in sub[i])>max(co[k][axis] for k in sub[j])+1e-6 for axis in range(3)):continue
            raise AssertionError((ob.name,'crossed',sub[i],sub[j]))
    return dict(solids=len(groups),min_volume=minvol,paint_faces=len(polys)-len(solid_faces))
def check_sites(data):
    summary={}
    for row in plans():
        for mode in ('A','B'):
            boxes=[];sheets=[];detached=[];over=[]
            for j,part in enumerate(row['parts']):
                if part['mode'] not in ('',mode):continue
                key=part['id'];item=data[key]
                x,y,z=part['x'],part['y'],part['z']
                rot=Mat.Rotation(radians(part['turn']),3,'Z')
                if not item['collision']:
                    sheets.append((j,key,x,y,z))
                for prim in item['collision']:
                    if 'box' in prim:
                        a,b,c,u,v,w=prim['box']
                        pts=[(a+dx*u/2,b+dy*v/2,c+dz*w/2) for dx in (-1,1) for dy in (-1,1) for dz in (-1,1)]
                    else:pts=prim['hull']
                    pts=[V((x,y,z))+rot@V(pt) for pt in pts]
                    lo=[min(pt[k] for pt in pts) for k in range(3)]
                    hi=[max(pt[k] for pt in pts) for k in range(3)]
                    boxes.append((j,key,lo,hi))
            for ((j,key,a,b),(m,other,c,d)) in combinations(boxes,2):
                depth=[min(b[i],d[i])-max(a[i],c[i]) for i in range(3)]
                if j!=m and min(depth)>.00005:over.append((j,key,m,other,depth))
            for j,key,x,y,z in sheets:
                if not any(a[0]-.005<=x<=b[0]+.005 and a[1]-.005<=y<=b[1]+.005 and abs(b[2]-z)<.005 for _,other,a,b in boxes):detached.append([j,key])
            for j,key,a,b in boxes:
                if a[2]>.001 and not any(abs(d[2]-a[2])<.001 and all(min(b[i],d[i])-max(a[i],c[i])>.0001 for i in (0,1)) for m,other,c,d in boxes):
                    detached.append([j,key])
            summary[row['key']+'-'+mode]=dict(physical_shapes=len(boxes),painted_parts=len(sheets),overlaps=over,unsupported=detached)
            if over or detached:print('Review',row['key'],mode,over,detached,flush=True)
    return summary
def run():
    parts=json.loads((K/'Data'/'Modules.json').read_text())
    data={e['key']:e for e in parts}
    report=dict(placements=check_sites(data),parts={},scenes={})
    all_geo=read(B/'Parts.blend')
    assert set(all_geo)==set(data)
    local={}
    for ob in bpy.context.scene.objects:
        if ob.type!='MESH':continue
        key=ob.name
        assert ob.asset_data,key
        stats=solids(ob)
        pts=[tuple(v.co) for v in ob.data.vertices]
        local[key]={key:(pts,all_geo[key][1])}
        lo=[min(p[i] for p in pts) for i in range(3)];hi=[max(p[i] for p in pts) for i in range(3)]
        info=data[key]
        if info['collision']:
            for i in (0,1):
                assert abs((hi[i]-lo[i])-info['size'][i])<.009,(key,i,hi[i]-lo[i],info['size'][i])
            lower=-info['size'][2] if info['origin']=='top' else 0
            assert abs(lo[2]-lower)<.005 and abs(hi[2]-lo[2]-info['size'][2])<.01,(key,lo,hi)
        report['parts'][key]=stats
    print('Checked topology and pivots',len(all_geo),flush=True)
    for kind in ('GLB','FBX'):
        value=read(K/kind/('Parts.'+kind.lower()))
        report['scenes']['Parts-'+kind]=check(all_geo,value,'Catalogue-'+kind)
    for fmt,folder in [('GLB',G/'Assets'/'Parts'),('FBX',K/'FBX'/'Parts')]:
        for key in local:
            alt=read(folder/(key+'.'+fmt.lower()))
            report['parts'][key][fmt]=check(local[key],alt,key+' '+fmt)
    for fn in sorted((B/'Courses').glob('*.blend')):
        plan=read(fn)
        for kind in ('GLB','FBX'):
            alt=read(K/kind/'Courses'/(fn.stem+'.'+kind.lower()))
            report['scenes'][fn.stem+'-'+kind]=check(plan,alt,fn.stem+'-'+kind)
    dump(R/'Modules.json',report)
    assert all(not e['overlaps'] and not e['unsupported'] for e in report['placements'].values())
    print('Passed',len(data),len(report['scenes']),flush=True)
if __name__=='__main__':run()

