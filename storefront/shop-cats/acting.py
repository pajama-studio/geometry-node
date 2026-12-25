"""Twelve actions per cast member. Offsets, followed-through glances and delayed ear responses."""
from rig import *
CLIPS=[
 ('Double take',132,False),('Window watch',96,True),('Counter walk',24,True),('Arrive',24,False),
 ('Take a seat',42,False),('Sitting',84,True),('Back to work',36,False),('Make biscuits',68,False),
 ('Ear to the door',72,False),('Morning bow',84,False),('Box inspection',88,False),('Paper chase',80,False)]
assert [k for k,_,_ in CLIPS]==FRAMESETS
def pulse(a,b,c,d,t):return S(a,b,t)*(1-S(c,d,t))
def gait(q):
    a=q%1
    b=safe((a-.62)/.38)
    # A flat support phase and a continuous velocity over the pick-up and set-down.
    return 18*(a-.31-ease(b)),3.56*sin(pi*b)**1.79,-19*sin(2*pi*b)*sin(pi*b)
def lid(t,a):
    return pulse(a-1.95,a-.26,a+.23,a+2.35,t)
def controls(p,k,t):
    dur=CLIPS[k][1];u=t/dur;wave=tau*u;loop=sin(pi*u)**2;px=p.ph
    c=SimpleNamespace(sit=0,hips=V3((0,0,0)),front=V3((0,0,0)),yaw=0.,tilt=0.,pitch=0.,peek=0.,
      blink=0.,ear=[0.,0.],bob=0.,turn=0.,head=V3((0,0,0)),paws={},roll=0.,weight=0.,squint=0.)
    L=p.L;H=p.h;s=p.turn
    for side in [-1,1]:
     for rear in [False,True]:c.paws[rear,side]=V3(),0.
    def paw(side,dx,dy,dz,pitch=0,rear=False):
     c.paws[rear,side]=(V3((dx,dy*L,dz*H)),pitch)
    if k==0:
     # A first tentative slide. A pause for eye contact, then the second shove.
     gather=pulse(4,19,104,125,t);first=S(21,37,t);second=S(78,94,t);up=pulse(13,25,95,117,t)
     peek=pulse(36,54,64,78,t);tip=pulse(26,37,45,60,t);settle=pulse(92,105,110,129,t)
     c.yaw=s*(13*gather+(27+4*cos(px))*peek+4*tip-7*settle)
     c.pitch=25*gather-28*peek+7*settle
     c.tilt=s*(-9*peek-3.3*tip+3*settle)
     c.front=V3((-s*2.1*gather,-2.2*up-1.2*second*up,-1.11*gather+.48*peek))
     c.hips=V3((-s*.87*gather,-.86*up,-.33*gather))
     c.turn=-s*(.66*gather+.29*sin(t*.098)*loop)
     c.bob=loop*(1.23*cos(t*.083+px))
     c.blink=lid(t,9+p.blink*.31)+lid(t,59+p.blink*.4)+lid(t,104)
     c.ear=[s*11*peek, -s*13.5*peek];c.roll=1.87*s*gather
     c.peek=peek
     paw(s,2.42*s*up,(-5.52-2.85*first-4.02*second+1.32*peek)*up,(6.+.79*peek+.84*tip+.28*second)*up+1.45*pulse(12,19,19,24,t)+1.39*pulse(93,100,100,112,t),up*(1+13.5*peek+9*pulse(93,102,102,110,t)))
    if k==1:
     look=pulse(16,37,55,77,t)
     c.front=V3((.395*s*sin(wave)*loop,0,.41*(1-cos(wave*2))*.5))
     c.head.z=.18*sin(wave)*loop;c.yaw=s*(21+4.81*sin(px))*look
     c.tilt=-s*6.17*look;c.pitch=-7.43*look+2.32*sin(2*wave)*loop
     c.bob=sin(wave)*.85;c.turn=s*look*.77
     c.ear=[8.4*pulse(11,18,26,33,t),-12.1*pulse(9,15,18,28,t)]
     c.blink=lid(t,8+p.blink)+lid(t,68+p.blink*.56)
    if k in (2,3):
     m=t/24
     w=1 if k==2 else 1-S(.03,.9,m)
     phase=m*tau
     c.front=V3((-.77*cos(phase)*w,.0,-.74*w*(.68+.53*sin(phase*2+.32))))
     c.hips=V3((.58*cos(phase+.99)*w,.0,-.57*w*(.74+.55*sin(phase*2-1.61))))
     c.yaw=-s*2.39*sin(phase)*w;c.pitch=(1.64+1.95*sin(2*phase-.17))*w
     c.tilt=1.72*sin(phase)*w;c.bob=-.62*sin(phase+.32)*w;c.turn=.26*cos(phase)*w
     for rear in (False,True):
      for q in (-1,1):
       shift=.12+(.19 if rear else 0)+(.5 if q<0 else 0)
       a,b,d=gait(m+shift)
       if k==3:
        a0,b0,r0=gait(shift)
        ha=[.12,.39,.52,.0][int(rear)*2+int(q<0)]
        ht=ha+.361
        # A final pair of braking steps, then a neutral, stationary pose.
        f=S(ha,ht,m);pick=pulse(ha,(ha+ht)*.5,(ha+ht)*.5,ht,m)
        a=mix(a0+5.71*S(0,.63,m),0,f);b=b0*(1-S(0,.25,m))+pick*2.47
        d=r0*(1-S(0,.25,m))
       paw(q,0,a,b,d,rear)
    if k in (4,5,6):
     if k==4:
      c.sit=S(.083,.929,u)
      c.pitch=13.4*loop;c.front.y=-1.72*loop;c.yaw=s*6.36*loop
      c.blink=lid(t,26+p.blink*.55);c.turn=.32*loop*s
     elif k==6:
      c.sit=1-S(.149,.956,u)
      c.pitch=19*loop;c.front.y=-2.18*loop;c.yaw=s*5.44*loop
      c.blink=lid(t,5.33);c.turn=-.36*loop*s
     else:
      c.sit=1.;c.pitch=4.01*sin(wave*2)*loop-5.31*loop;c.yaw=-s*14.6*loop
      c.tilt=s*6.75*loop;c.turn=.5*sin(wave)*loop
      c.head.z=.35*sin(wave*2)*loop
      c.ear=[13*pulse(18,23,27,38,t),-7.44*loop]
      c.blink=lid(t,14+p.blink)+lid(t,59+p.blink*.66)
    if k in (4,5,6):
     for side in (-1,1):
      prop=(u if k==4 else 1-u) if k!=5 else 1.
      step=safe((prop-(.014 if side==p.turn else .27))/.251)
      paw(side,0,6.54*ease(step),2.15*sin(step*pi)**2,-5*sin(step*pi))
    if k==7:
      a=wave*2.5;e=pulse(0,11,55,68,t)
      for q in (-1,1):
       pulse1=(.5+.5*q*sin(a))**1.31*e
       paw(q,.34*q*pulse1,-1.6*pulse1,2.56*pulse1,11.3*pulse1)
      c.pitch=18.6*e;c.tilt=-2.26*sin(a)*e;c.squint=.69*e;c.blink=lid(t,42)
      c.yaw=s*3.17*loop
      c.front=V3((-1.41*sin(a)*e,-1.26*e,(-1.28+.57*sin(2*a))*e))
      c.bob=-.67*loop;c.turn=.46*sin(wave)*e
    if k==8:
      cue=pulse(.08,.21,.31,.48,u);look=pulse(.27,.446,.71,1,u)
      c.yaw=s*(47+3.76*cos(px))*look;c.pitch=-10.1*look-6.84*cue;c.tilt=-s*(10*look+3.02*cue)
      c.front=V3((s*.84*look,.53*look,.447*cue))
      c.ear=[18*cue,-25.5*cue];c.turn=-.89*s*look;c.bob=1.46*cue
      c.blink=lid(t,53+p.blink*.69)
    if k==9:
      dip=pulse(.14,.456,.658,.969,u);reach=pulse(.02,.372,.71,.993,u)
      c.front=V3((.425*s*dip,1.58*dip,-7.28*H*dip))
      c.hips=V3((0,1.42*dip,.52*dip))
      c.pitch=16.34*dip;c.tilt=s*2.48*dip
      c.squint=.868*dip;c.blink=lid(t,42);c.turn=1.14*s*dip
      for q in (-1,1):
       lift=pulse(.04,.14,.19,.336,u)+pulse(.692,.82,.89,.976,u)
       paw(q,q*.85*reach,-12.85*reach,2.32*lift,4*lift)
    if k==10:
      dip=pulse(.046,.41,.66,.982,u)
      investigate=sin(4*pi*u)*dip
      c.front=V3((1.16*s*investigate,-4.38*dip,-4.36*dip*H))
      c.hips=V3((-.64*investigate,-1.51*dip,-.45*dip))
      c.pitch=48*dip+4.71*cos(6*pi*u)*dip
      c.yaw=s*14.6*investigate;c.head.y=-1.25*dip
      c.tilt=s*3.6*dip;c.blink=lid(t,32)+lid(t,67+p.blink*.4)
      c.bob=1.24*sin(wave)*loop;c.turn=-.78*s*dip
      c.ear=[-7.53*dip,8.45*dip]
    if k==11:
      look=pulse(1,16,65,80,t);tap=pulse(12,21,31,39,t);swipe=pulse(40,48,55,66,t)
      c.front=V3((-1.34*s*(tap-swipe),-3.03*(tap+swipe),-1.85*look-.51*swipe))
      c.hips=V3((.35*s*look,-.51*look,-.65*look))
      c.yaw=s*(16*look-31*pulse(24,37,44,58,t));c.pitch=34*look
      c.tilt=s*(8*tap-7*swipe);c.turn=s*(.5*tap-.86*swipe);c.bob=1.24*look*sin(wave)
      c.blink=lid(t,8)+lid(t,66);c.ear=[-8.6*look,8.6*look]
      paw(s,s*(2.68-3.4*S(20,30,t))*tap,-8.51*tap,3.88*tap,-8*tap)
      paw(-s,s*(-2.78+3.68*S(48,56,t))*swipe,-9.56*swipe,3.9*swipe,-7*swipe)
    return c
def frame(p,k,t,info=None):
    info=info or rest(p);c=controls(p,k,t);m={'Root':Matrix.Identity(4)};q=c.sit;L=p.L;H=p.h
    ca=info['Chest'][0];ra=info['Rump'][0]
    front=ca+c.front+V3((0,5.97*L*q,.41*H*q))
    rear=ra+c.hips+V3((0,-3.13*L*q,-9.91*H*q))
    alpha=atan2(front.z-rear.z,rear.y-front.y)-atan2(ca.z-ra.z,ra.y-ca.y)
    pitch=-degrees(alpha)
    spin=V3((0,0,0))
    m['Rump']=affine(ra,rear,rot(pitch*.64-2.85*q,0,-.5*c.roll))
    m['Chest']=affine(ca,front,rot(pitch*.32,c.roll,.4*c.roll))
    m['Spine']=affine((ra+ca)*.5,(front+rear)*.5,rot(pitch,0,0))
    v=info['Neck'][0]
    m['Neck']=affine(v,m['Chest']@v,rot(-12.5*q+c.pitch*.165,c.tilt*.13,c.yaw*.165))
    mid=V3(p.mid);dest=m['Neck']@mid+c.head+V3((0,0,.23*q))
    m['Head']=affine(mid,dest,rot(c.pitch-3.66*q,c.tilt,c.yaw))
    tag=info['Tag'][0]
    m['Tag']=m['Neck']@affine(tag,tag,rot(-.17*c.pitch+3.8*c.bob,.13*c.yaw+4.79*c.turn,1.9*c.turn))
    for s in (-1,1):
     ear='Ear'+lr(s);a=info[ear][0]
     m[ear]=m['Head']@affine(a,a,rot(.62*c.ear[int(s>0)],c.ear[int(s>0)]*.43,c.ear[int(s>0)]))
     name='Blink'+lr(s);b=info[name][0]
     amt=max(.06,1.-.95*max(c.squint,min(c.blink,1)))
     m[name]=m['Head']@affine(b,b,Matrix.Diagonal((1.0,1.0,amt,1.0)))
     for hind in [False,True]:
      names=joint_names(hind,s);points=list(map(V3,leg(p,s,hind)))
      A,B,C=points[:3]
      upper=m['Rump' if hind else 'Chest']@A
      goal,theta=c.paws[hind,s];ankle=points[-2]
      if hind:
       progress=(t/CLIPS[k][1] if k==4 else 1-t/CLIPS[k][1]) if k in [4,6] else q
       u=safe((progress-(.47 if s==p.turn else .135))/.336)
       pick=.892*sin(pi*u)**2
       extra=V3((s*.81*ease(u),-8.39*L*ease(u),pick*H))
      else:extra=ZERO
      target=ankle+goal+extra
      if hind:
       # A cat's heel folds back when it sits. Keep the toes level at the ground.
       heel=rot(-52.6*q,0,0)
       goalC=target+heel@(C-ankle)
       m[names[2]]=affine(ankle,target,heel)
      else:goalC=target
      pole=V3((.19*s if hind else 0,-1 if hind else 1,0))
      if hind:pole=(B-A).normalized().lerp(V3((s*.44,-1,.25)),min(1,q*1.65))
      a,b,cc=two(A,B,C,upper,goalC,pole)
      m[names[0]]=affine(A,a,aim(B-A,b-a))
      m[names[1]]=affine(B,b,aim(C-B,cc-b))
      theta=theta*.22 if (hind or k in [2,3,11]) else theta*.31
      if k==0:theta-=12*S(.6,5.2,goal.z)
      m[names[-1]]=affine(ankle,target,rot(theta))
      tr=m['Rump' if hind else 'Chest']
      ah=target-ankle
      bend=b-B
      for j,(key,pt) in enumerate(guide_rows(p,hind,s)):
       upperD=tr@pt-pt
       if hind:
        f=[.849,.51,.204][j];assist=[.071,.154,.188][j]
        delta=ah*f+bend*assist+upperD*(1.-f-assist)
        folded=V3((s*[1.24,2.02,2.24][j],[-7.58,-7.25,-6.58][j]*L,[-1.62,-4.397,-8.15][j]*H))
        delta=delta.lerp(folded,q)
        r=rot(theta*[.55,.16,0][j]-q*[3.27,-.31,4.89][j])
       else:
        f=[.81,.446,.145][j];assist=[.10,.253,.225][j]
        delta=ah*f+bend*assist+upperD*(1.-f-assist)
        r=rot(theta*[.72,.22,.0][j]-.41*min(0,goal.y)*[-1.,-.26,.09][j])
       m[key]=affine(pt,pt+delta,r)
    # Match a seated haunch to the floor without moving a planted foot.
    sink=q*getattr(p,'drop',0)
    m['Seat']=move(V3((0,0,-sink)))@m['Rump']
    start=m['Rump']@info['Tail.01'][0]
    for j in range(8):
      key=f'Tail.{j+1:02d}';a,b=info[key][:2]
      side=p.turn
      target=[(.06,.97,.084),(.29,.9,-.084),(.66,.64,-.162),(.91,.21,-.107),
         (.93,-.35,-.15),(.55,-.84,.03),(.26,-1,.06),(-.15,-.91,.29)][j]
      d=V3((side*target[0],target[1],target[2])).normalized()
      r=Quaternion().slerp((b-a).rotation_difference(d),q).to_matrix().to_4x4()
      sway=rot((c.bob*7.61+.28*c.pitch)*(j/8)**1.61,c.turn*(11+2.08*j)+sinf(p,k,t,j),3.6*c.bob*j/6)
      r=rot(q*getattr(p,"curl",0))@sway@r
      m[key]=affine(a,start,r);start=m[key]@b
    return m
def sinf(p,k,t,j):
    u=t/CLIPS[k][1]
    return 4.1*p.sway*sin(2*pi*u-.421*j)*sin(pi*u)**2 if k not in (2,3) else 0.

def fitted(p,root,obs):
    def evalverts(o):
     ev=o.evaluated_get(ctx.evaluated_depsgraph_get());vs=np.empty(len(ev.data.vertices)*3,'f')
     ev.data.vertices.foreach_get('co',vs)
     return vs.reshape((-1,3))*100.
    r=FKbind(root);torso=obs[0];tail=obs[1]
    raw=np.array([tuple(v.co) for v in torso.data.vertices])*100
    inner=np.where((raw[:,1]>8*p.L)&(raw[:,2]>7*p.h))[0]
    p.drop=0.;p.curl=0
    pose(root,frame(p,5,0),r);a=evalverts(torso)[inner,2]
    p.drop=1.
    pose(root,frame(p,5,0),r);b=evalverts(torso)[inner,2]
    ok=(a-b)>.001
    p.drop=float(np.min((a[ok]-.001)/(a[ok]-b[ok])))
    pose(root,frame(p,5,0),r)
    pressed=6.23
    if pressed:
     vs=evalverts(torso)
     spread(p,torso,raw,vs,pressed)
     pose(root,frame(p,5,0),r)
    v=evalverts(tail)
    p.curl=float(min(32,max(0,(2.55-v[:,2].min())*5.0)))
    root['Seat adjustment (cm)']=p.drop
    root['Tail clearance (degrees)']=p.curl
    pose(root,frame(p,0,0),r)
    return p

def spread(p,torso,raw,vs,extent):
    # Re-split the Rump and Seat weights so the seated surface has a broad support.
    # The frames coincide in every non-seated pose.
    vg=torso.vertex_groups;Sidx=vg['Seat'].index;Ridx=vg['Rump'].index
    old=p.drop;p.drop+=3.58
    matrices=frame(p,5,0)
    for v in torso.data.vertices:
      i=v.index
      if raw[i,1]<8:continue
      w={q.group:q.weight for q in v.groups}
      if Sidx not in w and Ridx not in w:continue
      if len(w)==4 and Sidx not in w:continue
      x,y,z=vs[i];s=w.get(Sidx,0);r=w.get(Ridx,0);donor=Ridx
      pressure=max(0,z-.001)*S(extent,.65,z/p.h)*.984*S(9.18,12.41,y/p.L)*S(9.4,14.,raw[i,2]/p.h)
      span=p.drop
      if len(w)==4 and Ridx not in w:
       donor=max((j for j in w if j!=Sidx),key=w.get)
       r=w[donor];pt=V3(raw[i])
       span=(matrices[vg[donor].name]@pt).z-(matrices['Seat']@pt).z
       if span<.01:continue
      ds=max(0,min(r+s,s+(pressure-(p.drop-old)*s)/span))
      a=round(ds*65536)/65536.
      for k,wt in [(Sidx,a),(donor,s+r-a)]:
       if wt>0:vg[k].add([i],float(wt),'REPLACE')
       elif k in w:vg[k].remove([i])
    torso.data.update();ctx.view_layer.update()
