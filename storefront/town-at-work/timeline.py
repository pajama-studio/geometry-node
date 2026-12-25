"""Town at Work | editable motion studies with a clean return to the bind pose."""
import os,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from acting import *
from rhythm import cue_at,keys,peak
import library
from dataclasses import replace
from collections import defaultdict
from math import pi, sin,cos

def fps(ends=96):
    s=ctx.scene
    s.frame_start=1;s.frame_end=ends;s.frame_set(1)
    s.render.fps=24;s.render.fps_base=1
    s.sync_mode='FRAME_DROP'

def curves(o):
    a=o.animation_data.action
    return a.layers[0].strips[0].channelbags[0].fcurves
def linear(o):
    for fc in curves(o):
        for k in fc.keyframe_points:k.interpolation='LINEAR'
        fc.update()

def key_motion(r,card,samples=None,end=97,title=None,style=None):
    """Keep keyframes on the animator's controls, allowing gesture edits in the Dope Sheet."""
    p=entries[card.n-1]
    ready(r,p)
    if samples is None:samples=[(f,cue_at(card,f)) for f in keys(card)]
    rb=r.pose.bones
    record=defaultdict(list)
    channels=controls_for(p)
    for frame,values in samples:
        act(r,card,*values,update=False)
        if style is not None:style(r,frame,values)
        for name in channels:
            for path in ('location','rotation_quaternion'):
                record[(name,path)].append(tuple(getattr(rb[name],path)))
    varied=[(a,b) for (a,b),values in record.items() if any(v!=values[0] for v in values[1:])]
    for name,attr in varied:
        b=rb[name]
        for (f,values),data in zip(samples,record[(name,attr)]):
            setattr(b,attr,data)
            b.keyframe_insert(data_path=attr,frame=f,group=name)
    a=r.animation_data.action
    a.name='%03d | '%card.n+(title or card.title)
    a['tw_number']=card.n
    a['tw_note']=card.note
    a['tw_end']=end
    for c in curves(r):
        for key in c.keyframe_points:
            key.interpolation='BEZIER'
            key.handle_left_type=key.handle_right_type='AUTO_CLAMPED'
        c.update()
    r['tw_motion']=a.name
    r['tw_tempo']=card.timing
    ctx.view_layer.update()
    return a

def manual(headline,body=''):
    start=bpy.data.texts.get('START HERE') or bpy.data.texts.new('START HERE')
    start.clear()
    start.write('Town at Work   /   '+headline+'\n\n'+body+'\n'+library.GUIDE)

def play(n):
    roots=open_roles(n)
    fps()
    tips=[]
    for root in roots:
        root.location.x*=1.335
        root.location.y*=1.289
        number=root['tw_number']
        c=cards[number]
        a=key_motion(root,c)
        tips.append('%s   /   %s\n   %s\n'%(root.name,c.title,c.note))
        print('Keyed',a.name,flush=True)
    camera((0,-.09,.945),(0,-7.21,4.68),7.993,2048,1536)
    manual('Working moments\n\nPress Space to play frames 1 to 96. Frame 97 matches frame 1.\nThe feet and working hands use IK. Leave their switches on during playback.\nThe Teams folder contains the same actors without keyframes.\n\n','\n'.join(tips))
    ctx.scene.frame_set(1)
    ctx.preferences.filepaths.save_version=0
    dst=KIT/'Motions'/(team(n)+'.blend')
    dst.parent.mkdir(parents=True,exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(dst),compress=True)

def read_clip(n):
    file=KIT/'Motions'/(team(n)+'.blend')
    bpy.ops.wm.open_mainfile(filepath=str(file))
    ctx.view_layer.update()
    return sorted([o for o in ctx.scene.objects if o.type=='ARMATURE'],key=lambda r:r.name)
if __name__=='__main__':
    for n in list(map(int,sys.argv[sys.argv.index('--')+1:])) or range(1,11):
        play(n)

