"""Install the single-file add-on with a temporary user profile. Run against the extracted copy."""
from pathlib import Path
import os,sys,bpy,hashlib,json
from mathutils import Vector,Matrix
root=Path(os.environ['O'])
isolated=Path(os.environ['BLENDER_USER_SCRIPTS']).resolve()
workspace=Path(os.environ['W']).resolve()
source=Path(os.environ.get('BW_TEST_KIT',str(root/'Juniper-Line')))/'Add-on'/'juniper_line.py'
assert workspace in isolated.parents and isolated==Path(bpy.utils.user_resource('SCRIPTS')).resolve()
assert workspace in Path(os.environ['BLENDER_USER_CONFIG']).resolve().parents
assert source.is_file() and 'juniper_line' not in sys.modules
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.context.preferences.use_preferences_save=False
assert bpy.ops.preferences.addon_install(filepath=str(source),overwrite=True)=={'FINISHED'}
installed=isolated/'addons'/'juniper_line.py'
assert installed.read_bytes()==source.read_bytes()
assert bpy.ops.preferences.addon_enable(module='juniper_line')=={'FINISHED'}
assert bpy.context.preferences.addons.get('juniper_line')
assert hasattr(bpy.types,'JUNIPER_PT_line')
wh=sys.modules['juniper_line']
assert Path(wh.__file__).resolve()==installed
ctx=bpy.context
s=ctx.scene
s.cursor.location=(7,-9,.3);s.frame_start=10
report=[];old=set()
for i,(rake,n,r,long,high,frames,moving) in enumerate([('MILK',3,6,0,0,240,True),('FAIR',4,9,8,8,1440,True),('SOLO',1,6,0,8,432,True),('POST',3,9,3,0,480,True),('POST',3,6,3,3,480,False)]):
    s.frame_set(10)
    assert bpy.ops.mesh.juniper_train(rake=rake,long=long,high=high,radius=str(r),frames=frames,rolling=moving)=={'FINISHED'}
    ctrl=ctx.active_object
    assert ctrl not in old and (ctrl.location-s.cursor.location).length<1e-6
    old.add(ctrl)
    assert len(ctrl.children)==4+2*(long+high)+2*n-1
    c=[x for x in ctrl.children if x.animation_data and x.animation_data.action]
    assert len(c)==(2*n-1 if moving else 0)
    if moving:
        initial=[o.matrix_world.copy() for o in c]
        s.frame_set(10+frames//2)
        assert all((o.matrix_world.translation-t.translation).length>1 for o,t in zip(c,initial))
        s.frame_set(10+frames)
        assert all(max(abs(o.matrix_world[k][j]-t[k][j]) for j in range(4) for k in range(4))<1e-4 for o,t in zip(c,initial))
    report.append(dict(rake=rake,straights=[long,high],radius=r,frames=frames if moving else 0,objects=len(ctrl.children),keys=len(c)))
assert bpy.ops.preferences.addon_disable(module='juniper_line')=={'FINISHED'}
assert not hasattr(bpy.types,'JUNIPER_PT_line')
(root/'Verification'/'Install.json').write_text(json.dumps(dict(pass_tests=report,sha256=hashlib.sha256(source.read_bytes()).hexdigest(),blender=bpy.app.version_string),indent=1))
print('PASS',len(report))
