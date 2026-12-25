"""Clusters around the actual drip line. Individual leaf ribbons, blossoms and seeds."""
from garden import *
def groundcover(group):
  rng=random.Random(1897)
  def batch(name,f):
    V=[];F=[];P=[]
    def add(points,ix,colors):
      n=len(V);V.extend(points);F.extend([tuple(n+i for i in t) for t in ix]);P.extend(colors)
    f(add);block(group,name,V,F,P)
  def cluster(add,x,y,scale=1,yellow=False,daisy=False):
    def leaf(a,l,w,c,el,sw=0):
      tang=Vector((cos(a),sin(a),0));side=Vector((-sin(a),cos(a),0))
      o=Vector((x+sw*sin(a),y-sw*cos(a),-.0035))
      p=o+tang*l*el+Vector((0,0,l*(.976-.578*el)))
      q=o+tang*l*el*.29+Vector((0,0,l*(.71-.331*el)))
      f=q+Vector((0,0,l*.066))+side*(w*.03)
      add([tuple(k)for k in (o,q-side*w,p,q+side*w,f)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],[tint(c,u)for u in (.61,.84,1.14,1.,1.08)])
    for i in range(rng.randrange(7,14)):
      a=tau*i*.387+rng.uniform(-.22,.22)
      c=rng.choice([0x8D9A50,0x536C3F,0xB1B859,0x597D40,0x769552]if not yellow else [0xC2A064,0x9F8A42,0xA8A45C])
      leaf(a,rng.uniform(.104,.265)*scale,rng.uniform(.011,.035)*scale,c,rng.uniform(.175,.938),rng.uniform(.011,.066)*scale)
    if daisy:
      for j in range(3):
       a=j*tau/3+.31;u=Vector((cos(a),sin(a),0))
       p=Vector((x,y,-.001))+u*.016;q=p+Vector((0,0,rng.uniform(.153,.276)*scale))+u*(rng.uniform(.049,.14)*scale)
       points=[tuple(k+Vector((cos(a+i*tau/3),sin(a+i*tau/3),0))*.0056) for k in (p,q)for i in range(3)]
       add(points,[(0,1,4),(0,4,3),(1,2,5),(1,5,4),(2,0,3),(2,3,5),(0,2,1),(3,4,5)],[tint(0x617440)]*6)
       for h in range(7):
        th=a+h*tau/7;side=Vector((-sin(th),cos(th),0));rad=Vector((cos(th),sin(th),.27))
        tip=q+rad*scale*.054
        points=[q-Vector((0,0,.003)),q+.032*scale*rad+.014*scale*side,tip,q+.032*scale*rad-.014*scale*side]
        add([tuple(p)for p in points],[(0,2,1),(0,3,2)],[tint(0xFFE6AF),tint(0xFCF0CC),tint(0xFFFBEC),tint(0xFFF5BA)])
       cap=[tuple(q+Vector((cos(a+i*tau/6)*.016,sin(a+i*tau/6)*.016,.004)))for i in range(6)]
       cap+=[tuple(q+Vector((0,0,.019))),tuple(q-Vector((0,0,.006)))]
       add(cap,[(i,(i+1)%6,6)for i in range(6)]+[((i+1)%6,i,7)for i in range(6)],[tint(0xD69B30)]*6+[tint(0xF9C14B),tint(0xE7953B)])
  def spots(add):
    for k,x,y,sz,a,blossom in [(-1,-5.82,-1.28,1.018,.81,1),(1,-2.366,-1.46,.773,1.8,0),(3,-5.31,-3.61,.87,4.17,0),(4,-1.35,-3.74,.647,-3.66,1),(5,-5.99,3.294,.746,3.137,0),(6,-3.622,2.97,.814,2.31,0),(7,1.18,3.18,.72,-.785,0),(8,6.336,2.964,.981,.39,0),(9,5.341,-2.3,1.21,.49,0),(10,3.722,-4.434,.64,-.8,0),(11,-1.921,2.497,.746,-.99,1),(12,1.103,2.166,.73,.626,0)]:
      for i in range(4):
        cluster(add,x+.17*i*cos(a),y+.17*i*sin(a),sz*(1.217-i*.235),k in (5,8),blossom and i==0)
  batch('Drifts and daisies',spots)
  def marsh(add):
    for start,amount,size in [(3,7,1.39),(21,4,.905),(30,3,.79),(43,3,.57),(59,3,.774)]:
      for j in range(amount):
       q=start+j*.73
       x,y=shore(q,rng.uniform(.285,.425))
       cluster(add,x,y,size*rng.uniform(.773,1.154),False,j==2)
  batch('Water grasses',marsh)
  def mulch(add):
   for k,x,y,scale,angle in PLANT:
    for j in range(19 if k in (1,2,34) else 9):
     a=rng.random()*tau;r=rng.uniform(.22,.92)*scale
     p=Vector((x+r*cos(a),y+r*sin(a),-.0024))
     if p.y>4.93 or -.1<p.y<1.76:continue
     d=spec(k)
     c=d.get('accent',d['color']) if k in (1,2,3,5) and j%2==0 else d['color']
     c={13:0x818B3F,61:0xA5A851,33:0xDA622B}.get(k,c)
     a=rng.random()*tau;u=Vector((cos(a),sin(a),0));v=Vector((-sin(a),cos(a),0))
     w=(.074 if k in (33,31,34,61) else .047)*rng.uniform(.778,1.12)
     vs=[p-u*w,p+v*w*.52+Vector((0,0,.013)),p+u*w+Vector((0,0,.023)),p-v*w*.49+Vector((0,0,.015)),p+Vector((0,0,.009))]
     add([tuple(a)for a in vs],[(0,4,1),(1,4,2),(2,4,3),(3,4,0)],[tint(c,j)for j in (.78,.8,1.08,1.13,1.27)])
  batch('Leaf litter',mulch)
