"""Palette masks in model space. Sharp flour marks sit over soft warm shadow washes."""
from face import *
def rgb(q):
    v=np.array([int(q[i:i+2],16) for i in (0,2,4)],float)/255
    return np.where(v>.04045,((v+.055)/1.055)**2.4,v/12.92)
def hexc(c):
    return ''.join('%02x'%i for i in np.uint8(np.clip(np.where(c>.0031308,1.055*np.maximum(0,c)**(1/2.4)-.055,c*12.92),0,1)*255+.5))
def soft(a,b,x):
    d=np.clip((x-a)/(b-a),0,1);return d*d*(3-2*d)
def dark(a,d=0):return np.maximum(a*d,0)
def paint(p,g,mask=False):
    name=g.name;cs=list(map(rgb,p.colors));b,ink,w,alt,eyes,tape,nose=cs
    t=p.f;j=p.j;px=p.ph
    bands=t in (0,2,9);light=t in (3,6)
    colors={'ink':'291d20','rim':'422f29','glint':'fff9e9','pupil':'17191b','mouth':'512d28','freckle':'975d48','pink':'e7897d','pinkDeep':'c35d52','blush':'eeae93','nose':'c86a68','brass':'e0a343','engraving':'60341e','whisker':'ffedc9','paper':'f9e7c8'}
    colors={k:rgb(q) for k,q in colors.items()}
    colors.update(iris=eyes,irisBright=mix(eyes,rgb('ffeba5'),.53),eyeDark=eyes*.34,nose=nose,noseDeep=nose*.41,
       ear=ink if t in (3,4,6) else b,earLight=mix(w,b,.32),tape=tape,tapeDark=tape*.61)
    if t in (7,1):colors['freckle']=rgb('75544d') if t==1 else rgb('e0bd95')
    if t==7:colors['mouth']=rgb('201818')
    if mask:b,ink,w,alt=np.eye(4,dtype=np.float32)
    if name=='Bib':
      v=np.asarray(g.v);return mix(b,w,.945*soft(-.26,-5.16,v[:,1,None]+16.58*p.L)) if t not in (4,7) else np.broadcast_to(b,(len(g.v),len(b))).copy()
    if name not in ('Torso','Head','Tail'):
      return np.array([colors[q] if isinstance(q,str) else rgb(q) for q in g.tone])
    x,y,z=np.array(g.v).T
    col=np.broadcast_to(b,(len(x),len(b))).copy()
    def dab(c,m):
      mm=np.clip(m,0,1)[:,None];col[:]=col*(1-mm)+c*mm
    def d(a,s=.057):return soft(-s,s,a)
    def oval(a,c,xo,yo,rx,ry,curve=0):
      return d(1-((a-xo+curve*np.sin(5*c))/rx)**2-((c-yo)/ry)**2,.138)
    def spots(a,c,seed,sx=1):
      v=a*sx*2.56+np.sin(c*6.85)*.2+seed
      u=c*1.81+np.cos(a*6)*.147
      return d(np.cos(v*pi)+np.cos(u*pi+np.floor((v+1)*.5)*1.14)-1.037,.214)
    if name=='Head':
      a=x/p.X;k=abs(a);u=(y-p.mid[1])/p.Y;v=(z-p.mid[2])/p.Z;fr=soft(.28,-.54,u)
      # Warm side light within the coat. Deliberately irregular crown and cheek stripes.
      dab(alt,soft(.08,-.76,v)*.53)
      if t in (0,2,9):
       stripes=np.zeros(len(x))
       for m in range(3):
        center=.083+.175*m+.12*(v-.36)+.039*np.sin(6.12*v+px*.22+m*.6)
        length=.285+.055*m+.035*sin(m+p.ph)
        width=(.046+.019*m)*soft(length-.023,length+.4,v)+.007
        stripes=np.maximum(stripes,d(width-abs(k-center),.016)*soft(length+.03,length+.12,v))
       dab(ink,stripes*fr*.97)
       for m in range(3):
        line=-.117-.165*m+.32*(k-.54)+.074*np.sin(k*4.0+m*.32+px*.36)
        dab(ink,d(.053-abs(v-line),.019)*soft(.57+.047*m,.84,k)*soft(.81,-.35,u)*.93)
       dab(ink,(1-fr)*d(.422-np.cos(np.arctan2(a,u)*10+v*2)**2)*soft(-.05,.5,u)*.48)
      if t==9:
       dab(alt,oval(a,v,.45*p.turn,.39,.39,.45,.05)*fr*.79)
      if t in (3,6):
       if t==3:
        dab(alt,d(v+.8*a*p.turn-.007+.14*np.sin(5*a+px),.04))
        dab(ink,d(v-1.07*a*p.turn-.31-.17*np.sin(5*a+px),.05))
        dab(alt,oval(a,v,-.75*p.turn,-.2,.22,.26,.049))
        dab(ink,oval(a,v,.382*p.turn,.107,.293,.287,.035))
       else:
        dab(ink,d(v-.47+.36*np.sin(4*a+px*1.2),.05))
        dab(ink,oval(a,v,.648*p.turn,.44,.47,.73,.06))
      if t==4:
       dab(alt,oval(a,v,0,-.013,.896,.79)*fr*.69)
       dab(ink,soft(.971,.386,np.sqrt((a*.91)**2+((v+.121)*.96)**2))*fr)
      if t==8:
       dab(ink,spots(a,v,px,1.6)*soft(.16,.38,np.maximum(-u*.28+v,k-.26))*.99)
      if t==5:
       dab(ink,soft(.037,.91,v)*.55)
       dab(w,oval(a,v,.013,-.24,.14,.335)*fr*.79)
      if t==7:
       dab(ink,soft(.12,.91,v)*.66)
      # A changing blaze links the crown to the muzzle and chin.
      if t in (0,1,2,3,5,6,8,9) and not (t in (2,8) and j%3==2):
       end=[.27,.42,.02,.41,.01,-.07,.52,0,-.14,.37][t]+.124*sin(px*1.1)
       half=(.046+.021*cos(px)) + .27*soft(end,-.398,v)
       mark=d(half-abs(a+.047*np.sin(6*v+px)),.029)*soft(end+.08,end-.05,v)
       dab(w,mark*fr)
      # Muzzle and cream chin. Keep a dark cat's natural profile.
      bb=.68 if t==4 else .112 if t==7 else 1
      wh=np.maximum(oval(k,v,.166,-.329,.258,.181),d(-.459-v-(a*.96)**2,.084))
      if t==1:wh=np.maximum(wh,oval(a,v,0,-.466,.481,.368))
      dab(w,bb*wh*fr)
      # A faint lip of pale fur around each eye.
      socket=np.sqrt(((abs(x)-p.eye_gap)/(2.22*p.er))**2+((z-p.mid[2]-p.eye_level)/(2.32*p.er))**2)
      dab(w,.29*fr*soft(1.38,1.02,socket)*soft(.82,.998,socket)*soft(.27,.0,v))
      col*=np.clip(.966+.083*v-.038*u,.77,1.08)[:,None]
    elif name=='Torso':
      a=x/(8.72*p.w);u=y/p.L/21.5;v=(z/p.h-21.24)/9.1;zz=z/p.h
      # Restrict flank marks to the back. Soften the belly in every coat.
      dab(alt,soft(-.26,-.94,v)*(.03 if t in (3,6) else .44))
      if bands:
       dab(ink,soft(.52,0,abs(a))*soft(.58,.99,v)*.86)
       for m in range(7):
        center=(m-3.1)*.271+.108*np.sin(v*3+m*.681+px*.47)+.039*a
        bottom=-.14+.207*sin(m*4.15+px*.873)
        width=(.038+.033*soft(bottom,1,v))*(.734+.25*sin(m*4+.08))
        dab(ink,d(width-abs(u-center),.011)*soft(bottom,bottom+.44,v)*.905)
       dab(ink,d(np.cos(zz*1.42+.42*a+.423*u)-.51,.295)*soft(13.8,11.2,zz)*.56)
      if t==4:
       dab(ink,soft(15,4,zz)*.94)
       dab(alt,soft(.51,1.13,u)*.59)
      if t in (3,6,9):
       for k in range(6):
        loc=.72*cos(k*2.57+px);lo2=.575*sin(2.99*k+px*.922)
        geo=oval(u,v,loc,lo2,.257+.072*cos(k+px),.64+.34*sin(k*1.56),.086)
        mm=geo*soft(-.96,.56,a*(-1)**k)
        if t==6:mm=mm*(.0 if k>2 else 1)
        if t==9:mm*=.6
        dab((ink,alt)[k%2],mm)
      if t==8:
       dab(ink,spots(u,v*.733,px*.45,2.77)*soft(-1,-.41,v))
      if t in (5,7,1):
       dab(ink,soft(-.31,1.,v)*.51)
      bib=.94 if t not in (7,4) else .057
      dab(w,soft(-.396,-.93,v)*soft(1.02,.42,abs(a))*soft(11,17,zz)*bib)
      dab(w,d(-.724-u-.16*v-.239*a*a,.085)*soft(-1.03,-.35,v)*bib)
      if t not in (4,7):
       sock=4.3+1.7*np.sin(u*5+px*.9)+1.2*np.sin(a*3.17+j)
       if t==1:sock+=2.88
       if t in (6,3):sock+=4
       dab(w,soft(sock+.19,sock-.09,zz))
      col*=np.clip(.93+.081*v+.06*soft(9,3,zz),.78,1.07)[:,None]
      # Painted pad and toe seams on the same continuous paw mesh.
      paw_x=abs(x)-np.where(y<0,4.87,5.47)*(.4+.6*p.w)
      paw_y=y/p.L-np.where(y<0,-14.5,13.8)
      pads=oval(paw_x,paw_y,0,-.66,1.34,1.02)
      for sx in (-1.67,-.56,.56,1.67):
        pads=np.maximum(pads,oval(paw_x,paw_y,sx,-3.26+.39*abs(sx),.495,.818))
      pad=(np.zeros(4) if getattr(p,'isolatePads',False) else alt) if mask else nose
      dab(pad,soft(.66,.08,zz)*pads*.94)
      seam=soft(.16,.05,abs(abs(paw_x)-1.04)) * soft(-3.59,-4.11,paw_y)*soft(2.27,1.02,zz)*soft(.22,.63,zz)
      dab(ink,.43*seam)
    else:
      a=np.array(g.block);q=np.asarray(getattr(g,'phase',np.arange(len(a))%16))
      if t==6:dab(ink,a*0+1)
      if t==4:dab(ink,soft(.02,.36,a))
      if t in (0,2,3,6,8,9):
       count=4+(j%3);mid=a+.014*np.sin(2*tau*q/16.+6*a+px)
       dab(alt if t in (3,6) else ink,d(np.cos(mid*tau*count)-.07,.49)*soft(.085,.25,a))
      if t==7:dab(ink,soft(.3,.88,a))
      if t in (0,1,3,6,9) or j in (2,6):dab(w,soft(.807+.033*sin(px),.87+.033*sin(px),a))
      elif t!=5:dab(ink,soft(.84,.93,a))
    return np.clip(col,0,1.16 if mask else 1)

def character(p):
 return [cat_body(p),cat_tail(p),throat(p),skull(p),rim_ear(p,-1),rim_ear(p,1),eye(p,-1),eye(p,1),mouth(p),whiskers(p),collar(p),trinket(p)]
