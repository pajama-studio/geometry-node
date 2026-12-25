"""Quad paths joining a blank human test figure. Inputs are right handed T-pose metres."""
from common import *
def strip(m,a,b):
    assert len(a)==len(b)
    for i in range(len(a)):
        m.polygon([a[i-1],a[i],b[i],b[i-1]],'Graphite',True)
def bridge(m,a,b,t):
    c=[m.vertex(V(m.xyz[i]).lerp(V(m.xyz[j]),t),blend(m.w[i],m.w[j],t)) for i,j in zip(a,b)]
    return c
def drop(m,idx):
    for a in (m.fm,m.faces,m.smooth):a.pop(idx)
def weld_hips(m,loop,s,n):
    drop(m,-1)
    trunk=m.trunk[0]
    if s==1:
        # 14 edges along the ilium and a shared six-edge arch.
        m.seat=[]
        for y,z in ((.091,.898),(.055,.864),(.006,.85),(-.042,.858),(-.073,.89)):
            m.seat.append(m.vertex((0,y,z),'Hips'))
    bound=[trunk[i if s==1 else (14-i)%28] for i in range(8)]+m.seat+[trunk[i if s==1 else (14-i)%28] for i in range(21,28)]
    for i in range(len(bound)):
        idx=bound[i]
        x,y,z=m.xyz[idx];outer=abs(x)/.173
        if i<=7 or i>=13:
            m.w[idx]=blend('Hips',n+'UpLeg',outer*.18)
    last=loop
    for t in (.26,.54,.8):
        c=bridge(m,loop,bound,t)
        for i,a in enumerate(c):
            x,y,z=m.xyz[a];rad=cos(tau*i/20)
            f=sin(pi*t)
            m.xyz[a]=(x+s*max(0,rad)*.005*f,y+sin(tau*i/20)*.008*f,z)
            fleg=mix(.89,.14*max(0,rad),t)
            m.w[a]=blend('Hips',n+'UpLeg',fleg)
        strip(m,last,c)
        last=c
    strip(m,last,bound)
def compact(m):
    hip_weights(m)
    indices=sorted(set(k for face in m.faces for k in face))
    imap={i:j for j,i in enumerate(indices)}
    m.xyz=[m.xyz[i] for i in indices]
    m.w=[m.w[i] for i in indices]
    m.part=[m.part[i] for i in indices]
    m.faces=[tuple(imap[k] for k in face) for face in m.faces]
    relax(m)
    # Make the glTF weight cutoff explicit before saving the native file.
    m.w=[weights({k:v for k,v in row.items() if v>.00015}) for row in m.w]

def hip_weights(m):
    for i,(x,y,z) in enumerate(m.xyz):
        if z<.685 or z>1.087:continue
        front=ease((.035-y)/.13)
        low=mix(.765,.688,front);high=mix(.973,1.064,front)
        weight=clamp((high-z)/(high-low));weight=mix(weight,ease(weight),.28)
        if weight==0:continue
        branch=ease((x+.044)/.088)
        upper=blend('RightUpLeg','LeftUpLeg',branch)
        pelvic=blend('Hips','Spine',ease((z-.962)/.163))
        m.w[i]=blend(pelvic,upper,weight)

def weld_shoulder(m,arm,cap,s,n):
    # Remove a quad window from the chest, then share its perimeter with the deltoid.
    drop(m,cap)
    def at(i,j):return m.trunk[i-3][j%28 if s==1 else (14-j)%28]
    window={at(i,j) for i in range(12,19) for j in range(-2,3)}
    cut=[i for i,face in enumerate(m.faces) if set(face).issubset(window)]
    assert len(cut)==24
    for i in cut[::-1]:drop(m,i)
    bound=[at(i,2) for i in range(15,19)]+[at(18,j) for j in (1,0,-1,-2)]+[at(i,-2) for i in range(17,11,-1)]+[at(12,j) for j in (-1,0,1,2)]+[at(i,2) for i in (13,14)]
    assert len(bound)==20
    # Pull the low edge of the armhole in, preserving chest volume on the front.
    for i,a in enumerate(bound):
        x,y,z=m.xyz[a];w=sin(i*tau/20)
        x*=1-.26*max(0,-w)
        m.xyz[a]=(x,y,z)
        m.w[a]=blend('Spine2',n+'Shoulder',clamp((abs(x)-.075)/.124))
    last=bound
    for t in (.22,.44,.64,.83):
        c=bridge(m,bound,arm,t)
        for i,a in enumerate(c):
            x,y,z=m.xyz[a];si=sin(tau*i/20)
            f=sin(pi*t)
            m.xyz[a]=(x,y+.011*f*cos(tau*i/20),z+f*.007*max(0,si)-f*.004*max(0,-si))
            k=.67*t+.14*f*max(0,si)
            m.w[a]=blend(m.w[bound[i]],n+'Arm',k)
        strip(m,last,c)
        last=c
    strip(m,last,arm)

def digits(m,loop,s,n):
    # Share each finger valley along one edge with its neighbour.
    drop(m,m.faces.index(tuple(loop[-1])))
    level=1.404
    end=loop[-1]
    m.label=n+' palm'
    y=[.046,.046,.036,.025,.014,.002,-.010,-.022,-.034,-.045,-.046]
    x=[.83,.83,.832,.834,.839,.84,.841,.839,.836,.834,.833]
    z=[0,.009,.014,.015,.018,.017,.019,.016,.017,.011,0]
    border=[]
    for i in range(20):
        k=min(i,20-i)
        border.append(m.vertex((x[k]*s,y[k],level-.002+z[k]*(1 if i<=10 else -1)),n+'Hand'))
    strip(m,end,border)
    seams=[border[0]]+[m.vertex(((x[i]+.009)*s,y[i],level-.002),n+'Hand') for i in (3,5,7)]+[border[10]]
    sockets={}
    for i,key in enumerate(('Pinky','Ring','Middle','Index')):
        k=2+i*2
        sockets[key]=[seams[i],border[k-1],border[k],border[k+1],seams[i+1],border[-k-1],border[-k],border[-k+1]]
    # The thumb exits the palm radially. Its rotation is independent of the fingers.
    a,b,c=loop[-4:-1]
    window={row[j] for row in (a,b,c) for j in (10,11,12)}
    cut=[i for i,face in enumerate(m.faces) if set(face)<=window]
    assert len(cut)==4
    for i in cut[::-1]:drop(m,i)
    sockets['Thumb']=[c[11],c[10],b[10],a[10],a[11],a[12],b[12],c[12]]
    m.w[c[11]]=blend(n+'Hand',n+'HandThumb1',.45)
    return sockets

def relax(m):
    # Only the new transition rows are faired. Keep soles and hinge loops exact.
    around=[set() for p in m.xyz]
    for face in m.faces:
        for i,j in zip(face,face[1:]+face[:1]):
            around[i].add(j);around[j].add(i)
    for step in range(5):
        prev=list(map(V,m.xyz))
        before=m.w[:]
        for i,(x,y,z) in enumerate(prev):
            hand=abs(x)>.759 and abs(x)<.848
            shoulder=1.196<z<1.516 and .079<abs(x)<.382
            hip=.8<z<1.02
            if not (shoulder or (hand and step<2) or (hip and step<3)):continue
            amt=.22 if hand else .37 if hip else .57
            adj=sorted(around[i])
            q=sum((prev[j] for j in adj),V((0,0,0)))/len(adj)
            m.xyz[i]=tuple(prev[i].lerp(q,amt))
            if shoulder:
                ws={}
                for j in adj:
                    for k,w in before[j].items():ws[k]=ws.get(k,0)+w/len(adj)
                parts=blend(before[i],ws,.51)
                m.w[i]=weights(dict(sorted(parts.items(),key=lambda x:-x[1])[:4]))

