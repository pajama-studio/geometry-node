"""Wrapped facial details, nested triangular ears and enamel tags."""
from shapes import *
def Hx(p,z):
 return p.X*(1-.055*z+(.033+.092*(p.ch-.9))*exp(-((z+.24)/.29)**2))
def front(p,x,z):
    a=x/Hx(p,z/p.Z);b=z/p.Z
    roundness=max(.0,1-a*a-b*b)**.471
    # Sculpt both whisker pads, the bridge, the chin and two eye sockets into the face.
    cheeks=1.78*p.ch*exp(-((abs(x)-1.63)/2.04)**2-((z+3.17)/1.69)**2)
    bridge=1.42*exp(-((x/1.51)**2+((z+1.56)/2.93)**2))
    chin=.91*exp(-((x/3.05)**2+((z+4.98)/1.83)**2))
    eyes=.44*exp(-((abs(x)-p.eye_gap)/2.49)**2-((z-p.eye_level)/2.64)**2)
    return -p.Y*roundness-(cheeks+bridge+chin-eyes)*min(1.,roundness*2)
def skull(p):
    g=Form('Head');g.style('face','Head')
    ctr=V3(p.mid);rows=[];n=104;m=62
    for j in range(1,m):
      t=pi*(j/m-.5);h=sin(t);z=h*p.Z;row=[]
      for i in range(n):
        a=tau*i/n;x=sin(a)*cos(t)*Hx(p,h)
        y=front(p,x,z) if cos(a)>.00001 else -cos(a)*cos(t)*p.Y
        if abs(cos(a))<1e-5:y=0
        row.append(ctr+V3((x,y,z)))
      rows.append(g.ring(row))
    g.close(rows,ctr+V3((0,0,-p.Z)),ctr+V3((0,0,p.Z)))
    return g
def ear_base(p,s):
 return V3(p.mid)+V3((s*p.X*.633,-1.17,p.Z*.557))
def ear_tips(p,s):
 return ear_base(p,s)+V3((s*(2.98+p.lean*4.85),.72+p.lean*1.61,8.43*p.eh))
def rim_ear(p,s):
    g=Form('Ear'+lr(s));g.style('ear','Ear'+lr(s));v=ear_base(p,s)
    def delta(x,z):
     t=(z+.52)/8.93
     return V3((s*(x*p.ew+p.lean*4.85*t),x*.32+(1.31+p.lean*1.61)*t,z*p.eh))
    profile=[(-4.87,-.67),(-4.17,.84),(-3.29,2.28),(-1.68,4.27),(.09,6.12),(1.56,7.48),
      (2.34,8.19),(2.95,8.43),(3.43,8.19),(3.72,7.49),(4.01,5.53),(4.29,3.37),(4.29,1.31),
      (4.15,-.6),(3.74,-2.25),(3.05,-3.71),(1.65,-4.43),(-.68,-4.41),(-2.92,-3.83),(-4.64,-2.02)]
    # Round the silhouette and fold the rim into an inset pink bowl.
    pairs=[]
    for i,x in enumerate(profile):
      a,b,c,d=[V3((*profile[k%len(profile)],0)) for k in (i-1,i,i+1,i+2)]
      pairs.extend([x,tuple((.5625*(b+c)-.0625*(a+d))[:2])])
    rows=[];middle=delta(.67,1.72)
    for r,d,t in [(.25,2.35,'ear'),(.62,1.94,'ear'),(.84,1.27,'ear'),(.966,.44,'ear'),
       (1,-.61,'ear'),(.972,-1.6,'ear'),(.9,-2.12,'ear'),(.8,-2.36,'earLight'),
       (.727,-2.15,'earLight'),(.667,-1.87,'blush'),(.538,-1.51,'pink'),(.344,-1.24,'pinkDeep'),(.194,-1.17,'pinkDeep')]:
      points=[]
      for x,z in pairs:
       q=middle.lerp(delta(x,z),r)
       q.y+=d*(1-.53*r*max(0,(z-1)/7)**1.25)
       q.y+=.82*S(5,8.2,z)*sin(p.ph+s*.35)*r
       points.append(v+q)
      rows.append(g.ring(points,tone=t))
    for a,b in zip(rows,rows[1:]):g.join(a,b)
    g.cap(rows[0],v+middle+V3((0,2.44,0)),tone='ear')
    g.cap(rows[-1],v+middle+V3((0,-1.16,0)),tone='pinkDeep')
    return g
def eye_base(p,s):
    x=s*p.eye_gap;z=p.eye_level
    return V3(p.mid)+V3((x,front(p,x,z),z))
def eye(p,s):
    g=Form('Eye'+lr(s));g.style('ink','Blink'+lr(s))
    m=V3(p.mid);xc=s*p.eye_gap;zc=p.eye_level
    rx=2.064*p.er;rz=2.26*p.er*(1+.047*sin(p.ph*3.7))
    def locate(a,b,d):
      x=xc+rx*a;z=zc+rz*(b+.074*a*s)
      return m+V3((x,front(p,x,z)-d,z))
    rows=[];N=36
    for t in [(1.059,1.046,-.37,'rim'),(1.048,1.025,.025,'rim'),(.99,1,.192,'ink'),(.96,.91,.332,'ink'),(.928,.86,.394,'eyeDark'),(.874,.814,.473,'iris'),(.769,.731,.651,'iris'),(.679,.692,.754,'irisBright'),(.612,.665,.808,'pupil'),(.59,.65,.839,'pupil'),(.453,.482,.932,'pupil'),(.265,.26,1.014,'pupil')]:
      a,b,d,tone=t
      row=[]
      for i in range(N):
        u=tau*i/N;r=sin(u);k=(.005 if tone=='rim' else .025)-.038*max(0,1-a)
        x=cos(u)*a-((1-a)*.12*s)
        z=r*b+k
        if r>0:z=z*(1-.08*s**2*r*r)+.015
        if tone=='rim' and r>0:z+=.034*r
        ink='eyeDark' if tone in ('iris','irisBright') and r>.5 else 'iris' if tone=='irisBright' and r>.0 else tone
        row.append(g.add(locate(x,z,d),tone=ink))
      rows.append(row)
    for a,b in zip(rows,rows[1:]):g.join(a,b)
    g.cap(rows[0],locate(0,0,-.6));g.cap(rows[-1],locate(-.07*s,0,1.051),tone='pupil')
    g.style('glint','Blink'+lr(s))
    g.ball(locate(-.293-.043*s,.318,.937),(.373*p.er,.192,.39*p.er),14,8)
    g.ball(locate(.237,-.316,.966),(.14,.118,.149),10,6)
    return g
def mouth(p):
    g=Form('Muzzle');m=V3(p.mid)
    def point(x,z,d=0):return m+V3((x,front(p,x,z)-d,z))
    # Rounded, slightly heart-shaped nose leather with a pair of recessed nostrils.
    g.style('nose','Head')
    profile=[(-1.1,.17),(-1.04,.44),(-.81,.55),(-.42,.52),(0,.47),(.42,.52),(.81,.55),(1.04,.44),(1.1,.17),(.94,-.11),(.63,-.38),(.26,-.66),(0,-.75),(-.26,-.66),(-.63,-.38),(-.94,-.11)]
    rings=[]
    for s,dy,t in [(.84,-.41,'noseDeep'),(1,.014,'noseDeep'),(.94,.33,'nose'),(.65,.535,'nose'),(.36,.626,'nose')]:
     rings.append(g.ring([point(x*s,-2.354+z*s,dy) for x,z in profile],tone=t))
    for a,b in zip(rings,rings[1:]):g.join(a,b)
    g.cap(rings[0],point(0,-2.354,-.46));g.cap(rings[-1],point(0,-2.354,.69))
    g.style('noseDeep')
    for s in [-1,1]:
     g.ball(point(.592*s,-2.41,.53),(.146,.091,.094),10,6)
    g.style('mouth')
    g.tube([point(0,-2.95-.71*t,.046) for t in np.linspace(0,1,7)],.092,7)
    for s in (-1,1):
     g.style('mouth')
     g.tube([point(s*t*1.796,-3.61-.45*sin(t*pi)**.93+.19*t,.044) for t in np.linspace(0,1,16)],
       [.085+.038*sin(pi*t)-.065*t*t for t in np.linspace(0,1,16)],8,(0,-1,0))
     g.style('freckle')
     for i,(u,z) in enumerate(((2.03,-2.84),(2.54,-3.28),(2.92,-2.69))):
      g.ball(point(s*u,z,.003),(.103,.092,.093),8,5)
    return g
def whiskers(p):
    g=Form('Whiskers');g.style('whisker')
    for s in (-1,1):
     for j,(x,z,u) in enumerate([(3.76,-2.74,1.6),(3.59,-3.17,0),(3.23,-3.51,-1.75)]):
      n=14;y0=front(p,x,z)
      pts=[];r=[]
      for i in range(n+1):
       t=i/n
       pts.append(V3(p.mid)+V3((s*(x+(10.2*p.ch**.4-j*.63)*t),y0-.02-1.49*sin(t*2.31)+1.45*t*t,z+u*t+.41*sin(pi*t)-.47*t*t)))
       r.append(.011+.072*(1-t)**.81)
      g.tube(pts,r,6,(0,0,1))
    return g
def throat(p):
    g=Form('Bib');g.style('bib','Neck')
    rows=[]
    for z,off,r,dep in [(-7.95,3.59,2.14,1.34),(-6.54,2.1,4.27,2.72),(-5.56,1.71,5.14,3.59),(-4.26,1.05,5.93,4.79),(-2.43,.72,6.6,5.92),(-1.2,.294,6.94,6.17),(-.76,.184,7.06,6.25),(.6,0,7.03,6.16),(1.66,-.291,6.94,6.09),(3.36,-.694,6.811,5.64),(5.52,-1.05,6.386,5.51),(7.15,-1.12,4.12,4.93)]:
      rw=[]
      for i in range(44):
       a=i*tau/44
       angle=cos(a)
       rw.append(g.add((r*p.w*sin(a),-16.58*p.L+off-dep*angle,23.48*p.h+z-angle*2.24*S(-8,-2,z))))
      rows.append(rw)
    g.close(rows)
    return g
def collar(p):
    g=Form('Collar');g.style('tape','Neck')
    rows=[];N=56
    for z,r,t in [(-1.11,-.22,'tapeDark'),(-1.08,.18,'tapeDark'),(-.93,.37,'tape'),(-.73,.427,'tape'),(.72,.427,'tape'),(.93,.37,'tape'),(1.08,.18,'tapeDark'),(1.11,-.22,'tapeDark')]:
      row=[]
      for i in range(N):
       a=i*tau/N
       row.append(g.add(((7.24*p.w+r)*sin(a),-16.58*p.L-(6.24+r)*cos(a),23.48*p.h+z-2.24*cos(a)),tone=t))
      rows.append(row)
    for a,b in zip(rows,rows[1:]+rows[:1]):g.join(a,b)
    g.style('brass','Neck')
    g.ball((0,-16.58*p.L-6.746,23.48*p.h-2.64),(.325,.385,.343),12,8)
    for i in range(-2,3):
      a=i*.46
      g.ball(((7.24*p.w+.428)*sin(a),-16.58*p.L-6.679*cos(a),23.48*p.h-2.24*cos(a)),(.183,.183,.183),10,6)
    return g
def tag_base(p):
 return V3((0,-16.58*p.L-6.85,23.48*p.h-2.84))
def trinket(p):
    g=Form('Tag');g.style('brass','Tag')
    o=tag_base(p)
    g.tube([o+V3((.56*cos(tau*i/20),-.13,.67*sin(tau*i/20)-.21)) for i in range(20)],.128,8,(0,1,0),True)
    mid=o+V3((0,-.28,-1.92))
    if p.charm==0:
     vv=[(-1.96,.05),(-1.66,.52),(-1.06,.925),(-.28,1.013),(.42,.81),(1.02,.31),(1.93,.904),(1.81,.02),(1.93,-.902),(1.02,-.32),(.42,-.81),(-.36,-.95),(-1.1,-.85),(-1.68,-.48)]
     # A bevelled silhouette. Use a fan inside the body and triangulate the concave tail.
     g.patch([(x,0,z) for x,z in vv],mid,(0,-1,0),[(.913,-.17),(1,-.105),(1,.113),(.919,.174)])
     g.style('ink','Tag');g.ball(mid+V3((-1,-.179,.17)),(.159,.057,.158),10,6)
     g.style('engraving','Tag')
     for a in (-.34,.045,.427):g.tube([mid+V3((a,-.183,.36)),mid+V3((a+.21,-.183,-.35))],.055,6)
    elif p.charm==1:
     g.ball(mid,(1.36,1.265,1.33),20,14)
     g.style('engraving','Tag');g.ball(mid+V3((0,-1.155,-.442)),(.258,.143,.262),12,8)
     g.style('brass','Tag');g.tube([mid+V3((1.356*cos(i*tau/24),1.27*sin(i*tau/24),.092)) for i in range(24)],.096,8,(0,0,1),True)
    elif p.charm==2:
     g.patch([(r*sin(i*pi/5),0,r*cos(i*pi/5)) for i in range(10) for r in [1.61 if i%2==0 else .85]],mid,(0,-1,0),[(.8,-.21),(1,-.08),(1,.09),(.8,.23)])
    elif p.charm==3:
     g.patch([(x,0,z) for x,z in [(-1.52,1.08),(1.52,1.08),(1.52,-1.08),(-1.52,-1.08)]],mid,(0,-1,0),[(.89,-.19),(1,-.11),(1,.105),(.88,.183)])
     g.style('engraving','Tag');g.tube([mid+V3((x,-.193,z)) for x,z in [(-1.34,.88),(0,-.22),(1.34,.88)]],.057,6,(0,1,0))
    else:
     g.style('glint','Tag')
     for j in range(6):
      th=tau*j/6;g.ball(mid+V3((.87*sin(th),0,.87*cos(th))),(.461,.196,.776),12,8,Matrix.Rotation(th,3,'Y'))
     g.style('brass','Tag');g.ball(mid+V3((0,-.13,0)),(.64,.264,.64),14,10)
    return g
