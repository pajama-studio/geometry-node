"""Install the buyer's add-on, exercise operators, save, disable, reopen and measure the result."""
import sys,os,hashlib,json,math,tempfile,shutil
import bpy
from pathlib import Path
from mathutils import Vector
folder=Path(os.environ['MD_OUT'])
kit=folder/'Town-at-Work'
work=Path(os.environ['MD_WORK'])
scripts=Path(os.environ['BLENDER_USER_SCRIPTS']).resolve()
source=kit/'Add-on'/'town_at_work.py'
assert work==scripts.parent and scripts==Path(bpy.utils.user_resource('SCRIPTS')).resolve()
assert work==Path(os.environ['BLENDER_USER_CONFIG']).resolve().parent
assert source.is_file() and 'town_at_work' not in sys.modules
bpy.ops.wm.read_factory_settings(use_empty=True)
ctx=bpy.context
ctx.preferences.use_preferences_save=False
ctx.preferences.filepaths.save_version=0
assert bpy.ops.preferences.addon_install(filepath=str(source),overwrite=True)=={'FINISHED'}
installed=scripts/'addons'/source.name
assert installed.read_bytes()==source.read_bytes()
assert bpy.ops.preferences.addon_enable(module='town_at_work')=={'FINISHED'}
api=sys.modules['town_at_work']
assert Path(api.__file__).resolve()==installed and hasattr(bpy.types,'TW_PT_town')
sandbox=tempfile.TemporaryDirectory(dir=work,prefix='Local library ')
local=Path(sandbox.name)/'On the shelf #1'
local.mkdir()
for k in ('Teams','Motions'):shutil.copytree(kit/k,local/k)
for k in ('Walk-Cycles.blend','Catalogue.json'):shutil.copyfile(kit/k,local/k)
assert bpy.ops.tw.catalogue(filepath=str(local/'Catalogue.json'))=={'FINISHED'}
sys.path.insert(0,str(Path(__file__).resolve().parent))
from exchange import snapshot
from rig_check import checkroot
from inspect_model import inspect
from match_test import diff
opts=api.options(ctx)
assert opts.base=='1' and opts.clip=='WORK'
result={'version':bpy.app.version_string,'sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'install':True,'cases':[]}
def spawn(n,pos,mode='WORK',mix=None,prop=True):
    assert bpy.ops.tw.clear_mix()=={'FINISHED'}
    opts.base=str(n);opts.clip=mode;opts.frame_range=True;opts.mix=bool(mix or not prop)
    opts.prop=prop
    for k,v in (mix or {}).items():setattr(opts,k,str(v))
    ctx.scene.cursor.location=pos
    assert bpy.ops.tw.cast()=={'FINISHED'}
    root=ctx.active_object
    assert (root.location-Vector(pos)).length<1e-5 and root['tw_number']==n
    assert api.actor(root)==root
    assert len(root.children)==(10 if prop else 9)
    if mode!='WORK':
        assert root.animation_data.action and root.animation_data.action['tw_number']==n
        assert ctx.scene.frame_end==(96 if mode=='MOMENT' else 32)
    else:assert not root.animation_data.action
    record=dict(n=n,pose=mode,recipe=root['tw_recipe'],children=len(root.children),motion=bool(root.animation_data.action))
    if prop:record['rig']=checkroot(root,False)
    result['cases'].append(record)
    print('PLACED',n,mode,root['tw_recipe'],flush=True)
    return root,record
a,rec=spawn(1,(-3.6,0,0))
start=snapshot(a)
assert bpy.ops.tw.pose()=={'FINISHED'} and a.show_in_front and ctx.mode=='POSE'
assert bpy.ops.tw.match(part='All',ik=True)=={'FINISHED'}
delta=diff(start,snapshot(a))['max_mm']
assert bpy.ops.tw.match(part='Arm',side='.L',ik=False)=={'FINISHED'}
assert bpy.ops.tw.reset()=={'FINISHED'}
assert bpy.ops.object.mode_set(mode='OBJECT')=={'FINISHED'}
rec.update(match_mm=delta,pose=True,reset_mm=diff(start,snapshot(a))['max_mm'])
assert delta<.10
b,rec=spawn(11,(-2.4,0,0),'MOMENT')
ctx.scene.frame_set(44)
posed=snapshot(b)
assert not bpy.ops.tw.match.poll()
assert bpy.ops.tw.freeze()=={'FINISHED'} and b.animation_data.action is None
assert bpy.ops.tw.match.poll()
rec['freeze_mm']=diff(posed,snapshot(b))['max_mm']
assert rec['freeze_mm']<.03,rec
c,rec=spawn(38,(-1.2,0,0),'WALK')
start=snapshot(c)
ctx.scene.frame_set(13)
rec['walk_motion_mm']=diff(start,snapshot(c))['max_mm']
assert rec['walk_motion_mm']>100
d,rec=spawn(21,(0,0,0),'MOMENT',dict(face=71,hair=40,coat=42,legwear=63,item_c=13))
e,rec=spawn(6,(1.2,0,0),'WORK',dict(face=10,hair=16,coat=11,legwear=35,item_d=19))
f,rec=spawn(1,(2.4,0,0),'WORK',dict(face=7,hair=58,coat=92,legwear=67,item_a=82))
g,rec=spawn(11,(3.6,0,0),'WORK',dict(face=19,hair=23,coat=88,legwear=4,item_b=20))
h,rec=spawn(21,(4.8,0,0),'WORK',prop=False)
assert a['tw_tool_id']==1 and d['tw_tool_id']==13 and e['tw_tool_id']==19 and f['tw_tool_id']==82 and g['tw_tool_id']==20 and h['tw_tool_id']==0
assert len({o.name for o in [a,b,c,d,e,f,g,h]})==8
assert len({o.data.name for o in [a,b,c,d,e,f,g,h]})==8
assert len({t.data.name for o in (a,b,c,d,e,f,g,h)for t in o.children})==79
ctx.scene.frame_set(24)
before={k.name:snapshot(k)for k in (a,b,c,d,e,f,g,h)}
fpath=work/'test-cast.blend'
bpy.ops.wm.save_as_mainfile(filepath=str(fpath),compress=True)
assert all(o.library is None for o in [*bpy.data.objects,*bpy.data.actions,*bpy.data.materials,*bpy.data.armatures,*bpy.data.meshes])
assert bpy.ops.preferences.addon_disable(module='town_at_work')=={'FINISHED'} and not hasattr(bpy.types,'TW_PT_town')
assert not hasattr(bpy.types.WindowManager,'tw_choices')
sandbox.cleanup()
assert not local.exists()
bpy.ops.wm.open_mainfile(filepath=str(fpath))
result['library_removed_before_reopen']=True
result['append_origin_records']=len(bpy.utils.blend_paths(absolute=False,packed=False,local=True))
ctx.scene.frame_set(24)
assert not bpy.data.libraries
result['without_addon']={name:diff(s,snapshot(bpy.data.objects[name]))['max_mm']for name,s in before.items()}
assert max(result['without_addon'].values())<.06,result['without_addon']
assert len([o for o in ctx.scene.objects if o.type=='ARMATURE'])==8
installed.unlink()
result['reopened']=True
(folder/'Verification/Install.json').write_text(json.dumps(result,indent=1))
print('PASSED',len(result['cases']),'cases',max(result['without_addon'].values()),flush=True)

