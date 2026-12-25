"""Analytical two-link foot placement and baked, portable FK. No external animations."""
from pilots import *
import numpy as np
def rx(deg):return Q((1,0,0),radians(deg))
def ry(deg):return Q((0,1,0),radians(deg))
def rz(deg):return Q((0,0,1),radians(deg))
def curve(t,keys):
    for (u,a),(v,b) in zip(keys,keys[1:]):
        if u<=t<=v:return mix(a,b,ease((t-u)/(v-u)))
    return keys[-1][1] if t>1 else keys[0][1]
# Last frame is the duplicate loop key or the end of the one-shot.
CLIPS={'Ready':(90,0,True),'Walk':(28,1.9,True),'Run':(18,5.25,True),
       'Crouch':(60,0,True),'Sneak':(28,1.15,True),'Jump':(21,0,False),'Fall':(30,0,True),
       'Land':(9,0,False),'Signal':(72,0,False)}
def solve(a,b,c,A,C,pole):
    u=(b-a).length;v=(c-b).length
    ac=C-A;d=ac.length;assert d<u+v+.0001 and d>abs(u-v)+.001,(d,u,v)
    direction=ac.normalized()
    y=(pole-direction*pole.dot(direction)).normalized()
    x=(u*u-v*v+d*d)/(2*d)
    B=A+direction*x+y*sqrt(max(0,u*u-x*x))
    return (b-a).rotation_difference(B-A),(c-b).rotation_difference(C-B),B
def gait_foot(p,phase,take,secs,v):
    run=take=='Run';low=take=='Sneak'
    c=.245 if run else (.52 if low else .49)
    speed=v*secs;span=speed*c
    u=phase/c;z=0
    if u<=1:
        y=span*(u-.5)
        pitch=curve(u,[(0,-(6 if not low else 2)),(.17,0),(.68,0),(1,(33 if run else 19 if not low else 12))])
        status='flat' if .17<=u<=.68 else 'roll'
    else:
        t=(phase-c)/(1-c)
        h=.183 if run else (.047 if low else .09)
        y=span*(.5-ease(t)) + speed*(1-c)*t*(1-t)*(1-2*t)*(.59 if run else .6)
        z=h*sin(pi*t)**1.55*(1+.23*sin(tau*t))
        pitch=curve(t,[(0,33 if run else 19 if not low else 12),(.31,57 if run else 25 if not low else 15),
                       (.68,6 if run else 3),(.88,-9 if not low else -3),(1,-6 if not low else -2)])
        status='swing'
    if low:y-=.127
    return y,z,pitch,status
class Animator:
    def __init__(self,p,rig,ob,m):
        self.p=p;self.rig=rig;self.mesh=ob;self.m=m;self.keys=skeleton(p)
        self.rest={n:rig.data.bones[PREFIX+n].matrix_local.to_quaternion() for n in self.keys}
        self.solids={}
        for s in (1,-1):
            foot=self.keys[side(s)+'Foot']['a']
            self.solids[s]=[vert.co-foot for vert,label in zip(ob.data.vertices,m.part) if label==side(s)+' shoe' and vert.co.z<.04*p.k]
        self.traces={}
    def unpose(self):
        self.rig.animation_data_clear()
        for b in self.rig.pose.bones:b.matrix_basis=Mat.Identity(4)
        bpy.context.view_layer.update()
    def state(self,take,t):
        p=self.p;k=p.k;spec=self.keys
        nframes,spd,loop=CLIPS[take];dur=nframes/30
        moving=spd>0;run=take=='Run';low=take in ('Sneak','Crouch')
        jump=take=='Jump';air=take=='Fall'
        u=t*tau
        roll=0.;yaw=0.;look=0.;pitch=0.;side_shift=0.;hip_y=0
        hip_z=.929;lift=0.;bend=4.
        signal=0
        if moving:
            off=.13 if run else .26
            side_shift=(.019 if run else .032)*cos(u-tau*off)
            yaw=(6 if run else 4)*cos(u-.2)
            roll=(-3 if run else -2)*cos(u-tau*off)
            dip=cos(2*u-2*tau*off)
            hip_z=(.88-.037*dip if run else (.625-.009*dip if low else .883+.035*dip))
            hip_y=.19 if low else .0
            bend=41 if low else (18+1.9*dip if run else 7+.9*dip)
            look=-yaw*.52
        elif take in ('Ready','Signal'):
            side_shift=.012*sin(u)
            hip_y=.006;hip_z=.947+.003*sin(u)
            yaw=2*sin(u);look=curve(t,[(0,0),(.2,0),(.33,-15),(.56,-11),(.71,6),(.88,0),(1,0)])
            bend=3+.9*cos(u)
            if take=='Signal':
                signal=curve(t,[(0,0),(.12,.04),(.31,1),(.68,1),(.91,0),(1,0)])
                look=24*signal
                pitch=signal*(-23+4*sin(u))
                side_shift=-.038*signal;roll=-5*signal
        elif low:
            side_shift=.013*sin(u);hip_y=.19;hip_z=.606+.003*sin(u);bend=42+1.1*sin(u)
            look=5*sin(u)
        elif jump or air:
            hip_z=.832 if air else curve(t,[(0,.854),(.19,.94),(.49,.895),(.76,.834),(1,.85)])
            yaw=6 if air else 8*sin(t*pi)
            bend=13+2*sin(u) if air else curve(t,[(0,19),(.23,6),(.54,22),(1,16)])
            pitch=9*sin(pi*t) if jump else 4+sin(u)*2
        elif take=='Land':
            lift=curve(t,[(0,0),(.34,1),(1,0)])
            hip_z=curve(t,[(0,.85),(.33,.667),(1,.947)])
            hip_y=.135*lift+.006*t
            bend=curve(t,[(0,16),(.37,37),(1,3.9)])
        else:raise ValueError(take)
        root_rot=rz(yaw)@ry(roll*.41)
        root=spec['Hips']['a']
        delta={'Hips':root_rot}
        feet={};traces={}
        for s in (1,-1):
            n=side(s)
            f=spec[n+'Foot']['a']
            phase=(t+(0 if s==1 else .5))%1.
            spread=.0;ang=0
            y=-.06*s;z=0;status='flat'
            if moving:
                y,z,ang,status=gait_foot(p,phase,take,dur,spd)
                if low:spread=.028
            elif low:spread=.035;y=-.077*s-.06
            elif jump:
                y=(-.46*s-.042)*sin(pi*t)-.06*s
                z=curve(t,[(0,0),(.13,.01 if s==1 else .042),(.45,.23 if s==1 else .205),(.83,.103 if s==1 else .075),(1,0)])
                ang=curve(t,[(0,0),(.30,6 if s==1 else 44),(.5,-14 if s==1 else 53),(.7,-6 if s==1 else 32),(1,0)])
                status='air' if 0<t<1 else 'flat'
            elif air:
                y=-.13*s;z=.114+.021*s+.008*sin(u+s);ang=7 if s==1 else 19
                status='air'
            elif take=='Land':
                spread=0
            foot_rot=rx(ang)
            # Roll about the current lowest heel or toe, with the same travel
            # rate as the floor through the flat part of each stance.
            toe=min(self.solids[s],key=lambda v:(foot_rot@v).z)
            offset=toe-(foot_rot@toe)
            foot=V(((.099+spread)*s*p.scale[0],y*k+offset.y,z*k-(foot_rot@toe).z))
            if status=='swing' and run:foot.x+=.021*k*s*sin((phase-.3)/.7*pi)**2
            feet[s]=(foot,foot_rot,status)
        hip=V((side_shift*k,hip_y*k,hip_z*k))
        for s,(foot,rot,status) in feet.items():
            n=side(s)
            a,b,c=[spec[n+bn]['a'] for bn in ('UpLeg','Leg','Foot')]
            off=root_rot@(a-root)
            d=(a-b).length+(b-c).length-.003*k
            xy=(hip+off-foot).xy.length
            assert xy<d
            hip.z=min(hip.z,foot.z+sqrt(d*d-xy**2)-off.z)
        for s,(foot,rot,status) in feet.items():
            n=side(s)
            a,b,c=[spec[n+bn]['a'] for bn in ('UpLeg','Leg','Foot')]
            A=hip+root_rot@(a-root)
            leg,shin,B=solve(a,b,c,A,foot,V((s*(.22 if low else .076),-1,0)))
            delta[n+'UpLeg']=leg;delta[n+'Leg']=shin
            delta[n+'Foot']=rot;delta[n+'ToeBase']=rot
            traces[n]=dict(ankle=list(foot),knee=list(B),contact=status)
        twist=(-1.20*yaw if moving else .65*yaw)
        spine=rz(yaw*.30)@ry(roll*.56)@rx(bend*.35)
        chest=rz(twist)@ry(roll)@rx(bend)
        delta.update(Spine=spine,Spine1=spine.slerp(chest,.58),Spine2=chest,Neck=rz(twist*.48+look*.45)@rx(bend*.53+pitch*.5),Head=rz(twist*.13+look)@rx(bend*(.36 if low else .16)+pitch))
        for s in (1,-1):
            n=side(s)
            swing=9+s*3+2*sin(u);flex=18;flare=9.
            curl=.19
            if moving:
                swing=44*cos(u+.26)*s+30 if run else (13*cos(u+.16)*s-2 if low else 24*cos(u+.15)*s+11)
                flex=(78+10*cos(u+.15)*s if run else 42+6*cos(u+.1)*s if low else 24+7*cos(u+.19)*s)
                flare=11 if run else (14 if low else 8)
                curl=.56 if run else .27
            elif low:
                swing=-6+s*11;flex=61;flare=15;curl=.29
            elif jump or air:
                amount=sin(t*pi) if jump else .77+.04*cos(u)
                swing=14-16*amount+(37 if air else 60)*s*amount
                flex=25+amount*((27-19*s) if air else (14-16*s))
                flare=11+amount*(43 if air else 15+5*s)
                curl=.16
            elif take=='Land':
                swing=14-30*lift;flex=25-8*lift;flare=11+21*lift
            elif take=='Signal' and s==1:
                swing=mix(swing,-136,signal);flex=mix(flex,28,signal);flare=mix(flare,21,signal);curl*=1-signal
            clav=chest@ry(-s*8*signal if s>0 else 0.)
            delta[n+'Shoulder']=clav
            base=rz(twist*.55)@rx(swing)@ry(s*(90-flare))
            fore=rz(twist*.55-s*min(10.,.13*flex))@rx(swing-flex)@ry(s*(90-flare))
            if signal>0 and s==1:
                # Keep the palm open without twisting the shoulder through a half turn.
                axis=V((1.,0,0))
                base=base.slerp(axis.rotation_difference(base@axis),signal*.73)
                fore=fore.slerp(axis.rotation_difference(fore@axis),signal*.66)
            hand=fore@ry(-s*4.)@rx(-s*5)
            delta[n+'Arm']=base;delta[n+'ForeArm']=fore;delta[n+'Hand']=hand
            for j,name in enumerate(('Index','Middle','Ring','Pinky','Thumb')):
                v=hand
                for i in (1,2,3):
                    if name=='Thumb':v=v@ry(s*curl*(22 if i==1 else 13))@rz(s*curl*(33 if i==1 else 10))
                    else:v=v@ry(s*curl*(40+4*j if i==1 else (71 if i==2 else 46)))
                    delta[n+'Hand'+name+str(i)]=v
        assert len(delta)==52
        self.traces[take,round(t*nframes)]=traces
        return hip-root,delta
    def pose(self,take,t,frame=None):
        shift,delta=self.state(take,t)
        for n,dr in delta.items():
            b=self.rig.pose.bones[PREFIX+n]
            parent=self.keys[n]['parent']
            rel=delta[parent].inverted()@dr if parent else dr
            q=(self.rest[n].inverted()@rel@self.rest[n]).normalized()
            if q.dot(b.rotation_quaternion)<0:q.negate()
            b.rotation_quaternion=q
            if n=='Hips':
                b.location=self.rest[n].inverted()@shift
                if frame is not None:b.keyframe_insert('location',frame=frame,group=n)
            if frame is not None:b.keyframe_insert('rotation_quaternion',frame=frame,group=n)
    def all_clips(self):
        self.unpose()
        rig=self.rig
        an=rig.animation_data_create()
        for name,(length,v,loop) in CLIPS.items():
            act=bpy.data.actions.new(name);an.action=act
            act.use_fake_user=True
            for i in range(length+1):self.pose(name,i/length,1+i)
            for slotlayer in act.layers:
                for strip in slotlayer.strips:
                    for bag in strip.channelbags:
                        for fc in bag.fcurves:
                            for pt in fc.keyframe_points:pt.interpolation='LINEAR'
            act.use_cyclic=loop
            an.action=None
        self.unpose()
        rig.animation_data_create().action=bpy.data.actions['Ready']
        bpy.context.scene.frame_end=CLIPS['Ready'][0]+1
        bpy.context.scene.frame_set(1)
        bpy.context.view_layer.update()
if __name__=='__main__':
    reset()
    a=Animator(*build(int(arg('--pilot',1))))
    studio((0,0,.85),2.24,(.57,-1,.12),ground=0)
    for name,t in [('Ready',0),('Run',.07),('Run',.36),('Crouch',0),('Jump',.45),('Signal',.5)]:
        a.pose(name,t);bpy.context.view_layer.update()
        frame((0,0,.73 if name=='Crouch' else .89),2.12,(1,-.6,.13) if name in ['Crouch','Run'] else (.52,-1,.18))
        render(W/'proofs'/(name+str(round(t*100))+'.jpg'),640,640,6)

