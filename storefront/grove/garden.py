"""Reading pool. Small scenic study, no borrowed props or bitmap textures."""
from studio import *
from timber import rgb
from math import sin,cos,pi,tau,atan2
from mathutils.geometry import tessellate_polygon
import bmesh,random
POOL=(1.31,-1.79)
RIM=(2.24,1.464)
def shore(i,offset=0):
 a=tau*i/68
 x,y=POOL;u,v=RIM
 return (x+cos(a)*(u+.13*sin(2*a)+offset)-.22*cos(2*a),y+sin(a)*(v+.088*cos(3*a)+offset)+.099*sin(2*a))
def tint(x,f=1.):
 return tuple(k*f for k in rgb(x))
def block(g,name,vs,faces,tones,location=(0,0,0),bevel=0):
 m=bpy.data.meshes.new(name)
 m.from_pydata(vs,[],faces);m.update()
 if bevel:
  bm=bmesh.new();bm.from_mesh(m)
  bmesh.ops.bevel(bm,geom=bm.edges[:],offset=bevel,segments=2,affect='EDGES',clamp_overlap=True)
  bm.to_mesh(m);bm.free();m.update()
 a=m.color_attributes.new(name='Color',type='BYTE_COLOR',domain='POINT')
 if isinstance(tones,int):tones=[tint(tones)]*len(m.vertices)
 if isinstance(tones,tuple):tones=[tones]*len(m.vertices)
 if len(tones)!=len(m.vertices):raise ValueError(name)
 colors=np.column_stack([tones,np.ones(len(tones))]).astype('f4')
 a.data.foreach_set('color',colors.ravel());m.color_attributes.active_color=a
 m.materials.append(paint())
 return put(g,name,m,location)
def cube(g,name,pos,dim,c,b=.0):
 x,y,z=[k/2 for k in dim]
 v=[(u*x,v*y,h*z)for h in [-1,1]for u,v in [(-1,-1),(1,-1),(1,1),(-1,1)]]
 return block(g,name,v,[(0,3,2,1),(4,5,6,7)]+[(j,(j+1)%4,(j+1)%4+4,j+4)for j in range(4)],c,pos,b)
def prism(g,name,xy,top,bottom,c,b=.0):
 n=len(xy);v=[(*p,z)for z in (bottom,top)for p in xy]
 faces=[tuple(reversed(range(n))),tuple(range(n,2*n))]+[(j,(j+1)%n,(j+1)%n+n,j+n)for j in range(n)]
 return block(g,name,v,faces,c,bevel=b)
def outline(dx,dy,r,N=6):
 return [(x*(dx-r)+r*cos((j/N+i)*pi/2),y*(dy-r)+r*sin((j/N+i)*pi/2))for i,(x,y) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1)))for j in range(N+1)]
def earth(g):
 # A genuine hollow with a tapered inner bank and an independent water surface.
 perimeter=outline(7.55,5.28,.545)
 cut=[shore(i)for i in range(68)]
 loop=perimeter+cut
 n=len(perimeter);p=len(loop)
 levels=[0,-.263]
 v=[(*q,z)for z in levels for q in loop]
 outer=[Vector(a) for a in v[:n]];inner=[Vector(a)for a in v[n:p]]
 # The hole winds clockwise for triangulation and faces into the basin on the sides.
 tri=tessellate_polygon([outer,inner[::-1]])
 translate=list(range(n))+list(reversed(range(n,p)))
 faces=[]
 for t in tri:
  ids=tuple(translate[x]for x in t)
  a,b,c=[Vector(v[x]) for x in ids]
  if (b-a).cross(c-a).z<0:ids=ids[::-1]
  faces.append(ids)
 if len(faces)!=len(loop):raise AssertionError((len(faces),len(loop)))
 faces.extend([tuple(p+i for i in f[::-1])for f in faces.copy()])
 for j in range(n):
  nxt=(j+1)%n;faces.append((j,j+p,nxt+p,nxt))
 for j in range(n,p):
  nxt=n+(j+1-n)%68;faces.append((j,nxt,nxt+p,j+p))
 cols=[tint(0xA5AE73,1+.102*sin(1.12*x+.44*y)+.14*cos(y*.97-x*.71))for x,y in loop]
 block(g,'Cut turf',v,faces,cols+[tint(0x937253)]*p)
 # Surface contacts at the hidden bearing plane are offset for overlapping substrates.
 prism(g,'Cherry wood tray',outline(7.565,5.295,.53),-.26,-.491,0x95623E,.037)
 prism(g,'Dark return',outline(7.465,5.194,.46),-.48,-.576,0x593C2B,.027)
 prism(g,'Pool water',[shore(i,.022)for i in range(68)],-.064,-.269,0x4E9894)
 rng=random.Random(3285)
 for i in range(34):
  # Individual cap stones, two curved sides to each arc.
  a=[shore(j,.136)for j in (2*i+.052,2*i+1,2*i+1.948)]
  b=[shore(j,-.047)for j in (2*i+1.948,2*i+1,2*i+.052)]
  prism(g,'Pool coping',a+b,rng.uniform(.044,.067),-.109,tint(0xC8B396,rng.uniform(.855,1.08)),.013)
def walkway(g):
 rng=random.Random(19553)
 def mid(x):
  return .846-.0027*x*x+.185*sin(.68*x+.681)
 def slab(x,d):
  return (x,mid(x)+d*(.58+.029*cos(1.16*x)))
 # Every block has its own closed, dressed edge with a recessed base.
 colors=[0xC3AC8A,0xD6BD99,0xD2B696,0xD9C5A9,0xC4A989,0xDFCAA9,0xC6AE92]
 rim=[slab(-7.526+j*(15.052/54),-1.135)for j in range(55)]+[slab(-7.526+j*(15.052/54),1.135)for j in range(54,-1,-1)]
 prism(g,'Fine gravel',rim,.0024,-.052,0x97866F)
 for r in range(2):
  a=-7.526;b=a
  while b<7.526:
   b=min(7.526,a+rng.uniform(.506,1.18))
   if b>7.15:b=7.526
   x=a+.014;y=b-.014
   xy=[slab(x,r-1+.017),slab(y,r-1+.017),slab(y,r-.017),slab(x,r-.017)]
   prism(g,'Path',xy,rng.uniform(.018,.029),-.043,colors[rng.randrange(len(colors))],.014)
   a=b
 for r in (-1,1):
  for j in range(32):
   a=-7.528+j*.471;b=a+.456
   y=-1.19 if r<0 else 1.078
   xy=[slab(a,y),slab(b,y),slab(b,y+.112),slab(a,y+.112)]
   prism(g,'Curb brick',xy,.046,-.034,tint(0x9E8568,rng.uniform(.89,1.04)),.008)
def bench(g,x,y,angle=0):
 first=len(g.objects)
 ink=0x2D534C;oak=0xAB623C
 pad=prism(g,'Bench footing',[(-1.11,-.41),(1.11,-.41),(1.11,.41),(-1.11,.41)],.036,-.03,0xC7B296,.018)
 for sign in (-1,1):
  a=.744*sign
  for b in (-.174,.17):
   cube(g,'Bench foot',(a,b,.067),(.104,.126,.071),ink,.012)
   o=cube(g,'Bench leg',(a,b*.91,.25),(.063,.071,.34),ink,.008)
   o.rotation_euler.x=.09*(1 if b>0 else -1)
  cube(g,'Cross rail',(a,0,.403),(.085,.522,.061),ink,.009)
  o=cube(g,'Back upright',(a,.238,.666),(.064,.063,.56),ink,.011)
  o.rotation_euler.x=-.118
  for b in (-.18,.2):
   cube(g,'Arm post',(a,b,.533),(.044,.046,.216),ink,.009)
  cube(g,'Arm rest',(a,.014,.659),(.083,.453,.051),ink,.01)
 for i in range(4):
  cube(g,'Seat slat',(0.,-.186+i*.122,.454),(1.928,.108,.047),tint(oak,1.+.069*(i%2)),.009)
 for i in range(3):
  o=cube(g,'Back slat',(0,.191+i*.014,.66+i*.111),(1.93,.042,.095),tint(oak,1.015+.05*(i%2)),.009)
  o.rotation_euler.x=-.118
 # A book left open face down with a folded red marker.
 for sign in (-1,1):
  a=-.301+sign*.076
  o=cube(g,'Paper edges',(a,-.035,.51),(.148,.211,.043),0xE6CA94,.006)
  o.rotation_euler.y=.134*sign
  o=cube(g,'Book cloth',(a+.003*sign,-.035,.534),(.156,.22,.009),0x376577,.002)
  o.rotation_euler.y=.134*sign
 cube(g,'Cloth spine',(-.301,-.035,.538),(.017,.218,.013),0x284550,.004)
 o=cube(g,'Bookmark',(-.355,-.144,.501),(.021,.117,.005),0xA64321,.001);o.rotation_euler.x=.141
 for o in list(g.objects)[first:]:
  p=o.location.copy()
  o.location=(x+p.x*cos(angle)-p.y*sin(angle),y+p.y*cos(angle)+p.x*sin(angle),p.z);o.rotation_euler.z+=angle
def lily(g,x,y,r,a):
 xy=[(x,y)]+[(x+r*cos(a+.196+(tau-.392)*j/22),y+.84*r*sin(a+.196+(tau-.392)*j/22))for j in range(23)]
 prism(g,'Lily pad',xy,-.051,-.068,0x678347,.0028)
def pads(g):
 for x,y,r,a in ((.25,-1.45,.228,.6),(-.16,-1.168,.173,-.48),(.33,-1.84,.147,-.47),(2.15,-2.66,.171,2.),(2.563,-2.37,.247,1.7),(1.986,-2.289,.212,1.),(1.708,-2.497,.12,.05)):
  lily(g,x,y,r,a)
 for x,y in [(.25,-1.45),(2.563,-2.37)]:
  for j in range(8):
   theta=j*tau/8+.4
   v=[(x+cos(theta+a)*.096*m,y+sin(theta+a)*.096*m,z) for m,a,z in ((0,0,-.054),(.66,-.36,-.019),(1,0,.034),(.66,.36,-.022),(.56,0,-.03))]
   block(g,'Water lily petal',v,[(j,(j+1)%4,4)for j in range(4)],0xF8E8CA)
  prism(g,'Water lily heart',[(x+.038*cos(j*tau/10),y+.038*sin(j*tau/10)) for j in range(10)],.006,-.055,0xF6BB4A,.009)
 for k,(x,y,w) in enumerate([(1.,-1.23,.36),(1.34,-1.46,.31),(2.33,-1.36,.175),(1.1,-2.66,.362),(.193,-2.49,.302),(.184,-2.625,.165),(1.85,-.984,.18)]):
  # Staggered narrow glints penetrate the surface, with a raised centre.
  vs=[(x-w/2,y,-.061),(x,y-.021,-.061),(x+w/2,y,-.059),(x,y+.021,-.061),(x,y,-.055),(x,y,-.065)]
  block(g,'Ripple',vs,[(j,(j+1)%4,4)for j in range(4)]+[(j,5,(j+1)%4)for j in range(4)],0x86BBB2)
# One practical planting of twelve linked, real-scale trees.
PLANT=[
 (34,-6.23,3.69,.881,-.55),(51,-3.48,3.42,.884,.68),(31,-.81,3.92,1.016,1.25),
 (5,1.575,3.277,.898,-.512),(45,3.85,3.668,.845,.586),(33,6.066,3.36,.894,-.343),
 (1,-5.945,-.862,1.057,.4),(13,-2.666,-.998,.799,.855),
 (61,5.627,-1.726,.89,-.2),(76,-4.394,-3.67,.805,.08),(3,-1.722,-3.637,.73,-.38),
 (2,4.016,-4.008,.63,.132)]
def populate(master=None):
 p=col('Reading pool')
 earth(col('Tray and stonework',p));walkway(col('Walk',p))
 bench(col('The open book',p),-.63,2.107,-.069)
 pads(col('Water lilies',p))
 from meadow import groundcover
 groundcover(col('Meadow',p))
 g=col('Twelve trees',p)
 for k,x,y,scale,angle in PLANT:
  if master is None:o=tree(k,g)
  else:
   o=master[k].copy();o.name='Pool | '+title(k);g.objects.link(o)
   if o.asset_data:o.asset_clear()
  o.location=(x,y,-.004);o.rotation_euler.z=angle;o.scale=(scale,)*3
 return p
def garden(sets=None,w=1800,h=1250,samples=15):
 g=setup(samples,False,True,2.6)
 next(o for o in g.objects if o.type=='MESH').location.z=-.5763
 p=populate(sets)
 fit((0,0,2.065),(9.7,-23.91,15.638),max(20.35,15.02*w/h),w,h)
 return p
if __name__=='__main__':
 clean();p=garden(None,1050,690,7)
 shot(W/'demo'/'trial.png')
 fit((-.24,.1,.76),(3.18,-8.433,4.484),7.11,890,620)
 shot(W/'demo'/'bench.png')
 fit((0,0,1),(0,-.0001,24),17.2,1024,748)
 shot(W/'demo'/'plan.png')
