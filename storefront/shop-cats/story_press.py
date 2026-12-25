"""Ink at the typewriter. A crumpled draft moves when the paw actually reaches it."""
from story_stage import *
def paperball(name,seed,r=2.9,tint='fff5cf'):
    b=bmesh.new();bmesh.ops.create_icosphere(b,subdivisions=3,radius=1.);b.verts.ensure_lookup_table();b.verts.index_update()
    rng=random.Random(seed);g=Model(name);g.style(tint)
    for v in b.verts:
        q=v.co.normalized()
        fac=.982+.108*rng.random()-(rng.random()*.392 if rng.random()<.481 else 0)
        fac+=.047*sin(q.x*10+q.y*5.3-1.9*q.z)
        if v.index%27==0:fac+=.135
        g.add(tuple(q*r*fac),tone=rng.choice([tint,tint,tint,tint,'dfc799','fffbe8']))
    for f in b.faces:g.f.append(tuple(v.index for v in f.verts))
    b.free()
    # A few surviving lines of type crease along triangular paper facets.
    for i,f in enumerate(g.f[:]):
        if rng.random()>.23:continue
        u,v,w=(V3(g.v[k])for k in f);c=(u+v+w)/3;n=(v-u).cross(w-u).normalized()
        a,b=(v-u),(w-(u+v)*.5)
        g.style(rng.choice(['765450','595455','5a5455','be5e36']))
        for j in range(rng.choice([1,2])):
            origin=c+b*(j*.227-.129)
            g.patch([a*xx*(.26-.07*j)+b*yy*.05 for xx,yy in [(-1,-1),(1,-1),(1,1),(-1,1)]],origin,n,[(1.,-.002),(1.,.012)])
    return g
def rolling(g,x,y):
    roll=aim(x=-.178*degrees((x-2.66)/2.74),y=.75*degrees((x-2.66)/2.74),z=-.21*degrees((x-2.66)/2.74))
    v=np.array(g.v)@np.array(roll).T
    z=-v[:,2].min()
    return v+np.array([x,y,z]),z,roll
def play_ball(st,ob,x0,y0,a):
    g=paperball('Draft fourteen',72,2.88)
    q=g.item(st.fg,rough=.796);q.data.polygons.foreach_set('use_smooth',np.zeros(len(q.data.polygons),dtype=np.bool_))
    tr=tcpt(x0,y0,a)
    ang=np.array(aim(z=a))
    faces=[p.vertices[:]for p in ob.data.loop_triangles]
    coords=[];turns=[];trace=[];first=2.66;prev=first
    def y(x):return -28.52-.17*(first-x) if t<41 else -29.347-.179*(x+2.206)
    for t in range(st.s.frame_end):
        st.s.frame_set(t+1)
        if t<16:val=first
        elif t>=41:val=-2.206
        else:val=prev
        cut=False
        if t in range(16,40) or t in range(42,65):
            vs=(data_world(ob)-np.array([x0,y0,0]))@ang
            bv=BVHTree.FromPolygons(vs.tolist(),faces,all_triangles=True)
            def touch(xt):
                v,_,_=rolling(g,xt,y(xt))
                return len(bv.overlap(BVHTree.FromPolygons(v.tolist(),g.f)))
            sg=1 if t<41 else -1
            val=prev
            if touch(val):
                cut=True;l=val;h=val-sg*1.85
                assert not touch(h)
                for i in range(14):
                    mid=(l+h)*.5
                    if touch(mid):l=mid
                    else:h=mid
                val=h-sg*.019
        elif 40<=t<42:val=-2.206
        elif t>=65:val=prev
        if t==27:begin=val;velocity=abs(coords[-1][0]-coords[-2][0])*100.
        if 27<t<41:
            # A scuffed paper ball quickly loses speed after it rolls off the paw.
            frac=(t-27)/13
            val=min(val,begin+(-2.206-begin)*(1.-(1.-frac)**2.13))
        if t==54:second=val
        if 54<t<=80:
            u=(t-54)/26
            val=max(val,second+8.72*(1.-(1.-u)**1.944))
        locy=y(val)
        v,z,ro=rolling(g,val,locy)
        coords.append((*[u*.01 for u in tr(val,locy)],z*.01));prev=val
        turns.append((aim(z=a)@ro).to_quaternion())
        if t>0 and turns[-1].dot(turns[-2])<0:turns[-1].negate()
        trace.append([t,round(val,5),round(locy,5),round(z,5),cut])
    q.rotation_mode='QUATERNION';keyed(q,'location',coords);keyed(q,'rotation_quaternion',turns);st.s.frame_set(1)
    put(ST/'qa'/'Ink-paper-cm.json',trace)
    print('SWAT',[(t,x)for t,x,y,z,c in trace if c],flush=True)
    return q
def machine(st,pos,angle):
    g=Model('The weekly | Typewriter')
    navy='264548';sea='418683';edge='286360';white='ffefc9';accent='bd3e27';dark='2b2d34';silver='b0a585'
    g.cube('Rubber feet',dark,(0,0,.49),(31.5,29.8,.98),.34,corner=2.82)
    g.cube('Frame',edge,(0,0,1.69),(33.7,32.,2.49),.775,corner=3.52)
    g.cube('Deck',sea,(0,0,2.72),(33.98,31.9,2.067),.73,corner=3.43)
    g.cube('Keyboard',dark,(0,-6.94,4.3),(28.73,15.72,2.21),.436,aim(x=11),corner=1.4)
    g.cube('Key guard',sea,(0,7.,7.11),(34.11,16.81,8.84),1.96,corner=3.72)
    for j in [-1,1]:
        g.cube('Cheek',sea,(j*15.6,-6.33,4.84),(2.54,17.55,3.97),.98,aim(x=11))
        g.lathe('Spindle',silver,(j*13.54,11.62,13.896),[(0,1.13),(5.,1.12)],aim(y=j*90))
        g.lathe('Adjuster',dark,(j*17.84,11.62,13.896),[(0,1.75),(.27,1.92),(2.64,1.925),(2.79,1.7)],aim(y=j*90))
        g.loop('Index',silver,(j*19.51,11.62,13.896),1.91,.102,aim(y=90),seg=32,tube=7)
    g.cube('Guard',navy,(0,10.33,11.75),(30.98,9.247,2.47),.94)
    g.lathe('Roller',dark,(0,11.62,13.896),[(-15.74,1.926),(-15.57,2.1),(15.57,2.1),(15.74,1.926)],aim(y=90))
    g.cube('Paper guide','827c6a',(0,9.55,14.45),(27.94,.83,1.91),.359)
    g.cube('Space bar',milk,(0,-13.72,4.57),(15.91,1.52,.734),.307)
    g.cube('Word mark','153f40',(0,-1.35,9.07),(11.87,.298,2.341),.141)
    for j in range(3):g.badge('Star',gold,((j-1)*3.17,-1.577,9.11),star(4,.743,.466),.135,aim(x=90))
    for j in range(4):
        for i in range(11):
            x=(i-5)*2.421+(.336 if j%2 else -.336);y=-11.1+j*2.761;z=4.12+j*.51
            g.lathe('Stem',silver,(x,y,z),[(0,.33),(1.14,.35)],seg=10)
            clr=accent if i==10 and j==2 else 'f0d49d' if j<3 else 'f6eacc'
            g.lathe('Key',clr,(x,y,z+1.04),[(-.26,.836),(-.14,1.025),(.2,1.026),(.429,.914),(.464,.748)],seg=14)
            g.cube('Type',dark,(x,y,z+1.506),(.391,.414,.024),.01,q=1)
    g.cord('Return',silver,[(-14,10.31,14.11),(-17.91,9.71,14.11),(-19.46,7,15.08),(-19.84,3.6,15.81)],.244,(0,0,1))
    g.cube('Handle',accent,(-19.84,3.6,15.81),(1.377,3.26,1.09),.497)
    # The sheet curls back from the carriage. Actual printed marks follow the paper.
    def curl(u,v,d=0):return (u,9.56+v*.12+.0097*v*v-d,14.62+v)
    with g.piece('Proof','ffeba9'):
        rows=[]
        for t in np.linspace(0,18,27):
            rows.append(g.ring([curl(u,t,d)for u,d in [(-10.45,-.043),(10.45,-.043),(10.45,.043),(-10.45,.043)]]))
        g.close(rows)
    for j in range(6):
        for i in range(4):
            v=12.8-j*1.69;L=2.71 if (i+j)%3==0 else 3.34
            g.cube('Ink',navy,curl(-6.29+i*4.12,v,.057),(L,.061,.282),.026,aim(x=-(6.8+v*1.12)),q=1)
    g.cube('Rule',accent,curl(0,14.36,.059),(16.1,.056,.185),.018,q=1)
    return g.item(st.fg,pos,angle,.505)
def sheets(st):
    g=Model('Drafts')
    rng=random.Random(773)
    for j in range(4):
        ang=aim(z=[7,-3,4,-11][j]);cx=30.16;cy=-4.96+j*.41;z=.084+j*.17
        g.cube('Proof',('e9d391','fdebab','fbecaf','fff1c0')[j],(cx,cy,z),(16.95,22.46,.168),.038,ang,q=2)
        if j==3:
            for i in range(11):
                length=(12.16 if not i%3 else 9.52)
                g.cube('Letters','6d5d52',V3((cx,cy,z+.092))+ang@V3((length*.5-6.78,7.84-1.42*i,0)),(length,.206,.042),.02,ang,q=1)
            for angle in [48,-48]:
                g.cube('Wrong','c43823',(cx,cy,z+.117),(17.,.448,.065),.03,aim(z=angle),q=2)
    g.item(st.fg)
    from story_atlas import pencil
    pencil(st,(29.,-22.81,.083),-32,'b93723')
def play():
    st=Studio('Play',80,.19,'a6cceb',-.35)
    a=-26.;x=5.4;y=3.04
    cat,obs=st.play(72,11,x,y,0,a)
    play_ball(st,obs['Torso'],x,y,a)
    surface(st,'Pine desk',('995730','a2683b','ac6442','9f5532'),width=18.88,count=13,y=-113,z=-.74)
    st.line('Blotter','38676a',(6.,.6,-.37),(76,77,.74),.325)
    st.line('Wall','e6bb72',(0,105.,50),(335,4.81,134),.34)
    st.line('Trim','c58348',(0,102.,6.4),(334,2.189,2.76),.46)
    machine(st,(-51.,-8.2,-.74),10.)
    st.object('Sprig',-51.5,59.15,-.74,-3,1.21)
    
    sheets(st)
    for j,loc in enumerate([(-26.61,-4.1),(-20.28,-14.91),(-25.2,-24.01)]):
        g=paperball('Another draft',249+j,2.8-j*.16)
        z0=g.bounds()[0][2]+.32;g.v=[(x1,y1,max(z0,z1)) for x1,y1,z1 in g.v]
        o=g.item(st.fg,(*loc,-g.bounds()[0][2]));o.data.polygons.foreach_set('use_smooth',np.zeros(len(o.data.polygons),dtype=np.bool_))
    st.light('Late sun',(-43,7,98),(5,-16,11),14,42,'ffcb88',71)
    st.light('Window',(72,-56,88),(-1,-16,22),19,49,'dbf0ff',66)
    st.light('Softbox',(-52,-70,31),(6,-14,17),5.5,44,'e5f7ff',71)
    st.light('Yellow rim',(51,47.,67.),(7,-3,24),29.,17,'ffd082',46)
    st.shot('Play',(-11.3,-9,21.55),(.149,-1,.381),128,1.51,78,4.4,(1,-16,18),52)
    st.shot('Proof-reader',(-10,-10.,21.54),(.26,-1,.556),130.,1.469,77,5.1,(3,-16,13),52)
    st.shot('Return',(-11.55,-10.22,22.33),(.052,-1,.233),128.,1.56,84,4.2,(.0,-17,12),54)
    st.shot('Rewrite',(-5.2,-17,21.82),(.042,-1,.214),60.,1.064,69,4.49,(-3,-22,15),25,group='detail')
    st.shot('Swat',(-6,-21.,9.8),(-.19,-1,.281),34,1.682,75,5.98,(-6,-23,5),53,group='detail')
    st.mark(A_bad_draft=0,First_paw=23,Second_paw=52,Out_it_goes=74)
    return st.done()
