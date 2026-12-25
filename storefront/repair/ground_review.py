"""Reopen installed layouts and cast rays from each of the four sole interiors to the real paving."""
from pathlib import Path
import os,sys,bpy,zipfile,json,hashlib
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from collections import defaultdict
W=Path(os.environ['WORKQC'])/'support'
W.mkdir(exist_ok=True,parents=True)
R=Path(os.environ['R'])/'Reports'
def graph(nodes):
    v=[];tris=[]
    for o in nodes:
        i=len(v);m=o.data
        v.extend(o.matrix_world@q.co for q in m.vertices)
        tris.extend(tuple(i+k for k in t.vertices)for t in m.loop_triangles)
    return BVHTree.FromPolygons(v,tris,all_triangles=True)
def analyze(ob,ground):
    verts=[ob.matrix_world@v.co for v in ob.data.vertices]
    z=min(v.z for v in verts)
    sites=[t.vertices[:] for t in ob.data.loop_triangles if max(verts[k].z-z for k in t.vertices)<.00001]
    groups={}
    for tri in sites:
        prev=set(tri)
        for a in list(tri):
            prev|=groups.get(a,set())
        for a in prev:groups[a]=prev
    soles=sorted(set(map(frozenset,groups.values())),key=lambda s:min(s))
    assert len(soles)==2,(ob.name,len(soles),z,len(sites))
    stats=[]
    for sole in soles:
        middle=sum((verts[k] for k in sole),Vector())/len(sole)
        points=[middle]
        for k in sorted(sole):
            for f in (.28,.64,.91):
                points.append(middle.lerp(verts[k],f))
        dz=[];miss=0
        for p in points:
            q,n,k,d=ground.ray_cast(p+Vector((0,0,.044)),(0,0,-1),.11)
            if q is None:miss+=1
            else:dz.append((p.z-q.z)*1000)
        assert len(dz)>.62*len(points),(ob.name,len(dz),len(points))
        stats.append(dict(probes=len(points),hits=len(dz),seam_or_recess=miss+sum(1 for x in dz if x>.12),min_mm=round(min(dz),6),on_paving=sum(1 for x in dz if abs(x)<.05),peak_recess_mm=round(max(dz),5)))
    return stats
def inspect(edition,file,sub,format):
    item=(sub+'.'+format)
    with zipfile.ZipFile(file)as z:
        name=next(n for n in z.namelist() if n.endswith('/'+item))
        blob=z.read(name)
    p=W/(edition+'-'+item)
    p.write_bytes(blob)
    if format=='blend':
        bpy.ops.wm.open_mainfile(filepath=str(p),load_ui=False,use_scripts=False)
    else:
        bpy.ops.wm.read_factory_settings(use_empty=True)
        assert 'FINISHED' in bpy.ops.import_scene.gltf(filepath=str(p),import_shading='NORMALS')
    bpy.context.view_layer.update()
    dg=bpy.context.evaluated_depsgraph_get()
    mesh=[o for o in bpy.context.scene.objects if o.type=='MESH']
    walk=[o.evaluated_get(dg)for o in mesh if any(q in o.name for q in ('Cut flags and kerb','Pavement-3x3','Kerb-corner-3x3','Yard-3x3')) or (o.parent and o.parent.get('part_code')in ('Pavement-3x3','Kerb-corner-3x3','Yard-3x3'))]
    assert walk,(edition,sub,format)
    ground=graph(walk)
    results={}
    for person in ('Jules','Nell'):
        actors=[o.evaluated_get(dg)for o in mesh if person in o.name or (o.parent and o.parent.get('part_code')==person)]
        assert len(actors)==1,(person,[o.name for o in actors])
        results[person]=analyze(actors[0],ground)
    p.unlink()
    return dict(file=name,sha256=hashlib.sha256(blob).hexdigest(),pavement_meshes=len(walk),shoes=results)
for arg in sys.argv[sys.argv.index('--')+1:]:
    label,loc=arg.split('=',1)
    data={}
    passing=True
    for sub in ['Block-A','Block-B']if label.endswith('QB')else ['Quayside']:
        for filetype in ['blend','glb']:
            item=inspect(label,Path(loc),sub,filetype)
            data[sub+'.'+filetype]=item
            shoes=[k for p in item['shoes'].values()for k in p]
            valid=all(x['on_paving']>=x['probes']*.56 and abs(x['min_mm'])<=.08 for x in shoes)
            if not valid:passing=False
            print('SUPPORT',label,sub,filetype,'seated',valid,[q['min_mm']for q in shoes],[q['on_paving']for q in shoes],flush=True)
    (R/(label+'-support.json')).write_text(json.dumps(dict(seated=passing,layouts=data),indent=2))
    if label.startswith('after'):assert passing,label
