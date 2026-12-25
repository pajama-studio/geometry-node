"""Palm-sized sea life. X right, -Y front in the sculpture studio."""
from art import *
P.update(Lobster='D23D30',Crab='F06143',Apricot='FFA457',Tentacle='D75241',Belly='FFD7A5',Velvet='9E3648',InkBlue='243951',NavyFin='2E5579',Pacific='438BA6',BlueFin='4CBBC9',Turquoise='63C8BE',Orchid='C388C5',Grape='67467E',Blush='F4A2A7',Plaster='F6E5D1',Goldfish='F8942E',Spice='C45336',DeepRed='822722',SeaStone='82918C',DampRock='52686E',Sargasso='4E693C',Lemon='F6D744',LimePeel='96BC51',MintFin='ABE5C8',SeaLily='FFA0C2',Bottle='20796E',SeaGrape='304D48',Cobalt='3266BD',Lavender='A298D8',Ocean='25485B',Persimmon='DE6633',Marsh='838D4D',OakShell='945C45',Bone='F6DFB0',CoralTip='EF7C71',Clam='BD7C57',ShellInside='FFE9DB',ShoreSand='DDBA83',Electric='5AE4C5',Salmon='F58063',WaterBlue='579EAA',Tidepool='427F91')
def mover(b,name,p,angle,axis=Y,**kw):
 return b.moving(name,p,angle,axis,par=kw.pop('par',b.layer),**kw)
def small(b,p,r,mat):
 b.oval(p,r,mat,n=b.lod(8,6,5),l=b.lod(4,3,3))
def pin(b,p,r,mat):
 b.oval(p,r,mat,n=b.lod(7,5,4),l=b.lod(3,3,2))
def bead(b,p,r,mat='Pepper',direction=(0,-1,.26),glint='Milk'):
 d=unit(direction)
 b.oval(p,r,mat,n=b.lod(14,9,7),l=b.lod(8,5,4))
 if b.detail:
  u,v,_=side_frame(d)
  q=plus(p,scale(unit(plus(d,plus(scale(u,-.24),scale(v,.36)))),.942*r))
  small(b,q,r*.211,glint)
def glance(b,p,r,surround='Butter',look=(0,-1,.27),pupil='Pepper',bulge=.49):
 b.oval(p,(r,r*.983,r*1.034),surround,n=b.lod(14,9,8),l=b.lod(8,5,4))
 bead(b,plus(p,scale(unit(look),bulge*r)),.643*r,pupil,look)
def rim(b,p,rx,ry,thick,ink,zfun=None,count=None):
 b.rope([(p[0]+rx*cos(a),p[1]+ry*sin(a),p[2]+(zfun(a)if zfun else 0)) for a in [TAU*j/(count or b.lod(24,14,11))for j in range(count or b.lod(24,14,11))]],thick,ink,b.lod(6,5,4),closed=True,guide=UP)
def scale01(u,lo,hi):return lo+(hi-lo)*u
def ringpts(p,axis,rx,ry,n):
 i,j,k=side_frame(axis)
 return [plus(p,plus(scale(i,rx*cos(a*TAU/n)),scale(j,ry*sin(a*TAU/n))))for a in range(n)]
def shape(b,p,q,w,h,m,normal=UP,bow=0.,form=None,n=None,twist=0.):
 # Smooth, closed taper. The larger width is in the plane perpendicular to normal.
 d=unit(sub(q,p));i,j,_=side_frame(d,normal)
 if dot(j,normal)<0:i,j=scale(i,-1),scale(j,-1)
 rings=[]
 if not form:form=[(.0,.23),(.16,.672),(.473,1.),(.794,.746),(1.,.103)] if b.detail else [(0,.33),(.474,1.),(.838,.666),(1.,.098)]
 for u,v in form:
  ctr=plus(lerpv(p,q,u),scale(j,bow*sin(pi*u)))
  rings.append([plus(ctr,plus(scale(i,cos(a+twist*u)*w*v),scale(j,sin(a+twist*u)*h*v)))for a in [k*TAU/(n or b.lod(10,7,5))for k in range(n or b.lod(10,7,5))]])
 b.loft(rings,m,soft=True)
def whisk(b,p,ctrl,q,r,m,tip=.33,n=None):
 b.rodcurve((p,ctrl,q),(r,r*tip),m,n or b.lod(8,5,4))
def claw(b,centre,side,length,openArm,closeJaw,m='Crab',m2='Lobster',accent='Bone',wide=1,name='Hand',yaw=0.,pitch=0.,roll=0.,par=None,spines=0):
 with mover(b,name,centre,openArm,Y,par=par or b.layer):
  with b.local(centre,s=length,yaw=yaw,tip=pitch,roll=roll):
   k=side
   b.oval((k*.17,-.11,.021),(.283*wide,.194,.255*wide),m,n=b.lod(16,10,7))
   b.oval((k*.24,-.221,-.019),(.184*wide,.103,.166*wide),m2)
   # The lower finger is rooted in the palm. The upper finger closes onto its turned tip.
   b.bend([(k*.214,-.11,-.062),(k*.483,-.15,-.069),(k*.691,-.193,-.027),(k*.785,-.18,.021)],[.135,.095,.049,.022],m2)
   b.rod2((k*.682,-.193,-.027),(k*.795,-.18,.036),.05,accent,.014)
   p=(k*.289,-.124,.107)
   with mover(b,name+'Tip',p,closeJaw,Y):
    b.bend([p,(k*.514,-.124,.158),(k*.666,-.149,.125),(k*.795,-.18,.073)],[.124,.09,.057,.018],m)
    b.rod2((k*.682,-.147,.119),(k*.793,-.18,.064),.054,accent,.015)
   b.peb((k*.283,-.271,.112),(.059,.043,.057),accent)
   if b.detail:
    for j in range(spines):
     x=(.031+j*.085)*k
     b.rod2((x,-.118,.215*wide),(x+k*.036,-.114,.37*wide),.044,m2,.008,7)
def mouth(b,p,width,m='Coffee'):
 b.arc(p,X,UP,width,width*.445,width*.105,m,191,348,b.lod(9,6,5))
def stone(b,p,d,m='SeaStone',seed=1,lichen=None):
 x,y,z=p;u,v,h=d
 n=b.lod(17,11,8)
 def ring(t,f):
  return [(x+u*f*cos(a)*(1+(.093*cos(a*3+seed)+.027*sin(6*a))*(t>0 and t<1)),y+v*f*sin(a)*(1+.086*cos(a*4-seed)*(t>0 and t<1)),z+h*t)for a in [k*TAU/n for k in range(n)]]
 b.loft([ring(t,f)for t,f in [(0,.78),(.142,.959),(.321,1),(.73,.889),(.959,.664),(1,.494)]],m,soft=True)
 if lichen:
  for j in range(3):
   a=seed*1.341+j*.978
   b.oval((x+u*.53*cos(a),y+v*.55*sin(a),z+h*.9),(u*.24,v*.26,h*.146),lichen,n=9,l=4)
def fingertip(b,p,q,r,m,m2=None):
 shape(b,p,q,r,r*.96,m,normal=X if abs(unit(sub(p,q))[0])<.89 else Y,form=[(.0,.74),(.26,1),(.72,.674),(1,.122)])
 if m2:small(b,lerpv(p,q,.952),.314*r,m2)
def striped(b,p,q,r0,r1,inks,n=None):
 v=sub(q,p);n=n or b.lod(10,7,5);loops=[]
 for j in range(len(inks)+1):
  u=j/len(inks);r=scale01(u,r0,r1)
  loops.append(ringpts(lerpv(p,q,u),v,r,r,n))
 b.loft(loops,inks,soft=True)
def toes(b,p,n,c=.041,m='Wheat'):
 x,y,z=p
 for i in range(n):
  k=i-(n-1)/2;fingertip(b,p,(x+k*c,y-c*1.55,z),c*.283,m)
def wisp(b,p,h,m='Ivy',k=0,ampl=.13):
 x,y,z=p
 for j in range(4):
  with b.local(p,yaw=91*j+63*k):
   b.leaf(Z,(h*(.35+j*.12),.01,h*(1-j*.123)),h*(.103 if j%2 else .145),m if j%2 else 'Sprout',Y,h*ampl)
def fronds(b,p,h,r,m='Leaf',tip='LimePeel',leaves=6,phase=0):
 with b.at(p):
  for j in range(leaves):
   with b.local(Z,yaw=j*360/leaves+phase):
    u=h*(.75+.25*cos(j*2.73));k=r*(1+.25*sin(j*2.21))
    b.bend([Z,(k*.5,0,u*.45),(k,0,u)],[k*.26,k*.214,k*.115],m,6)
    small(b,(k,0,u),k*.206,tip)
def fleck(b,p,dir,size,depth,m):
 with b.at(p,axes=side_frame(dir)):
  b.oval(Z,(*size,depth),m,n=b.lod(10,7,6),l=b.lod(4,4,3))
def tint(b,p,rad,m):
 if b.detail:small(b,p,rad,m)


def trace_skin(b,atom=-1):
 """Point decoration along a directed local ray on the last sculpted solid."""
 data=b.layers[b.layer]
 a,l,start,count=data.atom[atom]
 verts=(np.asarray(data.v[a:a+l])-np.asarray(b.ori))@np.linalg.inv(np.asarray(b.ax))
 indices=[]
 for face in data.f[start:start+count]:
  for i in range(1,len(face)-1):indices.append([face[0]-a,face[i]-a,face[i+1]-a])
 t=verts[np.asarray(indices)]
 e=t[:,1]-t[:,0];f=t[:,2]-t[:,0];n=np.cross(e,f)
 def pick(p,axis=UP,fallback=None):
  ray=np.asarray(unit(axis))
  delta=np.asarray(p)-t[:,0]
  D=n@ray
  D[np.abs(D)<1.e-8]=np.nan
  U=(np.cross(delta,f)@ray)/D
  V=(np.cross(e,delta)@ray)/D
  hit=(U>=-1.e-8)&(V>=-1.e-8)&(U+V<=1.+1.e-8)
  if not hit.any():return fallback
  k=(-np.sum(delta*n,axis=1)/D)[hit].max()
  return tuple(p+ray*k)
 return pick

