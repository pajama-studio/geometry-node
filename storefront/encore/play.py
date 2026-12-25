# SPDX-License-Identifier: GPL-3.0-or-later
"""Stage two original takes. All objects are internal. One second = 24 frames."""
import sys, os
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from setting import *
from math import sin,cos
from mathutils import Vector
def storycard(n):
    c=cards[n]
    if n==59:return replace(c,title='Hold the thought',note='Mabel leans closer, checks the tray and catches Sam playing along.',timing='Counterbalance',
        hips=(54,16,62),torso=(14,7,10),eyes=(26,0,9),cargo=(-38,17,23,1,-1,-7),step=(0,0,0,0))
    return replace(c,title='Copycat',note='Sam tries the trick with one boot. The kitten gets the last word.',timing='Echo',
        hips=(78,13,55),torso=(7,-7,-12),eyes=(28,0,-18),cargo=(43,-19,28,3,3,9),step=(-1,-48,-96,122))

def perform(c,f):
    t=f-1
    def hit(a,b,d,e):return beat(f,a,b,d,e)
    idle=sin(TAU*t/108);sigh=sin(TAU*t/72);breath=(1-cos(TAU*t/72))*.5
    if c.n==59:
        alert=hit(4,23,44,78)
        reach=hit(27,51,62,100)
        settle=hit(48,56,61,78)
        glance=hit(69,89,94,113)
        waiting=hit(97,114,135,176)
        startled=hit(121,128,131,148)
        admire=hit(139,158,174,200)
        nod=hit(157,166,168,179)
        echo=hit(171,189,193,212)
        # Small dip, a sharper rebound kept out of the tray, then a look at Sam.
        W=.045*breath+.29*alert+.666*reach-.119*settle+.63*waiting-.52*startled+.11*admire+.37*echo
        T=.025*breath+.29*alert+.692*reach-.08*settle+.61*waiting-.641*startled+.251*admire+.25*echo
        yaw=9*alert+13*reach+28*glance+12*waiting-6*startled+39*admire+9*echo+2.3*idle
        pitch=13*alert+17*reach+7*settle-8*glance+20*waiting-13*startled-7*admire+13*nod+11*echo+1.2*sigh
        tilt=-10*alert+6*reach+8*glance-8*waiting+6*startled+14*admire-9*echo+1.25*sigh
        C=.25*alert+.71*reach+.32*settle+.81*waiting+.69*startled+.13*admire+.12*echo
        return (W,T,0,C,0,0),(yaw,pitch,tilt,0)
    # Sam is still looking across the water when Mabel notices the paw.
    wait=hit(6,16,28,47);turn=hit(31,50,68,92)
    imitate=hit(51,70,82,106);listen=hit(77,95,110,139)
    lean=hit(108,119,128,146);prepare=hit(117,139,161,192)
    toe=hit(128,146,153,165)+.34*hit(166,172,174,181)
    tag=hit(129,142,151,173)
    caught=hit(148,162,169,187);proud=hit(177,191,194,215)
    W=.038*breath+.11*turn+.18*imitate+.12*listen+.95*prepare-.09*tag-.16*caught+.08*proud
    T=.03*breath-.15*wait+.63*turn+.157*imitate+.39*listen+.647*lean+.79*prepare-.233*tag-.678*caught+.16*proud
    yaw=20*wait-11*turn-8*imitate-7*listen-11*lean-14*prepare-17*caught-6*proud+1.5*idle
    pitch=-6*wait+29*turn+8*imitate+18*listen+13*lean+17*prepare-21*caught+12*proud+2*sigh
    tilt=3*wait-9*turn+18*imitate-7*listen+9*lean-12*prepare-4*tag+6*caught+4*proud+1.8*idle
    C=.15*wait+.538*turn+.115*imitate+.352*listen+.15*lean+.685*prepare+.35*tag-.22*caught
    return (W,T,0,C,0,toe),(yaw,pitch,tilt,0)

def accents(r,f,v):
    # Adjust both wrists together. Mabel keeps the tray horizontal while she bows.
    n=r['tw_number'];b=r.pose.bones['Carry']
    t=f-1;sigh=sin(TAU*t/72)
    if n==59:
        settle=beat(f,43,56,61,74);surprise=beat(f,120,127,131,146)
        b.location+=b.bone.matrix_local.to_3x3().inverted()@Vector((-.009*settle,0,.004*sigh+.031*settle+.042*surprise))
    else:
        tilt=beat(f,116,139,148,171)
        b.location+=b.bone.matrix_local.to_3x3().inverted()@Vector((.013*tilt,0,.033*tilt+.007*sigh))
        leg=r.pose.bones['Foot.IK.R']
        toe=v[0][-1]
        rot(leg,euler3((24*toe,4*toe,-14*toe)))

def human(k,x,y,az):
    c=storycard(k);p=entries[k-1]
    r=person(p,col(p.code),rigged=True)
    for tag in ('face','hair','wardrobe','trousers','tool_id'):r['tw_'+tag]=k
    r['tw_fit']=p.fit;r['tw_main_hand']=p.hand;r['tw_version']='1.0.0'
    r.location=(x,y,0);r.rotation_euler.z=radians(az)
    keys={*range(1,DUR+2,3),*range(119,149,2),40,45,70,92,169,191,DUR+1}
    key_motion(r,c,[(f,perform(c,f))for f in sorted(keys)],DUR+1,c.title,accents)
    print('Actor',r.name,len(keys),flush=True)
    return r

def views():
    studio((0,-.252,.856),(.42,-8.88,2.51),4.57,-.315,'LakePaper',1920,1080,4.375)
    s=ctx.scene;main=s.camera;main.name='A | The landing'
    g=main.users_collection[0]
    for title,target,d,zoom in [
        ('B | The wheel',(-.060,-.564,.276),(.233,-7.8,2.53),1.525),
        ('C | The glance',(0,-.063,1.351),(-.253,-9.876,1.54),2.718),
        ('D | Follow the boot',(.184,-.283,.398),(1.68,-8.66,2.86),2.324),
        ('E | The last word',(-.134,-.495,.29),(.91,-8.16,1.89),1.638)]:
        s.camera=put(g,title,main.data.copy());s.camera.data.name=title
        camera(target,d,zoom,1920,1080)
    s.camera=main
    return main

EDIT=[(1,'A','The landing'),(20,'B','Biscuit winds up'),(55,'A','A cautious audience'),(83,'C','The invitation'),(102,'E','Try again'),(132,'D','Copycat'),(155,'C','Caught'),(177,'A','The last word')]
def shot(f):
    return next(q[1]for q in EDIT[::-1]if q[0]<=f)
def cut():
    # Share the actual cast and f-curves. Only the cameras and timeline markers differ.
    wide=ctx.scene
    edit=wide.copy();edit.name='02 | One More Turn';edit.use_fake_user=True
    edit.timeline_markers.clear()
    for f,c,label in EDIT:
        cam=next(o for o in edit.objects if o.type=='CAMERA' and o.name.startswith(c+' |'))
        mark=edit.timeline_markers.new(label,frame=f)
        mark.camera=cam
    edit.camera=wide.camera
    edit.render.filepath='//Render/Cut-'
    edit.frame_set(1)
    wide.frame_set(144)
    assert len(set(edit.objects)-set(wide.objects))==0
    assert ctx.scene==wide
def make(test=False):
    clean();fps(DUR)
    ctx.scene.name='01 | The Landing'
    people=[human(*args)for args in [(59,-.891,.215,25),(66,.941,.222,-27)]]
    quay();boat()
    if not test:
        from biscuit import create
        create()
    views()
    for f,text in [(1,'A quiet landing'),(16,'Ears first'),(40,'First tap'),(57,'Steady the tray'),(78,'Copycat'),(101,'Just waiting'),(122,'And again'),(144,'One boot'),(162,'Caught'),(191,'Last word')]:
        ctx.scene.timeline_markers.new(text,frame=f)
    presentation(people)
    ctx.scene.frame_set(144)
    ctx.scene.render.filepath='//Render/One-More-Turn-'
    note=bpy.data.texts['START HERE'];note.clear()
    note.write((here/'Notes.txt').read_text() if (here/'Notes.txt').exists()else 'One More Turn\nPajama Miniatures\nSpace plays the timeline.')
    ctx.preferences.filepaths.save_version=0
    cut()
    bpy.ops.wm.save_as_mainfile(filepath=str(BLEND),compress=True)
    bpy.ops.wm.open_mainfile(filepath=str(BLEND),load_ui=False,use_scripts=False)
    print('Verified scenes',[(k.name,k.users,len(k.objects))for k in bpy.data.scenes],flush=True)
    assert {k.name for k in bpy.data.scenes}=={'01 | The Landing','02 | One More Turn'}
    assert ctx.scene.name=='01 | The Landing'

def switch(cam):
    s=ctx.scene
    c=next(ob for ob in s.objects if ob.type=='CAMERA' and ob.name.startswith(cam+' |'))
    s.camera=c
    return c
def render_views(when):
    s=ctx.scene
    s.render.use_persistent_data=True
    for code in when:
        tag,f=code[0],int(code[1:]);switch(tag);s.frame_set(f)
        render(code,int(os.getenv('SAMPLES','6')),WORKING/'proof',int(os.getenv('WIDTH','1152')),int(os.getenv('HEIGHT','648')))
if __name__=='__main__':
    args=sys.argv[sys.argv.index('--')+1:]
    if 'make' in args:make('test'in args)
    else:bpy.ops.wm.open_mainfile(filepath=str(BLEND),load_ui=False,use_scripts=False)
    if 'views'in args:render_views(args[args.index('views')+1:])

