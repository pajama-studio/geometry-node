"""Non-deforming native pose controls. Only built-in constraints and simple property drivers."""
from math import pi,atan2,radians
import math,bpy,os,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from mathutils import Matrix,Vector,Quaternion
from hands import FINGERS
from rigging import side,clear_pose,turn

def constraint(bone,target,kind,tip,name,local=False):
    c=bone.constraints.new(kind)
    c.name=name;c.target=target;c.subtarget=tip
    if local:c.owner_space='LOCAL';c.target_space='LOCAL'
    return c
def slider(root,prop,helptext):
    root[prop]=0.
    root.id_properties_ui(prop).update(min=0.,max=1.,soft_min=0.,soft_max=1.,default=0.,description=helptext)
def drive(root,prop,c):
    curve=c.driver_add('influence')
    d=curve.driver;d.type='AVERAGE'
    v=d.variables.new();v.name='switch';v.type='SINGLE_PROP'
    v.targets[0].id=root
    v.targets[0].data_path='["'+prop+'"]'
def set_switch(root,key,n):
    root[key]=float(n);root.update_tag()
def changes():
    bpy.context.view_layer.update()
def wraps(a):
    return (a+pi)%(2*pi)-pi
def rotation_error(bones,c):
    a,b=c['names'][:2]
    target=bones[a].bone.tail_local-bones[a].bone.head_local
    seen=bones[a].tail-bones[a].head
    direct=(bones[b].bone.tail_local-bones[a].bone.head_local).normalized()
    target=(target-direct*target.dot(direct)).normalized()
    seen=(seen-direct*seen.dot(direct)).normalized()
    return atan2(direct.dot(seen.cross(target)),seen.dot(target))
def add_bones(root,p):
    ctx=bpy.context
    ctx.view_layer.objects.active=root;root.select_set(True)
    bpy.ops.object.mode_set(mode='EDIT')
    ed=root.data.edit_bones
    inverse=[]
    new=[]
    def add(name,a,end,parent,group,axis):
        b=ed.new(name)
        b.head=a;b.tail=end;b.parent=ed[parent]
        b.use_deform=False;b.use_connect=False;b.align_roll(axis)
        new.append((name,group))
    try:
        # The tool carrier gives both wrist goals the same motion in two-hand poses.
        a=ed['Equipment'].head.copy()
        add('Carry',a,a+Vector((0,0,.145)),'Root','IK goals',Vector((0,-1,0)))
        for sign in [-1,1]:
            s=side(sign)
            for group,chain in [('Arm',('UpperArm','Forearm','Hand')),('Leg',('Thigh','Shin','Foot'))]:
                first,second,tip=names=tuple(t+s for t in chain)
                start=ed[first].head.copy();middle=ed[first].tail.copy();end=ed[second].tail.copy()
                axis=(end-start).normalized()
                out=(middle-start)-axis*(middle-start).dot(axis)
                # Pole placement uses the actual limb plane of each sculpt.
                assert out.length>.00001,(p.code,group,s)
                pole=middle+out.normalized()*(.399 if group=='Arm' else .48)
                pole_name=('Elbow' if group=='Arm' else 'Knee')+'.pole'+s
                ik_name=chain[2]+'.IK'+s
                parent='Carry' if group=='Arm' and p.fit=='B' else 'Root'
                add(pole_name,pole,pole+Vector((0,0,.095)),'Root','IK poles',Vector((0,-1,0)))
                add(ik_name,end,ed[tip].tail.copy(),parent,'IK goals',ed[tip].z_axis.copy())
                inverse.append(dict(names=names,goal=ik_name,pole=pole_name,prop=group+' IK'+s))
            palm=ed['Hand'+s]
            pos=palm.head.copy()+palm.z_axis.copy()*-.154
            add('Curl'+s,pos,pos+palm.y_axis.copy()*.089,'Hand'+s,'Finger controls',palm.z_axis.copy())
    finally:bpy.ops.object.mode_set(mode='OBJECT')
    for label in ('IK goals','IK poles','Finger controls'):root.data.collections.new(label)
    for name,label in new:
        bone=root.data.bones[name]
        root.data.collections[label].assign(bone)
        bone.color.palette='THEME09' if 'pole' in name else 'THEME03' if name.startswith('Curl') else 'THEME10'
    root.data.collections['Twist joints'].is_visible=False
    return inverse
def wire_object(name,points,edges):
    stored=bpy.data.objects.get(name)
    if stored:return stored
    me=bpy.data.meshes.new(name)
    me.from_pydata(points,edges,[]);me.update()
    o=bpy.data.objects.new(name,me)
    o.hide_render=True
    return o
def icon(k):
    from math import sin,cos,tau
    if k=='Pole':
        pts=[(.045,0,0),(0,.045,0),(-.045,0,0),(0,-.045,0),(0,0,-.045),(0,0,.045)]
        edges=[(i,(i+1)%4) for i in range(4)]+[(i,j) for i in range(4) for j in (4,5)]
    elif k=='Carry':
        pts=[(x,y,z) for z in (-.018,.018) for x,y in [(-.223,-.123),(.223,-.123),(.223,.123),(-.223,.123)]]
        edges=[(j+i,j+(i+1)%4) for j in (0,4) for i in range(4)]+[(i,i+4) for i in range(4)]
    elif k in ('Hand','Foot'):
        scale=.81 if k=='Hand' else 1.17
        pts=[(x*scale,y*scale,z*scale)for z in (-.046,.046) for x,y in [(-.087,-.023),(.087,-.023),(.085,.169),(-.085,.169)]]
        edges=[(j+i,j+(i+1)%4) for j in (0,4) for i in range(4)]+[(i,i+4) for i in range(4)]
    elif k=='Curl':
        pts=[(0,.052*cos(i*.134),.052*sin(i*.134)) for i in range(37)]
        pts.extend([(0,-.021,-.042),(0,.018,-.059)])
        edges=[(i,i+1) for i in range(36)]+[(36,37),(36,38)]
    else:
        pts=[(.346*cos(tau*i/48),.346*sin(tau*i/48),0)for i in range(48)]
        edges=[(i,(i+1)%48) for i in range(48)]
    return wire_object('TW control | '+k,pts,edges)
def style(bone,k):
    bone.custom_shape=icon(k)
    bone.use_custom_shape_bone_size=False
def install(root,p):
    info=add_bones(root,p)
    bones=root.pose.bones
    for d in info:
        a,b,tip=d['names']
        c=constraint(bones[b],root,'IK',d['goal'],'Reach · '+d['goal'])
        c.chain_count=2;c.use_stretch=False;c.use_tail=True;c.iterations=256
        c.pole_target=root;c.pole_subtarget=d['pole']
        d['constraint']=c
        bones[a].ik_stretch=bones[b].ik_stretch=0.
        c.pole_angle=0
        c.influence=1.
        style(bones[d['goal']],d['goal'].split('.')[0]);style(bones[d['pole']],'Pole')
    changes()
    for d in info:
        err=rotation_error(bones,d)
        d['err']=err
        d['constraint'].pole_angle=wraps(err)
    changes()
    for _ in range(5):
        stop=True
        for d in info:
            a=rotation_error(bones,d)
            if abs(a)>.000002:
                d['constraint'].pole_angle=wraps(d['constraint'].pole_angle+a)
                stop=False
        if stop:break
        changes()
    if os.getenv('DEBUG_IK'):
        for d in info:
            a,b,tip=d['names']
            print('IK-ON',p.code,a,'angle',round(d['constraint'].pole_angle,5),'roll',round(rotation_error(bones,d),6),
                'knee or elbow',round((bones[a].tail-bones[a].bone.tail_local).length*1000,5),'tip',round((bones[b].tail-bones[b].bone.tail_local).length*1000,5))
    for d in info:
        a,b,tip=d['names'];prop=d['prop']
        slider(root,prop,'0 uses direct bone rotation. 1 follows '+d['goal']+' and '+d['pole']+'.')
        c=d['constraint'];c.influence=0
        rot=constraint(bones[tip],root,'COPY_ROTATION',d['goal'],'Orient · '+d['goal'])
        rot.owner_space='POSE';rot.target_space='POSE';rot.influence=0
        drive(root,prop,c);drive(root,prop,rot)
    for s in ['.R','.L']:
        for order,amount in enumerate((.33,.68),1):
            b=bones['Twist.0'+str(order)+s]
            c=constraint(b,root,'COPY_ROTATION','Hand'+s,'Axial wrist turn',True)
            c.use_x=False;c.use_z=False;c.use_y=True;c.influence=amount
        curl=bones['Curl'+s]
        style(curl,'Curl')
        curl.lock_location=(True,True,True);curl.lock_rotation=(False,True,True);curl.lock_scale=(True,True,True)
        for finger in FINGERS:
            for i,factor in enumerate((.69,.95,.55),1):
                b=bones[finger+'.0'+str(i)+s]
                c=constraint(b,root,'COPY_ROTATION',curl.name,'Curl · '+s[1],True)
                c.use_x=True;c.use_y=False;c.use_z=False;c.mix_mode='ADD'
                c.influence=factor*(.32 if finger=='Thumb' else 1)
    style(bones['Carry'],'Carry');style(bones['Root'],'Root')
    bones['Carry'].bone.hide=p.fit!='B'
    bones['Root'].custom_shape_rotation_euler=(0,0,0)
    for b in bones:
        if b.name!='Root':b.lock_scale=(True,True,True)
    root['tw_rig']='Town at Work | 57 joints + 11 controls'
    assert len(bones)==68
    root.update_tag();changes()
def activate(root,arms=True,legs=True,value=1):
    for s in ('.L','.R'):
        if arms:set_switch(root,'Arm IK'+s,value)
        if legs:set_switch(root,'Leg IK'+s,value)
    changes()
def probe(root,p):
    bones=root.pose.bones
    clear_pose(root);changes()
    activate(root)
    levers=['Hand.L','Hand.R','Foot.L','Foot.R','Forearm.L','Forearm.R','Shin.L','Shin.R']
    drift={b:(bones[b].head-bones[b].bone.head_local).length for b in levers}
    angle={b:abs((bones[b].matrix.to_quaternion().rotation_difference(bones[b].bone.matrix_local.to_quaternion())).angle)for b in levers}
    angle={k:min(v,2*pi-v) for k,v in angle.items()}
    root0={b:bones[b].head.copy() for b in levers}
    # Lower the pelvis in a modest crouch. Both independently planted feet stay still.
    h=bones['Hips'];h.location=h.bone.matrix_local.to_3x3().inverted()@Vector((0,.018,-.069))
    changes()
    plant=max((bones[b].head-root0[b]).length for b in ('Foot.L','Foot.R'))
    feet_tip=max((bones[b].tail-bones[b].bone.tail_local).length for b in ('Foot.L','Foot.R'))
    clear_pose(root);changes()
    # Keep both palms on the tray through a small upward move.
    lever='Carry' if p.fit=='B' else 'Hand.IK'+side(p.hand)
    tip=bones[lever]
    d=Vector((.009,.027,.035))
    if p.fit=='D':d=Vector((.002,.016,.034))
    tip.location=tip.bone.matrix_local.to_3x3().inverted()@d
    changes()
    keys=['Hand.L','Hand.R'] if p.fit=='B' else ['Hand'+side(p.hand)]
    grip=max((bones[b].head-root0[b]-d).length for b in keys)
    hold=(bones['Equipment'].head-bones['Equipment'].bone.head_local-d).length
    clear_pose(root);activate(root,value=0)
    turn(root,'Hand.R',(0,1,0),44)
    turn(root,'Curl.L',(1,0,0),12);changes()
    twist=[bones['Twist.0'+str(n)+'.R'].matrix.to_quaternion().rotation_difference(bones['Twist.0'+str(n)+'.R'].bone.matrix_local.to_quaternion()).angle for n in (1,2)]
    curl=(bones['Index.03.L'].tail-bones['Index.03.L'].bone.tail_local).length
    clear_pose(root);changes()
    return dict(ik_switch_mm=max(drift.values())*1000,ik_switch_angle=max(angle.values())*180/pi,plant_mm=plant*1000,toes_mm=feet_tip*1000,grip_mm=grip*1000,tool_mm=hold*1000,
         tilt_angles=[min(2*pi-i,i)*180/pi for i in twist],index_motion_mm=curl*1000)

if __name__=='__main__':
    import json,sys,os
    from maker import person,col,clean,entries,WORK
    args=sys.argv[sys.argv.index('--')+1:]
    res={}
    for n in args or list(range(1,101)):
        clean()
        p=entries[int(n)-1];root=person(p,col(p.code),rigged=True,gear=not os.getenv('BARE'))
        r=res[p.code]=probe(root,p)
        print('CHECK',p.code,' '.join('%s=%.5f'%(k,v) for k,v in r.items() if isinstance(v,float)),r['tilt_angles'],flush=True)
    (WORK/'logs'/('kinematics'+os.getenv('RUN','')+'.json')).write_text(json.dumps(res,indent=2))
