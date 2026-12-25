"""Exercise the packaged stand add-on in factory settings, with no external dependencies."""
from pathlib import Path
import bpy,sys,json,os,importlib.util
sys.dont_write_bytecode=True
from mathutils import Vector
from mathutils.bvhtree import BVHTree
base=Path(os.environ['MD_OUT']).resolve()
p=base/'Market-Day'/'Add-on'/'market_day.py'
if not p.is_file():
    p=Path(__file__).with_name('market_day.py')
spec=importlib.util.spec_from_file_location('market_day_checked',p)
mod=importlib.util.module_from_spec(spec)
sys.modules[spec.name]=mod
spec.loader.exec_module(mod)
bpy.ops.wm.read_factory_settings(use_empty=True)
mod.register()
ctx=bpy.context
result=[]
def one(key,manual=None):
    ctx.scene.cursor.location=(2.1+.517*len(result),3.71,-.041)
    args={'kind':key}
    expected=mod.standard(key)
    if manual:
        args.update(manual)
        expected.update(manual)
    n=len(ctx.scene.objects)
    ret=bpy.ops.mesh.market_day_stand(**args)
    assert ret=={'FINISHED'},(key,ret)
    ob=ctx.active_object
    ctx.view_layer.update()
    assert ob.get('md_generated') and ob.type=='EMPTY' and ob.select_get()
    assert (ob.location-ctx.scene.cursor.location).length<1e-5
    for k,v in expected.items():
        value=ob['stand_'+k]
        assert value==v or isinstance(v,(int,float)) and abs(value-v)<.00001,(key,k,value,v)
    kids=list(ob.children)
    assert len(ctx.scene.objects)==n+1+len(kids)
    assert all(c.type=='MESH' and c.data.materials and len(c.data.polygons) for c in kids)
    names={c['md_layer'] for c in kids}
    assert ('Balance' in names)==bool(expected['weigh'])
    if not expected['stocked']:assert not {'Produce','Price cards'} & names
    lo=Vector((1e4,1e4,1e4))
    hi=-lo
    trees={}
    face_mats={}
    for c in kids:
        coords=[v.co[:] for v in c.data.vertices]
        m=c.data
        for i,coord in enumerate(zip(*coords)):
            lo[i]=min(lo[i],min(coord))
            hi[i]=max(hi[i],max(coord))
        face_mats[c['md_layer']]=[m.materials[t.material_index].name[5:] for t in m.loop_triangles]
        trees[c['md_layer']]=BVHTree.FromPolygons(coords,[t.vertices[:] for t in m.loop_triangles],all_triangles=True)
    conflicts=[]
    # Intentional joints to the tabletop or canvas frame are excluded.
    for a,d in [('Containers','Balance'),('Produce','Balance'),('Price cards','Balance'),
                ('Awning','Produce'),('Awning','Balance'),('Awning','Containers'),
                ('Containers','Price cards'),('Containers','Produce')]:
        if a in trees and d in trees:
            hits=trees[a].overlap(trees[d])
            if hits:
                from collections import Counter
                combinations=Counter(face_mats[a][u]+'/'+face_mats[d][v] for u,v in hits)
                # The display insert sits flush on the crate floor. Flower stems root in soil.
                if a=='Containers' and d=='Produce':
                    for pair in ['Grain/Oak','Soil/Chive','Pewter/Chive','Clay/Chive']:
                        combinations.pop(pair,None)
                if combinations:
                    conflicts.append([a,d,sum(combinations.values()),dict(combinations)])
    assert abs(hi.x-lo.x-expected['width'])<.0001 and abs(lo.z)<.00001
    assert hi.z<2.6 and lo.y>=-.97 and hi.y<.56
    t=sum(len(c.data.loop_triangles) for c in kids)
    result.append(dict(expected,mesh_layers=sorted(names),triangles=t,size=[round(v,5) for v in hi-lo],
                       collisions=conflicts))
    print('Test',len(result),key,t,conflicts,flush=True)
    for c in kids:
        m=c.data
        bpy.data.objects.remove(c,do_unlink=True)
        bpy.data.meshes.remove(m)
    bpy.data.objects.remove(ob,do_unlink=True)

for k in mod.PRESETS:
    one(k)
    for w,n in ((1.8,2),(1.8,4),(2.88,4),(2.88,2)):
        for val in (0.,1.):
            one(k,dict(width=w,count=n,stocked=val,reach=1-val,stripe='Petrol' if val else 'Berry',weigh=True))
    one(k,dict(width=2.46,count=3,stocked=.53,reach=.42,weigh=False))
mod.unregister()
assert not hasattr(bpy.types,'MARKETDAY_PT_shelf')
mod.register()
mod.unregister()
report={'blender':bpy.app.version_string,'source':p.name,'version':mod.bl_info['version'],
        'cases':len(result),'tests':result,'register_unregister_cycles':2}
out=base/'Verification'/'Stand-tests.json'
out.parent.mkdir(exist_ok=True,parents=True)
out.write_text(json.dumps(report,indent=2))
assert not any(r['collisions'] for r in result)
print('Passed',len(result),'cases')
