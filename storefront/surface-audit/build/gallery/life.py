from quays import *
from ecology import *
def harbor():
 b=Maker('Passenger Wharf');b.layer='Deck'
 # Wharf touches the promenade at the end of the main cross street.
 b.box((0,-12.125,1.03),(33,13.613,3.086),'Ash',.423,True)
 b.box((0,-12.15,2.588),(33.277,13.808,.278),'Dune',.136,True)
 for k in range(33):
  b.box(((k-16)*.987,-18.987,2.492),(.957,.453,.501),'Pebble' if k%2 else 'Paving',.041,True)
 for x in (-11.88,-2,11.88):
  a=25 if x<0 else 16
  b.box((x,-18.98-a/2,1.687),(3.66,a,.366),'Beam')
  for j in range(a*2):
   b.box((x,-18.957-j*.5,1.968),(3.944,.481,.248),'Cedar' if j%3 else 'Pinewood')
  for j in range(2,a,3):
   for s in [-1,1]:
    boardposts(b,(x+1.83*s,-19-j,2.101),-2.717,.18,.531,True)
  for j in range(4):
   b.box((x,-19.2-.38*j,2.677-.143*j-.127),(3.179,.599,.281),'Dune')
 for x in [-14,-6,3,7,15]:
  b.cyl((x,-18.482,3.06),.193,.678,'Iron',8);b.cyl((x,-18.482,3.364),.257,.131,'Brass',8)
 # Crates, rope spools and a gabled ticket window.
 for j,(x,y,z) in enumerate([(-14,-16,2.727),(-12.72,-16,2.727),(-13.921,-15.932,3.799),(7,-16,2.727),(6.78,-14.73,2.727)]):
  with b.at((x,y,z),j*.017):
   b.box((0,0,.535),(1.124,1.078,1.074),'Pinewood',.038,True)
   for s in [-1,1]:
    for p in [-1,1]:b.box((s*.423,p*.541,.538),(.123,.064,1.072),'Teak')
    b.timber((-.377,s*.543,.058),(.377,s*.543,1.004),.135,.067,'Cedar')
 with b.at((-6.564,-11.178,2.727),layer='Office'):
  lodge(b,5.535,4.711,3.287,'Milk','Verdigris','Bottle',1,1,True,False)
  flagstaff(b,2.926,-2.336,0,5.456)
 with b.at((11.586,-10.979,2.727),layer='Waiting Room'):
  lodge(b,5.748,5.118,3.148,'Ochre','Rust','Navy',2,1,True,False)
 return b
def moorings():
 return [(3,4.13,-30.858,-.006),(2,-6.562,-24.538,-.12),(5,-7.171,-36.232,pi+.122),(4,-16.729,-31.473,pi+.103),
 (0,-31.982,-52.98,-.133),(1,12.831,-64.242,.926),(2,27.47,-73.185,-1.319),(2,-39.914,-96.034,1.312),
 (0,21.974,-118.65,2.163),(5,-9.003,-95.434,.57),(4,-162.883,-123.6,1.22),(1,179.732,-84.248,-1.441),
 (2,-23.762,-32.431,1.014),(5,33.985,-47.166,2.834),(2,81.406,-108.69,1.365)]
def ripples(a):
 b=Maker('01 • Water strokes');b.layer='Ripples'
 rng=random.Random(1933641);surf=Surface()
 for i in range(1750):
  x,y=rng.uniform(-208,208),rng.uniform(-157,199);z=surf.height(x,y)
  if z>-.198 or rng.random()>.48:continue
  col='Breaker' if z>-.677 else rng.choice(['Shallow','Shallow','Reef','Reef','Shallow','Breaker'])
  length=rng.uniform(1.31,6.67);w=.118+rng.random()*.166
  with b.at((x,y,.017+.016*rng.random()),-.134+rng.random()*.251):
   b.poly([(-length/2,0),(-length*.277,-w*.56),(length*.36,-w*.36),(length/2,.096),(length*.087,w*.54)],-.06,.072,col)
   if i%4==0:b.box((length*.274,.711,.027),(length*.406,.122,.07),col,.044,True)
 # Waterline traced on the final mesh.
 b.layer='Tide'
 for tri in surf.f:
  vs=[surf.v[j] for j in tri];edge=[]
  for p,q in zip(vs,vs[1:]+vs[:1]):
   if (p[2]>0)!=(q[2]>0):
    k=p[2]/(p[2]-q[2])
    edge.append((lerp(p[0],q[0],k),lerp(p[1],q[1],k),.01))
  if len(edge)==2 and xylen(*edge)>.128:
   b.timber(*edge,.435,.073,'Breaker',ref=(0,0,1))
 return b
def life(a):
 houses=[home(i) for i in range(len(cottages))]
 for site in a['lots'][100:]:
  yield 'Houses',houses[site['home']],site['anchor'],site['rot']
 yield 'Wharf',harbor(),(0,0,0),0
 boats=[vessel(i) for i in range(6)]
 for index,x,y,az in moorings():yield 'Boats',boats[index],(x,y,0),az
 trees=[tree(i) for i in range(15)];rocks=[crag(i) for i in range(6)]
 for k,i,p,o in json.loads((W/'groves.json').read_text()):yield k,(rocks if k=='Rocks' else trees)[i],p,o
 from streets import furniture
 yield from furniture(a)
 yield 'Water',ripples(a),(0,0,0),0
