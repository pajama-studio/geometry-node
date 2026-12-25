"""Isolated install, base meshes, placement options, Studio exchange and reopened local scene."""
from pathlib import Path
import sys,os,json,bpy
sys.path.insert(0,str(Path(__file__).resolve().parent))
from editions import *
prefs=Path(os.environ['BLENDER_USER_CONFIG']).resolve()
scripts=Path(os.environ['BLENDER_USER_SCRIPTS']).resolve()
assert scripts.parent==prefs.parent==WORK
assert scripts==Path(bpy.utils.user_resource('SCRIPTS')).resolve()
clean()
ctx.preferences.use_preferences_save=False
src=KIT/'Add-on'/'room_to_talk.py'
assert 'room_to_talk' not in sys.modules
assert bpy.ops.preferences.addon_install(filepath=str(src),overwrite=True)=={'FINISHED'}
installed=scripts/'addons'/'room_to_talk.py'
assert installed.read_bytes()==src.read_bytes()
assert bpy.ops.preferences.addon_enable(module='room_to_talk')=={'FINISHED'}
assert hasattr(bpy.types,'RT_PT_place')
wm=ctx.window_manager
wm.rt_library=str(path(LIBRARY,'blend'))
wm.rt_snap=True
wm.rt_lights=True
wm.rt_turn='1'
ctx.scene.cursor.location=(.843,-3.16,.112)
assert bpy.ops.mesh.rt_part(part='Alma-Counselor')=={'FINISHED'}
p=ctx.active_object
assert len(p.children)==8 and p.get('rt_code')=='Alma-Counselor'
assert {c.get('rt_layer') for c in p.children} == {'Held tool','Left hand','Palm prop','Portrait','Right hand','Sleeves','Trousers','Wardrobe'}
assert (p.location-Vector((0,-3,.112))).length<.00001 and abs(p.rotation_euler.z-math.pi/2)<1e-5
def hand(root):return next(c for c in root.children if c.get('rt_layer')=='Left hand')
assert len(hand(p).vertex_groups)==8
ctx.scene.cursor.location=(6,0,0)
assert bpy.ops.mesh.rt_part(part='Alma-Counselor')=={'FINISHED'}
assert hand(p).data==hand(ctx.active_object).data
wm.rt_own=True
ctx.scene.cursor.location=(9,0,0)
assert bpy.ops.mesh.rt_part(part='Alma-Counselor')=={'FINISHED'}
assert hand(p).data!=hand(ctx.active_object).data
wm.rt_own=False
wm.rt_turn='0';wm.rt_snap=False
module=sys.modules['room_to_talk']
base=get('Build')
data={}
for i,k in enumerate([*THEMES,'Kit',FOCUS,MASTER,ALTERNATE]):
    wm.rt_preset=k
    ctx.scene.cursor.location=(0,14+i*48,0)
    assert bpy.ops.mesh.rt_build()=={'FINISHED'}
    parent=ctx.active_object
    assert parent['rt_placements']==base[k]['parts']
    t=Measured(list(parent.children))
    assert t.count==base[k]['placed_triangles'] and t.unique==base[k]['stored_triangles']
    local=np.array(t.extents())-np.array(parent.location)
    assert np.allclose(local,base[k]['world_bounds_m'],atol=.00006,rtol=0),(k,local)
    data[k]=dict(placements=parent['rt_placements'],triangles=t.count)
    print('Installed',k,t.count,flush=True)
    del t
wm.rt_lights=False
wm.rt_preset='Individual';wm.rt_cover='lift';wm.rt_people=False;wm.rt_doors=True
ctx.scene.cursor.location=(33,0,0)
assert bpy.ops.mesh.rt_build()=={'FINISHED'}
picked=list(ctx.active_object.children)
assert not any(o.get('rt_code') in PEOPLE for o in picked)
assert sum(o['rt_code']=='Quiet-Door' for o in picked)==1
assert all(abs(o.location.z-4.68)<.00001 for o in picked if PARTS[o['rt_code']].kind=='Roof')
wm.rt_furniture=False;wm.rt_cover='off'
ctx.scene.cursor.location=(44,0,0)
assert bpy.ops.mesh.rt_build()=={'FINISHED'}
assert len(ctx.active_object.children)==6
files=json.loads((WORK/'Exports'/'Samples.json').read_text())['samples']
n=0
for k,r in files.items():
    assert len(module.read_layout(str(WORK/'Exports'/(k+'.csv'))))==r['stats']['placed']
    n+=1
for k in KEYS:assert len(module.read_layout(str(path(k,'csv'))))==base[k]['parts']
failures=[]
for bad in ('not_here','Index'):
    try:module.read_layout(str(KIT/'Library'/(bad+'.csv')))
    except ValueError:failures.append(bad)
assert len(failures)==2
test='Row3-remix'
ctx.scene.cursor.location=(81,0,0)
wm.rt_csv=str(WORK/'Exports'/(test+'.csv'))
assert bpy.ops.mesh.rt_csv()=={'FINISHED'}
csv_parent=ctx.active_object
steps=module.read_layout(wm.rt_csv)
csv_roots=sorted(csv_parent.children,key=lambda o:o['rt_id'])
for step,o in zip(steps,csv_roots,strict=True):
    assert (Vector((step.x,step.y,step.z))-o.location).length<.00001
    assert abs(o.rotation_euler.z-radians(step.yaw))<.00001
    assert step.code==o['rt_code']
    if not step.details:assert not any(c.get('rt_layer') in module.DETAILS for c in o.children)
csv_data=Measured(csv_roots)
assert csv_data.count==files[test]['stats']['triangles'] and csv_data.unique==files[test]['stats']['unique']
nrt=len([o for o in ctx.scene.objects if 'rt_code' in o])
assert bpy.ops.preferences.addon_disable(module='room_to_talk')=={'FINISHED'}
assert not hasattr(bpy.types,'RT_PT_place') and not hasattr(bpy.types.WindowManager,'rt_library')
assert not any(lib.users_id for lib in bpy.data.libraries)
installed.unlink()
test_file=WORK/'Disabled-and-saved.blend'
assert bpy.ops.wm.save_as_mainfile(filepath=str(test_file),compress=True)=={'FINISHED'}
assert bpy.ops.wm.open_mainfile(filepath=str(test_file),use_scripts=False,load_ui=False)=={'FINISHED'}
assert not bpy.data.libraries
roots=[o for o in ctx.scene.objects if 'rt_code' in o]
assert len(roots)==nrt and all(o.children for o in roots)
nlights=len([o for o in ctx.scene.objects if o.type=='LIGHT'])
assert nlights and not any(o.animation_data for o in ctx.scene.objects)
dump(dict(version=bpy.app.version_string,source_sha256=hashlib.sha256(src.read_bytes()).hexdigest(),installed=True,
    enabled=True,part='Alma-Counselor',snapped_cursor=True,turn=90,room_presets=data,custom='Individual lift with doors and no people',
    csv_sample=test,csv_rows=len(steps),verified_tables=n+len(KEYS),csv_triangles=csv_data.count,removed=True,reopened_after_disable=True,roots=len(roots),
    libraries_required=0,point_lights=nlights),'Install-test')
print('Installation, removal and reopen complete',len(roots),'parts',nlights,'lights',flush=True)

