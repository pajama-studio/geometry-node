"""Original test dummies with a common 65-joint Mixamo naming contract."""
from common import *
from body_loops import *
from types import SimpleNamespace
PREFIX='mixamorig:'
COLUMNS=[
    dict(name='Pip',height=1.60,width=.94,depth=.95,radius=.255),
    dict(name='Pace',height=1.80,width=1.,depth=1.,radius=.30),
    dict(name='Rook',height=2.00,width=1.11,depth=1.075,radius=.36)]
def player(i):
    d=SimpleNamespace(**COLUMNS[i])
    d.k=d.height/1.8
    d.scale=(d.width*d.k,d.depth*d.k,d.k)
    return d
def side(s):return 'Left' if s>0 else 'Right'
def hand_nodes(s):
    Z=1.404
    out={}
    for name,y,x,l,r,spread in [('Index',-.034,.845,.086,.0112,-.010),('Middle',-.010,.851,.093,.0116,-.002),
                               ('Ring',.014,.847,.085,.011,.004),('Pinky',.036,.839,.068,.0094,.013)]:
        nodes=[]
        for u in (0,.44,.745,1):
            nodes.append(V(((x+l*u)*s,y+spread*u,Z-.002-.013*u*u)))
        out[name]=(nodes,r)
    out['Thumb']=([V((x*s,y,Z+z)) for x,y,z in [(.784,-.033,-.008),(.799,-.061,-.016),(.824,-.079,-.021),(.85,-.093,-.024)]],.0143)
    return out
def skeleton(p):
    bones={}
    def add(name,a,b,parent,z=(0,-1,0),group='Body',end=False):
        scale=lambda pt:V(tuple(t*u for t,u in zip(pt,p.scale)))
        bones[name]=dict(a=scale(a),b=scale(b),parent=parent,z=V(z),group=group,end=end)
    add('Hips',(0,0,.96),(0,0,1.044),None)
    add('Spine',(0,0,1.044),(0,0,1.174),'Hips')
    add('Spine1',(0,0,1.174),(0,0,1.30),'Spine')
    add('Spine2',(0,0,1.30),(0,0,1.49),'Spine1')
    add('Neck',(0,0,1.49),(0,0,1.565),'Spine2')
    add('Head',(0,0,1.565),(0,0,1.80),'Neck')
    add('HeadTop_End',(0,0,1.8),(0,0,1.846),'Head',group='Ends',end=True)
    for s in (1,-1):
        n=side(s)
        top=(.21*s,0,1.404);elbow=(.505*s,0,1.404);wrist=(.761*s,0,1.404)
        add(n+'Shoulder',(.042*s,0,1.445),top,'Spine2',(0,0,-1),n+' arm')
        add(n+'Arm',top,elbow,n+'Shoulder',(0,0,-1),n+' arm')
        add(n+'ForeArm',elbow,wrist,n+'Arm',(0,0,-1),n+' arm')
        add(n+'Hand',wrist,(.851*s,-.01,1.402),n+'ForeArm',(0,-1,0),n+' arm')
        for name,(nodes,r) in hand_nodes(s).items():
            prev=n+'Hand'
            for i,node in enumerate(nodes):
                part=n+'Hand'+name+str(i+1)
                end=nodes[i+1] if i<3 else node+(node-nodes[i-1])*.46
                add(part,node,end,prev,(0,-1,0) if name!='Thumb' else (-s*.5,-1,0),n+' fingers' if i<3 else 'Ends',i==3)
                prev=part
    for s in (1,-1):
        n=side(s)
        def pt(y,z):return (.099*s,y,z)
        add(n+'UpLeg',pt(0,.938),pt(-.015,.515),'Hips',(0,-1,0),n+' leg')
        add(n+'Leg',pt(-.015,.515),pt(0,.096),n+'UpLeg',(0,-1,0),n+' leg')
        add(n+'Foot',pt(0,.096),pt(-.128,.034),n+'Leg',(0,.55,-1),n+' leg')
        add(n+'ToeBase',pt(-.128,.034),pt(-.197,.034),n+'Foot',(0,0,-1),n+' leg')
        add(n+'Toe_End',pt(-.197,.034),pt(-.23,.034),n+'ToeBase',(0,0,-1),'Ends',True)
    assert len(bones)==65 and sum(not b['end'] for b in bones.values())==52
    return bones
def make_arm(p,coll):
    data=bpy.data.armatures.new(p.name+' • 65')
    rig=bpy.data.objects.new(p.name, data)
    coll.objects.link(rig);active(rig)
    keys=skeleton(p)
    groups={key:data.collections.new(key) for key in dict.fromkeys(v['group'] for v in keys.values())}
    bpy.ops.object.mode_set(mode='EDIT')
    for n,row in keys.items():
        eb=data.edit_bones.new(PREFIX+n)
        eb.head=row['a'];eb.tail=row['b'];eb.align_roll(row['z']);eb.use_deform=not row['end']
        if row['parent']:eb.parent=data.edit_bones[PREFIX+row['parent']]
        groups[row['group']].assign(eb)
    bpy.ops.object.mode_set(mode='OBJECT')
    groups['Ends'].is_visible=False
    data.display_type='OCTAHEDRAL'
    rig.show_in_front=True
    for n,row in keys.items():
        pb=rig.pose.bones[PREFIX+n]
        pb.rotation_mode='QUATERNION'
        pb.lock_location=(n!='Hips',)*3;pb.lock_scale=(True,)*3

    return rig
def skin(mesh,rig,p,coll):
    ob=mesh.object(p.name+' Shell',coll,p.scale)
    ob.parent=rig
    groups={n:ob.vertex_groups.new(name=PREFIX+n) for n,b in skeleton(p).items() if not b['end']}
    assert len(mesh.w)==len(ob.data.vertices)
    for i,row in enumerate(mesh.w):
        assert 1<=len(row)<=4 and abs(sum(row.values())-1)<1e-5,(i,row)
        for key,value in row.items():
            groups[key].add([i],value,'REPLACE')
    assert all(any(g.group==group.index for v in ob.data.vertices for g in v.groups) for group in groups.values())
    m=ob.modifiers.new('Skin • linear','ARMATURE');m.object=rig;m.use_deform_preserve_volume=False
    return ob
def spine_w(v):
    z=v[2]
    if z<1.13:return blend('Hips','Spine',ease((z-.962)/.163))
    if z<1.25:return blend('Spine','Spine1',ease((z-1.13)/.121))
    if z<1.49:return blend('Spine1','Spine2',ease((z-1.25)/.1))
    if z<1.545:return blend('Spine2','Neck',ease((z-1.468)/.077))
    return blend('Neck','Head',ease((z-1.545)/.051))
def torso(m,p):
    # The smooth blank head, neck, chest and pelvis share the same edge flow.
    m.label='Trunk'
    rows=[
        (.858,0,.072,.052),(.871,.004,.121,.081),(.898,.008,.156,.104),
        (.934,.01,.172,.118),(.97,.008,.172,.118),(1.006,.005,.165,.113),
        (1.052,.001,.155,.106),(1.09,0,.151,.103),(1.126,0,.151,.103),
        (1.17,-.001,.157,.108),(1.219,-.003,.161,.117),(1.272,-.006,.158,.124),
        (1.305,-.008,.173,.128),(1.354,-.007,.184,.125),(1.389,-.003,.19,.119),
        (1.413,0,.185,.11),(1.445,0,.153,.096),(1.477,0,.113,.081),
        (1.496,0,.092,.073),(1.511,0,.073,.066),(1.53,.001,.061,.06),
        (1.548,.002,.057,.059),(1.558,-.001,.057,.061),
        (1.567,-.015,.06,.077),(1.578,-.021,.066,.091),(1.593,-.019,.072,.099),
        (1.615,-.012,.08,.108),(1.638,-.006,.086,.114),(1.66,-.003,.09,.117),
        (1.686,0,.092,.118),(1.708,.001,.092,.117),(1.73,.002,.089,.113),
        (1.751,.002,.082,.104),(1.769,.002,.072,.091),(1.783,.002,.057,.073),
        (1.793,.002,.039,.05),(1.798,.002,.022,.029),(1.8,.002,.009,.012)]
    m.trunk=m.loft([(z,0,y,rx,ry,'Graphite',.89 if z<1.49 else .98) for z,y,rx,ry in rows[3:]],28,w=spine_w)
    drop(m,0)
def arm(m,p,s):
    n=side(s)
    def aw(v):
        x=abs(v[0])
        if x<.403:
            # Distribute shoulder rotation through the deltoid.
            return blend(n+'Shoulder',n+'Arm',(.67+.33*ease((x-.282)/.11)))
        if x<.665:
            inner=ease((.049-v[1])/.1)
            width=.098+.045*inner
            u=clamp(.5+(x-.505)/(2*width))
            return blend(n+'Arm',n+'ForeArm',mix(ease(u),u,.12+.78*inner))
        return blend(n+'ForeArm',n+'Hand',ease((x-.716)/.087))
    m.label=n+' arm'
    field=[(.139,.025),(.163,.059),(.19,.075),(.214,.079),(.236,.078),(.254,.076),
        (.282,.07),(.312,.066),(.348,.064),(.379,.061),(.411,.057),(.438,.053),
        (.456,.051),(.474,.049),(.491,.048),(.505,.048),(.519,.048),(.537,.05),
        (.557,.053),(.578,.054),(.599,.053),(.626,.05),(.651,.045),(.678,.04),
        (.698,.036),(.712,.034),(.725,.032),(.74,.031)]
    palm=[(.752,0,.031,.027),(.766,0,.034,.027),(.78,0,.039,.028),(.802,-.001,.044,.027),
        (.816,-.002,.046,.023)]
    profile=[(x*s,0,1.404,r*.94,r,'Graphite') for x,r in field]
    profile.extend((x*s,0,1.404+z,ry,rz,'Graphite',.84) for x,z,ry,rz in palm)
    cap=len(m.faces)
    loop=m.loft([row for row in profile if abs(row[0])>.27],20,'x',.97,w=aw)
    weld_shoulder(m,loop[0],cap,s,n)
    sockets=digits(m,loop,s,n)
    for name,(nodes,r) in hand_nodes(s).items():
        m.label=n+' '+name
        rings=[];ws=[];mats=[]
        for t,rad in [(-.28,.82),(0,1.),(.31,.98),(.7,.91),(.91,.94),(1.1,.935),(1.47,.85),(1.89,.825),(2.1,.825),(2.52,.74),(2.76,.69),(2.92,.51),(3,.26)]:
            if t<(1.1 if name=='Thumb' else .31):continue
            i=max(0,min(2,int(t)));u=t-i
            tangent=(nodes[i+1]-nodes[i]).normalized()
            if i>0 and u<.5:tangent=tangent.lerp((nodes[i]-nodes[i-1]).normalized(),.5-u).normalized()
            if i<2 and u>.5:tangent=tangent.lerp((nodes[i+2]-nodes[i+1]).normalized(),u-.5).normalized()
            center=nodes[i].lerp(nodes[i+1],u)
            a=V((-tangent.y*s,tangent.x*s,0)).normalized();b=tangent.cross(a).normalized()*s
            rings.append([center+(a*cos(j*tau/8)+b*sin(j*tau/8))*(rad*r) for j in range(8)])
            ii=max(0,min(2,round(t)))
            parent=n+'Hand' if ii==0 else n+'Hand'+name+str(ii)
            ws.append(blend(parent,n+'Hand'+name+str(ii+1),ease(.5+(t-ii)*1.2)))
            mats.append('Graphite')
        start=len(m.faces)
        finger=m.solid(rings,mats,ws)
        drop(m,start)
        strip(m,sockets[name],finger[0])

def leg(m,p,s):
    n=side(s)
    def lw(v):
        x,y,z=v
        if z>.71:
            inner=ease((.094-abs(x))/.096)
            return blend(n+'UpLeg','Hips',ease((z-.791+inner*.032)/.198))
        if z>.265:
            inner=ease((y+.07)/.128)
            width=.117+.064*inner
            t=clamp(.5+(z-.515)/(2*width))
            return blend(n+'Leg',n+'UpLeg',mix(ease(t),t,.15+.8*inner))
        if z>.116:return blend(n+'Foot',n+'Leg',ease((z-.105)/.108))
        return blend(n+'Foot',n+'ToeBase',ease((-y-.112)/.05))
    m.label=n+' shoe'
    rows=[
        (.132,0,.048,.061),(.145,.001,.045,.055),(.16,.002,.045,.053),
        (.183,.004,.046,.054),(.207,.006,.049,.057),
        (.231,.009,.053,.062),(.267,.01,.057,.067),(.306,.01,.061,.072),
        (.344,.007,.064,.076),(.379,.002,.063,.074),(.405,-.003,.062,.071),
        (.431,-.007,.061,.068),(.455,-.011,.061,.066),(.473,-.013,.061,.066),
        (.492,-.014,.062,.068),(.515,-.015,.064,.069),(.536,-.014,.064,.069),
        (.557,-.013,.065,.07),(.58,-.012,.067,.072),(.605,-.011,.069,.075),
        (.633,-.010,.071,.079),(.668,-.009,.074,.084),(.697,-.008,.077,.088),
        (.729,-.007,.08,.093),(.762,-.006,.082,.096),(.793,-.004,.084,.099),
        (.823,-.002,.085,.099),(.853,0,.087,.102),(.884,.003,.087,.106),
        (.911,.003,.085,.108),(.933,.003,.082,.099),(.956,.002,.072,.087),
        (.972,0,.05,.055),(.982,0,.028,.037)]
    def shoe(v):
        x,y,z=v
        t=clamp((-y-.137)/.067)
        return ((.099+x)*s,y,z+.014*t*t)
    boot=[(0,-.058,.055,.131),(.006,-.058,.061,.137),(.015,-.058,.063,.14),
        (.032,-.058,.063,.14),(.046,-.057,.061,.138),(.058,-.054,.059,.132),
        (.07,-.046,.057,.12),(.082,-.032,.055,.105),(.094,-.018,.054,.09),
        (.106,-.01,.052,.079),(.118,-.004,.05,.069)]
    legloop=m.loft([(z,0,y,rx,ry,'Graphite',.73+.23*ease(z/.17)) for z,y,rx,ry in boot+rows if z<.83],20,w=lw,rotate=shoe)
    weld_hips(m,legloop[-1],s,n)
def build(index):
    p=player(index)
    coll=collection(p.name+' / '+str(int(p.height*100))+' cm')
    rig=make_arm(p,coll)
    m=Mesh();torso(m,p)
    for s in (1,-1):
        arm(m,p,s);leg(m,p,s)
    compact(m)
    ob=skin(m,rig,p,coll)
    return p,rig,ob,m
if __name__=='__main__':
    reset()
    p,rig,ob,m=build(int(arg('--pilot',1)))
    studio((0,0,.9),2.38,(.14,-1,.08),ground=0)
    render(W/'proofs'/'bind.jpg',960,900,8)
    save(W/'bind.blend',rig)

