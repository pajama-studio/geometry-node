"""Metre-scale miniature joinery. Local X right, Y away from a street viewer, Z up."""
from catalogue import *
from collections import Counter
P.update(Red='AC402E',Sunred='D65E39',Chili='AF372D',Earth='A3704F',Cream='F4DEA9',RedIron='8C4030',
         Pale='F3EACA',Brindle='D8A378',Plank='C48650',Wood='AF7042',Pith='EDC27D',ShadeWood='633F2E',Bark='704134',
         Juniper='1B5147',FirLight='74A17B',Ocean='217577',Ink='253B40',Aqua='75BAB9',Fern='64944E',Violet='864A60',
         Mint='9BC295',Salt='F5F1DC',Chaff='D59536',Seed='F9CE68',Tin='95ACA9',Pumpkin='E77025',Rosehip='C95B56',
         Grain='E4B861',Ochre='CA8536',Pewter='556461',Foil='C3D2CE',Weather='9B7A56',Patina='51796C',Smoke='38484A',
         Inner='E4AF6C',Gum='BC6225',Bud='D5DB81',Redstone='AB684C',Rawhide='A56037',Snow='FBF7E8',Quartz='E4EBD7',
         Turquoise='50A39A',InkLeaf='235244',Seablue='3B7988',Turf='90A468',Sandstone='CC9569',Mulberry='844243',
         Coal='233638',Straw='E4B358',Blueiron='45616A',Shadow='3A4B43',Bleach='E7D3AB',WoodRed='A94C36',Station='913C33',
         Ribbon='AB3A29',SlateBlue='426574',Mahogany='87432F',Cocoa='805234',Orange='EFA334',Loam='775139',EarthDark='674838',
         Parchment='E7D0A6',PaperWhite='F7E7C4',Terrace='AE7F5E',ShadowWood='613D2C',Needle='26634F')
SIDES=(-1,1)
def mix(a,b,t):return tuple(x+(y-x)*t for x,y in zip(a,b))
def ray(a):return (cos(a),sin(a),0)
def across(a):return (-sin(a),cos(a),0)
def moved(p,d,r):return plus(p,scale(d,r))
def unitpath(v):return [unit(sub(b,a))for a,b in zip(v,v[1:])]
def ramp(a,b,n):return [a+(b-a)*i/n for i in range(n+1)]
def profile(b,c,path,m,n=16,**kwargs):
 with b.at(c):b.turned(path,m,n,**kwargs)
def pinegrain(i,light=False):
 return (('Plank','Pinewood','Plank','Brindle','Pinewood')if light else('Wood','Cedar','Rawhide','Plank','Wood'))[i%5]
def axes_z(direction,side=(0,0,1)):
 k=unit(direction)
 if abs(dot(k,side))>.98:side=(1,0,0)
 i=unit(cross(side,k));j=unit(cross(k,i))
 return (i,j,k)
class Mini(Maker):
 def __init__(self,n,lod=0,label=''):
  super().__init__(label or slug(n))
  self.n=n;self.lod=lod;self.close=lod==0;self.med=lod<2;self.axes={};self.scopes=[];self.labels={};self.trace=bool(os.getenv('TRACE'))
  self.seed=stable(('Longwind',n));self.rng=random.Random(self.seed)
  self.info=dict(id='%03d'%n,detail=LEVELS[lod],base='ground',front='-Y')
 @contextmanager
 def part(self,name,offset=Z,axis='Z',turn=0,tilt=0,motion=None):
  world=self.world(offset)
  if name in self.axes:assert norm(sub(self.axes[name]['at'],world))<1e-6
  else:self.axes[name]=dict(at=world,axis=axis,motion=motion)
  with self.at(offset,turn,tilt,layer=name):yield self
 def raw(self,v,f,m,soft=False):
  if isinstance(m,str):assert m in P,(self.name,m)
  else:assert not set(m).difference(P),(self.name,set(m).difference(P))
  if self.trace:
   import inspect
   fr=inspect.currentframe().f_back
   while fr and Path(fr.f_code.co_filename).name in ['form.py','fittings.py']and fr.f_code.co_name in ['turned','loft','box','raw','tube','cyl','bar','timber','profile','face','poly','meshbox']:fr=fr.f_back
   self.labels[(self.layer,len(self.layers[self.layer].atom)if self.layer in self.layers else 0)]=len(self.scopes)
   self.scopes.append((self.layer,Path(fr.f_code.co_filename).name,fr.f_lineno,fr.f_code.co_name))
  return super().raw(v,f,m,soft)
 def box(self,c,d,m,b=0,horiz=False):
  if b:
   # On these mostly rectangular pieces the silhouette is the detail.
   # Preserve a horizontal chamfer on the exposed trim at middle distance.
   trim={32:('Turquoise',),33:('Plank',),71:('Cut','Teak'),77:('Cut',),88:('Cream','Ochre'),96:('Steel',)}
   edge=self.lod==1 and m in trim.get(self.n,())
   if not self.close and (not self.med or b<.014 and not edge):b=0
   elif self.lod==1:horiz=True
  return super().box(c,d,m,b,horiz)
 def rings(self,n):
  if n<=8:return n
  return (n,max(8,int(n*.72/2+.5)*2),max(6,int(n*.43/2+.5)*2))[self.lod]
 def turned(self,profile,m,n=24,c=(0,0),off=0,smooth=False,seal=True):
  # Keep sides fixed where the panel has a separate colour on each face.
  if isinstance(m,str) or all(isinstance(k,str)for k in m):n=self.rings(n)
  super().turned(profile,m,n,c,off,smooth,seal)
 def cyl(self,c,r,h,m,n=20,r2=None,b=0,off=0,smooth=False):
  super().cyl(c,r,h,m,n,r2,b if self.close else 0,off,smooth)
 def rope(self,pts,r,m,n=7,taper=None,closed=False):
  """Sweep one continuous section. Parallel transport avoids split elbow seams."""
  pts=list(pts);tans=unitpath(pts+[pts[0]] if closed else pts);loops=[]
  for i,c in enumerate(pts):
   axis=tans[0]if not i and not closed else tans[-1]if i==len(pts)-1 and not closed else unit(plus(tans[(i-1)%len(tans)],tans[i%len(tans)]))
   if not i:x,y,_=axes_z(axis)
   else:
    x=unit(sub(x,scale(axis,dot(x,axis))));y=cross(axis,x)
   radius=r if taper is None else lerp(r,taper,i/(len(pts)-1))
   loops.append([plus(c,plus(scale(x,s*radius),scale(y,t*radius))) for s,t in ring2(n)])
  self.loft(loops,m,soft=True,seal=not closed)
 def torus(self,c,r,t,m,n=24,minor=6):
  self.rope([(c[0]+r*s,c[1]+r*v,c[2])for s,v in ring2(self.rings(n))],t,m,minor if self.med else 4,closed=True)
 def stud(self,c,r=.022,m='Brass',angle=0):
  if self.close:
   with self.at(c,rot=angle):face(self,Z,r,r*.71,m,7,b=.003)
 def stave(self,c,d,axis=0,boards=5,mat=None,gap=.006,b=.004):
  for i in range(boards):
   mid=list(c);dim=list(d);mid[axis]+=(i+.5-boards/2)*d[axis]/boards;dim[axis]=d[axis]/boards-gap
   self.box(mid,dim,(mat[i%len(mat)] if mat else pinegrain(i)),b)
def ring2(n,off=0):return [(cos(off+j*TAU/n),sin(off+j*TAU/n))for j in range(n)]
def cutrect(w,d,e=.017):
 a=w/2;b=d/2;t=min(e,a*.64,b*.64)
 return [(-a+t,-b),(a-t,-b),(a,-b+t),(a,b-t),(a-t,b),(-a+t,b),(-a,b-t),(-a,-b+t)]
def footed(b,x,y,z,w,d,h,m,e=.01):
 b.box((x,y,z+h*.5),(w,d,h),m,e)
def plank(b,c,w,d,h,m='Wood',e=.01):b.box(c,(w,d,h),m,e)
def tick(b,x,y,z,w,h,m='Milk',slant=0):
 with b.at((x,y,z),tilt=0,axes=((cos(slant),0,sin(slant)),(0,1,0),(-sin(slant),0,cos(slant)))):b.box(Z,(w,.006,h),m)
def letter(b,c,w,h,stock='PaperWhite',ink='Red',stamp=True):
 with b.at(c):
  b.box(Z,(w,.019,h),stock,.006)
  if b.med:
   for s in SIDES:b.timber((s*w*.457,-.011,.382*h),(s*w*.014,-.011,-h*.156),.034*h,.006,ink)
  if stamp:face(b,(0,-.0128,-.12*h),.093*h,.008,ink,9)
def parcel(b,c,w,d,h,m='Parchment',belt='Red',tilt=0):
 with b.at(c,rot=tilt):
  b.box((0,0,h/2),(w,d,h),m,.013)
  if b.med:
   for a in [-w*.24,w*.24]:
    b.box((a,0,h/2+.002),(.019,d+.008,h+.008),belt,.002)
   b.box((0,0,h/2+.001),(w+.008,.015,h+.011),'Twine' if 'Twine'in P else'Rope',.003)
   b.box((.044,-d/2-.001,h*.66),(.114,.009,.061),'Snow',.003)
   if b.close:b.box((.044,-d/2-.006,h*.67),(.078,.003,.007),'Cocoa')
def rolling(b,c,R,h=.08,spokes=10,col='Wood',edge='Iron',hub='Brass',rot=0):
 # In XZ, axle along Y. Each spoke is a distinct radius.
 with b.at(c,rot=rot,tilt=pi/2):
  b.tube(Z,R*.86,R,h,col,28)
  b.tube(Z,R*.986,R*1.049,h*.91,edge,28)
  b.cyl(Z,R*.201,h*1.4,edge,16,b=.008)
  b.cyl(Z,R*.112,h*1.73,hub,12,b=.004)
  for i in range(spokes):
   a=TAU*i/spokes
   with b.at(rot=a):
    b.box((.525*R,0,0),(.709*R,.087*R,h*.623),col,.005)
def brace(b,base,w,d,h,m='Beam',st=.078):
 with b.at(base):
  for s in SIDES:
   for t in SIDES:
    footed(b,s*(w*.5-st*.78),t*(d*.5-st*.78),0,st,st,h+.014,m,.006)
def table(b,c,w=1.24,d=.61,h=.84,mat='Wood',frame='Juniper'):
 with b.at(c):
  brace(b,Z,w-.024,d-.024,h-.065,frame)
  for s in SIDES:
   b.box((0,s*(d*.5-.096),h-.118),(w-.151,.055,.148),frame,.005)
   b.box((s*(w*.5-.079),0,h-.131),(.044,d-.139,.145),frame,.004)
  b.stave((0,0,h-.038),(w,d,.076),1,max(3,round(d/.18)),[mat,'Plank','Wood',mat],gap=.004,b=.006)
def bucket(b,c,r=.202,h=.352,metal='Tin',juice='Gum',handle=True):
 with b.at(c):
  b.turned([(0,r*.81),(.023*h,r*.833),(.982*h,r),(h,r*.988),(h*.996,r*.91),(.10*h,r*.746)],metal,18,seal=True)
  b.torus((0,0,h*.97),.981*r,.054*r,'Steel',18,5)
  if juice:b.cyl((0,0,.694*h),.885*r,.07*h,juice,18)
  if handle:
   for s in SIDES:b.bar((r*.876*s,0,h*.87),(r*1.039*s,0,h*.87),r*.071,'Brass')
   b.rope([(r*1.016*cos(a),0,h*.87+1.14*r*sin(a))for a in ramp(0,pi,12 if b.med else 6)],.009,'Iron',5)
   b.bar((-.38*r,0,h*.87+1.118*r),(.38*r,0,h*.87+1.118*r),.023,'Wood',7)
def lamp(b,c,size=1,case='Ink',loop=True,red=False):
 with b.at(c):
  k=size
  b.turned([(k*z,k*r)for z,r in [(0,.099),(.029,.116),(.055,.107),(.064,.092)]],case,12)
  b.turned([(k*z,k*r)for z,r in [(.057,.074),(.092,.084),(.222,.076),(.258,.066)]],'Rosehip'if red else'Lamp',12,smooth=True)
  b.turned([(k*z,k*r)for z,r in [(.248,.108),(.264,.124),(.3,.079),(.314,.062),(.348,.054)]],case,12)
  for s,t in ring2(4,.76):
   b.bar((s*.087*k,t*.087*k,.045*k),(s*.09*k,t*.09*k,.258*k),.008*k,'Brass',6)
  if b.med:b.torus((0,0,.285*k),.097*k,.01*k,'Gold',12,5)
  if loop:b.rope([(.047*k*cos(a),0,k*(.336+.097*sin(a)))for a in ramp(0,pi,9 if b.med else 5)],.008*k,case,5)
def lacing(b,c,r,h,start=0,n=3,m='Rope'):
 for i in range(n if b.med else 1):b.torus((c[0],c[1],c[2]+start+i*h*2.1),r,h,m,14,5)
def plate4(b,c,r=.32,base='Red',front='Milk'):
 with b.at(c):
  face(b,Z,r,.04,base,20,b=.006)
  if b.med:wheel(b,(0,-.021,0),r*.873,r*.058,.009,front,20)
  for a,q in [((.126,-.023,.563),(.126,-.023,-.496)),((.103,-.022,.511),(-.392,-.022,-.092)),((-.423,-.023,-.1),(.383,-.023,-.1))]:
   b.timber((a[0]*r,a[1],a[2]*r),(q[0]*r,q[1],q[2]*r),r*.114,.018 if a[0]>0.12 else .011,front)

def xz(a=0):
 return ((cos(a),0,sin(a)),(0,1,0),(-sin(a),0,cos(a)))
def along(b,c,aw,depth,h,angle,m,e=0):
 with b.at(c,axes=xz(angle)):b.box(Z,(aw,depth,h),m,e)
def flat_front(b,c,outline,d,m):
 # Outline in local X,Z, CCW as seen from outside.
 with b.at(c,tilt=pi/2):b.poly(outline,-d/2,d,m)
def taper(b,c,profiles,m,e=.02):
 with b.at(c):b.loft([[(x+dx,y+dy,z)for x,y in cutrect(w,d,e)]for z,w,d,dx,dy in profiles],m)
def band(b,c,r,h,mat='Steel',n=16):
 with b.at(c):b.tube(Z,r*.902,r,h,mat,n)
def nail(b,c,r=.017,m='Brass'):
 if b.close:b.cyl(c,r,r*.68,m,7,b=.002)
def worn(b,c,w,h,m='Wheat',direction=0):
 if not b.close:return
 with b.at(c,rot=direction):
  flat_front(b,Z,[(-w*.47,h*.06),(-w*.097,-h*.45),(w*.46,-h*.28),(w*.32,h*.14),(-.18*w,.49*h)],.0034,m)
def pin(b,c,R,metal='Brass',s=.017):
 face(b,c,R,s,metal,12,b=.002)
 if b.close:tick(b,c[0],c[1]-s*.5,c[2],R*1.25,R*.17,'Cocoa',-.4)
def ribbon(b,path,halfwidth,depth,mat,normal=(0,1,0)):
 d=unitpath(path);loops=[]
 for i,p in enumerate(path):
  t=d[0]if not i else d[-1]if i==len(path)-1 else unit(plus(d[i-1],d[i]))
  u=unit(cross(normal,t));v=cross(t,u)
  loops.append([plus(p,plus(scale(u,halfwidth*s),scale(v,depth*q/2)))for s,q in[(-1,-1),(1,-1),(1,1),(-1,1)]])
 b.loft(loops,mat,soft=True)
def dims(n):
 return ('%03d'%n,NAMES[n-1],ROUTE[(n-1)//20])

def angles(m):
 T=m['seconds'];d=radians(m['degrees']);t=m['kind']
 if t=='cycle':return [(i*T/16,d*i/16)for i in range(17)]
 if t=='lift':
  return [(i/24.,d*(.5-.5*cos(pi*min(1,max(0,(i-30)/42),max(0,(163-i)/43)))))for i in range(193)]
 raise ValueError(m)
