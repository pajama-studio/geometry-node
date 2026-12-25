"""Living Bellwater • miniature engineering and motion tools.
Coordinates here are right handed Z up, the street looks along +Y. All lengths in metres.
"""
from exporter import *
import re
P.update(Porcelain='FFF8E3',Wheat='F8D794',Amber='F4AC3A',Tangerine='F28532',Peach='FFAE73',Ginger='D9823B',
 Butter='FFE499',Custard='FFEDB3',Tea='B45835',Toffee='BD6833',AmberEye='B5711B',
 Chocolate='563323',Coffee='392725',Cinnamon='A14529',Clay='C3694C',Berry='A5424D',Rose='D86269',
 Petal='F29C8B',Peony='FFD3B8',Wine='7A3944',Mist='B2D3CD',Foam='DAEDE2',DuckEgg='91B6AE',Lagoon='338E92',
 SlateBlue='47667E',Harbour='284B5F',Night='172F42',Oyster='F4E9D5',Cloud='CEDDE2',Rain='7299B2',Wedge='5485A5',
 Leaf='569256',Sprout='83AB5B',Lime='B4C766',Moss='7F8E4F',Ivy='3C7959',Pine='224D44',Pepper='24212A',BerryBlue='4F4861',
 Aubergine='5D3B50',Plum='855674',Lilac='B99BBF',Mulberry='A66375',Lava='E44928',Poppy='F2553B',Ochre='D89941',
 Skin='EBA277',SkinB='AF6444',Rosy='F68B65',Ear='E49A83',Collar='277774',Indigo='334963',Steel='768B90',Nickel='B4B4A6',
 Glow='FFE7AA',LightBulb='FFF3CE',Firefly='FFCA51',GlowAmber='F79541',GlowBlue='76B6D8',WaterTint='56ACB7',GlassBlue='7BBDBD',
 MossBrick='898E7B',LimeStone='DBC59E',Dune='C4A179',Dust='D6AE8B',Pale='ECCFA7',YellowBrick='C88855',
 NightWall='476061',GreenWall='669986',OchreWall='E0AC6C',TealWall='396F72',Charcoal='282D33',Coast='3E6761')
METAL.update(['Nickel','Steel'])
FIBRE.update(['Indigo','Collar'])
DEG=pi/180
def slug(t):return re.sub('[^a-zA-Z0-9]+','-',t.replace("'","")).strip('-')
def dump(f,s):
 f=Path(f);f.parent.mkdir(exist_ok=True,parents=True);f.write_text(json.dumps(s,indent=2,ensure_ascii=True)+'\n')
def tint_at(p,d):return plus(p,d)
def qrot(axis,theta):
 a=scale(gl(unit(axis)),sin(theta*.5))
 return (*a,cos(theta*.5))
def vec(x):return x if isinstance(x,(list,tuple)) else (x,)*3
def pulse(t,a=.04,b=.35,c=.62,d=.95):return smooth((t-a)/(b-a))*(1-smooth((t-c)/(d-c)))
def beat(t,count=1,phase=0):return sin(TAU*(t*count+phase))
def cycle(t,count=1,phase=0):return .5-.5*cos(TAU*(t*count+phase))
def peak(t,x,w):return smooth(1-abs(t-x)/w)
def val(f,t):return f(t) if callable(f) else f
def seqkey(t,*pairs):
 if t<=pairs[0][0]:return pairs[0][1]
 for (a,x),(b,y) in zip(pairs,pairs[1:]):
  if t<=b:return lerp(x,y,smooth((t-a)/(b-a)))
 return pairs[-1][1]
def rotf(axis,degrees):return lambda t:qrot(axis,DEG*val(degrees,t))
def wedge(t,base,span,w):return peak(t,base+span*.5,w)
def projected(p,a):return plus(p,xf(a,frame(0)))
def circlepoint(x,y,r,a,z=0):return x+cos(a)*r,y+sin(a)*r,z
class Art(Kit):
 def __init__(self,name,level=0,seconds=6,clip='Evening'):
  super().__init__(name,level>0)
  self.level=level;self.far=level>=2;self.detail=not self.lite
  self.layer=name;self.seconds=seconds;self.clip=clip;self.paths={};self.emitters=[];self.steps=48
  self.lod=lambda high,mid,far:[high,mid,far][level]
  self.n=self.lod(16,10,7)
  self.nodes[name]['note']='Anchor in metres'
 def group(self,layer,pt=Z,parent=None,note=None):
  if layer not in self.nodes:self.add(layer,self.world(pt),parent,note)
  return self.at(layer=layer)
 def motion(self,who,rot=None,axis=Y,move=None,size=None,quaternion=None):
  paths=self.paths.setdefault(who,{})
  if rot is not None:
   ax=xf(axis,self.ax)
   paths['rotation']=rotf(ax,rot)
  if quaternion:paths['rotation']=quaternion
  if move is not None:
   ax1=self.ax
   paths['translation']=lambda t:gl(plus(self.nodes[who]['p'],xf(val(move,t),ax1)))
  if size is not None:paths['scale']=lambda t:tuple(abs(x) for x in gl(vec(val(size,t))))
 def moving(self,who,pt,rot=None,axis=Y,move=None,size=None,par=None,note=None,quaternion=None):
  self.add(who,self.world(pt),par,note)
  self.motion(who,rot,axis,move,size,quaternion)
  return self.at(layer=who)
 def sample(self,t):
  return {k:{field:f(t) for field,f in record.items()} for k,record in self.paths.items()}
 def take(self,title=None,seconds=None):
  times=graded(0,1,self.steps)
  return (title or self.clip,[(seconds or self.seconds)*t for t in times],[self.sample(t) for t in times])
 def light(self,name,point,cd=4,color=(1.,.67,.32),reach=3.6,parent=None):
  self.add(name,self.world(point),parent,'Point light in candela')
  self.emitters.append((name,dict(type='point',name=name,color=color,intensity=cd,range=reach)))
 def extend(self,output):
  if self.emitters:
   doc=output.doc
   doc.setdefault('extensionsUsed',[]).append('KHR_lights_punctual')
   lights=doc.setdefault('extensions',{}).setdefault('KHR_lights_punctual',dict(lights=[]))['lights']
   for name,light in self.emitters:
    doc['nodes'][output.index[name]].setdefault('extensions',{})['KHR_lights_punctual']=dict(light=len(lights));lights.append(light)
 def save(self,path):
  selffail=[k for k in self.layers if k not in self.nodes];assert not selffail,selffail
  info=self.spec()
  tr=[self.take()] if self.paths else None
  base=self.sample(0) if tr else None
  d=Export(self.center()).write(Path(path),tr,base)
  d.update(bounds=[gl(info['min']),gl(info['max'])],solids=info['solids'],seconds=self.seconds if tr else 0,tracks={k:list(v.keys())for k,v in self.paths.items()})
  d['bounds']=[list(x)for x in zip(*[sorted(v)for v in zip(*d['bounds'])])]
  return d
 @contextmanager
 def local(self,p=Z,roll=0,tip=0,yaw=0,s=1):
  with self.at(p,rot=yaw*DEG,tilt=tip*DEG):
   with self.at(axes=tuple(scale(rotate_y(v,roll*DEG),f)for v,f in zip((X,Y,UP),vec(s)))):yield self
 def box(self,c,d,m,b=0,horiz=False):
  super().box(c,d,m,0 if self.far else b,horiz or self.lite)
 def block(self,p,size,m,r=.009):self.box(p,size,m,r)
 def plate(self,p,size,m,r=.025,edge=.004):
  # Rounded rectangle in the vertical XZ plane.
  with self.at(p,tilt=pi*.5):self.chamfer(Z,(size[0],size[2],size[1]),m,r,edge)
 def disc(self,p,r,d,m,axis=Y,n=None,bev=.004):
  self.dowel(p,r,d,m,axis,bev,n)
 def rod2(self,p,q,r,m,r2=None,n=None):
  self.bar(p,q,r,m,n or self.lod(10,7,5),r2)
 def bend(self,points,r,m,k=None):
  self.rope(points,r,m,k or self.lod(8,6,5))
 def loop(self,p,r,t,m,axis=Y,n=None):
  self.ring(p,r,t,m,n or self.lod(20,13,9),self.lod(7,5,4),axis=axis)
 def arc(self,p,u,v,r0,r1,t,m,a=0,b=180,n=None):
  self.bend([plus(p,plus(scale(u,r0*cos(x*DEG)),scale(v,r1*sin(x*DEG))))for x in graded(a,b,n or self.lod(12,7,4))],t,m)
 def lathe(self,p,profile,colors,n=None,soft=True,seal=True):
  with self.at(p):self.turned(profile,colors,n or self.n,smooth=soft,seal=seal)
 def oval(self,p,r,m,n=None,l=None):
  # Superellipsoidal profile with capped poles and smooth side normals.
  x,y,z=p;u,v,w=vec(r);nc=n or self.lod(14,9,6);nr=l or self.lod(9,6,4)
  rings=[[(x+u*a*cos(h),y+v*b*cos(h),z+w*sin(h)/sin(1.482))for a,b in circ(nc)] for h in graded(-1.482,1.482,nr)]
  self.loft(rings,m,soft=True)
 def peb(self,p,r,m):
  self.oval(p,r,m,n=self.lod(9,7,5),l=self.lod(5,4,3))
 def rodcurve(self,pts,r,m,steps=6):
  ps=bezier(pts,steps)
  if isinstance(r,tuple):r=graded(*r,steps)
  self.bend(ps,r,m)
 def turnedbar(self,start,end,profile,colors):
  with self.at(start,axes=side_frame(sub(end,start))):
   self.lathe(Z,[(t*norm(sub(end,start)),r) for t,r in profile],colors)
 def nail(self,p,r=.012,m='Brass',ax=Y):
  if self.detail:self.disc(p,r,r*.63,m,ax,8,0)
 def leaf(self,p,q,w,m='Leaf',normal=(0,-1,.1),curve=.013):
  # Plump pointed blade. midrib is raised, the edge rolls away from the bowed centre.
  a=sub(q,p);l=norm(a);k=unit(a);i,j,_=side_frame(k,normal)
  if dot(j,normal)<0:j=scale(j,-1);i=scale(i,-1)
  loops=[]
  for t,f in ([(0,.09),(.39,1),(.69,.81),(1,.035)] if self.detail else [(0,.1),(.49,1),(1,.06)]):
   mid=plus(lerpv(p,q,t),scale(j,4*curve*t*(1-t)))
   loops.append([plus(mid,plus(scale(i,x*w*f),scale(j,y*w*f)))for x,y in [(1,0),(0,.34),(-1,0),(0,-.12)]])
  self.loft(loops,m,soft=True)
 def fan(self,pts,z,h,m):
  # Counter-clockwise radial outline. Both caps are triangulated from the same vertex.
  n=len(pts);vs=[(x,y,t)for t in (z,z+h)for x,y in pts]
  faces=[(i,(i+1)%n,(i+1)%n+n,i+n)for i in range(n)]
  for i in range(2,n):faces.extend([(0,i,i-1),(n,n+i-1,n+i)])
  self.raw(vs,faces,m)
 def star(self,p,r,t,m,count=5):
  x,y,z=p
  # Alternating radial tips, shallow pitched face with a rear triangle fan.
  v=[(x,y-t,z),(x,y+t,z)]+[(x+sin(i*pi/count)*r*(.47 if i%2 else 1),y,z+cos(i*pi/count)*r*(.47 if i%2 else 1))for i in range(count*2)]
  fs=[]
  for i in range(count*2):
   a=2+i;q=2+(i+1)%(count*2);fs.extend([(0,q,a),(1,a,q)])
  self.raw(v,fs,m)
def bezier(pts,n=8):
 def step(t):
  cur=pts
  while len(cur)>1:cur=[lerpv(a,b,t)for a,b in zip(cur,cur[1:])]
  return cur[0]
 return [step(x) for x in graded(0,1,n)]
def pick(arr,i):return arr[i%len(arr)]
def faceboard(b,x,y,z,w,h,material='Milk',frame='Teak',r=.045):
 b.plate((x,y,z),(w,.044,h),frame,r,.005)
 b.plate((x,y-.022,z),(w-.065,.011,h-.065),material,max(.01,r-.025),.003)
def littlepot(b,p,material='Clay',size=1,soil=True):
 with b.local(p,s=size):
  prof=[(0,.086),(.012,.095),(.195,.138),(.197,.153),(.232,.153),(.236,.119),(.04,.084),(.04,.006),(.0,.006)]
  b.lathe(Z,prof[:7],material)
  if soil:b.dowel((0,0,.209),.122,.015,'Chocolate')
  if b.detail:b.tube((0,0,.17),.129,.137,.012,'Pale',16)
def blossom(b,p,r,m='Petal',middle='Amber',count=5,normal=(0,-1,.25)):
 with b.at(p,axes=side_frame(normal)):
  for i in range(count):
   with b.at(rot=TAU*i/count):b.peb((0,r*.60,.006),(r*.35,r*.52,r*.23),m)
  b.peb((0,0,r*.24),(.34*r,.34*r,.3*r),middle)
def sprig(b,p,s=1,flowers=None,pot='Clay',seed=0):
 with b.local(p,s=s):
  littlepot(b,Z,pot)
  for i,(x,y,z)in enumerate([(-.158,-.015,.55),(.156,-.02,.485),(.018,.022,.64)][:2 if b.far else 3]):
   orig=(.026*(i-1),0,.205);q=(x,y,z+.036*sin(i+seed))
   b.rod2(orig,q,.012,'Ivy',.006)
   for j in range(b.lod(3,2,1)):
    h=lerpv(orig,q,.24+j*.22);f=(-1 if (i+j)%2 else 1)
    b.leaf(h,plus(h,(.153*f,-.024,.089-j*.013)),.062,pick(['Leaf','Sprout','Ivy'],seed+i+j))
   if flowers:blossom(b,q,.073,flowers if isinstance(flowers,str)else pick(flowers,i))
   else:b.leaf(q,plus(q,(x*.41,-.021,.093)),.056,'Sprout')
def bookrow(b,p,n=5,h=.29,seed=0):
 x,y,z=p
 for j in range(n):
  w=pick([.075,.096,.058,.061,.079],j+seed)
  hh=h*pick([1,.75,.94,.91,.84],j+seed);m=pick(['Rose','Sea','Wedge','Amber','Wine','Denim','Clay','Teak'],seed+j)
  front=y-.011*(j%3)
  b.box((x+w*.5,front+.091,z+hh*.5),(w,.184,hh),m,.004)
  if not b.far:b.block((x+w*.5,front-.002,z+hh*.76),(w*.78,.009,.015),'Cream',.001)
  if b.detail:b.box((x+w*.5,front+.103,z+hh),(w*.75,.15,.006),'Linen')
  x+=w+.002
def vessel(b,p,m='Lagoon',s=1):
 with b.local(p,s=s):
  b.lathe(Z,[(0,.088),(.025,.10),(.124,.149),(.204,.13),(.291,.057),(.34,.052),(.35,.068),(.372,.068),(.372,.046),(.312,.04)],m)
  if not b.far:b.loop((0,0,.351),.066,.007,'Gold',UP)
def mug(b,p,m='Sea',s=1,side=1):
 with b.local(p,s=s):
  b.lathe(Z,[(0,.066),(.022,.078),(.167,.085),(.18,.084),(.181,.072),(.025,.064)],m)
  b.dowel((0,0,.15),.076,.013,'Coffee')
  b.arc((side*.073,0,.095),scale(X,side),UP,.062,.056,.013,m,-92,91)
  if not b.far:b.loop((0,0,.178),.079,.006,'Cream',UP)
def bottle(b,p,m='Wake',s=1):
 with b.local(p,s=s):
  b.lathe(Z,[(0,.055),(.013,.068),(.196,.068),(.224,.059),(.253,.031),(.321,.031),(.328,.038),(.35,.038)],m)
  b.dowel((0,0,.363),.029,.029,'Cork')
  if not b.far:
   b.dowel((0,0,.135),.0697,.081,'Milk')
   b.disc((0,-.0696,.135),.019,.005,'Glaze',Y,9)
def clockface(b,p,r=.23,m='Teak',hands=True):
 x,y,z=p
 b.disc(p,r,.067,m,n=b.lod(28,18,12))
 b.disc((x,y-.033,z),r*.85,.019,'Milk',n=b.lod(28,18,12))
 if not b.far:
  for i in range(12):
   with b.local(p,roll=i*30):b.box((0,-.043,.67*r),(.05*r,.007,.15*r if i%3==0 else .09*r),'Old')
 if hands:
  b.rod2((x,y-.048,z),(x+r*.52,y-.048,z+r*.25),.011,'Rim')
  b.rod2((x,y-.052,z),(x-r*.28,y-.052,z+r*.35),.012,'Rim')
  b.disc((x,y-.059,z),.018,.018,'Brass')
def lineup(b,p,style,idx=0):
 with b.at(p):
  if style==0:bookrow(b,(-.2,0,0),5,.30,idx)
  elif style==1:
   for i in [-1,0,1]:bottle(b,(i*.17,.105,0),pick(['Sea','SlateBlue','Clay'],i+idx),.74+.14*abs(i))
  elif style==2:sprig(b,(0,.11,0),.71,'Peony','Lagoon',idx)
  elif style==3:
   vessel(b,(-.12,.115,0),'Rose',.8)
   vessel(b,(.114,.12,0),'Lemon' if 'Lemon' in P else 'Amber',.66)
  else:
   for i in range(3):b.block((.012*cos(i),.10,.055+.11*i),(.36-i*.04,.19,.11),pick(['Mail','Teal','Clay','Mist'] if 'Mail'in P else ['Indigo','Sea','Clay','Mist'],i+idx),.01)

def swing(p,o,axis,degrees):
 v=sub(p,o);k=unit(axis);a=DEG*degrees
 return plus(o,plus(scale(v,cos(a)),plus(scale(cross(k,v),sin(a)),scale(k,dot(k,v)*(1.-cos(a))))))
@contextmanager
def reach(b,name,base,end,parent=None,note=None):
 """Stretch a local +Z linkage between two animated anchors. Coordinates in current frame."""
 p=val(base,0);l=norm(sub(val(end,0),p));ax=b.ax
 assert l>.0005 and abs(ax[2][2])>.9999*norm(ax[2]),ax
 def delta(t):return sub(val(end,t),val(base,t))
 def q(t):
  u=unit(xf(UP,ax));v=unit(xf(delta(t),ax));d=max(-1,min(1,dot(u,v)))
  if d>.9999999999:return (0,0,0,1)
  if d<-.9999999999:return qrot(X,pi)
  return qrot(cross(u,v),math.acos(d))
 with b.moving(name,p,par=parent or b.layer,note=note,move=(lambda t:sub(val(base,t),p)) if callable(base) else None,quaternion=q,size=lambda t:(1,1,norm(xf(delta(t),ax))/(l*norm(ax[2])))):
  with b.at(p):yield l

