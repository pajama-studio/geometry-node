"""A robin, the shop window and a real room on the other side of the glass."""
from story_stage import *
def make_robin(st,pos,angle,limb):
    # Local +X points towards the bird's tail. The branch crosses the pads.
    dark='473023';root='92603b';rust='dc5827';chest='fc8a2d';moss='847247';ivory='f6e9c6'
    g=Model('Robin | Wings folded')
    ctx.view_layer.update()
    bvh=BVHTree.FromPolygons(data_world(limb).tolist(),[f.vertices[:] for f in limb.data.loop_triangles],all_triangles=True)
    transform=tcpt(pos[0],pos[1],angle)
    def contact(u,v,r=.103):
        x,y=transform(u,v)
        pt=bvh.ray_cast((x,y,pos[2]+3),(0,0,-1),9)[0]
        if pt is None:raise ValueError((u,v,x,y))
        return (u,v,pt.z-pos[2]+r)
    for side in [-1,1]:
        y=1.02*side
        pad=contact(-.31,y)
        g.cord('Leg',dark,[(.01,y*1.48,4.41),(.583,y*1.21,2.42),pad],.194,(0,1,0),seg=10)
        for j in [-1,0,1]:
            pts=[contact(-.31-1.03*u,y-(.69-j*.268)*side*u,.094-.061*u) for u in np.linspace(0,1,10)]
            g.cord('Toe',dark,pts,[.175-.098*i/9 for i in range(10)],(0,1,0),seg=9)
        g.cord('Toe',dark,[pad,contact(.26,y,.09),contact(.78,y*1.132,.063),contact(1.09,y*1.22,.012)],[.17,.138,.11,.057],(0,1,0))
    for j in range(3):
        g.pod('Tail',('5a4b37','756340','493d32')[j],(7.47,(j-1)*.866,6.41-(j%2)*.37),(5.72,1.07,.466),aim(0,-15+(j%2)*3,(j-1)*8),power=.72,seg=26)
    g.pod('Mantle',moss,(.11,0,6.63),(5.97,4.63,4.997),aim(0,15),seg=40,bands=25)
    g.pod('Belly',ivory,(-.86,0,5.26),(4.98,4.45,3.87),aim(0,13),seg=36,bands=24)
    g.pod('Bib',chest,(-3.43,0,7.158),(3.603,4.11,4.31),aim(0,8),seg=36,bands=24)
    for side in [-1,1]:
        g.pod('Wing','6c5a46',(2.03,side*3.39,6.75),(5.68,1.446,2.651),aim(0,13,side*-9),seg=32,bands=19)
        for j in range(3):
            g.pod('Flight',('5d4f3e','8b724e','a18c5e')[j],(3.86-j*.292,side*(3.91+j*.155),5.89+j*.696),(4.15,.482,.656),aim(0,13-j*3,-side*15),seg=22,bands=14)
        g.pod('Covert','8d8356',(.56,side*4.02,7.44),(2.755,1.025,1.82),aim(0,15,-side*5),seg=30)
        for j in range(2):
            g.pod('Wing bar','e3ce94',(.8+j*1.26,side*4.977,7.52-j*.31),(.498,.113,.218),aim(0,6,-side*8),seg=16,bands=10)
    body=g.item(st.fg,pos,angle)
    g=Model('Robin | Turn')
    pivot=V3((-2.93,0,10.26))
    g.pod('Crown','89794f',(-2.95,0,10.62),(4.35,4.17,4.09),seg=44,bands=28)
    g.pod('Hood',rust,(-4.19,0,10.155),(3.806,4.154,3.666),seg=44,bands=30)
    g.pod('Throat',chest,(-4.45,0,9.2),(3.255,3.93,3.286),seg=36,bands=26)
    for side in [-1,1]:
        g.pod('Orbital ring','c8a56a',(-5.705,side*3.598,11.4),(.974,.466,1.001),aim(z=-side*24),seg=24)
        g.pod('Eye','201e18',(-5.78,side*3.759,11.404),(.84,.491,.854),aim(z=-side*22),seg=28)
        g.pod('Catchlight',milk,(-6.13,side*4.067,11.77),(.229,.127,.2),aim(z=-side*29),seg=14,bands=10)
    g.lathe('Bill','423122',(-7.29,0,10.65),[(0,.83),(.42,.777),(1.11,.57),(2.83,.104),(2.89,.059)],aim(0,-89),seg=18)
    g.lathe('Bill edge','b47c3c',(-7.32,0,10.37),[(0,.616),(.52,.563),(2.62,.069)],aim(0,-93),seg=18)
    g.v=[tuple(V3(v)-pivot)for v in g.v]
    head=g.item(st.fg);head.parent=body;head.location=cm(pivot)
    smooth_keys(head,'rotation_euler',[(a,Euler(tuple(radians(v)for v in (x,y,z))))for a,x,y,z in [(0,10,14,-11),(8,12,16,-11),(12,-7,-4,3),(23,-8,-3,4),(29,10,4,11),(48,10,4,11),(51,-6,1,2),(64,-7,-3,-1),(69,4,16,-7),(78,10,14,-11)]])
    return body,head
def branch(st,p):
    rng=random.Random(72)
    g=Model('Wet pear branch')
    g.cord('Limb','603d2f',[(-10,-3,-6),(-7,-2,-3),(-4,-.7,-2.51),(-2,0,-1.93),(0,0,-1.784),(2,.28,-2.07),(9,.82,-3.84),(15,1,-4.74),(23,1.36,-10.3),(30,3.38,-10.24),(46,6,-21.3)],[.42,.74,1.31,1.68,1.82,1.96,2.01,2.16,2.29,2.69,3.06],(0,1,0),16)
    for start,end,n in [((-4.8,0,-2.6),(-7,-1.18,-6.06),3),((11.,1.,-4.41),(24.,1.,6.2),4),((16.,1.,-5.3),(8.,-1.,-17.),6),((23.,1.,-10.),(30.,4.,4.),4),((34.,3.,-14.),(43.,9.,-2.),5)]:
        points=[V3(start).lerp(V3(end),i/11)+V3((-.923,.76,1.42))*sin(pi*i/11) for i in range(12)]
        g.cord('Spur','6d4834',points,[.63-.53*i/11 for i in range(12)],(0,1,0),9)
        for j in range(n):
            R=aim(x=rng.uniform(-19,23),y=rng.uniform(-65,65),z=(170 if j%2 else 17)+rng.uniform(-18,18))
            origin=points[11-j*2];size=.64+rng.random()*.49;mid=origin+R@V3((3.2*size,0,0))
            g.pod('Leaf',rng.choice(['71965b','567248','bba046','929a48','c68339']),mid,(3.74*size,1.31*size,1.91*size),R,power=1.26,seg=20,bands=12)
            g.cord('Vein','c3be6b',[origin+R@(size*V3(q)) for q in [(0,0,0),(1.,-.967,0),(3.1,-1.32,0),(5.,-1.,0),(6.,-.51,0)]],.072,(0,0,1),6)
        if n==3 or n==6:
            for j in range(4):
                t=points[9]+V3((cos(j*1.85)*1.41,sin(j*1.85)*1.47,-1.5-.4*j))
                g.cord('Pedicel','825630',[points[9],t],.103,(0,1,0),7)
                g.pod('Berry','cb4325',t,(.835,.813,.89),seg=14,bands=9)
    return g.item(st.fg,p)
def window():
    st=Studio('Window',78,.24,'abcbe9',.11)
    st.play(27,8,-26.71,3.51,0,12,at=-2,speed=.906)
    st.play(32,1,5.38,.41,0,8,at=7,speed=1.21)
    ledge=-36.9
    st.object('Bread-counter',0,15.2,-88,0,(1.71,1,1),paint={elm:'b78352'})
    st.line('Weather board','225852',(0,ledge,-5.5),(212,6.98,11),.59)
    st.line('Outside sill','37756d',(0,ledge-5.11,.76),(185,10.8,3.91),.54)
    st.line('Gilt wire','d79647',(0,ledge-10.46,-.06),(184,1.28,.468),.166)
    g=Model('The reading room')
    for x in [-85,-44,49,90]:
        g.cube('Stile','386c65',(x,0,35),(3.5,6.57,70),.52)
        g.cube('Bolection','538f81',(x,-3.01,35),(5.28,1.44,70),.3)
        g.cube('Seal','234e4b',(x,.03,35),(6.96,1.77,70),.3)
    for z in [3.26,59.82,72.0]:
        g.cube('Cill','2c685f',(0,0,z),(207,6.18,3.67),.32)
        g.cube('Rail','40776b',(0,-2.5,z+.66),(207,1.94,1.183),.203)
    g.item(st.stage,(0,ledge,0))
    pane=st.line('Single glazing','daeaf0',(0,ledge,36),(205,.383,68),.087)
    glass(pane,'f5feff',1.,.011,1.499)
    pane.visible_shadow=False
    drops=Model('Beads on the outside')
    rand=random.Random(614)
    for j in range(286):
        x=rand.uniform(-62.,63.);z=rand.uniform(3.8,61.)
        if abs(x+22)<12.94 and abs(z-33.5)<9.61 or abs(x-8.21)<11.68 and abs(z-26.94)<8.2:continue
        r=rand.choices([.102,.15,.2,.29,.317,.379,.49],[5,7,6,2,2,1,1])[0]
        drops.pod('Bead','ebffff',(x,-.196,z),(r,.78*r,r*rand.uniform(1.,1.61)),seg=12,bands=8)
        if r>.32 and rand.random()<.54:
            drops.cord('Run','eeeaff',[(x,-.216,z),(x-.048,-.182,z+r*1.82),(x+.123,-.19,z+1.26),(x+.177,-.193,z+2.33)],[r*.65,r*.4,r*.31,r*.14],(0,1,0),8)
    o=drops.item(st.stage,(0,ledge,0));glass(o,'e8f9ff',1.,.027,1.336);o.visible_shadow=False
    bookwall(st,-145,235,-30,4,grain='91492e')
    
    for j in range(27):
        x=-107+j*8.5
        st.practical('Shop garland',(x,137,61+6*sin(.084*x+.41)),'ffba68',16,1.16)
    st.light('Window light',(-81,-99,91),(-16,-11,19),38,45,'bedaff',78)
    st.light('Warm shop',(-46,45,105),(2,-5,13),60,60,'ffba73',38)
    st.light('Sky after the rain',(66,-100,62),(8,-34,16),14,53,'d5eaff',74)
    st.light('Soft edge',(27,123,35),(1,229,44),.74,141,'ffad65',23)
    for l in st.pract.objects:
        if l.type=='LIGHT':l.visible_glossy=False;l.visible_transmission=False;l.visible_camera=False
    where=(33.04,-47.25,23.81)
    make_robin(st,where,-7,branch(st,where))
    st.shot('Window',(1,-31,27),(-.003,-1,.028),116,1.54,98,3.4,(2,-34,29),40)
    st.shot('Visitor',(0,-31,27.66),(-.084,-1,.063),113,1.55,89,4.1,(0,-33,29),46)
    st.shot('Who',(1,-30,27.5),(.088,-1,.061),117,1.61,92,3.1,(4,-36,27),38)
    st.shot('Two-pairs',(-10,-26,31.9),(.134,-1,.008),65,1.62,84,3.2,(-5,-25,31),33,group='detail')
    st.shot('Two-visitors',(22,-38,29.62),(-.117,-1,.071),58,1.56,83,7.8,(20,-42,30),45,group='detail')
    st.mark(Outside=0,A_chirp=13,Otis_turns=31,Miso_sees_it_too=43,One_more=65)
    return st.done()
