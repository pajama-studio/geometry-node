"""Original test dummies with a common 65-joint Mixamo naming contract."""
from common import *
from types import SimpleNamespace
PREFIX='mixamorig:'
COLUMNS=[
    dict(name='Pip',height=1.60,width=.94,depth=.95,radius=.255,colour='Pool',shade='Azure',trim='Ice',code=1),
    dict(name='Pace',height=1.80,width=1.,depth=1.,radius=.30,colour='Amber',shade='Heat',trim='Peach',code=2),
    dict(name='Rook',height=2.00,width=1.11,depth=1.075,radius=.36,colour='Acid',shade='Brass',trim='Lemon',code=3)]
def player(i):
    d=SimpleNamespace(**COLUMNS[i])
    d.k=d.height/1.8
    d.scale=(d.width*d.k,d.depth*d.k,d.k)
    return d
def side(s):return 'Left' if s>0 else 'Right'
def hand_nodes(s):
    Z=1.43
    out={}
    for name,y,x,l,r,spread in [('Index',-.034,.845,.086,.0112,-.010),('Middle',-.010,.851,.093,.0116,-.002),
                               ('Ring',.014,.847,.085,.011,.004),('Pinky',.036,.839,.068,.0094,.013)]:
        nodes=[]
        for u in (0,.44,.745,1):
            nodes.append(V(((x+l*u)*s,y+spread*u,Z-.002-.013*u*u)))
        out[name]=(nodes,r)
    out['Thumb']=([V((x*s,y,Z+z)) for x,y,z in [(.788,-.024,-.005),(.815,-.051,-.012),(.842,-.075,-.017),(.87,-.087,-.021)]],.0143)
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
        top=(.21*s,0,1.43);elbow=(.505*s,0,1.43);wrist=(.761*s,0,1.43)
        add(n+'Shoulder',(.042*s,0,1.445),top,'Spine2',(0,0,-1),n+' arm')
        add(n+'Arm',top,elbow,n+'Shoulder',(0,0,-1),n+' arm')
        add(n+'ForeArm',elbow,wrist,n+'Arm',(0,0,-1),n+' arm')
        add(n+'Hand',wrist,(.851*s,-.01,1.428),n+'ForeArm',(0,-1,0),n+' arm')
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
        pb.bone.color.palette='THEME04' if n.startswith('Left') else ('THEME01' if n.startswith('Right') else 'THEME09')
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
    return blend('Spine2','Neck',ease((z-1.49)/.108))
def torso(m,p):
    hot,dark,light=p.colour,p.shade,p.trim
    m.label='Suit'
    m.loft([( .858,0,0,.09,.073,'Ink'),(.873,0,.003,.136,.094,'Ink'),(.905,0,.006,.167,.116,'Midnight'),
            (.949,0,.005,.176,.121,'Midnight'),(.98,0,.003,.172,.115,'Midnight'),(1.009,0,0,.165,.107,'Ink'),
            (1.033,0,0,.162,.109,'Ink'),(1.043,0,0,.163,.113,'Cloud'),(1.05,0,0,.167,.114,'Ink'),
            (1.066,0,0,.168,.114,dark),(1.085,0,0,.161,.110,hot),(1.139,0,0,.155,.106,hot),
            (1.211,0,-.002,.166,.117,hot),(1.28,0,-.005,.18,.126,hot),(1.333,0,-.006,.192,.132,hot),
            (1.37,0,-.003,.196,.128,hot),(1.398,0,0,.198,.123,hot),(1.402,0,0,.199,.123,'Chalk'),
            (1.421,0,0,.2,.120,'Chalk'),(1.437,0,0,.19,.113,'Chalk'),(1.465,0,0,.16,.099,'Chalk'),
            (1.489,0,0,.111,.085,'Chalk'),(1.5,0,0,.09,.078,'Chalk')],28,pow=.81,w=spine_w)
    m.label='Collar'
    m.loft([(1.471,0,0,.089,.083,'Midnight'),(1.493,0,0,.103,.095,'Midnight'),
            (1.513,0,0,.103,.095,'Ink'),(1.522,0,0,.09,.081,'Ink'),(1.534,0,0,.065,.066,'Ink'),
            (1.594,0,0,.056,.06,'Jet')],24,pow=.9,w=spine_w)
    m.label='Buckle'
    m.box((0,-.112,1.035),(.072,.016,.045),'Denim',spine_w)
    m.box((0,-.122,1.035),(.044,.006,.009),'Chalk',spine_w)
    # A raised front instrument and a low profile pace marker around the spine.
    m.label='Chest patch'
    m.loft([(1.288,0,-.129,.054,.009,'Midnight'),(1.303,0,-.132,.059,.013,'Ink'),(1.368,0,-.128,.059,.014,'Ink'),(1.377,0,-.126,.052,.012,'Ink')],24,pow=.32,w=spine_w)
    for j in range(p.code):m.box(((j-(p.code-1)/2)*.024,-.145,1.333),(.013,.009,.042),'Chalk',spine_w)
    m.label='Back marker'
    m.loft([(1.242,0,.098,.066,.021,'Ink'),(1.257,0,.105,.077,.022,'Midnight'),(1.366,0,.109,.077,.023,'Midnight'),(1.38,0,.105,.067,.02,'Midnight')],24,pow=.42,w=spine_w)
    for j in range(p.code):m.box(((j-(p.code-1)/2)*.036,.134,1.32),(.021,.011,.065),'Chalk',spine_w)
    m.box((0,.125,1.277),(.081,.009,.007),light,spine_w)
def helmet(m,p):
    hot,dark,light=p.colour,p.shade,p.trim
    h='Head'
    m.label='Helmet'
    n=32
    # Crown and lower jaw share a single continuous shell.
    face=.74 if p.code==1 else (.82 if p.code==2 else .62)
    m.loft([(1.535,0,-.007,.063,.067,'Ink'),(1.547,0,-.012,.092,.096,'Ink'),(1.561,0,-.014,.108,.112,'Chalk'),
            (1.582,0,-.012,.118,.126,'Chalk'),(1.618,0,-.009,.125,.128,'Chalk'),(1.665,0,-.003,.127,.13,'Chalk'),
            (1.698,0,-.001,.127,.128,'Chalk'),(1.72,0,-.001,.126,.126,hot),
            (1.729,0,-.001,.125,.126,hot),(1.739,0,-.002,.123,.123,'Chalk'),
            (1.768,0,-.002,.107,.11,'Chalk'),(1.789,0,0,.077,.084,'Chalk'),(1.798,0,0,.039,.054,'Chalk'),
            (1.8,0,0,.021,.031,'Chalk')],n,pow=face,w=h)
    m.label='Visor'
    m.loft([(1.591,0,-.066,.081,.077,'Ink'),(1.599,0,-.065,.109,.087,'Ink'),
            (1.611,0,-.063,.121,.094,'Glass'),(1.682,0,-.061,.126,.096,'Glass'),
            (1.701,0,-.059,.121,.095,'Ink'),(1.709,0,-.057,.117,.09,'Ink'),(1.716,0,-.055,.103,.082,'Ink')],32,pow=.64,w=h)
    m.label='Optics'
    for s in (1,-1):
        m.ellipsoid((s*.045,-.155,1.646),(.009,.005,.021 if p.code!=3 else .013),'Signal',h,n=12,l=8,k=.7)
        for a,b,r,mat in [(.113,.133,.049,'Ink'),(.13,.144,.039,hot),(.142,.148,.025,'Chalk')]:
            m.cylinder((s*a,.01,1.651),(s*b,.01,1.651),r,mat,h,24)
        m.box((s*.148,.011,1.651),(.005,.022,.008),'Ink',h)
    for j in range(3):m.box(((j-1)*.022,.126,1.663),(.011,.01,.045),'Denim',h)
    if p.code==1:
        m.ellipsoid((0,.112,1.72),(.06,.038,.021),hot,h,n=16,l=8,k=.6)
    if p.code==3:
        m.loft([(1.699,0,-.031,.12,.126,'Ink'),(1.707,0,-.033,.135,.154,hot),(1.72,0,-.028,.131,.146,hot),(1.729,0,-.021,.12,.134,hot)],28,pow=.65,w=h)
def arm(m,p,s):
    n=side(s)
    hot,dark,light=p.colour,p.shade,p.trim
    def aw(v):
        x=abs(v[0])
        if x<.403:
            # The cut of the sleeve follows the shoulder. The top seam has more reach.
            return blend(n+'Shoulder',n+'Arm',(.935+.065*ease((x-.17)/.172)))
        if x<.665:
            inner=ease((.049-v[1])/.1)
            width=.098+.045*inner
            u=clamp(.5+(x-.505)/(2*width))
            return blend(n+'Arm',n+'ForeArm',mix(ease(u),u,.12+.78*inner))
        return blend(n+'ForeArm',n+'Hand',ease((x-.716)/.087))
    m.label=n+' sleeve'
    field=[(.139,.025,'Chalk'),(.163,.061,'Chalk'),(.19,.077,'Chalk'),(.224,.079,'Chalk'),
        (.247,.078,hot),(.267,.076,hot),(.299,.071,hot),(.306,.071,light),(.317,.071,hot),(.343,.067,hot),
        (.366,.064,dark),(.377,.061,'Midnight'),(.392,.059,'Midnight'),(.414,.057,'Midnight'),
        (.436,.056,'Midnight'),(.456,.054,'Midnight'),(.474,.053,'Denim'),(.491,.052,'Denim'),
        (.505,.0519,'Denim'),(.519,.052,'Denim'),(.537,.053,'Midnight'),(.557,.055,'Midnight'),(.578,.056,'Midnight'),
        (.599,.055,'Midnight'),(.626,.053,'Midnight'),(.651,.05,'Midnight'),(.678,.047,'Midnight'),(.692,.046,'Ink'),
        (.702,.047,'Chalk'),(.712,.046,'Chalk'),(.719,.046,hot),(.733,.045,hot),(.742,.043,'Ink'),(.758,.038,'Ink'),(.778,.033,'Ink')]
    m.loft([(x*s,0,1.43,r*.94,r,col) for x,r,col in field],16,'x',.91,w=aw)
    m.label=n+' palm'
    m.loft([(x*s,0,1.43+z,ry,rz,mat) for x,z,ry,rz,mat in [
        (.747,0,.03,.026,'Ink'),(.764,0,.035,.028,'Ink'),(.78,0,.039,.029,'Denim'),(.802,-.001,.044,.028,'Denim'),
        (.826,-.002,.048,.024,'Denim'),(.843,-.002,.047,.019,'Ink'),(.852,-.002,.04,.015,'Ink'),(.859,-.002,.03,.01,'Ink')]],16,'x',.77,w=aw)
    m.label=n+' hand patch'
    m.ellipsoid((s*.805,.002,1.454),(.026,.026,.007),light,n+'Hand',n=12,l=6,k=.58)
    for name,(nodes,r) in hand_nodes(s).items():
        m.label=n+' '+name
        rings=[];ws=[];mats=[]
        for t,rad in [(-.28,.82),(0,1.),(.31,.98),(.7,.91),(.91,.94),(1.1,.935),(1.47,.85),(1.89,.825),(2.1,.825),(2.52,.74),(2.76,.69),(2.92,.51),(3,.26)]:
            i=max(0,min(2,int(t)));u=t-i
            tangent=(nodes[i+1]-nodes[i]).normalized()
            if i>0 and u<.5:tangent=tangent.lerp((nodes[i]-nodes[i-1]).normalized(),.5-u).normalized()
            if i<2 and u>.5:tangent=tangent.lerp((nodes[i+2]-nodes[i+1]).normalized(),u-.5).normalized()
            center=nodes[i].lerp(nodes[i+1],u)
            a=tangent.cross(V((0,0,1))).normalized();b=tangent.cross(a).normalized()
            rings.append([center+(a*cos(j*tau/10)+b*sin(j*tau/10))*(rad*r) for j in range(10)])
            ii=max(0,min(2,round(t)))
            parent=n+'Hand' if ii==0 else n+'Hand'+name+str(ii)
            ws.append(blend(parent,n+'Hand'+name+str(ii+1),ease(.5+(t-ii)*1.2)))
            mats.append('Denim' if t<.91 or 1.1<=t<1.89 else 'Ink')
        m.solid(rings,mats,ws)

def leg(m,p,s):
    n=side(s);hot=p.colour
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
        return blend(n+'Foot',n+'Leg',ease((z-.101)/.115))
    m.label=n+' trousers'
    rows=[
        (.117,.001,.038,.042,'Ink'),(.143,.003,.042,.048,'Ink'),(.167,.005,.046,.051,'Chalk'),
        (.177,.006,.05,.056,'Chalk'),(.19,.007,.052,.058,'Ink'),(.203,.007,.054,.06,'Midnight'),
        (.231,.009,.053,.062,'Midnight'),(.267,.01,.057,.067,'Midnight'),(.306,.01,.061,.072,'Midnight'),
        (.344,.007,.064,.076,'Midnight'),(.379,.002,.063,.074,'Midnight'),(.405,-.003,.062,.071,'Midnight'),
        (.431,-.007,.061,.068,'Midnight'),(.455,-.011,.061,.066,'Midnight'),(.473,-.013,.061,.066,'Denim'),
        (.492,-.014,.062,.068,'Denim'),(.515,-.015,.064,.069,'Denim'),(.536,-.014,.064,.069,'Denim'),
        (.557,-.013,.065,.07,'Midnight'),(.58,-.012,.067,.072,'Midnight'),(.605,-.011,.069,.075,'Midnight'),
        (.633,-.010,.071,.079,'Midnight'),(.668,-.009,.074,.084,'Midnight'),(.697,-.008,.077,.088,'Midnight'),
        (.729,-.007,.08,.093,'Midnight'),(.762,-.006,.082,.096,'Midnight'),(.793,-.004,.084,.099,'Midnight'),
        (.823,-.002,.085,.099,'Midnight'),(.853,0,.087,.102,'Midnight'),(.884,.003,.087,.106,'Midnight'),
        (.911,.003,.085,.108,'Midnight'),(.933,.003,.082,.099,'Midnight'),(.956,.002,.072,.087,'Midnight'),
        (.972,0,.05,.055,'Midnight'),(.982,0,.028,.037,'Midnight')]
    m.loft([(z,.099*s,y,rx,ry,mat) for z,y,rx,ry,mat in rows],20,pow=.93,w=lw)
    m.label=n+' shoe'
    def fw(v):
        x,y,z=v
        if z>.116:return blend(n+'Foot',n+'Leg',ease((z-.105)/.102))
        return blend(n+'Foot',n+'ToeBase',ease((-y-.112)/.05))
    def shoe(v):
        x,y,z=v
        t=clamp((-y-.137)/.067)
        return ((.099+x)*s,y,z+.014*t*t)
    boot=[
        (0,0,-.058,.059,.135,'Jet'),(.007,0,-.058,.065,.141,'Ink'),(.015,0,-.058,.066,.142,'Cloud'),
        (.033,0,-.058,.066,.142,'Chalk'),(.039,0,-.058,.064,.141,hot),(.059,0,-.057,.062,.139,hot),
        (.075,0,-.051,.06,.131,'Chalk'),(.086,0,-.039,.059,.117,'Chalk'),(.097,0,-.021,.058,.097,'Chalk'),
        (.111,0,-.009,.057,.082,'Chalk'),(.126,0,-.004,.056,.073,'Ink'),(.143,0,-.002,.055,.065,'Ink'),
        (.15,0,0,.051,.06,'Ink')]
    m.loft(boot,24,pow=.68,w=fw,rotate=shoe)
    for j in range(3):
        m.label=n+' lace'
        m.box((s*.099,-.135+.015*j,.089+.009*j),(.062,.008,.009),'Ink',n+'Foot',Euler((.5,0,0)).to_matrix())
    m.label=n+' heel'
    m.box((s*.099,.077,.088),(.03,.015,.037),hot,n+'Foot')
def build(index):
    p=player(index)
    coll=collection(p.name+' / '+str(int(p.height*100))+' cm')
    rig=make_arm(p,coll)
    m=Mesh();torso(m,p);helmet(m,p)
    for s in (1,-1):
        arm(m,p,s);leg(m,p,s)
    ob=skin(m,rig,p,coll)
    return p,rig,ob,m
if __name__=='__main__':
    reset()
    p,rig,ob,m=build(int(arg('--pilot',1)))
    studio((0,0,.9),2.38,(.14,-1,.08),ground=0)
    render(W/'proofs'/'bind.jpg',960,900,8)
    save(W/'bind.blend',rig)

