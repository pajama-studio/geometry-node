"""The sunny patch and the mystery of the missing mouse."""
from story_stage import *
def slipper(st,at,angle):
    # Wool mule. The open heel has a low felt insole and a stitched band.
    g=Model('Red slipper')
    g.cube('Cork','774438',(0,0,.563),(12.62,28.7,1.126),.53,corner=6.244,q=8)
    g.cube('Felt','b23b2f',(0,0,1.34),(12.671,28.8,1.18),.531,corner=6.291,q=8)
    g.cube('Lining','d3a064',(0,0,1.87),(11.34,27.9,.648),.292,corner=5.664,q=7)
    for j in range(20):
        a=(j-9.5)*pi/20
        g.pod('Topstitch',cream,(5.99*sin(a),-8.02-5.99*cos(a),1.792),(.34,.105,.107),aim(z=degrees(a)),seg=10,bands=7)
    levels=[(-1.5,6.23,8.01),(-.35,6.28,7.74),(2.4,6.3,7.37),(6,6.35,6.82),(8.,6.28,6.61),(9.9,5.91,6.08),(11.85,4.95,5.31),(13.4,3.36,4.04),(14.2,1.92,2.66),(14.29,.59,.79)]
    def arch(y,w,h,a,d=.0):
        return ((w-d)*cos(a),y,1.487+(h-d)*sin(a)**.847)
    with g.piece('Vamp','a9382c'):
        rows=[]
        for y,w,h in levels:
            pts=[arch(y,w,h,t)for t in np.linspace(0,pi,33)]
            pts.extend(arch(y,w,h,t,.47)for t in np.linspace(pi,0,33))
            rows.append(g.ring(pts))
        g.close(rows)
    for i in range(2):
        g.cord('Cuff','edd8aa',[arch(-1.58+i*.93,6.07,7.82-i*.22,t)for t in np.linspace(0,pi,30)],.656,(0,1,0),10)
    for t in np.linspace(0,pi,31):
        g.pod('Wool','ffe4b3',arch(-1.42,6.13,7.91,t),(.672,.851,.742),seg=12,bands=8)
    for i in range(11):
        g.pod('Stitch','ffcb7a',arch(1.19,6.3,7.577,(i+1)*pi/12),(.306,.132,.23),aim(y=(-15*i+76)),seg=12,bands=6)
    for j in [-1,1]:
        for i in range(4):
            g.pod('Snowflake','eed5a9',(.52*j,6.+.078*i,8.29),(.142,1.84,.133),aim(x=-7,y=0,z=i*45),seg=15,bands=6)
    return g.item(st.fg,at,angle,.786)
def radiator(st,x,y):
    g=Model('Cast iron radiator')
    g.cord('Supply','c9965e',[(-57,0,-.6),(-57,0,9),(-56,0,11),(-54,0,12),(-43,0,12)],1.6,(0,1,0))
    for i in range(-7,8):
        g.cube('Column','f0e0be',(i*6.21,0,30),(4.597,13.92,50.36),2.22,q=5)
    for z in [9,49]:
        g.cord('Header','d2b591',[(-46,0,z),(46,0,z)],3.47,(0,1,0),seg=20)
    for i in [-1,1]:
        g.cube('Foot','ead9b9',(34*i,0,3.6),(6.36,13.81,7.2),.73,q=3)
    return g.item(st.world,(x,y,0))
def gauze(st,pos):
    g=Model('Pleated curtain')
    with g.piece('Linen','fed9a8'):
        rows=[]
        for z in [0,.691,1.934,4.13,8.38,16,34,78,98,128,142]:
            ps=[]
            for side in [0,1]:
                for i in (range(157) if side==0 else range(156,-1,-1)):
                    t=i/156
                    x=(t-.5)*(48.-6.*(z/142))
                    y=3.22*sin(t*33+z*.004)+1.785*sin(t*11.2)+side*.22-2.39*exp(-z/6.3)
                    ps.append((x,y,1.34+z+(.889+.656*sin(t*23.1+.5))*exp(-z/4)))
            rows.append(g.ring(ps))
        g.close(rows)
    return g.item(st.world,pos)
def dawn():
    st=Studio('Sunbeam',84,.226,'99bfec',-.53)
    ground=-.84
    surface(st,'Sun-warmed oak',('a7643f','c2814e','b97643','c48654','ce8758'),y=-133,z=ground,width=14.42,count=21,angle=-2)
    st.object('Reading-mat',0,1,ground,-3,(.85,.887,1),paint={mint:'618c89',pine:'224749',cream:'f4d89b'})
    st.line('Bedroom wall','9ba7a6',(0,69,54),(341,4.22,116),.45)
    st.line('Oak base','754128',(0,65,6.9),(345,4,15.48),.36)
    st.line('Ogee','da9a5c',(0,64.09,14.52),(345,4.36,2.26),.54)
    radiator(st,40.6,54.41)
    gauze(st,(-43,56,0))
    st.play(81,9,5.88,.63,0,-48)
    x=-34.7;y=-13.72;a=48.
    slipper(st,(x,y,0),a)
    tr=tcpt(x,y,a)
    st.object('Felt-mouse',*tr(-.63,-6.58),2.197,a+13,.935)
    slipper(st,(-34.41,7.44,0),77)
    st.object('Ball-of-yarn',29.51,-18.2,0,35,1.03)
    st.light('Window fill',(40,-41,61),(3,1,17),5.81,78,'bfd4f3',74)
    st.light('Bounce',(-40,-74,39),(3,1,17),4.72,51,'ffe6cc',42)
    # A real off-camera sash breaks a low golden shaft across the floor.
    st.light('Sun from the east',(-133,-72,121),(0,0,0),9.69,1.76,'ffd49b',kind='SUN')
    curtain=Model('Morning shadows')
    for k in [-1,1]:
        curtain.cube('Jamb','6b493e',(-122,-67+k*83.11,110),(4.1,90,236),.15)
        curtain.cube('Top and bottom','754633',(-122,-66,131+k*77.16),(4.1,102,70),.15)
    curtain.cube('Vertical shade',pine,(-122,-42,132),(4.34,6.87,151),.1)
    for h in [92,144.41]:curtain.cube('Crossbar',pine,(-122,-66,h),(4.21,116,6.23),.14)
    frame=curtain.item(st.world);frame.visible_camera=False
    st.shot('Sunbeam',(-1,-6,18),(-.146,-1,.346),108,1.556,74,4.41,(-6,-12,13),46)
    st.shot('Long-stretch',(0,-8,17),(.198,-1,.47),106,1.55,68,5.31,(-13,-14,15),47)
    st.shot('Mouse',(-19,-17,17.9),(-.258,-1,.303),64,1.205,74,4.53,(-18,-16,11),26,group='detail')
    st.shot('One-more-minute',(-3,-6,18.67),(-.451,-1,.59),110,1.486,64,5.7,(-12,-11,17),46)
    st.shot('Before-work',(-2,-6,19.8),(-.218,-1,.34),106,1.451,64,4.5,(-10,-11,17),14)
    st.mark(Up_early=0,Reach=31,Hold=42,Ready=82)
    return st.done()
