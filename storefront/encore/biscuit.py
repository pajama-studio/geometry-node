# SPDX-License-Identifier: GPL-3.0-or-later
"""A seated ginger kitten with a skinned paw, a swivelling head and a tapering striped tail."""
from setting import *
from mathutils import Quaternion
PALETTE.update(Marmalade='D47938',Toffee='AC4825',Toast='DA7433',Fur='FBA957',Butter='FFEDCC',Cinder='432519',TeaRose='D06E68',Cheek='F19B6F',EyeLight='FFFFDE',BiscuitBlue='2E797D',AntiqueGold='E59B39')
V=Vector
HEAD=V((.042,-.054,.350))
SHOULDER=V((.102,-.076,.217))
EYES=[V((s*.0555,-.0995,.001)) for s in (-1,1)]
CURL=V((-.224,.032,.046))
HOME=V((.118,HUB.y,TOE))
LIMB=14
NC=20
SLOTS={}
def interp(f,pts):
    for (a,v),(b,u) in zip(pts,pts[1:]):
        if a<=f<=b:
            t=ease((f-a)/(b-a))
            return v*(1-t)+u*t
    return pts[0][1]if f<=pts[0][0]else pts[-1][1]
def approach(f,c):
    a,b,z,tr=c
    if f<=b:return .51*stroke(b,c)-stroke(f,c)
    t=min(2,f-b)
    return -.49*stroke(b,c)-rate(c)*t*(1-.25*t)
def twist(f):
    for c in CUTS:
        a,b=c[:2]
        if a-12<=f<=b+19:return approach(f,c)*beat(f,a-12,a-1,b+5,b+19)
    return 0.
def contact(f,c,extra=0):
    angle=approach(f,c)
    r=RADIUS+TOE-.00012+extra
    return HUB+V((-r*cos(angle),0,r*sin(angle)))
def tap(f,c,delay,j):
    a,b,z,tr=c
    if f<a:
        rad=.048 if j==0 else .062
        return interp(f,[(a-delay,HOME),(a-delay*.68,V((.186,-.183,.084))),(a-delay*.38,V((.221,-.179,.213))),(a-4,contact(a,c,rad)+V((.006,-.007,.012))), (a,contact(a,c))])
    if f<=b:return contact(f,c)
    stop=b+(25 if not j else 31)
    if f<=b+5:return contact(f,c,.062*ease((f-b)/5))
    return interp(f,[(b+5,contact(b+5,c,.062)),(b+11,V((.188,-.186,.094))),
                    (stop-4,V((.137,-.175,.062))),(stop,HOME)])
def wrist(f):
    if f<=82:return tap(f,CUTS[0],24,0)
    return tap(f,CUTS[1],21,1)
def centers(f):
    p0=SHOULDER;p2=wrist(f)
    chord=p2-p0
    u=chord.normalized()
    lateral=V((u.z,.51,-u.x));bend=(lateral-u*lateral.dot(u)).normalized()
    # A smooth bow with extra flexion on the return stroke.
    sag=max(.021,min(.068,.035+(.219-chord.length)*.494))
    p1=(p0+p2)*.5+bend*(sag*2.)
    result=[]
    for i in range(LIMB+1):
        t=i/LIMB
        co=p0*((1-t)**2)+p1*(2*t*(1-t))+p2*(t*t)
        tangent=((p1-p0)*(1-t)+(p2-p1)*t).normalized()
        result.append((co,tangent))
    return result
def limbname(i):return 'Reach.'+str(i+1).zfill(2)
def tailbones():return ['Plume.01','Plume.02','Plume.03']
def tailpath():
    pts=[(-.071,.06,.081),(-.102,.105,.075),(-.134,.127,.061),(-.179,.127,.051),(-.217,.103,.042),(-.242,.068,.039),(-.256,.031,.04),(-.256,-.011,.045),(-.244,-.056,.054),(-.213,-.095,.077),(-.199,-.123,.09),(-.207,-.147,.108),(-.224,-.16,.12),(-.245,-.167,.122),(-.253,-.167,.122)]
    return list(map(Vector,pts))

def skeleton(g):
    root=put(g,'Biscuit',bpy.data.armatures.new('Biscuit | Bench rig'))
    root.location=ORIGIN
    ctx.view_layer.objects.active=root
    root.select_set(True)
    bpy.ops.object.mode_set(mode='EDIT')
    def add(name,at,parent='Seat',d=.023):
        b=root.data.edit_bones.new(name);b.head=at;b.tail=V(at)+V((0,d,0))
        if parent:b.parent=root.data.edit_bones[parent]
    add('Seat',(0,0,0),None,.099)
    add('Look',HEAD+V((0,0,-.049)),d=.074)
    for i,s in enumerate(['R','L']):
        add('Ear.'+s,HEAD+V((.081*(-1 if not i else 1),0,.057)),'Look')
        add('Blink.'+s,HEAD+EYES[i],'Look',.016)
    for i,(pt,_) in enumerate(centers(1)):add(limbname(i),pt,d=.014)
    add('Mitten',HOME,d=.028)
    tail=tailpath()
    for i,(name,n) in enumerate(zip(tailbones(),[1,6,10])):
        add(name,tail[n],tailbones()[i-1]if i else 'Seat',.035)
    bpy.ops.object.mode_set(mode='OBJECT')
    root.data.display_type='OCTAHEDRAL'
    root['Frame rate']=24;root['Taps']='40–45 and 122–125'
    root['Reach']='Fourteen spans follow a bent foreleg. Mitten carries the contact patch.'
    root['Controls']='Look, Blink.L/R, Ear.L/R, Plume.01 to .03'
    root['Stage']='Keep the pivot at road level when moving Biscuit with the boat.'
    for name,where,shade in [('Face',['Look','Ear.R','Ear.L','Blink.R','Blink.L'],'THEME03'),('Paw',['Mitten']+[limbname(i) for i in range(LIMB+1)],'THEME04'),('Seated body',['Seat']+tailbones(),'THEME09')]:
        c=root.data.collections.new(name)
        for k in where:
            bone=root.data.bones[k];c.assign(bone);bone.color.palette=shade
    for b in root.pose.bones:b.rotation_mode='QUATERNION'
    return root

def skinned(g,r,b,title,where):
    mesh=next(iter(b.pack('Biscuit | '+title).values()))
    o=put(g,'Biscuit | '+title,mesh);o.parent=r
    if type(where)==str:
        group=o.vertex_groups.new(name=where);group.add(list(range(len(mesh.vertices))),1,'REPLACE')
    else:
        groups={}
        for i,w in enumerate(where):
            for part,val in w.items():
                if not val:continue
                if part not in groups:groups[part]=o.vertex_groups.new(name=part)
                groups[part].add([i],val,'REPLACE')
            assert abs(sum(w.values())-1)<1e-5
        assert len(where)==len(mesh.vertices)
    mod=o.modifiers.new('Biscuit | Skin','ARMATURE');mod.object=r;mod.use_deform_preserve_volume=False
    return o

def stripes(b,names,count,which,caps=True):
    # Every band shares vertices with its neighbour.
    coords,fs,idx,smooth,slots=next(iter(b.layers.values()))
    ids={m:slots.setdefault(m,len(slots))for m in names}
    for k in range((len(coords)//count-1)):
        for i in range(count):idx[k*count+i]=ids[which(k)]
    if caps:idx[-1]=ids[which(len(coords)//count-2)]

def bodyshape(g,r):
    b=Builder()
    # Pear-shaped back with a narrow neck and a broad haunch.
    b.loft('Marmalade',[[(x+a*rx,y+v*ry,z)for a,v in ring(36)]for z,x,y,rx,ry in [
        (.000, -.034,.026,.089,.066),(.006,-.034,.026,.109,.078),(.036,-.031,.021,.129,.105),
        (.09,-.026,.019,.132,.119),(.155,-.008,.006,.125,.113),(.202,.012,-.012,.117,.094),
        (.238,.026,-.027,.101,.085),(.27,.029,-.041,.084,.072),(.293,.032,-.046,.065,.065)]],True)
    b.oval('Butter',.028,-.064,.163,.078,.051,.112,28,16)
    for s in (-1,1):
        with b.at(s*.104-.031,.016,.078,az=.172*s,rx=-.215):
            b.oval('Marmalade',0,0,0,.071,.087,.076,26,16)
        b.oval('Butter',s*.103-.011,-.061,.029,.051,.063,.029,26,13)
    # Low forefoot and compact ivory toes.
    b.pipe('Fur',[(-.027,-.056,.221),(-.04,-.098,.172),(-.049,-.11,.109),(-.05,-.119,.066),(-.049,-.15,.031)],
        [.046,.041,.033,.030,.029],22)
    b.oval('Butter',-.049,-.159,.030,.042,.054,.030,24,14)
    for j in range(3):
        b.oval('Butter',-.049+(j-1)*.021,-.194+.007*abs(j-1),.022,.0175,.023,.020,16,10)
    # Fitted collar and pendant.
    with b.at(.033,-.036,.251,az=.235,rx=.059,ry=-.121):
        b.band('BiscuitBlue',0,0,0,.087,.0138,40,12)
        b.band('Greenwash',0,0,.008,.088,.006,40,8)
        with b.at(0,-.095,-.016,rx=pi/2):
            b.band('AntiqueGold',0,0,0,.0115,.0035,22,7)
        b.oval('ToyGold',0,-.099,-.036,.024,.024,.022,24,14)
        b.band('AntiqueGold',0,-.099,-.038,.0236,.0027,26,7)
        b.oval('Cinder',0,-.12,-.043,.005,.003,.005,12,8)
    # A tuft over the left shoulder.
    b.oval('Marmalade',.089,-.064,.217,.053,.047,.047,22,14)
    skinned(g,r,b,'Apron and bell','Seat')

def facework(g,r):
    b=Builder()
    with b.at(*HEAD):
        b.oval('Fur',0,0,0,.135,.115,.122,44,30)
        # Stripe tips hug the forehead.
        for i in [-1,0,1]:
            x=i*.034
            # The stripe starts above the eyes.
            path=[]
            for j in range(13):
                a=.437+.117*j+.143*abs(i)
                q=x*(1-.22*sin(a));u=sqrt(max(0,1-(q/.135)**2))
                path.append((q,-.115*cos(a)*u*.991,.122*sin(a)*u*.992))
            b.pipe('Toffee',path,[.0019,.006,.008,.0095,.009,.008,.008,.008,.007,.006,.006,.004,.001],9)
        for s in [-1,1]:
            b.oval('Butter',s*.025,-.101,-.033,.045,.031,.034,26,16)
            with b.at(s*.082,-.085,-.026,az=s*.59,ry=s*.29):
                b.oval('Cheek',0,0,0,.023,.007,.011,20,11)
            for j in range(3):
                a=-.045+j*.013
                b.pipe('Cinder',[(s*.05,-.117,a),(s*.084,-.128,a-.002),(s*.121,-.129,a+(j-1)*.009),(s*(.172-.011*abs(j-1)),-.118,a+(j-1)*.018)],
                       [.00187,.00172,.00135,.00057],7)
            b.pipe('Cinder',[(0,-.133,-.029),(s*.007,-.133,-.039),(s*.014,-.133,-.041),(s*.023,-.132,-.037)],
                   [.0022,.0021,.00194,.0011],8)
        b.oval('Cinder',0,-.132,-.026,.014,.009,.0098,18,9)
        b.oval('TeaRose',0,-.1358,-.024,.011,.006,.0065,18,8)
    skinned(g,r,b,'Whiskers','Look')
    for i,s in enumerate([-1,1]):
        side='R' if s<0 else 'L'
        b=Builder()
        with b.at(*HEAD):
            for color,off,sh in [('Marmalade',0,1.),('TeaRose',-.019,.645)]:
                b.loft(color,[[(s*x+dx*w*sh,y+dy*d*sh+off,z)for dx,dy in ring(18)]
                    for z,x,y,w,d in [(.049,.084,0,.053,.032),(.078,.088,.001,.048,.031),
                    (.109,.099,.004,.036,.023),(.143,.113,.007,.018,.015),(.158,.118,.008,.01,.009),(.161,.119,.009,.004,.006)]
                    if color=='Marmalade'or z<=.143],True)
        skinned(g,r,b,'Ear.'+side,'Ear.'+side)
        b=Builder()
        with b.at(*(HEAD+EYES[i]),az=s*.332):
            b.oval('Cinder',0,0,0,.018,.010,.023,25,17)
            b.oval('Black',0,-.004,.002,.014,.008,.017,22,14)
            b.oval('EyeLight',-.004,-.011,.009,.0054,.003,.0054,14,10)
            b.oval('GoldTip',.005,-.009,-.009,.0027,.002,.0027,10,6)
        skinned(g,r,b,'Eye.'+side,'Blink.'+side)

def legs(g,r):
    b=Builder()
    rad=[.043,.044,.042,.040,.038,.035,.032,.031,.029,.028,.027,.026,.026,.027,.028]
    p=centers(1)
    sections=[]
    ax=p[0][1].orthogonal().normalized()
    for i,(pos,t)in enumerate(p):
        v=t.cross(ax).normalized();ax=v.cross(t).normalized()
        sections.append([pos+rad[i]*(u*ax+w*v) for u,w in ring(NC)])
    b.loft('Fur',sections,True)
    stripes(b,['Fur','Toffee','Butter'],NC,lambda k:'Toffee'if k in (5,6)else('Butter'if k>10 else 'Fur'))
    skinned(g,r,b,'Reach',[{limbname(i):1}for i in range(len(p))for _ in range(NC)])
    b=Builder()
    b.oval('Butter',*HOME,TOE,TOE,TOE,36,24)
    for i in [-1,0,1]:
        with b.at(*HOME):
            b.oval('Butter',i*.0154,-.024+.004*abs(i),-.004,.011,.014,.015,18,11)
            b.oval('Cheek',i*.013,-.012,-.0304+.0016*abs(i),.0051,.005,.0044,16,10)
    skinned(g,r,b,'Mitten','Mitten')
    b=Builder();tail=tailpath();n=16
    b.pipe('Marmalade',tail,[.033,.034,.033,.03,.029,.027,.026,.025,.024,.023,.022,.022,.02,.015,.005],n)
    stripes(b,['Marmalade','Toffee','Butter'],n,lambda i:('Toffee'if i in [2,5,6,9]else 'Butter' if i>=11 else 'Marmalade'))
    control=[('Seat',0),('Plume.01',1),('Plume.01',4),('Plume.02',7),('Plume.02',8),('Plume.03',11),('Plume.03',14)]
    weights=[]
    for i in range(len(tail)):
        a,bone,end,bone2=next((a,p,e,q)for(p,a),(q,e)in zip(control,control[1:])if a<=i<=e)
        u=ease((i-a)/(end-a));weights+=([{bone:1-u,bone2:u}]if bone!=bone2 else [{bone:1}])*n
    skinned(g,r,b,'Striped tail',weights)
def animate(r):
    p=r.pose.bones
    base=centers(1)
    for f in range(1,DUR+2):
        t=f-1
        wave=sin(TAU*t/54)
        def h(*v):return beat(f,*v)
        curious=h(4,19,32,47)
        track=h(20,42,47,59)
        like=h(49,64,71,87)
        check=h(67,85,94,112)
        pause=h(83,97,109,136)
        test=h(97,111,120,130)
        tip=h(114,129,135,153)
        wait=h(125,144,151,167)
        boot=h(137,157,178,197)
        last=h(175,191,195,211)
        # The sights lead the paw, interrupt the spin, then meet the boot.
        yaw=21+11*curious+15*track+18*like-47*check+2*pause+12*test+22*tip+6*wait+43*boot-8*last
        pitch=6-9*curious+14*track+6*like-27*check+6*pause-5*test+14*tip+7*wait-19*boot+5*last
        list_=1.4*wave-11*curious+13*like-13*check-4*test+10*tip-12*boot+10*last
        if f%2==1:
            bone=p['Look'];bone.rotation_quaternion=euler3((pitch,list_,yaw))
            bone.keyframe_insert(data_path='rotation_quaternion',frame=f,group='Look')
            flutter=h(8,11,12,17)+.81*h(98,101,103,108)+h(194,197,199,203)
            for side,s in [('L',1),('R',-1)]:
                b=p['Ear.'+side];b.rotation_quaternion=euler3((-6*like-9*boot+4*last,s*(3*curious-4*pause+4*wait),s*(3*wave+18*flutter)))
                b.keyframe_insert(data_path='rotation_quaternion',frame=f,group='Ear')
            for j,name in enumerate(tailbones()):
                swing=(sin(TAU*t/108-.41*j)+.53*sin(TAU*t/54-.52*j))/1.53
                b=p[name]
                b.rotation_quaternion=euler3(((-8*curious-6*pause-10*like-9*boot)*(j>0),(-9*tip+6*check)*(j>0),swing*(3+4*j)+(4*like-4*test+6*wait)))
                b.keyframe_insert(data_path='rotation_quaternion',frame=f,group='Tail')
        blink=max(h(3,6,8,12),h(55,57,58,61),h(91,93,94,96),h(129,131,132,135),h(185,190,193,198))
        for side in ('L','R'):
            eye=p['Blink.'+side]
            eye.scale=(1,1,1.-.916*blink)
            eye.keyframe_insert(data_path='scale',frame=f,group='Blink')
        reach=centers(f)
        for i,(pt,unit) in enumerate(reach):
            b=p[limbname(i)]
            b.location=pt-base[i][0]
            b.rotation_quaternion=base[i][1].rotation_difference(unit)
            for d in ('location','rotation_quaternion'):b.keyframe_insert(data_path=d,frame=f,group='Foreleg')
        toe=p['Mitten']
        toe.location=wrist(f)-HOME
        toe.rotation_quaternion=Quaternion((0,1,0),twist(f))
        for attr in ('location','rotation_quaternion'):toe.keyframe_insert(data_path=attr,frame=f,group='Mitten')
    linear(r)
    r.animation_data.action.name='Biscuit | One more turn'

def create():
    g=col('50 | Biscuit')
    r=skeleton(g)
    bodyshape(g,r);facework(g,r);legs(g,r);animate(r)
    print('ASSET Biscuit',len(r.data.bones),len(r.children),flush=True)
    return r
