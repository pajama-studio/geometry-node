"""Isolated Blender add-on installation, negative controls, coexistence and reopen without source."""
from pathlib import Path
import os,sys,bpy,tempfile,shutil,json,hashlib,math
from mathutils import Vector
import numpy as np
work=Path(os.environ['SW'])
profile=Path(os.environ['BLENDER_USER_SCRIPTS']).resolve()
pref=Path(os.environ['BLENDER_USER_CONFIG']).resolve()
assert profile==Path(bpy.utils.user_resource('SCRIPTS')).resolve()and profile.parent==pref.parent
assert profile.parent.is_relative_to(work)and profile.name=='scripts'and pref.name=='config'
suite=Path(os.environ['D'])
bpy.ops.wm.read_factory_settings(use_empty=True)
ctx=bpy.context
ctx.preferences.use_preferences_save=False
ctx.preferences.filepaths.save_version=0
src=Path(os.environ.get('PLAYER',Path(os.environ['ARENA'])/'Director'))
qa=Path(os.environ['SQA'])
kit=Path(os.environ.get('DIRECTOR_LIBRARY',Path(os.environ['TW'])/'Readback/Town-at-Work'))
old=kit/'Add-on/town_at_work.py';new=src/'town_duets.py'
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def install(file):
    assert file.stem not in sys.modules
    assert bpy.ops.preferences.addon_install(filepath=str(file),overwrite=True)=={'FINISHED'}
    dest=profile/'addons'/file.name
    assert dest.is_file()and digest(file)==digest(dest)
    assert bpy.ops.preferences.addon_enable(module=file.stem)=={'FINISHED'}
    api=sys.modules[file.stem]
    assert Path(api.__file__).resolve()==dest
    return api
def disable(file):
    assert bpy.ops.preferences.addon_disable(module=file.stem)=={'FINISHED'}
    path=profile/'addons'/file.name
    assert path.is_relative_to(work)
    path.unlink()
def bad(fn):
    try:fn()
    except (ValueError,RuntimeError,OSError):return True
    raise AssertionError('A negative control was accepted.')
def ensure(o,ref):
    current=snapshot(o)
    assert current.keys()==ref.keys()
    return max(float(np.linalg.norm(current[k]-v,axis=1).max())*1000 for k,v in ref.items())
def state(g):
    return (g.frame_start,g.frame_end,g.frame_current,g.frame_subframe,g.render.fps,g.render.fps_base,tuple((z.name,z.frame)for z in g.timeline_markers),tuple(sorted(r.name for r in g.objects)))
def changed():
    return {(r.session_uid,r.name)for r in bridge.idblocks()}
original=install(old)
bridge=install(new)
sys.path.insert(0,str(suite/'town-at-work'))
from exchange import snapshot
from rig_check import checkroot
assert hasattr(bpy.types,'TW_PT_town') and hasattr(bpy.types,'PJDUET_PT_director')
assert len(bridge.PRESETS)==50 and len(bridge.MENU)==100
scene=ctx.scene
scene.render.fps=30;scene.render.fps_base=1
scene.frame_start=2;scene.frame_end=255;scene.frame_set(39)
scene.timeline_markers.new('Original cue',frame=77)
pg=bridge.settings(ctx)
proof=dict(version=bpy.app.version_string,hash=digest(new),original_addon=digest(old),independent_profile=True)
stage=tempfile.TemporaryDirectory(prefix='duet-library-',dir=work/'test')
library=Path(stage.name)
(library/'Motions').mkdir()
shutil.copyfile(kit/'Catalogue.json',library/'Catalogue.json')
for fil in (kit/'Motions').glob('*.blend'):shutil.copyfile(fil,library/'Motions'/fil.name)
assert bpy.ops.pjduet.choose(filepath=str(library/'Catalogue.json'))=={'FINISHED'}
assert Path(pg.source)==library/'Catalogue.json'
assert bridge.read_choices(pg)==(13,45,32,24,0)
# Repeated loading, swapping and applying all scene ideas.
for n,entry in enumerate(bridge.PRESETS,1):
    pg.preset=str(n)
    assert bpy.ops.pjduet.set(task='IDEA')=={'FINISHED'}
    assert pg.code==entry[1]
    a,b,d,h,s=bridge.read_choices(pg)
    pg.code='';assert bpy.ops.pjduet.set(task='WRITE')=={'FINISHED'}
    assert pg.code==entry[1]
    assert bpy.ops.pjduet.set(task='SWAP')=={'FINISHED'}
    assert bridge.read_choices(pg)==(b,a,-d,h,s)
    pg.code=entry[1]
    assert bpy.ops.pjduet.set(task='READ')=={'FINISHED'}
    assert bridge.read_choices(pg)==(a,b,d,h,s)
proof['presets']=50
badcodes=('','0/2/0/0/0','2/2/0/24/0','001/101/0/24/0','1/100/-37/24/0',
          '100/001/+37/0/0','012/044/1/26/0','01/02/-9/24/81','2/1/+22/0/-1','13/45/+34.0/0/0')
for val in badcodes:bad(lambda:bridge.parse(val))
assert bridge.parse(' 1/99/0/48/80 ')==(1,99,0,48,80)
proof['invalid_codes']=len(badcodes)
# Exhaust ordered pair layout arithmetic independently of the browser implementation.
envelope=json.loads((Path(os.environ['QA'])/'Envelope.json').read_text())
trials=0
for a in range(1,101):
    for b in range(1,101):
        if a==b:continue
        for k,h in enumerate([0,24,48]):
            row=(a,b,36,h,0)
            assert bridge.parse(bridge.cue(*row))==row
            reach=envelope['actors'][a-1]['high'][k]-envelope['actors'][b-1]['low'][3+k]
            assert bridge.spacing(row)==10*math.ceil(max(960,reach+120)/10)
            trials+=1
assert trials==29700;proof['layouts']=trials
# Keep this user's existing handle and existing key independent of subsequent placements.
existing=bpy.data.objects.new('Existing marker',None)
scene.collection.objects.link(existing);ctx.view_layer.update()
existing.location=(-8,3,9)
existing.select_set(True);ctx.view_layer.objects.active=existing
before=state(scene)
v=(13,45,32,24,0)
catalogue=library/'Catalogue.json'
raw=catalogue.read_bytes()
catalogue.write_bytes(raw+b'\n')
bad(lambda:bridge.build(ctx,library,v));catalogue.write_bytes(raw)
file=library/bridge.MOTION[4][0];data=file.read_bytes()
file.unlink();bad(lambda:bridge.build(ctx,library,v))
file.write_bytes(data[:-1]+bytes([data[-1]^1]));bad(lambda:bridge.build(ctx,library,v));file.write_bytes(data)
bad(lambda:bridge.build(ctx,library,(13,13,0,0,0)))
bad(lambda:bridge.build(ctx,library,v,first=-1))
assert state(scene)==before and ctx.active_object==existing
proof['negative_source_checks']=5
real=bridge.retime
def fail_second(arm,offset):
    if arm.get('tw_number')==45:raise ValueError('Injected failure in the second member.')
    return real(arm,offset)
bridge.retime=fail_second
ids=changed()
bad(lambda:bridge.build(ctx,library,v,0,True,True))
bridge.retime=real
assert before==state(scene)and ids==changed()and ctx.active_object==existing and existing.select_get()
proof['rollback']=True
pg.code='013/045/+32/24/0'
assert bpy.ops.pjduet.set(task='READ')=={'FINISHED'}
scene.cursor.location=(1.15,-2.32,.323)
assert not pg.timing and not pg.markers and scene.frame_current==39
assert bpy.ops.pjduet.stage()=={'FINISHED'}
first=ctx.active_object
assert state(scene)[:-1]==before[:-1] and first.type=='EMPTY'and len(first.children)==2
assert (first.location-scene.cursor.location).length<1e-6
assert tuple(existing.location)==(-8.,3.,9.)and existing in list(scene.objects)
arms=sorted(list(first.children),key=lambda x:x['tw_number'])
assert all(checkroot(r,False)['max_influences']<=4 for r in arms)
scene.frame_set(56);stills=[snapshot(arm)for arm in arms]
pg.first=0;pg.timing=True;pg.markers=True;scene.cursor.location=(2.9,.4,0)
assert bpy.ops.pjduet.stage()=={'FINISHED'}
second=ctx.active_object
assert (second.location-scene.cursor.location).length<1e-6
assert len(scene.timeline_markers)==3 and scene.timeline_markers['Original cue'].frame==77
assert scene.frame_start==0 and scene.frame_end==95 and scene.render.fps==24 and scene.frame_current==0
assert sorted(m.frame for m in scene.timeline_markers)==[55,66,77]
more=sorted(list(second.children),key=lambda x:x['tw_number'])
for r,s in zip(arms,more):
    assert r!=s and r.data!=s.data and r.animation_data.action!=s.animation_data.action
    assert not {m.data for m in r.children}&{m.data for m in s.children}
    a=r.animation_data.action.layers[0].strips[0].channelbags[0].fcurves[0]
    b=s.animation_data.action.layers[0].strips[0].channelbags[0].fcurves[0]
    posed=a.keyframe_points[2].co.copy()
    b.keyframe_points[2].co.y+=.001;b.update()
    assert (posed-a.keyframe_points[2].co).length<1e-7
    b.keyframe_points[2].co.y-=.001;b.update()
second.rotation_euler.z=.57;scene.frame_set(56)
proof['duplicate_shift_mm']=max(ensure(r,v)for r,v in zip(arms,stills))
assert proof['duplicate_shift_mm']<.02
proof['moved_as_group']=True
pg.timing=True;pg.markers=False;pg.first=408;pg.preset='7'
assert bpy.ops.pjduet.set(task='IDEA')=={'FINISHED'}
scene.cursor.location=(5.87,.12,0)
assert bpy.ops.pjduet.stage()=={'FINISHED'}
assert scene.frame_start==408 and scene.frame_end==503 and scene.frame_current==408
# The original panel and its data still work with the new panel enabled.
assert bpy.ops.tw.catalogue(filepath=str(kit/'Catalogue.json'))=={'FINISHED'}
original.options(ctx).base='1'
assert original.collection_ready(ctx)[1][0]['job']=='Counselor'
# Repeat a failure with a populated scene.
bridge.retime=fail_second
previous=state(scene);ids=changed()
bad(lambda:bridge.build(ctx,library,v,0,True,True))
bridge.retime=real
assert state(scene)==previous and changed()==ids
all_rigs=[o for o in scene.objects if o.type=='ARMATURE']
assert len(all_rigs)==6 and len(bpy.data.actions)==6
prev={r.name:snapshot(r)for r in all_rigs}
file=work/'test'/'After-removal.blend'
assert bpy.ops.wm.save_as_mainfile(filepath=str(file),compress=True)=={'FINISHED'}
# Exercise the integrated Walk in place button before restoring the saved duet test.
if 'DIRECTOR_LIBRARY'in os.environ:
    walk_record=json.loads((qa/'Foot-controls.json').read_text())
    assert digest(kit/'Walk-Cycles.blend')==walk_record['output']
    score=[]
    a=original.options(ctx)
    a.clip='WALK';a.frame_range=True;a.mix=False
    photos=json.loads((kit/'Catalogue.json').read_text())['roles']
    chosen=[1,11,22,32,42,59,66,71,86,97]
    for i,n in enumerate(chosen):
        a.base=str(n)
        scene.cursor.location=(i*1.80,2.8,0)
        assert bpy.ops.tw.cast()=={'FINISHED'}
        actor=ctx.active_object
        assert actor.type=='ARMATURE' and actor['tw_number']==n
        assert actor.animation_data.action['tw_number']==n
        assert actor.animation_data.action.name.startswith('%03d | Walk -'%n)
        assert abs(actor['tw_stride_m']-photos[n-1]['stride_m'])<.0001
        assert len([c for c in actor.animation_data.action.layers[0].strips[0].channelbags[0].fcurves
                    if 'Foot.IK.'in c.data_path and all(k.handle_right_type=='FREE'for k in c.keyframe_points)])==14
        score.append((actor,next(o for o in actor.children if o['tw_layer']=='Shoes')))
    assert scene.frame_start==1 and scene.frame_end==32 and scene.render.fps==24
    probe={}
    for t in range(257):
        scene.frame_set(t//8+1,subframe=(t%8)/8)
        graph=ctx.evaluated_depsgraph_get()
        for actor,shoe in score:
            ev=shoe.evaluated_get(graph)
            raw=np.empty(len(ev.data.vertices)*3,dtype=np.float32)
            ev.data.vertices.foreach_get('co',raw)
            tr=np.array(ev.matrix_world)
            distance=(raw.reshape(-1,3)@tr[2,:3]+tr[2,3]).min()*1000.
            probe[actor.name]=max(probe.get(actor.name,0.),abs(float(distance)))
    assert max(probe.values())<.15,probe
    proof['walk_panel']=dict(source=walk_record['output'],samples=257*len(chosen),largest_mm=max(probe.values()),profiles=probe)
disable(new);disable(old)
stage.cleanup()
assert not library.exists()
assert not hasattr(bpy.types,'PJDUET_PT_director')and not hasattr(bpy.types.WindowManager,'pj_duet')
assert not hasattr(bpy.types,'TW_PT_town')and not hasattr(bpy.types.WindowManager,'tw_choices')
assert bpy.ops.wm.open_mainfile(filepath=str(file),load_ui=False,use_scripts=False)=={'FINISHED'}
assert not bpy.data.libraries and len(bpy.data.actions)==6
ctx.scene.frame_set(408)
proof['uninstalled']=True
proof['source_removed']=True
proof['reopened_max_mm']=max(ensure(bpy.data.objects[n],p)for n,p in prev.items())
assert proof['reopened_max_mm']<.04
proof['coexistence']=True
proof['rigs_reopened']=len(prev)
proof['verified']=True
print('VERIFIED',proof)
(qa/('Installer-extracted.json' if os.environ.get('PLAYER') else 'Installer-precision.json' if 'DIRECTOR_LIBRARY'in os.environ else 'Installer.json')).write_text(json.dumps(proof,indent=1))

