"""Install the delivered single-file add-on into a disposable Blender profile."""
from pathlib import Path
import os,sys,bpy,hashlib,json
root=Path(os.environ['MD_OUT'])
isolated=Path(os.environ['BLENDER_USER_SCRIPTS']).resolve()
workspace=Path(os.environ.get('MD_WORK',str(Path(__file__).resolve().parent.parent/'build'/'market'))).resolve()
source=root/'Market-Day'/'Add-on'/'market_day.py'
assert workspace in isolated.parents and isolated==Path(bpy.utils.user_resource('SCRIPTS')).resolve()
assert Path(os.environ['BLENDER_USER_CONFIG']).resolve().parent==workspace
assert source.is_file() and 'market_day' not in sys.modules
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.context.preferences.use_preferences_save=False
assert bpy.ops.preferences.addon_install(filepath=str(source),overwrite=True)=={'FINISHED'}
installed=isolated/'addons'/'market_day.py'
assert installed.read_bytes()==source.read_bytes()
assert bpy.ops.preferences.addon_enable(module='market_day')=={'FINISHED'}
assert bpy.context.preferences.addons.get('market_day')
assert hasattr(bpy.types,'MARKETDAY_PT_shelf')
assert Path(sys.modules['market_day'].__file__).resolve()==installed
bpy.context.scene.cursor.location=(.15,-.52,.177)
assert bpy.ops.mesh.market_day_stand(kind='FLORIST')=={'FINISHED'}
root_o=bpy.context.active_object
assert root_o['stand_stripe']=='Delft' and abs(root_o['stand_width']-2.53)<1e-4
assert len(root_o.children)==5
assert bpy.ops.preferences.addon_disable(module='market_day')=={'FINISHED'}
assert not hasattr(bpy.types,'MARKETDAY_PT_shelf')
assert len(root_o.children)==5
installed.unlink()
result=dict(blender=bpy.app.version_string,isolated_profile=True,addon_install='FINISHED',enable='FINISHED',
            sidebar_registered=True,new_object='Flower shop',created_layers=5,disable='FINISHED',
            meshes_retained_after_disabling=True,sha256=hashlib.sha256(source.read_bytes()).hexdigest())
(root/'Verification'/'Install.json').write_text(json.dumps(result,indent=2))
print('Installed in a private profile, built the preset and disabled the add-on.',flush=True)
