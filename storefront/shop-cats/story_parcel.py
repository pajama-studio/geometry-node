"""Two noses at the returns counter. A crumpled shipping bow has already come off."""
from story_stage import *
def bow(g,where,size,tint='c33936',ax=0):
    # Tied cotton tape, two flat loops and cut tails.
    start=len(g.v)
    for side in [-1,1]:
        line=[V3((side*(.268+3.49*(1-cos(t))+.21*sin(t)),.31*sin(t)+.25*side,-.91*sin(t)+.29*(1-cos(t)))) for t in np.linspace(0,tau,43)]
        g.cord('Loop',tint,line,(1.31,.092),axis=(0,1,0),seg=14)
        pts=[]
        for j in range(31):
            s=j/30;pts.append((side*(.13+5.3*s+.72*sin(4.6*s)),.34*side-7.8*s,-1.15+.192*(1-s)+.92*exp(-5.5*s)+.387*sin(s*6.7)**2))
        g.cord('Tail',tint,pts,(1.082,.084),axis=(1,.4*side,0),seg=12)
    g.cube('Knot',tint,(0,0,.18),(2.98,3.22,2.7),1.25,q=6)
    base=V3(where);R=aim(z=ax)
    g.v[start:]=[tuple(base+R@(size*V3(q)))for q in g.v[start:]]
def gift(st,loc,sizes,angle,paper,ribbon):
    g=Model('Wrapped parcel')
    x,y,z=sizes
    g.cube('Wrap',paper,(0,0,z/2+.116),sizes,.43,q=3)
    for v in [-1,1]:
        g.cube('Band',ribbon,(v*(x/2+.016),0,z/2+.123),(.156,2.14,z+.16),.072)
        g.cube('Binding',ribbon,(0,v*(y/2+.016),z/2+.142),(2.14,.156,z+.24),.067)
    for h in [z+.124,.142]:
        g.cube('Tape',ribbon,(0,0,h),(x+.173,2.14,.149),.066)
        g.cube('Tie',ribbon,(0,0,h+.049 if h>1 else h-.046),(2.14,y+.162,.192),.079)
    bow(g,(0,0,z+1.36),.93,ribbon,7)
    return g.item(st.stage,loc,angle)
def covered(st,x,y,a):
    g=Model('Unwrapped')
    bow(g,(0,0,1.231),1.,'c7352b',13)
    g.cord('Loose ribbon',clay,[(.75,-.235,.371),(6.24,-2.04,.148),(11.2,-2.76,.168),(15.13,-1.82,.32),(17.04,-.97,.94),(18.13,.058,2.12),(18.92,1.27,2.18),(20.18,2.48,1.46),(21.44,3.22,.47),(23.11,3.31,.16),(26.41,2.43,.14)],(.985,.111),(0,1,0),16)
    return g.item(st.fg,(x,y,0),a)
def parcel():
    st=Studio('Parcel',96,.18,'abc7f6',-.38)
    x=-32.51;y=-3.43
    left=st.play(58,1,x,y,0,70)
    sx,sy,sz=2.068,2.354,1.45
    right=st.play(9,5,21.,-6.77,.572*sz,-71,at=3,speed=.952)
    st.object('Shipping-box',27.41,-4.884,0,0,(sx,sy,sz))
    surface(st,'Wrapping table',('a36b43','b57b4a','a57748','a46f4b'),width=21.3,y=-104,count=12)
    covered(st,-17.44,-33,0)
    st.line('Back wall','668787',(0,192,34),(315,5,165))
    g=Model('Post office')
    for row in range(3):
        for j in range(-6,7):
            v=25.14*j;w=22.18*row+8.01
            g.cube('Drawer',('224d45','285458','295758','27595b','245456')[(j+row)%5],(v,96,w),(24.9,17,21.95),.697,q=2)
            g.cube('Moulding','b48456',(v,87.48,w+2.4),(10.91,.59,5.61),.238,q=2)
            g.cube('Label','edd199',(v,87.18,w+2.4),(8.81,.33,3.97),.134,q=2)
            g.pod('Pull','ba8343',(v,86.8,w-3.81),(1.52,1.218,1.54),seg=12,bands=9)
    g.item(st.world,(10,58,0))
    gift(st,(-103.,48.,.0),(33.,21.,18.4),-13,'388178','d6a343')
    gift(st,(-102.,82.,.0),(22.,19.,20.4),-7,'be8955','bc3831')
    gift(st,(98.,49.,.0),(26.,27.,24.),-14,'963830','c49349')
    gift(st,(59.,57.,.0),(23.,19.,14.),2,'d2a05a','497967')
    st.light('North window',(-67,-47,104),(6,-8,21),29,54,'cbeaff',72)
    st.light('Paper bounce',(32,-81,41),(-11,-8,10),10,48,'ffedcf',49)
    st.light('Panes',(23,47,89),(7,2,13),38,51,'ffc095',22)
    st.light('Post bins',(-14,74,58),(5,143,24),5.1,59,'ffc691',53)
    for i in range(18):
        x1=-144+i*15.9
        st.practical('Bulb',(x1+3,118,66+sin(x1*.064)*9),'ffc66e',9,1.63)
    st.shot('Parcel',(1.71,-8,19.56),(.116,-1,.33),139,1.696,83,3.46,(-.5,-10,25),41)
    st.shot('Hello',(3.61,-7,17.89),(.301,-1,.231),140,1.716,77,3.91,(-1,-8,25),19)
    st.shot('Box-seat',(.51,-5,16.9),(-.045,-1,.716),141,1.502,76,5.5,(-3,-10,20),39)
    st.shot('Noses',(-2,-10,30.3),(.126,-1,.054),64,1.646,82,3.37,(-1,-10,29),21,group='detail')
    st.shot('Who-ordered-you',(1,-8,18.5),(-.071,-1,.351),145,1.67,84,4.5,(-1,-8,25),13)
    st.mark(A_box=0,A_suspicion=21,Greeting=42,My_box=86)
    return st.done()
