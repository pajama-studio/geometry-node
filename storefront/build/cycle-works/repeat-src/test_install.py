"""Install the single-file add-on with a temporary user profile. Run against the extracted copy."""
from pathlib import Path
import os,sys,bpy,hashlib,json
from mathutils import Vector,Matrix
root=Path(os.environ['O'])
isolated=Path(os.environ['BLENDER_USER_SCRIPTS']).resolve()
workspace=Path(os.environ['W']).resolve()
source=Path(os.environ.get('WH_TEST_KIT',str(root/'Wheelhouse')))/'Add-on'/'wheelhouse.py'
assert workspace in isolated.parents and isolated==Path(bpy.utils.user_resource('SCRIPTS')).resolve()
assert workspace in Path(os.environ['BLENDER_USER_CONFIG']).resolve().parents
assert source.is_file() and 'wheelhouse' not in sys.modules
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.context.preferences.use_preferences_save=False
assert bpy.ops.preferences.addon_install(filepath=str(source),overwrite=True)=={'FINISHED'}
installed=isolated/'addons'/'wheelhouse.py'
assert installed.read_bytes()==source.read_bytes()
assert bpy.ops.preferences.addon_enable(module='wheelhouse')=={'FINISHED'}
assert bpy.context.preferences.addons.get('wheelhouse')
assert hasattr(bpy.types,'WHOUSE_PT_cycles')
wh=sys.modules['wheelhouse']
assert Path(wh.__file__).resolve()==installed
ctx=bpy.context
P=ctx.window_manager.wheelhouse
ops=bpy.ops.wheelhouse
# Defaults, cursor snap, all load choices, cache round trip, bounds and independent roots.
assert P.model=='BELL'
if P.load!='BASKET':print('DEFAULT LOAD',P.load)
assert P.load=='BASKET'
results=[]
for i,k in enumerate(wh.MODELS):
    P.model=k
    s=wh.Spec.preset(k)
    assert wh.settings(P)==s,(wh.settings(P),s)
    loc=Vector((.15+i*3,-.52,.177))
    ctx.scene.cursor.location=loc
    assert ops.add()=={'FINISHED'}
    o=ctx.active_object
    ctx.view_layer.update()
    assert (o.location-loc).length<1.e-6
    assert o['wh_preset']==k
    count=len(o.children)
    assert wh.can_edit(o)
    o.rotation_euler.z=1.5707963267948966
    ctx.view_layer.update()
    prev=o.matrix_world.copy()
    for j,load in enumerate(wh.LOADS[k]):
        P.load=load
        P.paint=list(wh.PAINTS)[(i+j+1)%len(wh.PAINTS)]
        for key,(lo,hi) in wh.RANGES.items():setattr(P,key,1. if j%2 else -1.)
        P.rubber=10 if j%2 else -.3
        state=wh.settings(P)
        assert all(abs(getattr(state,key)-span[j%2])<1.e-6 for key,span in wh.RANGES.items())
        assert ops.refit()=={'FINISHED'}
        ctx.view_layer.update()
        assert ctx.active_object==o and o.matrix_world==prev
        assert wh.Spec.decode(o['wh_spec'])==state
        assert ops.reset()=={'FINISHED'} and wh.settings(P)==s
        ctx.view_layer.objects.active=o.children[0]
        assert ops.load()=={'FINISHED'} and wh.settings(P)==state
        results.append(dict(frame=k,load=load,paint=P.paint,layers=len(o.children),reach=P.reach))
    ops.reset()
    assert ops.refit()=={'FINISHED'}
    assert len(o.children)==count
    print('ADD',k,count,'layers',flush=True)
assert len({o.data for o in ctx.scene.objects if o.type=='MESH'})==len([o for o in ctx.scene.objects if o.type=='MESH'])
o=ctx.active_object
original=o['wh_spec']
old_names={c.name for c in o.children}
# Invalid rebuild leaves the complete previous product in place.
try:wh.replace_cycle(o,wh.replace(wh.Spec.preset('DECK'),load='BAGS'))
except ValueError:pass
else:raise AssertionError('unsupported carrier accepted')
assert o['wh_spec']==original and old_names=={c.name for c in o.children}
tag=bpy.data.objects.new('Personal part',None)
ctx.collection.objects.link(tag)
tag.parent=o.children[0]
assert not wh.can_edit(o)
assert not ops.refit.poll()
tag.parent=o
assert wh.can_edit(o)
P.model='DECK';P.load='LIDS'
assert ops.refit()=={'FINISHED'} and tag.parent==o
assert len([ob for ob in ctx.scene.objects if ob.get('wh_spec')])==len(wh.MODELS)
# Temporary save to ensure an unregistered operator does not invalidate geometry.
bpy.context.preferences.filepaths.save_version=0
file=workspace/'test'/'Cycles-generated.blend'
bpy.ops.wm.save_as_mainfile(filepath=str(file),compress=True)
old=len(ctx.scene.objects)
assert bpy.ops.preferences.addon_disable(module='wheelhouse')=={'FINISHED'}
assert not hasattr(bpy.types,'WHOUSE_PT_cycles')
assert 'FINISHED' in bpy.ops.wm.open_mainfile(filepath=str(file),load_ui=False,use_scripts=False)
assert len(ctx.scene.objects)==old and all(len(o.children)>=10 for o in ctx.scene.objects if o.get('wh_spec'))
installed.unlink()
report=dict(blender=bpy.app.version_string,isolated=True,install='FINISHED',enable='FINISHED',disable='FINISHED',
            controls=len(results),tested=results,refit_preserves_transform=True,read_selected_child=True,
            invalid_build_keeps_meshes=True,protected_nested_attachment=True,generated_file_reopens_without_addon=True,
            sha256=hashlib.sha256(source.read_bytes()).hexdigest())
(root/'Verification'/'Install.json').write_text(json.dumps(report,indent=1))
print('Isolated install, create, recall, refit, disable and reopen passed',len(results))

