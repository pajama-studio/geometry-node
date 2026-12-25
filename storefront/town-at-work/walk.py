"""A measured walking cycle per actor. Bake local controls with no root motion."""
import sys,os,math,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from timeline import *
from rhythm import ease,curve
from itertools import groupby

LENGTH=32
WALKS=KIT/'Walk-Cycles.blend'
SAMPLES=WORK/'footsteps'
def stride(p):
    # Shorter steps with a shoulder-bound load, longer with a single free hand.
    return {'A':.824,'B':.778,'C':.864,'D':.806}[p.fit]+.036*math.sin(p.id*1.78)
def travel(p):
    return stride(p)*p.height
def name(p):return '%03d | Walk - '%(p.id+1)+p.role
def floor_patch(r):
    obs=next(o for o in r.children if o['tw_layer']=='Shoes')
    soles={}
    for s in (-1,1):
        ctrl=r.pose.bones['Foot.IK'+side(s)]
        local=ctrl.bone.head_local
        soles[s]=[v.co-local for v in obs.data.vertices if v.co.x*s>0 and v.co.z<.058]
    return soles
def footfall(p,sole,sign,phase):
    # The supporting foot travels backwards in local space at exactly the
    # advertised forward speed. Roll from the actual heel to the actual toe.
    swing=ease((phase-.5625)/.4375)
    heel=-9*(1-ease(phase/.09375)+ease((phase-.76)/.231))
    push=31*curve(phase,.40625,.572,.65,.845)
    degrees=push+heel
    turn=euler3((degrees,0,0))
    mat=turn.to_matrix()
    best=min((mat@a).z for a in sole)
    # With feet flat, the contact offset is zero. While rolling, keep the
    # outline of the heel or toe in contact with the path.
    ground=Vector((0,-.157 if degrees>0 else .094,-.124))
    correction=ground-mat@ground
    movement=(phase-.28125-swing)*stride(p)
    air=max(0.,math.sin(max(0.,phase-.5625)/.4375*math.pi))**1.44
    lift=.047*air*(1-.25*math.cos(math.pi*(1-phase)/.4375))
    loc=Vector((sign*(.121+.009*air),movement+correction.y,-best+lift))
    return loc,turn
def tick(r,p,soles,frame):
    phase=((frame-1)%LENGTH)/LENGTH
    u=phase*TAU
    sway=sin(u-.20)
    twice=cos(2*u-.41)
    step=cos(u-.18)
    # Weight over the supporting leg, highest in mid-stance.
    x=.047*sway
    motion=Vector((x,.003*sin(u*2),-.054-.023*twice))
    bones=r.pose.bones
    offset(bones['Hips'],motion)
    rot(bones['Hips'],euler3((1.1,2.2*sway,-5.25*step)))
    rot(bones['Spine'],euler3((1.6+.71*twice,-.9*sway,5.4*step)))
    rot(bones['Chest'],euler3((.6,-1.73*sway,4.91*step)))
    rot(bones['Neck'],euler3((-.87*twice,.19*sway,-1.28*step)))
    rot(bones['Head'],euler3((-1.5+1.3*sin(u*2+.52),1.8*sway,-3.3*step+1.6*cos(u+p.id*.946))))
    for s in (-1,1):
        angle=(phase+(.5 if s==-1 else 0))%1
        v,q=footfall(p,soles[s],s,angle)
        f=bones['Foot.IK'+side(s)]
        offset(f,v-f.bone.head_local);rot(f,q)
        k=bones['Knee.pole'+side(s)]
        offset(k,Vector((x*.39,.054*cos(angle*TAU),.036*cos(angle*TAU))))
    # Both wrists travel with the level carrier on tray poses.
    ctrl=bones['Carry'] if p.fit=='B' else bones['Hand.IK'+side(p.hand)]
    base=ctrl.bone.head_local
    yaw=euler3((0,0,3.4*step))
    lift=.006*twice+.009*sin(u+.21*p.id)
    lag=cos(u+.192)*p.hand
    free={'A':.016,'B':0,'C':.021,'D':.034}[p.fit]
    margin={'A':.008,'B':.011,'C':.018,'D':.057}[p.fit]
    if p.id+1 in (10,42,78,89):margin=.084
    d=Vector((p.hand*margin-.006*sway,lag*free-.015,lift))
    if p.fit=='D':d.z+=.023;d.y-=.016*p.hand*step
    pivot=Vector((0,0,1.15))
    offset(ctrl,motion+(yaw@(base+d-pivot))+pivot-base)
    tilt=(3.8 if p.fit=='D' else 2.4 if p.fit=='C' else 1.4)
    clearance=21 if p.id+1==42 else 14 if p.id+1 in (10,78,89) else 6 if p.fit=='D' else 0
    rot(ctrl,yaw@euler3((lag*tilt,sway*tilt*.36,p.hand*clearance)))
    if p.hand:
        s=-p.hand;k=side(s)
        # A hanging sleeve can swing much further than an open conversational hand.
        a,spread,bend,wrist,sw={'w':(-27,7,-43,22,10),'o':(-10,6,-18,18,12),'g':(-18,8,-31,13,13),'d':(4,3,7,8,16)}[p.action]
        raise_arm=a-sw*s*math.cos(u+.03)
        spread+=1.8*sway*s
        rot(bones['UpperArm'+k],euler3((-raise_arm,-s*spread*.63,s*spread*.59)))
        local(bones['Forearm'+k],bend-4*s*math.cos(u-.46),0,0)
        local(bones['Hand'+k],2*step,(wrist+4*sin(u+.21))*s,0)
        local(bones['Curl'+k],3+2.4*step,0,0)
        local(bones['Index.01'+k],-2.1*step,0,0)
        local(bones['Thumb.02'+k],-.82*step,0,0)
def record(r):
    p=entries[r['tw_number']-1]
    ready(r,p)
    soles=floor_patch(r);data=defaultdict(lambda:defaultdict(list))
    for f in range(1,LENGTH+2):
        tick(r,p,soles,f)
        for lab in controls_for(p):
            b=r.pose.bones[lab]
            for field in ('location','rotation_quaternion'):
                value=tuple(getattr(b,field))
                data[lab][field].append(value)
    active={}
    for bone,paths in data.items():
        active[bone]={}
        for field,values in paths.items():
            zero=(0,)*3 if field=='location' else (1,0,0,0)
            if any(v!=zero for v in values):active[bone][field]=values
    SAMPLES.mkdir(parents=True,exist_ok=True)
    (SAMPLES/(p.code+'.json')).write_text(json.dumps(active,separators=(',',':')))
    return active
def create_action(r,p):
    data=json.loads((SAMPLES/(p.code+'.json')).read_text())
    a=bpy.data.actions.new(name(p))
    a.use_fake_user=True
    r.animation_data.action=a
    for lab,props in data.items():
        b=r.pose.bones[lab];b.rotation_mode='QUATERNION'
        for field,values in props.items():
            for f,v in enumerate(values,1):
                setattr(b,field,v);b.keyframe_insert(data_path=field,frame=f,group=lab)
    assert r.animation_data.action==a and len(a.slots)==1
    for fc in curves(r):
        for k in fc.keyframe_points:
            k.interpolation='BEZIER'
            k.handle_left_type=k.handle_right_type='AUTO_CLAMPED'
        fc.update()
    a['tw_number']=p.id+1
    a['tw_end']=LENGTH+1
    a['tw_stride_m']=round(travel(p),7)
    a['tw_note']='Walk in place. Move along local -Y %.4f m per 32 frames at 24 fps.'%travel(p)
    a.asset_mark()
    a.asset_data.author='Pajama Miniatures'
    a.asset_data.description=a['tw_note']+' Use with '+p.code+'.'
    a.asset_data.tags.new('Locomotion')
    a.asset_data.tags.new('Town at Work')
    a.asset_data.tags.new(p.role)
    return a
def assign(r,action):
    p=entries[r['tw_number']-1]
    assert action['tw_number']==p.id+1
    r.animation_data.action=None
    ready(r,p)
    r.animation_data.action=action
    r.animation_data.action_slot=action.slots[0]
    r['tw_motion']=action.name
    r['tw_stride_m']=round(travel(p),7)
    ctx.view_layer.update()
def load_walks(roots):
    with bpy.data.libraries.load(str(WALKS),link=False)as (origin,requested):
        requested.actions=[name(entries[r['tw_number']-1])for r in roots]
    for r,a in zip(roots,requested.actions):assign(r,a)
    fps(LENGTH)
def collect(groups):
    for t in groups:
        roots=open_roles(t)
        for r in roots:record(r)
        print('Footsteps',t,flush=True)
def build():
    roots=open_roles(0)
    fps(LENGTH)
    create=roots[0]
    for p in entries:create_action(create,p)
    for i,r in enumerate(roots):
        p=entries[r['tw_number']-1]
        assign(r,bpy.data.actions[name(p)])
        r.location=((i-1.5)*1.217,0,0)
        r.rotation_euler.z=radians(43 if i%2 else 32)
    manual('Footsteps','Press Space. Four of the 100 in-place walks are on display.\nEach action fits its matching numbered character. The steps are 32 frames\nlong. Frame 33 is a copy of frame 1. For travel along a path, move the\ncharacter along its local -Y axis. The distance per cycle is listed in\nSTART.html, Catalogue.csv and in the action property tw_stride_m.\n\n')
    camera((0,-.08,.853),(0,-7.38,1.036),5.04,2304,1152)
    ctx.scene.name='Footsteps'
    ctx.scene.frame_set(5)
    ctx.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(WALKS),compress=True)
if __name__=='__main__':
    args=sys.argv[sys.argv.index('--')+1:]
    if args[0]=='collect':collect(list(map(int,args[1:]))or range(1,11))
    if args[0]=='build':build()

