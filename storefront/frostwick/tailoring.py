"""Stitched garment surfaces. Control loops, shoulder rolls and sleeve cuffs are
part of the fabric, not separate solids. Coordinates use metres and -Y forward.
"""
from mathutils import Vector
from math import cos,sin,pi,sqrt,acos,atan2,radians,exp,copysign
from collections import defaultdict
def sc(v,e):
    return copysign(abs(v)**e,v) if abs(v)>1e-8 else 0.
def smooth(u):
    u=min(1.,max(0.,u))
    return u*u*(3-2*u)
class Fabric:
    def __init__(self):
        self.v=[];self.f=[];self.c=[]
    def pt(self,v):
        self.v.append(Vector(v));return len(self.v)-1
    def row(self,points):
        return [self.pt(p) for p in points]
    def patch(self,ids,c):
        self.f.append(list(ids));self.c.append(c)
    def bridge(self,a,d,c,loop=True):
        assert len(a)==len(d)
        for i in range(len(a) if loop else len(a)-1):
            j=(i+1)%len(a);self.patch((a[i],a[j],d[j],d[i]),c)
    def finish(self,b,support=False):
        from hands import refine
        pts,faces=refine(self.v,self.f)
        if support:
            # Flatten only the contact patch of the thighs. The transition
            # curves gently under the hamstrings into the back of the knee.
            for v in pts:
                if -.348<v.y<.149 and .415<v.z<.469:
                    z=max(0.,v.z-.4586)
                    v.z=.45504+z*(.01396/.0104)
        b.geometry(self.c[0],pts,faces,True)
        if len(set(self.c))>1:
            _,_,ids,_,slots=b.layers[b.layer]
            i=len(ids)-len(faces)
            for c,f in zip(self.c,self.f):
                n=len(f)
                ids[i:i+n]=[slots.setdefault(c,len(slots))]*n
                i+=n
            assert i==len(ids)
def stirrup(j,s,standing):
    if standing:
        return (.188*s-.008,-.122 if s==-1 else .111)
    return (.178*s, -.434 if s<0 else -.548)
def seated_leg(j,s,steps):
    x,y=stirrup(j,s,False)
    ydev=(y+.503)
    # Width, centre X, front seam (y,z), back seam (y,z). Inside bend
    # compresses and outside bend lengthens, as in a pattern cut for sitting.
    controls=[]
    for z,rx,ry,k in [(.165,.064,.064,0),(.171,.083,.084,0),(.176,.091,.092,0),(.205,.091,.093,0),(.209,.088,.09,0),(.211,.08,.082,0),(.218,.079,.079,0),(.235,.081,.08,.02),(.279,.084,.083,.15),(.34,.092,.091,.4),(.385,.094,.094,.61)]:
        cx=abs(x)*(1-k)+k*.112
        cy=y*(1-k)+k*(-.495+ydev*.39)
        controls.append((rx,cx,cy-ry,z,cy+ry,z))
    for idx,(rx,cx,oy,oz,iy,iz) in enumerate([
      (.094,.115,-.590,.424,-.398,.406),
      (.093,.113,-.590,.459,-.395,.421),
      (.098,.112,-.591,.501,-.391,.430),
      (.101,.111,-.588,.535,-.387,.438),
      (.102,.109,-.579,.570,-.380,.445),
      (.102,.109,-.561,.604,-.372,.451),
      (.103,.109,-.531,.631,-.363,.455),
      (.103,.108,-.492,.649,-.350,.457),
      (.102,.107,-.447,.657,-.327,.458),
      (.101,.107,-.392,.657,-.306,.457),
      (.102,.108,-.322,.655,-.264,.455),
      (.104,.110,-.283,.652,-.219,.455),
      (.106,.111,-.246,.651,-.167,.455)]):
        c=smooth((12-idx)/12)
        controls.append((rx,cx,oy+ydev*c*.50,oz,iy+ydev*c*.43,iz))
    for k,(rx,cx,oy,oz,iy,iz) in enumerate(controls):
        row=[]
        for a in steps:
            u=sc(cos(a),.898);v=sc(sin(a),.875)
            # A shallow diagonal compression behind the knee and the fabric
            # resting on the instep. Neither cuts across the kneecap.
            crease=-.006*exp(-((k-12.7-.91*u-.18*sin(j+s))/.9)**2)*max(0.,-v+.22)
            crease+=.0027*exp(-((k-14.1-.48*u)/1.2)**2)*max(0.,-v)
            crease-=.0036*exp(-((k-7.7+.52*u)/.86)**2)*max(0.,v)
            t=.5+.5*v*(1+crease/.1)
            row.append((s*(cx+(rx+crease)*u),oy*t+iy*(1-t),oz*t+iz*(1-t)))
        yield row
def upright_leg(j,s,steps):
    x,y=stirrup(j,s,True)
    for z,w,d,cy,cx in [
        (.165,.064,.064,y,abs(x)),(.171,.083,.084,y,abs(x)),(.176,.091,.092,y,abs(x)),
        (.205,.091,.093,y,abs(x)),(.209,.088,.09,y,abs(x)),(.211,.081,.082,y,abs(x)),(.223,.08,.082,y,abs(x)),
        (.26,.083,.084,y*.93,abs(x)),(.328,.088,.092,y*.78,abs(x)*.775+.028),
        (.395,.091,.097,y*.72-.012,.152+(abs(x)-.188)*.55),(.45,.092,.095,y*.65-.021,.143+(abs(x)-.188)*.32),
        (.477,.092,.095,y*.56-.027,.139),(.497,.094,.099,y*.54-.029,.136),
        (.538,.096,.099,y*.45-.019,.13),(.61,.099,.108,y*.28-.004,.119),(.664,.104,.113,y*.16,.112)]:
        row=[]
        for a in steps:
            u,v=sc(cos(a),.934),sc(sin(a),.942)
            delta=(-.0056*exp(-((z-.472-.023*u)/.026)**2)*max(0.,-v)
                   -.0048*exp(-((z-.247+.032*u)/.03)**2)*max(0.,v))
            row.append((s*(cx+u*(w+delta)),cy-(d+delta)*v,z))
        yield row
def finish_waist(m,cloth,last,seated):
    count=len(last[1]);half=count//2
    steps=[-pi/2+i*2*pi/count for i in range(count)]
    def d_ring(s,t,through=False):
        w,h=(.210,.1024) if seated else (.214,.135)
        along=t
        for i,a in enumerate(steps):
            x=max(0,sc(cos(a),.897))*w*s
            v=sc(sin(a),.87)
            if i>half:
                x=0.;v=1-2*(i-half)/half
                along=t+.021*(-cos(a))
            if i==0 or i==half:x=0.
            if seated:
                # The inner edge of the hip fold reaches the crotch sooner.
                yield (x,along-.069*v,.552+v*h)
            else:yield(x,-v*h,along)
    center={}
    sides={}
    for s in (1,-1):
        prev=last[s]
        target=list(d_ring(s,-.119 if seated else .745))
        for t in (.45,.78,1.):
            ids=[]
            for idx,(a,d) in enumerate(zip(last[s],target)):
                p=m.v[a].lerp(Vector(d),t)
                if idx==0 or idx>=half:
                    if t==1:
                        if idx not in center:center[idx]=m.pt(p)
                        ids.append(center[idx]);continue
                    p.x=s*(abs(m.v[a].x)*(1-t**1.28))
                ids.append(m.pt(p))
            m.bridge(prev,ids,cloth)
            prev=ids
        sides[s]=prev[:half+1]
    old=sides[1]+sides[-1][-2:0:-1]
    if seated:
        # Cut a single continuous overall. The outside of the bend travels
        # around the seat. The inner fold turns up beneath the bib.
        rows=[
           (.214,.026,.453,-.175,.655),(.215,.082,.454,-.165,.659),
           (.218,.133,.466,-.163,.664),(.218,.156,.489,-.165,.669),
           (.219,.167,.526,-.17,.674),(.221,.165,.586,-.178,.683),
           (.223,.148,.65,-.183,.693),(.221,.132,.686,-.188,.703),
           (.219,.13,.69,-.189,.707),(.22,.128,.701,-.192,.71),
           (.222,.127,.708,-.194,.716),(.218,.125,.711,-.196,.72),
           (.208,.102,.736,-.214,.737),(.203,.064,.81,-.239,.81),
           (.239,.02,.946,-.324,.953),(.209,-.046,1.037,-.321,1.035),
           (.129,-.073,1.075,-.316,1.075)]
        for k,(width,oy,oz,iy,iz) in enumerate(rows):
            new=[]
            for ang in steps:
                ease=smooth((k-6)/5)
                x=width*sc(cos(ang),.897+.103*ease)
                t=.5+.5*sc(sin(ang),.87+.13*ease)
                new.append((x,oy+(iy-oy)*t,oz+(iz-oz)*t))
            ids=m.row(new)
            shade='Dye' if k in (8,10) else 'Harness' if k==9 else 'Sleeve' if k>11 else cloth
            m.bridge(old,ids,shade);old=ids
        m.patch(old,cloth)
        return
    tail=[(.786,.212,0,.145),(.844,.206,0,.145),(.886,.193,0,.14),(.9,.163,0,.124)]
    for a,w,z,h in tail:
        new=[]
        for ang in steps:
            x=w*sc(cos(ang),.897);v=h*sc(sin(ang),.87)
            new.append((x,a,z+v) if seated else (x,-v,a))
        ids=m.row(new)
        m.bridge(old,ids,cloth);old=ids
    m.patch(old,cloth)
def trousers(b,cloth,j,standing):
    m=Fabric()
    ends={}
    angles=[-pi/2+2*pi*i/16 for i in range(16)]
    for s in [-1,1]:
        old=None
        for k,ps in enumerate((upright_leg if standing else seated_leg)(j,s,angles)):
            new=m.row(ps)
            if old:m.bridge(old,new,('Glow' if k==7 else 'Line' if k in (6,8) else 'Night' if k in (1,2,3) else cloth))
            else:m.patch(new,cloth)
            old=new
        ends[s]=old
    finish_waist(m,cloth,ends,not standing)
    m.finish(b,not standing)



def sleeve(b,a,e,w,cloth,cuff,trim=None,puffed=False,braid=False,marine=None,small=False):
    """Parallel sections, a finite bend radius and an integral turned cuff.
    The cuff moves along the forearm on acute gestures so the inside wall
    never reverses direction at the crook of the elbow.
    """
    from math import tan,ceil
    a,e,w=map(Vector,(a,e,w))
    d=(e-a).normalized()
    u=(w-e).normalized()
    theta=d.angle(u)
    x=d.cross(u).normalized()
    if x.length<.4:x=d.orthogonal().normalized()
    n=d.cross(x).normalized()
    full=(e-a).length
    roll=.090 if small else .102
    r=.0705 if small else .077
    q=.086 if small else .096
    h=roll*tan(theta/2)
    stop=full-h
    assert stop>.021,(stop,full,theta,tuple(a),tuple(e),tuple(w))
    m=Fabric()
    last=None
    def loop(center,outer,radius,col,deform=0.):
        nonlocal last
        pts=[]
        for j in range(12):
            angle=j*pi/6
            xa,ya=cos(angle),sin(angle)
            k=radius+deform*max(-ya,0.)**2
            pts.append(center+(x*xa+outer*ya)*k)
        ids=m.row(pts)
        if last is not None:m.bridge(last,ids,col)
        else:m.patch(ids,col)
        last=ids
    # Rounded sleeve head cut with an allowance that disappears into the vest.
    for t,ratio in [(-.986,.215),(-.869,.516),(-.595,.821),(-.267,.963),(0,1.)]:
        loop(a+d*(q*t),n,q*ratio,cloth)
    # The puffed version makes the shoulder fullness part of the same cloth.
    cut=[(.27,1.13),(.48,1.21),(.65,1.17),(.78,.923),(.875,.870),(1,r/q)] if puffed else [(.35,1.003),(.72,.914),(1,r/q)]
    if marine:
        cut=[(.111,1.),(.28,1.03),(.397,1.014),(.548,.988),(.665,.946),(.81,.903),(.914,.876),(1,r/q)]
    for i,(t,k) in enumerate(cut):
        c=marine if marine and i in (2,4,6) else cloth
        loop(a+d*stop*t,n,q*k,c)
    center=e-d*h-n*roll
    turns=max(2,int(ceil(theta/.34)))
    for i in range(1,turns+1):
        t=i*theta/turns
        outer=n*cos(t)+d*sin(t)
        loop(center+roll*outer,outer,r+.0022*sin(pi*i/turns),cloth,-.0031*sin(pi*i/turns))
    start=max(.015 if small else .021,h+.004)
    if not small:start=max(start,(w-e).length-.126)
    # Knit bands share edge loops with the turned-under lip.
    lip=.078 if small else .084
    stops=[(0,r+.001,cloth),(.006,lip-.005,cuff),(.012,lip,cuff)]
    if braid:
        stops.extend([(.021,lip+.001,trim),(.029,lip,cuff)])
    stops+=[(.032,lip+.0008,cuff),(.046,lip,trim or cuff),(.055,lip-.0008,cuff),(.062,lip-.005,cuff),(.065,lip-.014,cuff),(.064,lip-.029,cuff),(.059,.037,cuff)]
    assert start+.07<(w-e).length-.014,(start,theta,tuple(a),tuple(e),tuple(w))
    for dist,rad,c in stops:
        loop(e+u*(start+dist),outer,rad,c)
    m.patch(last,cuff)
    m.finish(b)
