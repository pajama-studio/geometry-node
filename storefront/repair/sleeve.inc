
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
def pullover(b,j,c,accent,width,standing):
    """Shape the contrast knit bands in the garment mesh itself."""
    data=[(.585,.170,.13,.001),(.605,.205,.159,.002),(.633,.215,.163,.003),(.673,width+.003,.157,0),(.716,width,.151,-.003),(.839,width-.012,.147,-.022),(.939,.223,.153,-.026),(.989,.208,.137,-.021),(1.034,.133,.112,-.016),(1.053,.093,.085,-.013)]
    marks=[(.621,.636)] if standing else [(.668,.682)]
    if j in (4,13,14,18,19):
        marks+=[(.711+i*.061,.731+i*.061) for i in range(1 if j==4 else 3)]
    levels=sorted(set([t[0] for t in data]+[z for p in marks for z in p]))
    # Align near-coincident profile knots with the knit bands.
    levels=[z for z in levels if any(z in m for m in marks) or min(abs(z-m) for pair in marks for m in pair)>.006]
    def shape(z):
        for a,d in zip(data,data[1:]):
            if a[0]-.0001<=z<=d[0]+.0001:
                t=(z-a[0])/(d[0]-a[0])
                return tuple(l*(1-t)+r*t for l,r in zip(a[1:],d[1:]))
    m=Fabric();last=None
    for z in levels:
        w,h,y=shape(z)
        wide=.0022 if any(z in m for m in marks) else 0.
        r=m.row([((w+wide)*cos(i*pi/12),y+(h+wide)*sin(i*pi/12),z) for i in range(24)])
        if last:
            color=accent if any(a<.5*(z+prev)<d for a,d in marks) else c
            m.bridge(last,r,color)
        else:m.patch(r,c)
        last=r;prev=z
    m.patch(last,c)
    m.finish(b)

