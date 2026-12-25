"""Closed rings, curved profiles and a connected quadruped cage."""
from cats import *
from mathutils import Vector,Matrix,Quaternion,Euler
import numpy as np
V3=Vector
class Form:
 def __init__(self,name='Coat'):
    self.name=name;self.v=[];self.f=[];self.groups=[];self.block=[];self.tone=[];self.paints=[]
    self.style('base')
 def style(self,tone,bone='Head',tag=''):
    self.ink=tone;self.bone=bone;self.tag=tag
 def add(self,point,bone=None,tone=None,tag=None):
    self.v.append(tuple(point));self.groups.append(bone if bone!=None else self.bone)
    self.block.append(tag if tag!=None else self.tag);self.tone.append(tone if tone!=None else self.ink)
    return len(self.v)-1
 def ring(self,points,**cfg):return [self.add(a,**cfg) for a in points]
 def join(self,a,b):
    assert len(a)==len(b)
    self.f.extend((q,b[t-1],b[t],a[t]) for t,q in enumerate(a[-1:]+a[:-1]))
 def cap(self,ring,point=None,**cfg):
    if point is None:self.f.append(tuple(ring));return
    j=self.add(point,**cfg)
    self.f.extend((i,ring[t],j) for t,i in enumerate(ring[-1:]+ring[:-1]))
 def close(self,rows,first=None,last=None):
    for a,b in zip(rows,rows[1:]):self.join(a,b)
    self.cap(rows[0],first);self.cap(rows[-1],last)
 def ball(self,p,r,seg=16,n=10,rot=None,power=1):
    p=V3(p);trans=rot or Matrix.Identity(3)
    def at(a,b):
      x,y,z=cos(a)*cos(b),sin(a)*cos(b),sin(b)
      return p+trans@V3(tuple(s*copysign(abs(q)**power,q) for s,q in zip(r,(x,y,z))))
    rows=[self.ring(at(tau*i/seg,pi*(j/n-.5)) for i in range(seg)) for j in range(1,n)]
    self.close(rows,at(0,-pi/2),at(0,pi/2))
 def tube(self,ps,rs,seg=10,axis=(1,0,0),loop=False,tones=None,bones=None):
    ps=list(map(V3,ps));a=V3(axis);rings=[]
    for j,p in enumerate(ps):
     d=ps[(j+1)%len(ps) if loop else min(j+1,len(ps)-1)]-ps[j-1 if j or loop else 0]
     d.normalize();a-=a.dot(d)*d
     if a.length<.01:a=d.orthogonal()
     a.normalize();b=d.cross(a);r=rs[j] if isinstance(rs,list) else rs
     rx,ry=r if isinstance(r,tuple) else (r,r)
     rings.append(self.ring([p+a*(rx*cos(i*tau/seg))+b*(ry*sin(i*tau/seg)) for i in range(seg)],
       bone=bones[j] if bones else None,tone=tones[j] if tones else None))
    for r,t in zip(rings,rings[1:]):self.join(r,t)
    if loop:self.join(rings[-1],rings[0])
    else:self.cap(rings[0]);self.cap(rings[-1])
 def revolve(self,center,levels,seg=24,rot=None,closed=False):
    p=V3(center);R=rot or Matrix.Identity(3);rows=[]
    for j,q in enumerate(levels):
     z,r=q[:2];tone=q[2] if len(q)>2 else None
     rx,ry=r if type(r) in (tuple,list) else (r,r)
     rows.append(self.ring([p+R@V3((rx*cos(i*tau/seg),ry*sin(i*tau/seg),z)) for i in range(seg)],tone=tone))
    if closed:
     for a,b in zip(rows,rows[1:]+rows[:1]):self.join(a,b)
    else:self.close(rows)
 def patch(self,points,center,normal,steps):
    rows=[]
    for scale,d in steps:
      rows.append(self.ring([V3(center)+V3(normal)*d+V3(pt)*scale for pt in points]))
    self.close(rows)
 def subdivide(self):
    # One Catmull–Clark refinement on a closed two-manifold cage.
    N=len(self.v);F=len(self.f);norm=[[] for x in self.v];mid=[[] for x in self.v];edges={}
    v=np.array(self.v);ids=[];u=[];k=[];a0=[];a1=[];fk=[];j0=[];j1=[]
    for fi,face in enumerate(self.f):
      for i,a in enumerate(face):
        b=face[i-1];e=tuple(sorted((a,b)));j=edges.setdefault(e,[len(edges)])
        j.append(fi);a0.append(a);a1.append(b);ids.append(fi);u.append(j[0])
        k.append(edges.setdefault(tuple(sorted((a,face[(i+1)%len(face)]))),[len(edges)])[0])
    ec=np.array(list(edges.keys()))
    assert all(len(q)==3 for q in edges.values())
    ef=np.array([a[1:] for a in edges.values()])
    fp=np.zeros((F,3));np.add.at(fp,ids,v[a0]);fp/=np.bincount(ids)[:,None]
    ep=(v[ec[:,0]]+v[ec[:,1]])*.5
    nv=np.zeros_like(v);n=np.bincount(a0,minlength=N).clip(1)[:,None]
    np.add.at(nv,a0,fp[ids]+2*ep[u]);nv=(nv/n+(n-3)*v)/n
    self.v=np.concatenate((nv,fp,ep*.5+(fp[ef[:,0]]+fp[ef[:,1]])*.25)).tolist()
    self.f=np.column_stack((a0,np.array(u)+N+F,np.array(ids)+N,np.array(k)+N+F)).tolist()
    self.tone=[self.ink]*len(self.v);self.groups=[self.bone]*len(self.v);self.block=[self.tag]*len(self.v)
def leg(p,s,hind):
    side=lr(s);L=p.L;H=p.h;x=s*(5.47 if hind else 4.87)*(.4+.6*p.w)
    if hind:
      return [(x,13.93*L,22.53*H),(x+.33*s,8.95*L,14.14*H),(x,16.55*L,7.68*H),(x,13.8*L,3.04*H),(x,10.7*L,1.56*H)]
    return [(x,-13.6*L,23.49*H),(x,-9.74*L,14.18*H),(x,-14.5*L,3.26*H),(x,-17.7*L,1.63*H)]
def joint_names(hind,s):
    return [q+lr(s) for q in (['Thigh','Shin','Hock','HindPaw'] if hind else ['Upper','Forearm','ForePaw'])]
def cat_body(p):
    g=Form('Torso');g.style('body','Spine');H=p.h;L=p.L;W=p.w
    # Socket boundaries occupy six longitudinal and six radial intervals.
    sections=[(-21.55,1.46,24.15,2.27),(-21.15,3.5,23.71,4.23),
       (-19.75,5.91,23.09,6.67),(-18.46,7.32,22.35,7.95),(-16.45,8.23,21.93,8.59),
       (-13.9,8.77,21.41,8.99),(-11.34,8.9,21.1,9.08),(-8.83,8.71,20.97,9.06),
       (-6.53,8.49,20.95,8.88),(-4.11,8.25,21.05,8.69),(-1.36,8.08,21.22,8.37),
       (1.16,8.05,21.45,8.23),(3.82,8.35,21.57,8.19),(5.47,8.75,21.57,8.35),
       (7.72,9.25,21.64,8.58),(10.36,9.68,21.61,8.97),(13.45,9.78,21.37,9.15),
       (16.29,9.28,21.05,8.98),(19.12,8.21,20.82,8.38),(21.57,6.56,20.88,6.64),
       (22.97,4.27,21.57,4.65),(23.52,2.18,21.8,2.28)]
    n=28;grid={}
    for j,(y,w,zc,h) in enumerate(sections):
      for i in range(n):
       a=i*tau/n;index=min(i,n-i)
       if 1<index<7 and (2<j<8 or 13<j<19):continue
       x=sin(a)*w*W;z=zc*H-h*cos(a)*(.72*H+.28*W)
       if index<=1:
        u=max(S(-21,-17,y)*S(-4,-7,y),S(3,8,y)*S(23,18,y))
        x*=1-.58*u;z+=u*(2.05*H+.51*W)*(1.0-.15*index)
       grid[j,i]=g.add((x,L*y,z))
    def at(j,i):return grid[j,i%n]
    for j in range(len(sections)-1):
      for i in range(n):
       if ((1<=i<7) or (n-7<=i<n-1)) and (2<=j<8 or 13<=j<19):continue
       g.f.append((at(j,i),at(j+1,i),at(j+1,i+1),at(j,i+1)))
    g.cap([at(0,i) for i in range(n)],(0,-21.76*L,24.2*H))
    g.cap([at(len(sections)-1,i) for i in range(n)],(0,23.77*L,21.79*H))
    for s in (-1,1):
     for rear,start in [(False,2),(True,13)]:
      ring=[at(start,s*(1+i)) for i in range(6)]+[at(start+i,7*s) for i in range(6)]+[at(start+6,s*(7-i)) for i in range(6)]+[at(start+6-i,s) for i in range(6)]
      x0=abs(leg(p,s,rear)[0][0]);size=.53+.47*W
      levels=([(12.15,12.94,4.12,6.14),(11.65,11.81,3.83,5.43),(11.81,10.56,3.52,4.83),
           (12.81,9.32,3.14,4.33),(14.09,8.51,2.79,3.72),(15.35,7.67,2.55,2.88),
           (15.95,7.05,2.33,2.34),(15.51,6.28,2.12,2.08),(14.99,5.51,2.,1.98),
           (14.46,4.58,2.02,1.97),(14.02,3.72,2.09,2.08),(13.63,3.19,2.22,2.3)]
          if rear else [(-12.1,12.72,3.18,4.04),(-11.67,11.92,3.01,3.5),(-11.63,10.81,2.84,3.13),
           (-12.05,9.41,2.63,2.83),(-12.75,7.89,2.42,2.5),(-13.47,6.44,2.22,2.24),
           (-14.04,5.11,2.11,2.13),(-14.4,4.08,2.06,2.07),(-14.57,3.36,2.19,2.31)])
      if rear:
       blend=.923
       levels=[(y+blend*(v-y),z,rx,ry)for (y,z,rx,ry),v in zip(levels,[12.30,11.92,11.80,12.04,12.75,13.62,14.09,14.39,14.42,14.33,14.02,13.63])]
      yy=13.8 if rear else -14.5
      levels+=[(yy-.52,3.04,2.42,2.82),(yy-1.23,2.68,2.71,3.39),(yy-1.61,2.2,2.86,3.62),
       (yy-1.74,1.48,2.97,3.73),(yy-1.77,.74,2.94,3.59),(yy-1.73,.29,2.78,3.33),
       (yy-1.68,.046,2.35,2.89),(yy-1.6,0,1.94,2.34),(yy-1.6,0,.91,1.13)]
      for j,(y,z,rx,ry) in enumerate(levels):
       row=[]
       for i in range(24):
        a=tau*i/24-3*pi/4
        cor=1. if z>3 else .79
        xx=rx*size*copysign(abs(cos(a))**cor,cos(a))
        dy=ry*L*copysign(abs(sin(a))**cor,sin(a))
        if z<2.72 and dy<0:
         dy+=.41*exp(-((abs(xx)-1.08*size)/.35)**2)*S(-1,-3,dy)
        heel=S(.0,2.,z)*S(3.,1.52,z)
        shift=.61 if rear else .23
        if z<2.72 and dy<0:
         dy+=.41*exp(-((abs(xx)-1.05*size)/.52)**2)*S(-1,-3,dy)*heel
        row.append((s*(x0+xx*(1-.047*S(9.,14.,z))),y*L+dy,(z-shift*S(9.2,12.,z)*S(0,-2.8,xx))*H))
       if j==0:
        for amount in (.36,.74):
         points=[]
         for k,(pt,tgt) in enumerate(zip(ring,row)):
          # First bridge is biased towards the outside of the shoulder.
          src=V3(g.v[pt]);goal=V3(tgt)
          q=src.lerp(goal,amount if amount==.36 else .58)
          q.x+=s*(.21 if rear else .37)*S(4.,8.9,abs(q.x))*sin(amount*pi)
          q.z-=.22*S(4.,1.,abs(q.x))
          points.append(q)
         rw=g.ring(points);g.join(ring,rw);ring=rw
       rw=g.ring(row);g.join(ring,rw);ring=rw
      g.cap(ring,(s*x0,(yy-1.6)*L,0))
    # Relax the four socket transitions before subdivision. Preserve the sole and wrist.
    arr=np.asarray(g.v)
    edges=np.array([(i,fc[j-1]) for fc in g.f for j,i in enumerate(fc)]);ii=edges.ravel();kk=edges[:,::-1].ravel()
    influence=np.array([S(4.8,12,z/H)*S(24,17,z/H)*S(1.4,4.5,abs(y/L)) for x,y,z in arr])
    for _ in range(5):
      sumv=np.zeros_like(arr);np.add.at(sumv,ii,arr[kk])
      arr+=.53*influence[:,None]*(sumv/np.bincount(ii)[:,None]-arr)
    g.v=arr.tolist();g.subdivide()
    return g
def tail_path(p,t):
    # Two broad, tangent arcs. The curl radius grows with the plume's thickness.
    sign=p.turn
    r=10.69*(.69+.31*p.tl)
    a=.292+.094*sin(p.ph)
    weight=min(t/.375,1)
    b=a+(pi/2-a)*weight
    y=r*(sin(b)-sin(a));z=r*(cos(a)-cos(b))
    z+=min(.275,max(0,t-.375))/.275*9.48*p.tl
    x=sign*(2.39+.99*sin(p.ph))*sin(pi*.83*min(t,.629))**2
    h=safe((t-.65)/.35)
    extent=(1.94+.264*cos(p.ph)+.079*sin(p.j))*h
    radius=max(5.62*p.tl,4.04*p.tw)
    sideway=radius*(1-cos(extent));z+=radius*sin(extent)
    phi=.671+.324*sin(p.ph*.91)
    x+=sign*sideway*cos(phi);y-=sideway*sin(phi)
    tilt=[0,.31,.07,.14,.53,.08,.21,.66,.09,.38][p.j]
    r=Matrix.Rotation(-tilt,3,'X')@V3((x,y,z))
    return V3((0,19.62*p.L,23.7*p.h))+r
def cat_tail(p):
    g=Form('Tail');g.style('tail','Tail.01');n=42
    ts=[i/n for i in range(n+1)]+[1.015,1.029,1.038]
    pts=[tail_path(p,t) for t in ts[:n+1]]
    d=(pts[-1]-pts[-2]).normalized();q=pts[-1].copy()
    pts.extend([q+d*1.77*p.tw*s for s in (.36,.71,.94)])
    rs=[(2.34-.76*t+.21*sin(pi*t))*p.tw for t in ts[:n+1]]+[1.48*p.tw,1.14*p.tw,.56*p.tw]
    g.tube(pts,rs,16,tones=['tail']*len(ts))
    g.block=[t for t in ts for k in range(16)]
    return g
