"""Joint-space acting. The motion is authored on the same native controls a buyer can edit."""
import os,sys,json,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from production import *
from mathutils import Quaternion
from controls import activate,set_switch,changes,side
from beats import cards
from town_at_work import pose_reset
def euler3(v):
    return Euler(tuple(radians(x) for x in v),'XYZ').to_quaternion()
def mm(a):return Vector(a)*.001
def rot(bone,quat):
    v=bone.bone.matrix_local.to_quaternion()
    bone.rotation_mode='QUATERNION'
    q=v.inverted()@quat@v
    if q.w<0:q.negate()
    bone.rotation_quaternion=q
def offset(bone,vector):
    bone.location=bone.bone.matrix_local.to_3x3().inverted()@Vector(vector)
def local(bone,x,y,z):
    bone.rotation_mode='QUATERNION';bone.rotation_quaternion=euler3((x,y,z))
def controls_for(p):
    names=['Hips','Spine','Chest','Head','Neck','Foot.IK.L','Foot.IK.R','Knee.pole.L','Knee.pole.R']
    if p.fit=='B':names+=['Carry']
    else:
        k=side(-p.hand)
        names+=['Hand.IK'+side(p.hand)]+[label+k for label in ('UpperArm','Forearm','Hand','Curl','Index.01','Thumb.02')]
    return names
def ready(r,p):
    pose_reset(ctx,r)
    for s in [-1,1]:
        suff=side(s)
        set_switch(r,'Arm IK'+suff,1 if p.hand in (0,s)else 0)
        set_switch(r,'Leg IK'+suff,1)
    changes()
def act(r,card,alpha=(1,1,1,1,1,1),variation=(0,0,0,0),update=True):
    p=entries[card.n-1]
    W,T,H,C,F,S=alpha
    vlook,vdip,vtilt,vswing=variation
    bones=r.pose.bones
    t=bones['Hips']
    dx,dy,lower=card.hips
    move=mm((dx,dy,-lower))*W
    offset(t,move)
    pitch,lean,sway=card.torso
    rot(t,euler3((.16*pitch*W,.19*lean*W,.29*sway*W)))
    rot(bones['Spine'],euler3((.49*pitch*T,.45*lean*T,.44*sway*T)))
    rot(bones['Chest'],euler3((.35*pitch*T,.36*lean*T,.27*sway*T)))
    nod,cant,turn=card.eyes
    look=(nod*H+vdip,cant*H+vtilt,turn*H+vlook)
    rot(bones['Neck'],euler3([x*.21 for x in look]))
    rot(bones['Head'],euler3([x*.79 for x in look]))
    # Nodding pivots about the upper neck. Tuck the chin while sliding
    # the skull a little higher so collars and beards can pass one another.
    clean_angle=max(0.,look[0]+.48*abs(look[1])-5.)
    height=.00129*clean_angle
    if p.expression=='beard':height+=.00148*min(19,clean_angle)
    offset(bones['Head'],(0,min(.015,height*.276),height))
    cargo=card.cargo
    pivot=Vector((0,0,1.163))
    name='Carry' if p.fit=='B' else 'Hand.IK'+side(p.hand)
    ctrl=bones[name]
    position=ctrl.bone.head_local
    yaw=sway*(.29*W+.71*T)
    base=euler3((0,0,yaw))
    d=mm(cargo[:3])*C
    displacement=move+Vector((lean*.0062*T,-pitch*.0063*T,0))
    dest=base@((position-pivot)+d)+pivot+displacement
    offset(ctrl,dest-position)
    rot(ctrl,base@euler3([degree*C for degree in cargo[3:]]))
    if p.hand:
        s=-p.hand;tail=side(s)
        a,b,c,d,f=card.gesture
        rot(bones['UpperArm'+tail],euler3((-a*F,-s*b*F*.63,s*b*F*.59)))
        local(bones['Forearm'+tail],c*F,0,0)
        local(bones['Hand'+tail],vswing*.33,(d*F+vswing)*s,0)
        local(bones['Curl'+tail],f*F,0,0)
        local(bones['Index.01'+tail],-f*.38*F,0,0)
        local(bones['Thumb.02'+tail],-f*.22*F,0,0)
    sign,x,y,z=card.step
    for s in (-1,1):
        index=side(s);foot=bones['Foot.IK'+index];pole=bones['Knee.pole'+index]
        d=mm((x,y,z))*S if sign==s else Vector()
        offset(foot,d)
        rot(foot,euler3(((5 if y>=0 else -8)*S if sign==s else 0,0,sign*8*S if sign==s else 0)))
        offset(pole,d*.47+Vector((lean*.0032*T+dx*.0003*W,-.021*W,.001)))
    if update:changes()
def maximum(p):
    g=p.matrix.to_quaternion()
    return g.angle
def monitor(r,p,with_mesh=True):
    from inspect_model import inspect
    graph=ctx.evaluated_depsgraph_get()
    bones=r.pose.bones
    def hand(e):
        return (bones[e].head-bones[e[:4]+'.IK'+e[-2:]].head).length*1000
    tips=['Foot.L','Foot.R']
    tips+=['Hand'+side(p.hand)]if p.hand else ['Hand.R','Hand.L']
    errs={b:round(hand(b),4) for b in tips}
    out={'ik':errs}
    if with_mesh:
        f=inspect(r,True)
        out['loose']=f['loose'];out['folds']=f['folds'];out['marks']=f['first_fold']
        out['grip']=f['grip']
        out['contacts']=[k for k in f['contact_pairs']if (('hand' in k and not any(s in k for s in ['Sleeves','Equipment'])) or ('Equipment' in k and 'hand' not in k)) or 'Sleeves' in k and ('Face' in k or 'Trousers' in k)]
        s=snapshot(r)['Shoes']
        out['sole']=round(float(min(s[:,2]))*1000,4)
    return out
def sample(ids,rendered=True):
    clean()
    roots=[]
    for i,n in enumerate(ids):
        p=entries[n-1]
        root=person(p,col(p.code),((i-(len(ids)-1)/2)*1.294,0,0),0,True)
        ready(root,p);act(root,cards[n])
        row=monitor(root,p)
        print('ACT',p.code,str(row)[:400],flush=True)
        roots.append(root)
    if rendered:
        studio((0,-.13,1.014),(0,-7.36,1.647),1.27*len(ids),-.0004,'Parchment',574*len(ids),1020,6.1)
        render(os.getenv('NAME','Act-study'),13,WORK/'proof')
if __name__=='__main__':sample(list(map(int,sys.argv[sys.argv.index('--')+1:])),not os.getenv('CHECK_ONLY'))

