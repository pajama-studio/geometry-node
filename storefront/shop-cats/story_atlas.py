"""After hours. A reader has stepped away for tea. Someone is keeping their place."""
from story_stage import *
def combine(st,i,k,l,root,span):
    p=profile(i)
    with bpy.data.libraries.load(str(K/'Blender'/(p.label+'.blend')),link=False)as(src,dst):
        dst.actions=[CLIPS[l][0]]
    assert dst.actions[0].name==CLIPS[l][0]
    follow(root,k,l);root.animation_data.action.name='Then '+CLIPS[l][0]
    root['Performance']=CLIPS[k][0]+' + '+CLIPS[l][0]
    st.s.frame_end=span+1
def specs(st,pos,a):
    g=Model('Tortoiseshell frames');h=Model('Two reading lenses')
    for sign in [-1,1]:
        x=3.22*sign
        g.loop('Frame','732d20',(x,0,.253),(2.51,2.21),.25,tube=14)
        g.loop('Rim','b77732',(x,0,.413),(2.491,2.19),.079)
        h.lathe('Glass','c7dcef',(x,0,.29),[(-.113,(2.21,1.9)),(-.081,(2.41,2.1)),(.052,(2.37,2.06)),(.089,(1.44,1.41))],seg=64)
        g.cube('Hinge','67291f',(5.81*sign,.64,.344),(1.09,.86,.657),.18)
        g.pod('Brass pin',brass,(6.031*sign,.71,.628),(.213,.217,.12))
        z=.815+(.432 if sign>0 else 0)
        g.cord('Arm','532e24',[(sign*r,y,height) for r,y,height in [(6.05,.63,.54),(5.66,.594,z),(4.78,.567,z),(1.11,.543,z),(-2.55,.512,z),(-4.01,.195,z),(-5.68,-1.18,z)]],[.135,.172,.158,.156,.206,.241,.257],(0,0,1),12)
    g.cord('Bridge','c7914c',[(-.993,.446,.34),(-.403,.728,.418),(.44,.727,.417),(.944,.456,.34)],.209,(0,0,1),12)
    sh=g.item(st.fg,pos,a,.327)
    lens=h.item(st.fg,pos,a);glass(lens,'f5fafe',1,.042,1.445);lens.visible_shadow=False
    return sh
def rotgrid(x0,y0,a):
    tr=tcpt(x0,y0,a)
    return lambda p:(*tr(*p[:2]),p[2])
def chart(st,x,y,a):
    # Scale the actual illustrated guide into an atlas and print a new plate on the level pages.
    tr=tcpt(x,y,a)
    obj=st.object('Open-book',x,y,0,a,(1.91,1.94,1.08),exclude=['Illustration','Compass','Text'])
    level=2.271*1.08
    g=Model('Atlas | Constellation')
    blue='233951';yellow='ffd68c';text='453d35'
    g.lathe('Sky','1e354c',(-16.,3.86,level-.002),[(0,11.78),(.01,11.78)],seg=128)
    for radius in [3.2,5.4,7.87,10.7,11.33]:
        g.loop('Orbit',yellow if radius>10 else '4b768f',(-16,3.86,level+.011),radius,.0366 if radius>10 else .0298,seg=82,tube=6)
    for j in range(60):
        v=tau*j/60
        g.cube('Tick',yellow,(-16+11.02*sin(v),3.86+11.02*cos(v),level+.014),(.061,.36 if j%5 else .602,.014),.004,aim(z=-j*6),q=1)
    rng=random.Random(310)
    for j in range(67):
        r=rng.uniform(2,10.28);th=rng.uniform(0,tau)
        g.pod('Star',yellow,(-16+r*cos(th),3.86+r*sin(th),level+.012),(.102,.102,.018),seg=6,bands=4)
    path=[(-6.93,3.22),(-6.9,6.11),(-3.92,4.53),(-1.06,6.49),(-.98,2.95),(-2.35,1.04),(.43,-.15),(3.04,-3.1),(2.75,-5.93),(-3.85,-5.76),(-3.09,-1.63),(-5.42,1.05),(-6.93,3.22)]
    trail=[(2.75,-5.93),(5.91,-4.82),(7.48,-1.14),(7.71,1.88)]
    for ps in [path,trail]:
        pts=[(-16+u,3.86+v,level+.036)for u,v in ps]
        g.cord('Constellation',yellow,pts,.09,(0,0,1),seg=7)
        for u,v,w in pts[1:]:
            g.badge('North star',milk,(u,v,w),star(4,.601,.32),.045)
            g.pod('Star',yellow,(u,v,w+.036),(.261,.261,.088),seg=10,bands=5)
    for j in range(12):
        if j in [5,9]:continue
        x1=-27.64 if j<4 else -26.62
        if j<4:
            ln=(20.-j%3*2.04)
            g.cube('Ink',text,(x1+ln*.5,-11-j*1.61,level+.008),(ln,.295,.019),.006,q=1)
    for j in range(18):
        rng=random.Random(312+j);org=5.462 if j%6==0 else 4.45
        while org<24-(3.67 if j%6==5 else .0):
            length=rng.uniform(1.42,3.74)
            g.cube('Ink','554638',(org+length/2,16.49-j*2.,level+.003),(length,.303,.009),.003,q=1)
            org+=length+.49
    for x1 in [-16.,16.]:g.cube('Chapter rule','a57945',(x1,18.44,level+.003),(23.,.168,.011),.004,q=1)
    g.item(st.fg,(x,y,0),a)
    specs(st,(*tr(-17.6,-12.98),level+.014),a-13)
    return level+.013
def pencil(st,pos,a,shade='d88731'):
    g=Model('Chewed school pencil')
    g.lathe('Cedar','e8c384',(0,0,.412),[(-9.03,.057),(-8.71,.121),(-6.66,.401),(6.84,.4)],aim(0,90),seg=12)
    g.lathe('Lead','3b3232',(0,0,.412),[(-9.31,.061),(-8.55,.155)],aim(0,90),seg=12)
    g.lathe('Paint',shade,(0,0,.412),[(-6.98,.45),(6.66,.45)],aim(0,90),seg=6)
    g.lathe('Ferrule','a18053',(0,0,.412),[(6.36,.421),(6.53,.461),(7.68,.447),(7.71,.408)],aim(0,90),seg=22)
    g.lathe('Rubber','cc6c5b',(0,0,.412),[(7.66,.425),(8.47,.42),(8.54,.399),(8.59,.31)],aim(0,90),seg=22)
    for xx in [6.62,6.84,7.48]:g.loop('Ring','e6b462',(xx,0,.412),.449,.046,aim(0,90),seg=18,tube=8)
    return g.item(st.fg,pos,a)
def reading():
    st=Studio('Reading',104,.053,'757fff',-.69)
    surface(st,'Oak reading desk',('58332b','63372b','683e32','644031'),width=17.8,count=10)
    x=-2.;y=-8.1;a=-8;tr=tcpt(x,y,a)
    z=chart(st,x,y,a)
    who=44
    rt,obs=st.play(who,4,*tr(14.14,.75),z,a-8)
    combine(st,who,4,5,rt,104)
    litlamp(st,-31.64,31.3,0,28,1.17,6.39)
    st.object('Tea-mug',-46.,-7.93,0,-25,1.04)
    drink=Model('One sip gone');drink.lathe('Tea','854727',(0,0,0),[(1.44,3.73),(9.28,3.875),(9.34,3.772)],seg=52)
    scaled(drink.item(st.fg,(-46,-7.93,0),rough=.28),1.04)
    pencil(st,(-10.61,-34.21,.083),4)
    st.object('Sprig',-67.31,28.02,0,14,1.21)
    for i in range(4):
        st.object('Library-book',54.8,13.6,i*3.845,[-10,-4,7,18][i],1,paint={clay:[clay,'467976','d79037','33576b'][i],berry:'67453a'})
    bookwall(st,-158,153,-34,4,grain='8a482b',seed=91)
    st.light('Amber pool',(-30,-5,44),(6.1,-15,21.2),7.8,21,'ffb667',16)
    st.light('Winter moon',(54,57,71),(14,-9,20),14.5,36,'76adff',44)
    st.light('Cool page bounce',(34,-64,51),(7,-11,24),6.8,36,'c1d5ff',52)
    st.light('The next desk',(-76,108,61),(-42,144,36),1.18,35,'ffbd70',54)
    for i in range(19):
        x0=-110+10.21*i
        st.practical('Glow',(x0,97.,41.81+7.4*sin(.0631*x0+.087)),'ffcc7b',20,.677)
    st.shot('Reading',(-4,-10.1,18.4),(.091,-1,.687),111,1.47,74,4.5,(2,-16,17),80)
    st.shot('On-the-page',(-5,-12,14),(-.271,-1,1.31),105,1.455,64,6.7,(5,-16,16),84)
    st.shot('Bedtime',(-4,-10.4,17.8),(.149,-1,.488),108,1.485,74,3.9,(6,-21,22),78)
    st.shot('Bookmark',(-4,-11,12),(-.136,-1,3.96),83,1.37,72,6.7,(-1,-17,8),71,group='detail')
    st.shot('Reader',(6,-14,23.1),(-.094,-1,.279),58,1.08,76,3.9,(8,-25,31),79,group='detail')
    st.shot('First-sentence',(-4,-10.6,20.5),(-.106,-1,.527),113,1.39,79,4.5,(3,-20,22),6)
    st.mark(The_atlas=0,Pick_a_chapter=25,Settle_in=42,Finished_reading=84)
    return st.done()
