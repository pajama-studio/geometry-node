"""Test Blender's actual local append operation against the separate 001 source."""
from pathlib import Path
import sys,os,hashlib
sys.path.insert(0,str(Path(__file__).resolve().parent))
from checks import *

old=Path(os.environ['Q_ORIGINAL'])/'Scenes'/'Block-A.blend'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
results={}
for name in BLOCKS:
    path=KIT/'Scenes'/(name+'.blend')
    orig=sha(old),sha(path)
    assert bpy.ops.wm.open_mainfile(filepath=str(old),load_ui=False,use_scripts=False)=={'FINISHED'}
    ctx.preferences.filepaths.save_version=0
    before=len(ctx.scene.objects)
    data_path=str(path)+'/Collection/'
    assert bpy.ops.wm.append(directory=data_path,filepath=data_path+EAST,filename=EAST,link=False,autoselect=False)=={'FINISHED'}
    ctx.view_layer.update()
    joined=[o for o in ctx.scene.objects if o.get('md_code')]
    plan=PLANS[name]()
    omit=west_ids(plan)
    ids=set(range(1,len(plan)+1))-set(omit)
    assert {o['md_id'] for o in joined}==ids
    assert len(joined)==len(ids)
    for o in joined:
        p=plan[o['md_id']-1]
        assert o['md_code']==p.code and not o.library
        delta=o.location-Vector((p.x+39,p.y,p.z))
        assert delta.length<.00002 and abs(o.rotation_euler.z-radians(p.yaw))<.00002
        assert all(not c.library and not c.data.library for c in o.children)
    assert not any(o.type=='CAMERA' for o in bpy.data.collections[EAST].objects)
    physical=Measured(joined)
    lo,hi=physical.extents()
    ground=Measured([o for o in joined if o['md_code'] in SURFACES])
    ground_bounds=ground.extents()
    assert np.allclose(ground_bounds,[[36.,-9.,-.345],[75.,36.,1.524 if name=='Canal-Market' else .005]],atol=.002),ground_bounds
    # Tree crowns may overhang the edge of the footway. Check the clearance too.
    highest=20.
    for k,groups in physical.parts.items():
        for v,t in groups:
            low=v[v[:,0]<35.9999]
            if len(low):
                assert joined[k]['md_code'] in (TREE,'Lombardy-poplar'),(name,joined[k]['md_code'],low.min(0),low.max(0))
                highest=min(highest,float(np.min(low[:,2])))
    assert highest>2.1,highest
    after=len(ctx.scene.objects)
    temp=WORK/('Merged-'+name+'.blend')
    assert bpy.ops.wm.save_as_mainfile(filepath=str(temp),compress=True)=={'FINISHED'}
    assert bpy.ops.wm.open_mainfile(filepath=str(temp),load_ui=False,use_scripts=False)=={'FINISHED'}
    assert not bpy.data.libraries
    assert len([o for o in ctx.scene.objects if o.get('part_code')])>169
    assert len([o for o in ctx.scene.objects if o.get('md_code')])==len(ids)
    assert len(ctx.scene.objects)==after
    assert orig==(sha(old),sha(path))
    results[name]=dict(append_collection=EAST,imported_roots=len(ids),omitted_west_roads=list(omit),
        imported_objects=after-before,extent_m=[lo,hi],ground_extent_m=ground_bounds,
        lowest_overhanging_tree_vertex_m=round(highest,4),blend_reopened=True,external_data_libraries=0,
        source_digests_unchanged=True)
    print('Append and reopen',name,results[name],flush=True)
    temp.unlink()
(CHECK/'East-append.json').write_text(json.dumps(results,indent=2))
