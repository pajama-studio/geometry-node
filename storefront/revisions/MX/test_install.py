"""Install the delivered single-file add-on into a disposable Blender profile."""
from pathlib import Path
import os,sys,bpy,hashlib,json
root=Path(os.environ['MD_OUT'])
isolated=Path(os.environ['BLENDER_USER_SCRIPTS']).resolve()
workspace=Path(os.environ.get('MD_WORK',str(Path(__file__).resolve().parent.parent/'build'/'market-1.1'))).resolve()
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
assert hasattr(bpy.types,'MARKETDAY_PT_builder')
manager=bpy.context.window_manager
manager.market_day_library=str(root/'Market-Day'/'Scenes'/'Modules.blend')
bpy.context.scene.cursor.location=(3.,0.,0.)
assert bpy.ops.mesh.market_day_kiosk(bays=2,pitched=True,front='Open-bay',sign=True)=={'FINISHED'}
booth=bpy.context.active_object
assert booth['md_placements']==len(booth.children)
bpy.context.scene.cursor.location=(7.,0.,0.)
assert bpy.ops.mesh.market_day_part(part='Rosa-Apiarist',separate=True)=={'FINISHED'}
person=bpy.context.active_object
assert person['md_code']=='Rosa-Apiarist' and len(person.children)==6
bpy.context.scene.cursor.location=(21.,21.,0.)
assert bpy.ops.mesh.market_day_town(code='C1-S2-G0-H3')=={'FINISHED'}
town=bpy.context.active_object
assert town['shared_road_pieces']==51
count=len(town.children)
assert count==town['md_placements'] and count>900
assert bpy.ops.preferences.addon_disable(module='market_day')=={'FINISHED'}
assert not hasattr(bpy.types,'MARKETDAY_PT_shelf')
assert len(root_o.children)==5 and len(person.children)==6 and len(town.children)==count
print('Library trace:',[(lib.name,lib.users,len(lib.users_id)) for lib in bpy.data.libraries],
      'Panel property:',hasattr(bpy.types.WindowManager,'market_day_code'),flush=True)
assert not hasattr(bpy.types.WindowManager,'market_day_code')
assert not any(lib.users_id for lib in bpy.data.libraries)
installed.unlink()
snapshot=workspace/'After-removal.blend'
result=dict(blender=bpy.app.version_string,isolated_profile=True,addon_install='FINISHED',enable='FINISHED',
            sidebar_registered=True,new_object='Flower shop',created_layers=5,disable='FINISHED',
            kiosk_parts=len(booth.children),placed_person=person['md_code'],town_parts=count,external_libraries=0,
            meshes_retained_after_disabling=True,sha256=hashlib.sha256(source.read_bytes()).hexdigest())
assert bpy.ops.wm.save_as_mainfile(filepath=str(snapshot),compress=True,relative_remap=False)=={'FINISHED'}
assert bpy.ops.wm.open_mainfile(filepath=str(snapshot),load_ui=False,use_scripts=False)=={'FINISHED'}
assert not bpy.data.libraries and not bpy.data.texts
assert len([x for x in bpy.context.scene.objects if x.get('md_code')])==count+result['kiosk_parts']+1
result['reopened_after_disable']=True
snapshot.unlink()
(root/'Verification'/'Install.json').write_text(json.dumps(result,indent=2))
print('Installed in a private profile, built the preset and disabled the add-on.',flush=True)
