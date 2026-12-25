"""Planting plan rooted on the triangular terrain. No scatter beyond site boundaries."""
from shore import *
from collections import defaultdict
class Surface:
 def __init__(self):
  q=np.load(W/'terrain.npz');self.v=q['v'].tolist();self.f=q['f'].tolist()
  self.cells=defaultdict(list)
  for i,t in enumerate(self.f):
   u,v,w=[self.v[j] for j in t]
   xs,ys,zs=zip(u,v,w)
   for x in range(floor(min(xs)/6),floor(max(xs)/6)+1):
    for y in range(floor(min(ys)/6),floor(max(ys)/6)+1):
     self.cells[x,y].append(i)
 def height(self,x,y,fall=-4):
  for i in self.cells.get((floor(x/6),floor(y/6)),()):
   u,v,w=[self.v[j] for j in self.f[i]]
   ax,ay,h=u;bx,by,k=v;cx,cy,l=w
   det=(by-cy)*(ax-cx)+(cx-bx)*(ay-cy)
   if abs(det)<1e-11:continue
   d=((by-cy)*(x-cx)+(cx-bx)*(y-cy))/det
   if d<-.0001 or d>1.0001:continue
   e=((cy-ay)*(x-cx)+(ax-cx)*(y-cy))/det
   if e>=-.0001 and d+e<1.0001:return h*d+k*e+l*(1-d-e)
  return fall
class KeepClear:
 def __init__(self,a):
  self.grid=defaultdict(list);self.border=defaultdict(list);self.land=defaultdict(list)
  for t in a['links']+a['roads']+a['aprons']:
   for x,y,z in t['ps']:
    self.grid[floor(x/9),floor(y/9)].append((x,y,.27+t['width']*.5))
  for p in a['lots']:
   x,y,z=p['loc'];self.land[floor(x/9),floor(y/9)].append(p)
   if p['ocean']:
    for x,y,z in Route([p['loc'],p['lane']],False).intervals(.892):self.grid[floor(x/9),floor(y/9)].append((x,y,1.575))
  self.land[0,0].append(dict(loc=(0,-13,2),rot=0,w=39,d=17))
 def clear(self,x,y,rad,near=True):
  i=floor(x/9);j=floor(y/9)
  if -22-rad<x<22+rad and -46-rad<y<-4+rad:return False
  for u in range(i-2,i+3):
   for v in range(j-2,j+3):
    for l in self.land.get((u,v),()):
     if inside(x,y,l,rad+.129):return False
    if abs(i-u)>1 or abs(j-v)>1:continue
    for px,py,r in self.grid.get((u,v),()):
     if (px-x)**2+(py-y)**2<(rad+r)**2:return False
    if near:
     for px,py,r in self.border.get((u,v),()):
      if (px-x)**2+(py-y)**2<(.91*(r+rad))**2:return False
  return True
 def hold(self,x,y,r):self.border[floor(x/9),floor(y/9)].append((x,y,r))
def planting(a):
 surf=Surface();test=KeepClear(a);ids=[];rng=random.Random(44878)
 trees=[tree(i) for i in range(15)]
 widths=[]
 for b in trees:
  v,q=b.bounds();widths.append(max(abs(n) for n in (*v[:2],*q[:2])))
 for _ in range(379):
  x0=rng.uniform(-188,178);y0=rng.uniform(-106,181)
  h0=surf.height(x0,y0)
  if h0<.4:continue
  n=rng.randrange(3,18);kind=rng.choice([0,1,2,3] if y0<55 else [0,0,1,3])
  for j in range(n):
   x=x0+rng.gauss(0,5.23);y=y0+rng.gauss(0,5.2)
   t=rng.choice((kind,kind,kind,0,1,2,3))*3+rng.randrange(3)
   radius=widths[t]
   if not test.clear(x,y,radius):continue
   z=surf.height(x,y)
   if z<.61:continue
   relief=max(abs(surf.height(x+c,y+f)-z) for c,f in [(.818,0),(0,.818),(-.818,0),(0,-.818)])
   if relief>1.05:continue
   test.hold(x,y,radius);ids.append(('Trees',t,[x,y,z],rng.random()*TAU))
 for _ in range(1811):
  x=rng.uniform(-187,173);y=rng.uniform(-101,173);z=surf.height(x,y)
  t=rng.randrange(12,15)
  if z<.62 or not test.clear(x,y,1.095):continue
  if max(abs(surf.height(x+u,y+v)-z) for u,v in [(.898,0),(-.898,0),(0,.898),(0,-.898)])>.754:continue
  test.hold(x,y,1.004);ids.append(('Hedges',t,[x,y,z],rng.random()*TAU))
 # Group small rock outcrops at the water and on exposed escarpments.
 for _ in range(4100):
  x=rng.uniform(-196,186);y=rng.uniform(-111,185);z=surf.height(x,y)
  if z>1.36 or z<-.782 or not test.clear(x,y,1.609):continue
  if z<-.321 and (-66<x<66 and y<-35):continue
  for k in range(rng.randrange(1,4)):
   u=x+rng.uniform(-1.728,1.728);v=y+rng.uniform(-1.728,1.728);h=surf.height(u,v)
   if h<-1.401 or not test.clear(u,v,1.572,False):continue
   t=rng.randrange(0,6) if h>-.512 else rng.randrange(2,5)
   ids.append(('Rocks',t,[u,v,h-.05],rng.random()*TAU))
  test.hold(x,y,1.638)
 for _ in range(2450):
  x=rng.uniform(-187,178);y=rng.uniform(-75,175);z=surf.height(x,y)
  if z<2 or not test.clear(x,y,1.632):continue
  slope=max(abs(surf.height(x+u,y+v)-z) for u,v in [(.901,0),(-.901,0),(0,.901),(0,-.901)])
  if 1.136<slope<2.796 and (y<113 or rng.random()<.22):
   t=rng.choice((0,1,2,2,3,4,5));ids.append(('Rocks',t,[x,y,z-.13],rng.random()*TAU));test.hold(x,y,1.39)
 return ids
def tree(i):
 b=Maker('Trees %02d'%i);b.layer='Crown'
 v=i%3;t=i//3;h=[4.777,6.81,8.177][v]
 if t==0:
  b.cyl((0,0,h*.306),.23,h*.74,'Teak',7,.137)
  for k in range(3):
   r=h*(.247-k*.041)
   z=h*(.27+k*.205)
   b.turned([(z-.17,r*.64),(z,r),(z+h*.388,r*.084)],[('Pine','Fir','Spruce')[k],('Fir','Spruce','Bay')[k]],8,off=.116*k)
 elif t==1:
  b.cyl((0,0,h*.29),.178,h*.721,'Teak',7,.113)
  b.turned([(h*f,h*k) for f,k in [(.283,.043),(.356,.134),(.564,.156),(.799,.112),(.993,.033)]],['Pine','Fir','Cypress','Stem'],9)
 elif t in (2,3):
  dark='Spruce' if t==3 else 'Leaf';light='Bay' if t==3 else 'LeafLight'
  h*=.854
  b.cyl((0,0,h*.256),.22,h*.65,'Teak',8,.125)
  for j in range(3):
   x,y,z=xy((.188 if j<2 else .065)*h,TAU*j/3,(.643 if j<2 else .823)*h)
   b.bar((0,0,h*.311),(x,y,z),.121,'Teak',6)
   b.turned([(z+h*k,h*r) for k,r in [(-.245,.082),(-.117,.219),(.092,.245),(.216,.16),(.257,.066)]],[dark,dark if j==0 else light,light,light],7,(x,y),off=.225*j)
 else:
  b.turned([(-.418,.532),(.09,.946+v*.086),(.57,.913),(.905,.708),(1.023+.196*v,.38)],['Stem','Moss','Leaf','LeafLight'],9)
 return b
def crag(i):
 b=Maker('Crag %02d'%i);b.layer='Stone'
 a=[.743,1.456,1.861,2.317,2.59,1.277][i];m=['Granite','Ledge','Strata','Ash','Rock','Pebble'][i]
 h=a*(.649+(i%3)*.316)
 n=5+i%3;x=.183*a
 b.turned([(-h*.581,.682*a),(-.11,.897*a),(.573*h,.776*a),(.92*h,.484*a)],[m,m,'Pebble' if i%2 else 'Ash'],n)
 for j,v in enumerate(b.layers[b.layer].v):
  b.layers[b.layer].v[j]=(v[0]*1.213+.267*v[2],v[1]*.874,v[2]+.117*v[0])
 return b
if __name__=='__main__':
 a=json.loads((W/'map.json').read_text());plants=planting(a)
 print({c:len([x for x in plants if x[0]==c]) for c in ('Trees','Hedges','Rocks')})
 (W/'groves.json').write_text(json.dumps(plants))
