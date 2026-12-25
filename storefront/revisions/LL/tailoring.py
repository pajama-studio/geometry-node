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
    assert stop>.032,(stop,full,theta)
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
    # Knit bands share edge loops with the turned-under lip.
    lip=.078 if small else .084
    stops=[(0,r+.001,cloth),(.006,lip-.005,cuff),(.012,lip,cuff)]
    if braid:
        stops.extend([(.021,lip+.001,trim),(.029,lip,cuff)])
    stops+=[(.032,lip+.0008,cuff),(.046,lip,trim or cuff),(.055,lip-.0008,cuff),(.062,lip-.005,cuff),(.065,lip-.014,cuff),(.064,lip-.029,cuff),(.059,.037,cuff)]
    assert start+.07<(w-e).length-.028
    for dist,rad,c in stops:
        loop(e+u*(start+dist),outer,rad,c)
    m.patch(last,cuff)
    m.finish(b)
