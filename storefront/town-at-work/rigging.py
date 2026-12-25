"""Matched FK skeletons for Town at Work. The default grip is the skin bind pose."""
import os,sys,math,collections,hashlib
from math import radians
from mathutils import Vector,Matrix
import bpy
from core import assemble,pose
from maker import arm,shoulder,arm_cloth
from hands import FINGERS,zone
from directory import entries
from tailoring import stirrup,smooth
def side(s):return '.L' if s==1 else '.R'
def knee(p,s):
    x,y=stirrup(p.id,s,True)
    return Vector(((.117+.417*(abs(x)-.112))*s,.417*y-.035,.49))
def ankle(p,s):
    x,y=stirrup(p.id,s,True)
    return Vector((x,y,.13))
def thumb_axis(entry,s):
    e,w,d,n,g=arm(entry,s)
    d=Vector(d).normalized()
    n=(Vector(n)-d*Vector(n).dot(d)).normalized()
    return d,n
def skeleton(model,p):
    data={}
    def put(k,a,b,above=None,z=(0,-1,0),section='Body'):
        a,b,z=map(Vector,(a,b,z))
        assert (b-a).length>.001,(p.code,k)
        along=(b-a).normalized()
        z=z-along*along.dot(z)
        z=z.normalized() if z.length>.01 else along.orthogonal().normalized()
        data[k]=(a,b,above,z,section)
    put('Root',(0,0,0),(0,-.19,0),None,(0,0,1),'Root and tool')
    put('Hips',(0,0,.728),(0,0,.895),'Root')
    put('Spine',(0,0,.895),(0,-.01,1.058),'Hips')
    put('Chest',(0,-.01,1.058),(0,-.014,1.285),'Spine')
    put('Neck',(0,-.014,1.285),(0,-.028,1.384),'Chest')
    put('Head',(0,-.028,1.384),(0,-.028,1.718),'Neck')
    for s in (-1,1):
        suffix=side(s)
        d='Right' if s<0 else 'Left'
        a=shoulder(p,s)
        e,w,_,_,g=arm(p,s)
        e,w=Vector(e),Vector(w)
        up,low=(e-a).normalized(),(w-e).normalized()
        # Place the pivot in the rounded sleeve, away from the intersection
        # of the two construction lines outside the joint.
        bend=up.angle(low)
        e=e+(low-up).normalized()*.09*(1/math.cos(bend*.5)-1)*.93
        up,low=(e-a).normalized(),(w-e).normalized()
        turn=up.cross(low).normalized()
        direct,n=thumb_axis(p,s)
        put('Clavicle'+suffix,(.037*s,-.014,1.227),a,'Chest',(0,0,1),d+' arm')
        put('UpperArm'+suffix,a,e,'Clavicle'+suffix,turn.cross(up),d+' arm')
        put('Forearm'+suffix,e,w,'UpperArm'+suffix,turn.cross(low),d+' arm')
        put('Hand'+suffix,w,w+direct*.074,'Forearm'+suffix,n,d+' arm')
        for order,amount in enumerate((.46,.79),1):
            put('Twist.0'+str(order)+suffix,e.lerp(w,amount),e.lerp(w,amount+.142),'Forearm'+suffix,turn.cross(low),'Twist joints')
        for finger,nodes in model.guides[s].items():
            parent='Hand'+suffix
            for i,(start,finish) in enumerate(zip(nodes,nodes[1:])):
                bone=finger+'.0'+str(i+1)+suffix
                local=direct.cross(n).normalized()
                if finger=='Thumb':
                    local=(nodes[1]-nodes[0]).cross(nodes[3]-nodes[1]).normalized()
                    if local.length<.7:local=direct.cross(n).normalized()
                axis=local.cross(finish-start).normalized()
                put(bone,start,finish,parent,axis,d+' fingers')
                parent=bone
        hip=Vector((s*.112,0,.747))
        kn=knee(p,s);ank=ankle(p,s);toe=ank+Vector((.014*s,-.098,-.075))
        put('Thigh'+suffix,hip,kn,'Hips',(0,1,0),d+' leg')
        put('Shin'+suffix,kn,ank,'Thigh'+suffix,(0,1,0),d+' leg')
        put('Foot'+suffix,ank,toe,'Shin'+suffix,(0,0,1),d+' leg')
        put('Toe'+suffix,toe,toe+Vector((.008*s,-.068,-.014)),'Foot'+suffix,(0,0,1),d+' leg')
    contact=model.socket.translation
    put('Equipment',contact,contact+model.socket.to_3x3()@Vector((0,0,.12)),'Hand'+side(p.hand or -1),(0,-1,0),'Root and tool')
    assert len(data)==57,len(data)
    return data
def blend(a,b,t):
    if t<=.0002:return {a:1.}
    if t>=.9998:return {b:1.}
    return {a:1.-t,b:t}
def blend3(a,b,c,v,d,e):
    value=blend(a,b,smooth((v-d[0])/(d[1]-d[0])))
    if v>=e[0]:value=blend(b,c,smooth((v-e[0])/(e[1]-e[0])))
    return value
def clothing(pos):
    x,y,z=pos
    if z<.767 and y<-.038:
        # Blend the lower edge of long aprons without parting the central seam.
        q=.29*smooth((.767-z)/.123)
        t=smooth((x+.18)/.36)
        return {'Hips':1-q,'Thigh.R':q*(1.-t),'Thigh.L':q*t}
    return blend3('Hips','Spine','Chest',z,(.824,.97),(.977,1.172))
def leg(pos,layer,p):
    x,y,z=pos
    s=-1 if x<0 else 1
    f=side(s)
    if layer=='Shoes':
        # Keep the tongue, eyelets and laces on the same last. Only the cuff
        # and sock bend into the shin. Toe roll starts in front of the laces.
        if z>.132:return blend('Foot'+f,'Shin'+f,smooth((z-.132)/.073))
        return blend('Foot'+f,'Toe'+f,smooth((ankle(p,s).y-y-.105)/.067)*smooth((.114-z)/.041))
    if z<=.594:
        # Recess the crease behind the kneecap. A wide, shallow weight ramp
        # on the inside avoids stitching two inverted folds on a high step.
        t=smooth((y-knee(p,s).y+.066)/.142)
        extent=.182+.098*t
        u=max(0.,min(1.,(z-.59+extent)/extent))
        a=.12+.78*t
        return blend('Shin'+f,'Thigh'+f,smooth(u)*(1-a)+u*a)
    hip=smooth((z-.594)/.201)
    centre=(1-smooth(abs(x)/.084))*smooth((z-.57)/.114)
    hip=hip+(1-hip)*centre*.928
    near=.5*(1-smooth(abs(x)/.049))*smooth((z-.582)/.131)
    return {'Hips':hip,'Thigh'+f:(1-hip)*(1-near),'Thigh'+side(-s):(1-hip)*near}
def finger_map(me,model,s,p,info):
    suff=side(s);hand='Hand'+suff;forearm='Forearm'+suff
    a,w=info[forearm][:2]
    tangent=((w-a).normalized()+(info[hand][1]-w).normalized()).normalized()
    labels=collections.defaultdict(set)
    for poly in me.polygons:
        mark=zone(me,poly.index)
        for i in poly.vertices:labels[i].add(mark)
    result={}
    for v in me.vertices:
        i=v.index
        tags=labels[i]
        u=v.co
        if len(tags)>1:
            result[i]={hand:1.}
            if 'Forearm' in tags:result[i]=blend(forearm,hand,smooth(((u-w).dot(tangent)+.042)/.08))
            continue
        label=next(iter(tags))
        if label in ('Forearm','Palm'):
            result[i]=blend(forearm,hand,smooth(((u-w).dot(tangent)+.042)/.08))
            continue
        pts=model.guides[s][label]
        axes=[(d-c).normalized() for c,d in zip(pts,pts[1:])]
        along=(u-pts[0]).dot(axes[0])
        if along<.008 and (u-pts[0]).length<.028:
            result[i]=blend(hand,label+'.01'+suff,smooth((along+.006)/.014))
            continue
        d0=(u-pts[1]).dot((axes[0]+axes[1]).normalized())
        d1=(u-pts[2]).dot((axes[1]+axes[2]).normalized())
        if d0<0 or d0<.011 and d1<-.009:
            result[i]=blend(label+'.01'+suff,label+'.02'+suff,smooth((d0+.011)/.022))
        else:
            result[i]=blend(label+'.02'+suff,label+'.03'+suff,smooth((d1+.009)/.018))
    return result
def weights(obj,model,p,info):
    layer=obj['tw_layer']
    me=obj.data
    batches=collections.defaultdict(lambda:collections.defaultdict(list))
    hand=layer.endswith(' hand')
    if hand:handweights=finger_map(me,model,1 if layer.startswith('Left') else -1,p,info)
    for v in me.vertices:
        if hand:group=handweights[v.index]
        elif layer=='Sleeves':
            sign,(c,up,lo)=model.seam_weights[v.index]
            group={'Chest':c,'UpperArm'+side(sign):up,'Forearm'+side(sign):lo}
        elif layer in ('Shoes','Trousers'):group=leg(v.co,layer,p)
        elif layer=='Coat':group=clothing(v.co)
        elif layer=='Equipment':group={'Equipment':1.}
        elif layer in ('Face','Hair and hat'):group={'Head':1.}
        elif layer=='Neck':group=blend3('Chest','Neck','Head',v.co.z,(1.254,1.316),(1.32,1.401))
        else:raise ValueError(layer)
        if hand or layer=='Sleeves':
            sign=(1 if layer=='Left hand' else -1) if hand else sign
            suff=side(sign)
            name='Forearm'+suff
            if name in group:
                amount=group.pop(name)
                start,end=info[name][:2]
                f=(v.co-start).dot(end-start)/((end-start).length_squared)
                partial=blend3(name,'Twist.01'+suff,'Twist.02'+suff,f,(.19,.51),(.531,.89))
                for bone,portion in partial.items():group[bone]=amount*portion
        amounts={k:round(8388608*t) for k,t in group.items() if t>.0000005}
        amounts[max(amounts,key=amounts.get)]+=8388608-sum(amounts.values())
        for k,t in amounts.items():
            assert k in info and 0<t<=8388608
            batches[k][t].append(v.index)
    for key in info:
        if key not in batches:continue
        g=obj.vertex_groups.new(name=key)
        for t,ids in batches[key].items():g.add(ids,t/8388608,'REPLACE')
def attach(model,p,meshes,collection):
    info=skeleton(model,p)
    armature=bpy.data.armatures.new(p.code+' | FK')
    root=bpy.data.objects.new(p.code,armature)
    collection.objects.link(root)
    ctx=bpy.context
    ctx.view_layer.objects.active=root
    bpy.ops.object.select_all(action='DESELECT')
    root.select_set(True)
    bpy.ops.object.mode_set(mode='EDIT')
    sections={}
    try:
        for name,(start,end,parent,up,group) in info.items():
            bone=armature.edit_bones.new(name)
            assert bone.name==name
            bone.head=start;bone.tail=end;bone.align_roll(up)
            if parent:
                bp=armature.edit_bones[parent]
                bone.parent=bp
                if name!='Head' and (bp.tail-bone.head).length<.00001:bone.use_connect=True
            bone.use_deform=True
            sections[name]=group
    finally:bpy.ops.object.mode_set(mode='OBJECT')
    for label in dict.fromkeys(sections.values()):armature.collections.new(label)
    for bone in armature.bones:
        group=sections[bone.name]
        armature.collections[group].assign(bone)
        bone.color.palette='THEME04' if 'Left' in group else 'THEME01' if 'Right' in group else 'THEME03'
    armature.display_type='STICK';armature.show_names=False
    root.show_in_front=False
    root['tw_rig']='Town at Work | 57 joints'
    root['tw_head_matrix']=[v for row in model.head for v in row]
    root['tw_socket_matrix']=[v for row in model.socket for v in row]
    root['tw_colours']='|'.join(arm_cloth(p))
    root['tw_tone']=p.tone
    assemble(collection,p.code,meshes,root=root)
    for o in root.children:
        weights(o,model,p,info)
        mod=o.modifiers.new('Town | Skin','ARMATURE')
        mod.object=root
        mod.use_deform_preserve_volume=False
    return root
def turn(root,key,axis,angle):
    from mathutils import Quaternion
    b=root.pose.bones[key]
    b.rotation_mode='QUATERNION'
    b.rotation_quaternion=Quaternion(Vector(axis),radians(angle))
def clear_pose(root):
    for bone in root.pose.bones:bone.matrix_basis=Matrix.Identity(4)
def pose_test(root,case='step'):
    p=entries[root['tw_number']-1]
    free=side(-p.hand if p.hand else 1)
    if case=='step':
        turn(root,'Head',(0,1,0),13)
        turn(root,'Thigh.L',(1,0,0),-22)
        turn(root,'Shin.L',(1,0,0),36)
        turn(root,'Foot.L',(1,0,0),-12)
        turn(root,'Spine',(0,1,0),5)
        if p.hand:
            turn(root,'Forearm'+free,(1,0,0),19)
            turn(root,'Hand'+free,(1,0,0),-7)
            for f in ('Index','Middle','Ring','Little'):turn(root,f+'.02'+free,(1,0,0),9)
    elif case=='other':
        turn(root,'Thigh.R',(1,0,0),-28)
        turn(root,'Shin.R',(1,0,0),44)
        turn(root,'Foot.R',(1,0,0),-17)
        turn(root,'Chest',(0,1,0),-7)
        turn(root,'Neck',(0,1,0),-9)
        if p.hand:turn(root,'Forearm'+side(p.hand),(1,0,0),-11)
    elif case=='examine':
        turn(root,'Head',(1,0,0),-7)
        turn(root,'Spine',(1,0,0),4)
        if p.hand:turn(root,'UpperArm'+free,(0,0,1),-6 if free=='.L' else 6)
    else:raise KeyError(case)
