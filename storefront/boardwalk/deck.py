"""Make a continuous layered blank. Bolt holes and through slots run all the way through."""
from press import *
BOLT=20.625
HALF=27
def rows(g):
 p=g.p
 bolts=[p.centre(s)+d*HALF for s in (-1,1) for d in (-1,1)]
 fixed=[a+i for a in bolts for i in (-5,5)]+[p.centre(s) for s in (-1,1)]
 if p.thru:fixed+=[p.centre(s)+d*11 for s in (-1,1) for d in (-1,1)]
 def add(y,tol=1.):
  if min(abs(a-y) for a in fixed)>tol and all(abs(a-y)>5.1 for a in bolts):fixed.append(y)
 for y,w in g.profile:
  add((y/1000-.5)*p.L,.48)
 for (a,c),(b,d) in zip(g.profile,g.profile[1:]):
  if abs(d-c)>.058 and b-a>6:
   add(((a+b)/2000-.5)*p.L,1.25)
 for s in [-1,1]:
  for w in (44,63,85,107,133,157):
   x=p.axley(s)-s*w
   if p.code in ('drop','double','thru'):add(x,5)
  for m in (0,23,47,77,117,160):
   x=p.axley(s)+s*(m+44)
   if abs(x)<g.l-6:add(x,5)
 for a,b in zip(sorted(fixed),sorted(fixed)[1:]):
  if b-a>9 and any(abs((a+b)/2-x)<.1 for x in bolts):continue
  steps=ceil((b-a)/(20 if abs((a+b)*.5)>p.L*.36 else 48))
  for i in range(1,steps):add(lerp(a,b,i/steps),1)
 return sorted(fixed),bolts
def blank(h,p):
 g=Form(p);ys,bolts=rows(g)
 pts={};inside={};edge={}
 # Left and right drill lands remain flat. The centre runs through a narrower mortise.
 levels=[-1,-.72,-.41,-.16,0,.16,.41,.72,1]
 slot=[-11,0,11] if p.thru else [0]
 def xs(y):
  w=g.half(y);k=min(1,w/32)
  side=[(BOLT-5)*k,(BOLT+5)*k]
  side.extend([lerp(side[-1],w,t) for t in (.38,.73,1)])
  return [-x for x in side[::-1]]+[x*k for x in slot]+side
 vertices=[];bed=[];walls={}
 def pt(k,x,y,inner=None):
  i=len(vertices);pts[k]=i
  vertices.append((x,y))
  if inner:inside[i]=inner
  return i
 for j,y in enumerate(ys):
  line=xs(y);w=g.half(y)
  for i,x in enumerate(line):
   a=x*(1-min(.12,1.75/w)*ease((abs(x)/w-.78)/.22))
   yy=g.edge_y(x,y)
   b=yy
   if abs(y)>g.l-38:b-=math.copysign(ease((abs(y)-g.l+38)/38)*1.64,y)
   idx=pt((i,j),a,b)
   if i==0 or i==len(line)-1 or j==0 or j==len(ys)-1:edge[idx]=(x,yy)
 def add(*q):
  assert len(set(q))==len(q)
  bed.append(q)
  for i,j in zip(q,q[1:]+q[:1]):
   if (j,i) in walls:del walls[j,i]
   else:walls[i,j]=True
 for j,(low,high) in enumerate(zip(ys,ys[1:])):
  yy=(low+high)/2
  for i,(x,x2) in enumerate(zip(xs(low),xs(low)[1:])):
   pos=(x+x2)/2
   if p.thru and abs(pos)<11 and min(abs(yy-p.centre(s)) for s in (-1,1))<32.0001:continue
   q=[pts[k] for k in ((i,j),(i+1,j),(i+1,j+1),(i,j+1))]
   if abs(abs(pos)-BOLT)<.01 and min(abs(yy-a) for a in bolts)<.01 and abs((high-low)-10)<.01:
    assert abs((x2-x)-10)<.001
    # Twelve sides, inset driver support and a cylindrical clearance bore.
    ring=[]
    for k in range(12):
     theta=-pi*.75+k*pi/6
     ring.append(pt(('drill',j,i,k),pos+2.74*cos(theta),yy+2.74*sin(theta),True))
    for e,a in enumerate(q):
     b=q[(e+1)%4];r=[ring[(e*3+v)%12] for v in range(4)]
     add(a,b,r[2],r[1]);add(a,r[1],r[0]);add(b,r[3],r[2])
   else:add(*q)
 assert len(inside)==8*12,(p,len(inside))
 active=sorted(set(a for q in bed for a in q))
 # Remove unneeded points in the open slots.
 vert=[];faces=[];mats=[];smooth=[]
 def v(x,y,height):
  i=len(vert);vert.append((x,y,g.surface(x,y)+height));return i
 def f(ind,mat,soft=True):
  faces.append(ind);mats.append(mat);smooth.append(soft)
 top={i:v(*vertices[i],p.thick) for i in active};under={i:v(*vertices[i],0) for i in active}
 for q in bed:
  f(tuple(top[i] for i in q),p.gripmat)
  f(tuple(under[i] for i in q[::-1]),p.deckmat)
 # Build the radiused line and distinct veneer bands only along the perimeter.
 loops=[top];t=p.thick
 layers=[(t-.37,.58),(t-1.53,1),(t*.708,1),(t*.57,1),(t*.44,1),(t*.294,1),(1.47,1),(.37,.58)]
 for z,r in layers:
  sec={}
  for i,(x,y) in edge.items():
   a,b=vertices[i];sec[i]=v(lerp(a,x,r),lerp(b,y,r),z)
  loops.append(sec)
 loops.append(under)
 veneer=['CutPly','Maple','CutPly','Amber',p.core,'Maple','CutPly','Maple','CutPly']
 for a,b in walls:
  if a in edge:
   assert b in edge
   for u,l,col in zip(loops,loops[1:],veneer):f((u[b],u[a],l[a],l[b]),col)
  else:f((top[b],top[a],under[a],under[b]),'Fibre' if a in inside else 'Amber',a in inside)
 h.raw(vert,faces,mats,smooth)
def pads(h,p):
 g=Form(p)
 # Skids and guard rails follow the actual camber of this blank, screwed in from below.
 if p.code in ('reissue','hammer'):
  for s in (-1,1):
   x=p.W*.345*s;length=p.span-174;half=length/2
   foot(h,p,g,x,p.shift,14,half,8,'Oxlip' if p.n%2 else p.stripe,4)
 if p.code=='free':
  for s in (-1,1):
   y=(g.l-39)*s;foot(h,p,g,0,y,p.W*.56,15,5.7,p.stripe,2,True)
def foot(h,p,g,x,y,width,half,rise,mat,n,across=False):
 l,r= (width*.5,half) if across else (half,width*.5)
 def uv(d,k):return (x+d,y+k) if across else (x-k,y+d)
 rows=[-l,-l+2,-l+5,-l+8,-l+14]+[(-.59+i*.295)*l for i in range(5)]+[l-14,l-8,l-5,l-2,l]
 loops=[]
 for d in rows:
  off=max(0,abs(d)-l+8)
  w=r-.063*off**2
  bevel=min(w*.44,2.9)
  contour=[(-w+bevel,0),(-w,bevel*.9),(-w,rise-.63),(-w+.8,rise),(w-.8,rise),(w,rise-.63),(w,bevel*.9),(w-bevel,0)]
  pts=[]
  for k,z in contour:
   a,b=uv(d,k)
   pts.append((a,b,g.surface(a,b)-z*(1-.007*off**2)+.24))
  loops.append(pts)
 # Cross section spans +perp and -Z, axis +along.
 h.loft(loops,mat,True)
 for i in range(n):
  a,b=uv(lerp(-l+11,l-11,i/(n-1)),0)
  z=g.surface(a,b)-rise
  h.cyl((a,b,z-.01),3.12,1.15,'Steel',12,b=.28)
  h.cyl((a,b,z-.535),1.45,.2,'Bore',6)
if __name__=='__main__':
 for p in BOOK:
  h=Maker(p.label)
  blank(h,p);pads(h,p)
  if p.n%5==1:print(p.ident,h.ntri(),h.bounds())
