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
    step=.052*sin(j+s*1.3)
    return s*(.133+.019*cos(j*3.157+s*.61)),(-.038+step if standing else -.503+step*.437)
def seated_leg(j,s,steps):
    x,y=stirrup(j,s,False)
    ydev=(y+.503)
    # Width, centre X, front seam (y,z), back seam (y,z). Inside bend
    # compresses and outside bend lengthens, as in a pattern cut for sitting.
    controls=[]
    for z,rx,ry,k in [(.151,.063,.063,0),(.148,.078,.081,0),(.152,.085,.087,0),(.177,.086,.088,0),(.181,.083,.085,0),(.182,.079,.08,0),(.19,.079,.079,0),(.22,.081,.08,.02),(.279,.084,.083,.15),(.34,.092,.091,.4),(.385,.094,.094,.61)]:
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
      (.104,.110,-.234,.652,-.214,.455),
      (.106,.111,-.159,.651,-.159,.455)]):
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
        (.16,.062,.06,y,abs(x)),(.155,.079,.081,y,abs(x)),(.16,.086,.088,y,abs(x)),
        (.191,.086,.089,y,abs(x)),(.196,.084,.086,y,abs(x)),(.198,.079,.081,y,abs(x)),(.215,.08,.082,y,abs(x)),
        (.26,.083,.084,y*.93,abs(x)),(.328,.088,.092,y*.78,abs(x)*.8+.024),
        (.395,.091,.097,y*.7-.012,.122),(.45,.092,.095,y*.65-.021,.119),
        (.477,.092,.095,y*.55-.027,.118),(.497,.094,.099,y*.54-.029,.117),
        (.538,.096,.099,y*.45-.019,.116),(.61,.099,.108,y*.28-.004,.115),(.664,.104,.113,y*.16,.112)]:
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
            if seated:yield (x,along,.555+v*h)
            else:yield(x,-v*h,along)
    center={}
    sides={}
    for s in (1,-1):
        prev=last[s]
        target=list(d_ring(s,-.026 if seated else .745))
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
    tail=[(.024,.211,.556,.104),(.095,.207,.558,.105),(.133,.192,.56,.093),(.158,.15,.566,.078),(.168,.092,.568,.047)] if seated else [(.786,.212,0,.145),(.844,.206,0,.145),(.886,.193,0,.14),(.9,.163,0,.124)]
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
        for ps in (upright_leg if standing else seated_leg)(j,s,angles):
            new=m.row(ps)
            if old:m.bridge(old,new,cloth)
            else:m.patch(new,cloth)
            old=new
        ends[s]=old
    finish_waist(m,cloth,ends,not standing)
    m.finish(b,not standing)

