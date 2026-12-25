"""Refit saved native vehicles with the distributed add-on and reopen the results. Originals are read only."""
import os,sys,hashlib,json
from pathlib import Path
root=Path(os.environ.get('BW_TEST_KIT',os.environ['K']))
sys.path.insert(0,str(root/'Add-on'))
import bpy
import bellwater as bw
from mathutils.bvhtree import BVHTree
assert Path(bw.__file__).resolve()==root/'Add-on'/'bellwater.py'
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
def vehicle(o):
    return o.type=='EMPTY' and 'bw_spec' in o
def digest(o):
    return sorted((c.name,len(c.data.vertices),len(c.data.polygons)) for c in o.children if c.type=='MESH')
def identity(scene):
    return {o.name:digest(o) for o in scene.objects if o.type=='EMPTY'}
def check_park(o,house):
    # Determine whether any triangle of a rebuilt vehicle crosses the actual walls or contents.
    # Floor faces are tested separately in fit_tests because they should touch the tyres.
    def accel(parent,skip):
        pts=[]
        tris=[]
        for c in parent.children:
            if c.type!='MESH' or c.get('bw_layer') in skip:continue
            n=len(pts)
            M=c.matrix_world
            pts.extend([M@v.co for v in c.data.vertices])
            tris.extend([tuple(n+i for i in t.vertices) for t in c.data.loop_triangles])
        return BVHTree.FromPolygons(pts,tris,all_triangles=True)
    fixed=accel(house,{'Floor and foundation'})
    moved=accel(o,set())
    assert not moved.overlap(fixed),(o.name,house.name)
def survey(key):
    orig=root/'Scenes'/(key+'.blend')
    before=sha(orig)
    assert bpy.ops.wm.open_mainfile(filepath=str(orig),load_ui=False,use_scripts=False)=={'FINISHED'}
    ctx=bpy.context
    scene=ctx.scene
    start=identity(scene)
    occupants=[o for o in scene.objects if vehicle(o)]
    assert occupants
    results=[]
    for j,o in enumerate(occupants):
        label=o.name
        matrix=o.matrix_world.copy()
        original=bw.Spec.decode(o['bw_spec'])
        control=ctx.window_manager.bellwater
        assert bw.can_edit(o)
        ctx.view_layer.objects.active=next(c for c in o.children if ' wheel ' in c['bw_layer'])
        assert bpy.ops.bellwater.load()=={'FINISHED'} and bw.settings(control)==original
        if key=='First-Out' and o.get('bw_code')=='South-Sound':
            control.model='WATCH'
        else:control.model=next(k for k in bw.MODELS if k!=original.model)
        control.base='LONG'
        control.number=99-j
        control.bullbar=True;control.beacon=True
        expect=bw.settings(control)
        assert bpy.ops.bellwater.refit()=={'FINISHED'}
        ctx.view_layer.update()
        assert o.matrix_world==matrix and bw.Spec.decode(o['bw_spec'])==expect
        assert 'bw_id' not in o and 'bw_code' not in o
        # Verify the unedited assembly and its opposite street instance continue to exist.
        now=identity(scene)
        del start[label]
        assert all(now[k]==v for k,v in start.items())
        start=now
        checked=None
        if .059<o.location.z<.061 and key!='Modules':
            where=[]
            for b in scene.objects:
                k=b.get('bw_code')
                if k not in ('Engine-Hall','Lake-Bay'):continue
                p=b.matrix_world.inverted()@o.matrix_world.translation
                lanes=[3]+([9] if k=='Engine-Hall' else [])
                if 0<p.y<9 and min(abs(p.x-x) for x in lanes)<.01:where.append(b)
            assert len(where)==1
            check_park(o,where[0]);checked=where[0]['bw_code']
        results.append(dict(preset=original.model,changed=expect.model,root=o.name,unit=expect.number,
          preserved_matrix=True,parking_check=checked,spec=o['bw_spec']))
    ctx.preferences.filepaths.save_version=0
    out=Path(os.environ['W'])/'test'/('Change-'+key+'.blend')
    assert bpy.ops.wm.save_as_mainfile(filepath=str(out),compress=True)=={'FINISHED'}
    assert bpy.ops.wm.open_mainfile(filepath=str(out),load_ui=False,use_scripts=False)=={'FINISHED'}
    for r in results:
        o=ctx.scene.objects[r['root']]
        assert o['bw_spec']==r.pop('spec') and bw.can_edit(o)
    assert sha(orig)==before
    return dict(source_sha256=before,unchanged=True,refits=len(results),room_checks=sum(r['parking_check'] is not None for r in results),records=results,reopened=True)
if __name__=='__main__':
    bw.register()
    try:
        final={k:survey(k) for k in ['First-Out','Fleet','Roll-Call','Through-Shift']}
        print('Refitted and reopened',sum(x['refits'] for x in final.values()),'vehicles and checked',sum(x['room_checks'] for x in final.values()),'parked envelopes')
        Path(os.environ['O'],'Verification','Existing-vehicles.json').write_text(json.dumps(final,indent=1))
    finally:bw.unregister()
