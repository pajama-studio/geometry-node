"""Actual single-file install, use, removal and reopen with a scratch profile only."""
from pathlib import Path
import sys,os,json,bpy
sys.path.insert(0,str(Path(__file__).resolve().parent))
from district import *
prefs=Path(os.environ['BLENDER_USER_CONFIG']).resolve()
scripts=Path(os.environ['BLENDER_USER_SCRIPTS']).resolve()
assert scripts.parent==prefs.parent==WORK
assert scripts==Path(bpy.utils.user_resource('SCRIPTS')).resolve()
clean()
ctx.preferences.use_preferences_save=False
src=KIT/'Add-on'/'lakeside_life.py'
assert 'lakeside_life' not in sys.modules
assert bpy.ops.preferences.addon_install(filepath=str(src),overwrite=True)=={'FINISHED'}
installed=scripts/'addons'/'lakeside_life.py'
assert installed.read_bytes()==src.read_bytes()
assert bpy.ops.preferences.addon_enable(module='lakeside_life')=={'FINISHED'}
assert hasattr(bpy.types,'LL_PT_base') and hasattr(bpy.types,'LL_PT_town')
wm=ctx.window_manager
wm.ll_library=str(path(LIBRARY,'blend'))
wm.ll_snap=True
wm.ll_people=True
wm.ll_lights=True
wm.ll_turn='1'
ctx.scene.cursor.location=(.843,-3.16,.112)
assert bpy.ops.mesh.ll_part(part='Iris-Delivery')=={'FINISHED'}
p=ctx.active_object
assert len(p.children)==6 and p.get('ll_code')=='Iris-Delivery'
assert (p.location-Vector((0,-3,.112))).length<.00001 and abs(p.rotation_euler.z-math.pi/2)<1e-5
print('Placed person and snapped to grid',flush=True)
wm.ll_room='Lakeside-Inn'
ctx.scene.cursor.location=(30,20,0)
assert bpy.ops.mesh.ll_room()=={'FINISHED'}
room=ctx.active_object
assert len(room.children)==42 and room['ll_placements']==42
assert len([o for o in room.children_recursive if o.type=='LIGHT'])>0
wm.ll_scene='F'
ctx.scene.cursor.location=(67,18,0)
assert bpy.ops.mesh.ll_scene()=={'FINISHED'}
small=ctx.active_object
assert len(small.children)==63
print('Placed inn and studio',flush=True)
wm.ll_lights=False
wm.ll_code=SECOND
ctx.scene.cursor.location=(92,23,0)
assert bpy.ops.mesh.ll_town()=={'FINISHED'}
district=ctx.active_object
expected=get('Build')[ALTERNATE]['parts']
assert len(district.children)==expected and district['ll_layout']==SECOND
assert bpy.ops.wm.ll_preset(code=PRIMARY)=={'FINISHED'} and wm.ll_code==PRIMARY
assert bpy.ops.preferences.addon_disable(module='lakeside_life')=={'FINISHED'}
assert not hasattr(bpy.types,'LL_PT_base') and not hasattr(bpy.types.WindowManager,'ll_library')
assert len(district.children)==expected
assert not any(lib.users_id for lib in bpy.data.libraries)
installed.unlink()
test_file=WORK/'Disabled-and-saved.blend'
assert bpy.ops.wm.save_as_mainfile(filepath=str(test_file),compress=True)=={'FINISHED'}
assert bpy.ops.wm.open_mainfile(filepath=str(test_file),use_scripts=False,load_ui=False)=={'FINISHED'}
assert not bpy.data.libraries
roots=[o for o in ctx.scene.objects if 'll_code' in o]
assert len(roots)==1+42+63+expected
assert all(o.children for o in roots)
nlights=len([o for o in ctx.scene.objects if o.type=='LIGHT'])
assert not any(o.animation_data for o in ctx.scene.objects)
dump(dict(version=bpy.app.version_string,source_sha256=hashlib.sha256(src.read_bytes()).hexdigest(),installed=True,
    enabled=True,part='Iris-Delivery',snapped_cursor=True,turn=90,room='Lakeside Inn',small_scene='Silverlight',
    plan=SECOND,plan_modules=expected,removed=True,reopened_after_disable=True,roots=len(roots),
    libraries_required=0,point_lights=nlights),'Install-test')
print('Installation, removal and reopen complete',len(roots),'parts',nlights,'lights',flush=True)
