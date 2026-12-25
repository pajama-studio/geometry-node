"""Replay the guide's native hierarchy duplicate and vehicle placement exercise."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from contacts import *
def linked_copy(items,delta):
    bpy.ops.object.select_all(action='DESELECT')
    for r in items:
        r.select_set(True)
        for c in r.children_recursive:c.select_set(True)
    ctx.view_layer.objects.active=items[-1]
    assert bpy.ops.object.duplicate(linked=True)=={'FINISHED'}
    new=sorted([o for o in ctx.selected_objects if not o.parent],key=lambda o:o.location.x)
    assert len(new)==len(items)
    for o,r in zip(new,items):
        assert o!=r and o['bw_code']==r['bw_code'] and len(o.children)>0
        assert {c.data for c in o.children}=={c.data for c in r.children}
        o.location+=Vector(delta)
    ctx.view_layer.update()
    return new
def lesson():
    clean()
    codes=['Apron-3x3','Lake-Bay','South-Sound','Slip-trolley','Skiff']
    with bpy.data.libraries.load(str(path_for('Modules')),link=False,assets_only=True) as (src,dst):
        dst.collections=['BW | '+k for k in codes]
    for g in dst.collections:ctx.scene.collection.children.link(g)
    ctx.view_layer.update()
    index={o['bw_code']:o for o in ctx.scene.objects if 'bw_code' in o}
    assert sorted(index)==sorted(codes)
    assert all(not q.parent and q.location.length<1.e-5 for q in index.values())
    tile=index[codes[0]]
    strip=[tile]+linked_copy([tile],(3,0,0))
    for k in [1,2,3]:strip+=linked_copy(strip[-2:],(0,3,0))
    assert len(strip)==8
    rows=[rec(codes[0],x,y) for y in [0,3,6,9] for x in [0,3]]
    other=[rec(BAY,0,3),rec('South-Sound',3,6,-90,.06)]+trolley(2.8,1.5,0)
    for p,r in zip(rows,strip):assert (r.location-Vector((p.x,p.y,p.z))).length<1.e-5
    for p in other:
        r=index[p.code]
        r.location=(p.x,p.y,p.z)
        r.rotation_euler.z=radians(p.yaw)
    ctx.view_layer.update()
    group=strip+[index[p.code] for p in other]
    m=Measured(group)
    hits=overlap(m,rows+other)
    supports=support(m,rows+other)
    assert not supports['issues']
    assert np.allclose(np.asarray(m.extents())[:,:2],[[0,0],[6,12]],atol=1e-5)
    before=next(c.data for c in strip[0].children)
    unique={o.data for r in strip for o in r.children}
    assert len(unique)==1 and before.users>=8
    target=strip[-1].children[0]
    target.data=target.data.copy()
    assert before!=target.data and all(t.children[0].data==before for t in strip[:-1])
    ctx.preferences.filepaths.save_version=0
    fname=WORK/'test'/'Build-a-yard.blend'
    assert bpy.ops.wm.save_as_mainfile(filepath=str(fname),compress=True,relative_remap=False)=={'FINISHED'}
    assert bpy.ops.wm.open_mainfile(filepath=str(fname),load_ui=False,use_scripts=False)=={'FINISHED'}
    assert not bpy.data.libraries
    assert len([o for o in ctx.scene.objects if 'bw_code' in o])==12
    return dict(components=codes,copy_operations=4,tile_instances=8,shared_tile_meshes=1,single_user_copy_verified=True,
          placed_meshes=m.objcount,triangles=m.count,origin_and_bounds=m.extents(),mesh_interfaces=hits,grounding=supports,
          appended_sha256=sha(path_for('Modules')),exercise_reopens=True,external_libraries=0)
def grouping():
    rr=native('Last-Turn')
    before={o.name:o.matrix_world.copy() for r in rr for o in [r,*r.children]}
    bpy.ops.object.select_all(action='DESELECT')
    bpy.ops.object.empty_add(type='PLAIN_AXES',location=(0,0,0))
    group=ctx.active_object
    for r in rr[1:]:r.select_set(True)
    ctx.view_layer.objects.active=group
    assert bpy.ops.object.parent_set(type='OBJECT',keep_transform=True)=={'FINISHED'}
    ctx.view_layer.update()
    assert len(group.children)==5 and rr[0].parent is None
    group.location=(9,6,0)
    group.rotation_euler.z=radians(83)
    ctx.view_layer.update()
    worst=0.
    for r in rr:
        for o in [r,*r.children]:
            predicted=group.matrix_world@before[o.name] if r!=rr[0] else before[o.name]
            worst=max(worst,float(np.abs(np.array(o.matrix_world)-np.array(predicted)).max()))
    assert worst<2.e-5
    return dict(components=[r['bw_code'] for r in group.children],pad_unmoved=True,worst_matrix_error=worst,
            after_rotation=interaction(rr,False))
if __name__=='__main__':
    save_json('Native-lesson.json',dict(yard=lesson(),move_crew=grouping()))
    print('Replayed 6 × 12 m assembly, linked repeats, single-user edit and 83 degree group rotation.')
