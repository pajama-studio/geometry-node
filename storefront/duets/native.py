"""Assemble independent native duet scenes with the original rigs and sparse control curves."""
from pathlib import Path
import sys,os,json,time,hashlib,math
from collections import defaultdict
import bpy,numpy as np
from mathutils import Vector
sys.path.insert(0,str(Path(os.environ['D'])/'town-at-work'))
from studio import ctx,studio,setup_view,clean,camera
from exchange import snapshot
folder=Path(os.environ['QA']).parent/'Duet-Examples'
base=Path(os.environ['TW'])/'Readback/Town-at-Work'
qa=Path(os.environ['QA'])
dest=Path(os.environ.get('DUET_NATIVE',folder/'Duets.blend'))
duos=json.loads((qa/'Exports.json').read_text())
start_index=16 if os.environ.get('STORY_SHEET')=='1'else 0
scenes=duos['cases'][start_index:duos['summary']['presets']]
assert len(scenes)==(34 if start_index else 16)
roles=json.loads((base/'Catalogue.json').read_text())['roles']
limits=json.loads((qa/'Envelope.json').read_text())['actors']
def digest(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def name(i,row):return '%02d | '%i+row['title']
def cycle(actor,shift):
    # Preserve all Bezier handles, including the two ends. Repeat the original outside its range.
    action=actor.animation_data.action
    bag=action.layers[0].strips[0].channelbags[0]
    assert not actor.animation_data.nla_tracks and len(action.slots)==1
    worst=0
    for ch in bag.fcurves:
        assert tuple(ch.range())==(1.,97.) and not ch.modifiers
        checks=[(t,ch.evaluate(t)) for t in [1.+t*.5 for t in range(193)]]
        assert abs(checks[0][1]-checks[-1][1])<1.e-6
        if not shift:continue
        values=[(k.co.copy(),k.handle_left.copy(),k.handle_right.copy())for k in ch.keyframe_points]
        for k,(p,a,b)in zip(ch.keyframe_points,values):
            k.handle_left_type=k.handle_right_type='FREE'
            k.co=(p.x+shift,p.y)
            k.handle_left=(a.x+shift,a.y)
            k.handle_right=(b.x+shift,b.y)
        m=ch.modifiers.new(type='CYCLES')
        m.mode_before='REPEAT';m.mode_after='REPEAT'
        ch.update()
        for t,v in checks:
            dt=(t+shift-1)%96+1
            worst=max(worst,abs(ch.evaluate(dt)-v))
    assert worst<2e-6,(actor.name,worst)
    return dict(action=action.name,curve_count=len(bag.fcurves),max_curve_delta=worst,keys_per_curve=len(bag.fcurves[0].keyframe_points))
def bring(role,turn,offset,delay):
    file=base/role['motion_file']
    assert digest(file)==limits[role['number']-1]['motion_sha256']
    with bpy.data.libraries.load(str(file),link=False) as (src,dst):
        assert role['code']in src.collections
        dst.collections=[role['code']]
    group=dst.collections[0]
    assert group.name==role['code'] and len(group.objects)==11
    ctx.scene.collection.children.link(group)
    actor=group.objects[role['code']]
    assert actor.type=='ARMATURE' and len(actor.pose.bones)==68
    actor.location=(offset,0,0)
    actor.rotation_euler.z=math.radians(turn)
    actor['Cue offset in frames']=delay
    actor['Turn toward centre in degrees']=turn
    stats=cycle(actor,delay)
    for pb in actor.pose.bones:
        if pb.custom_shape:
            assert not pb.custom_shape.users_collection
    return actor,stats
# Front-on a spoon can project onto a mouth and a flag can cover an eye.
# Chosen after comparing each two-shot. All root positions and keyframes stay fixed.
view_degrees={1:-38,3:6,5:18,7:22,9:-12,14:-18,16:-9}
if start_index:
    view_degrees={int(k):v for k,v in json.loads((qa/'Yaw.json').read_text()).items()}
    assert sorted(view_degrees)==list(range(17,51))
def shot(i):
    a=math.radians(view_degrees.get(i,0))
    return (9*math.sin(a),-9*math.cos(a),1.42)
def fit(performers,i):
    # Project the complete performance to find a single locked camera, including props and soles.
    az=math.radians(view_degrees.get(i,0))
    cs,sn=math.cos(az),math.sin(az)
    up=np.asarray(Vector((-1.42*sn,1.42*cs,9)).normalized())
    right=np.asarray([cs,sn,0.])
    low=np.full(2,np.inf);high=-low
    minimum=np.inf
    for f in range(1,97):
        ctx.scene.frame_set(f)
        edges=[]
        for side,r in enumerate(performers):
            samples=snapshot(r)
            assert len(samples)==10
            pts=np.concatenate(list(samples.values()))
            uv=pts@up
            xy=pts@right
            low=np.minimum(low,(xy.min(),uv.min()))
            high=np.maximum(high,(xy.max(),uv.max()))
            edges.append(pts[:,0].min() if side else pts[:,0].max())
        minimum=min(minimum,edges[1]-edges[0])
    assert minimum>.1199
    mid=(high+low)*.5;sizes=high-low
    width=max(sizes[0]*1.177,sizes[1]*1.168*1.42857143)
    return (float(mid[0]*cs),float(mid[0]*sn),float(mid[1]/up[2])),float(width),float(minimum),list(map(float,sizes))
def intro(records):
    start=bpy.data.texts.new('START HERE')
    start.write("""DUETS   /   TOWN AT WORK      •      PAJAMA MINIATURES

Use the Scene selector in the top bar to switch between the saved
pairings. Press Space to play the loop. The two timeline markers show
each performer's cue. The camera, paper floor and lights are part of
each Blender scene. They are absent from the GLBs.

Play frames 1–96 at 24 fps. Frame 97 repeats the opening pose.
A is on the left. B on the right enters early or late through a shift
of the original control keys. A Cycles modifier on each shifted curve
wraps the action before and after its key range. The notes below are
ideas for staging. They describe off-camera events and imagined places.

For a timing change, select B's armature in the Outliner. Open the
Dope Sheet in Action Editor mode, disable Only Show Selected if needed,
and show the whole action with Home. Select all its keys and move them
with G, X and a frame count. Include keys outside the playback range.
Keep the first and last key 96 frames apart with matching values.

For a pose change, select either armature. Enable Overlays and Bones in
the viewport, then enter Pose Mode. The hands, feet, elbow and knee
poles and Carry controls are the same as in Town at Work. Preserve the
IK slider settings on these actions. Curve handles on the shifted take
are free to retain their original shape. Check tangents, finger contact
and the loop join after editing. Faces are fixed. No add-on is required.
The original pack contains neutral poses, matching tools and walk cycles.

""")
    for s in records:
        start.write(s['scene']+'\n'+s['cue']+'\n'+s['story']+'\n\n')
    for scr in bpy.data.screens:
        for area in scr.areas:
            if area.type=='TEXT_EDITOR':area.spaces.active.text=start
def localize():
    # Blender records an append-history path on imported data blocks. A local copy
    # drops the weak reference as well as making all data independently editable.
    old=[]
    for source in [bpy.data.materials,bpy.data.meshes,bpy.data.armatures,bpy.data.collections]:
        for block in list(source):
            if not block.library_weak_reference:continue
            if not block.users:old.append(block);continue
            label=block.name
            dst=block.copy()
            assert not dst.library_weak_reference
            block.name='Transient source'
            dst.name=label
            block.user_remap(dst)
            old.append(block)
    bpy.data.batch_remove(ids=old)
    ctx.view_layer.update()
    assert not any(r.library_weak_reference for source in [bpy.data.materials,bpy.data.meshes,bpy.data.armatures,bpy.data.collections]for r in source)
    print('LOCAL',len(old),len(bpy.utils.blend_paths(absolute=False)),flush=True)
def build(limit=16):
    clean()
    stats=[];start=time.monotonic()
    assert len({row[k]for row in scenes for k in ('left','right')})==2*len(scenes)
    for i,row in enumerate(scenes[:limit],start_index+1):
        title=name(i,row)
        if i==start_index+1:s=ctx.scene;s.name=title
        else:s=bpy.data.scenes.new(title);ctx.window.scene=s
        s.unit_settings.system='METRIC';s.unit_settings.length_unit='METERS'
        s.render.fps=24;s.render.fps_base=1;s.frame_start=1;s.frame_end=96;s.sync_mode='FRAME_DROP'
        s.frame_set(1)
        x=row['stage']['mm']/2000
        a,b=[roles[row[k]-1]for k in ('left','right')]
        first,result1=bring(a,row['angle'],-x,0)
        second,result2=bring(b,-row['angle'],x,row['delay'])
        fa=a['frame'];fb=(b['frame']-1+row['delay'])%96+1
        cue='A    %s   /   %s   /   %02d     +     B    %s   /   %s   /   %02d'%(a['person'],a['job'],fa,b['person'],b['job'],fb)
        for frame,side,role in [(fa,'A',a),(fb,'B',b)]:
            s.timeline_markers.new(side+' | '+role['moment'],frame=frame)
        s['Direction']=row['story'];s['Cues']=cue;s['Spacing in mm']=row['stage']['mm']
        target,width,gap,spans=fit([first,second],i)
        palette='Parchment'if i%3==0 else 'WarmPaper' if i%3==1 else 'Paper'
        studioGroup=studio(target,shot(i),width,base=-.0002,paper=palette,w=1600,h=1120,lightsize=4.68)
        studioGroup.name='Studio %02d | '%i+row['title']
        s.camera.name='Camera %02d | '%i+row['title']
        s.camera.data.name='Lens %02d'%i
        s.render.filepath='//Render/Duet-%02d-'%i
        s.frame_set(min(fa,fb))
        setup_view()
        for obj in studioGroup.objects:
            obj.hide_set(True)
        ctx.view_layer.objects.active=second;second.select_set(True)
        for scr in bpy.data.screens:
            for area in scr.areas:
                if area.type=='VIEW_3D':
                    v=area.spaces.active
                    v.overlay.show_bones=False;v.overlay.show_outline_selected=False
                    if hasattr(v.overlay,'show_cursor'):v.overlay.show_cursor=False
        stats.append(dict(scene=title,cue=cue,story=row['story'],actor_a=result1,actor_b=result2,camera_target=target,
                          frame_width=width,yaw=view_degrees.get(i,0),size=spans,gap_m=gap,actor_a_frame=fa,actor_b_frame=fb,glb=row['name']))
        print('ASSEMBLED',i,title,round(width,3),round(gap,4),round(time.monotonic()-start,1),flush=True)
    ctx.window.scene=bpy.data.scenes[stats[0]['scene']]
    ctx.scene.frame_set(stats[0]['actor_a_frame'])
    intro(stats)
    # Share exact copies of palette materials and viewport widgets across the appended collections.
    choices={}
    for m in list(bpy.data.materials):
        if not m.get('tw_pigment'):continue
        namekey=m.get('tw_key',m.name.split('.')[0])
        token=(namekey,m.get('tw_pigment'),tuple(m.diffuse_color),tuple(sorted(x.bl_idname for x in m.node_tree.nodes)))
        if token not in choices:choices[token]=m
        else:m.user_remap(choices[token])
    shapes={}
    for obj in list(bpy.data.objects):
        if not obj.name.startswith('TW control |')or obj.users_collection:continue
        token=(obj.name.split('.')[0],obj.type)
        if token not in shapes:shapes[token]=obj
        else:obj.user_remap(shapes[token])
    localize()
    ctx.preferences.filepaths.save_version=0
    assert bpy.ops.wm.save_as_mainfile(filepath=str(dest),compress=True)=={'FINISHED'}
    print('SAVED',dest.name,dest.stat().st_size,digest(dest))
    (qa/('Native.json'if limit==len(scenes) else 'Native-pilot.json')).write_text(json.dumps(dict(source=duos['summary']['shas'],file=dest.name,sha256=digest(dest),bytes=dest.stat().st_size,scenes=stats),indent=1))
if __name__=='__main__':build(int(os.environ.get('DUET_LIMIT',str(len(scenes)))))

