"""Water, paths, walls and rooted supports for Beacon Hill."""
from plan import *
import numpy as np
def land():
 b=Maker('01 • Basalt and turf');b.layer='Hills'
 q=np.load(W/'terrain.npz');v=q['v'].astype(float);f=q['f'];a,bp,c=v[f[:,0]],v[f[:,1]],v[f[:,2]]
 normal=np.cross(bp-a,c-a);s=normal[:,2]/np.maximum(.00001,np.linalg.norm(normal,axis=1))
 mid=(a+bp+c)/3;x,y,z=mid.T
 v1=np.sin(.11*x-.07*y)*np.sin(.17*y)+np.cos(x*.33-y*.1)*.54
 v2=np.sin(.87*z+x*.037)+np.cos(.69*y+x*.12)*.43
 masks=[z<.704,s<.33,s<.60,s<.748,s<.826,(v1>.73)&(s>.923),(v1<-.544)]
 mat=np.select(masks,[np.where(s<.7,'Pebble','Dune'),np.where(v2>.45,'Granite','Rock'),np.where(v2>0,'Ash','Strata'),np.where(v2>0,'Pebble','Ledge'),'Moss','Field','Hill'],'Grass').tolist()
 verts=v.tolist();faces=f.tolist()
 loop=list(set(q['edge'].flatten().tolist()));loop.sort(key=lambda i: atan2(v[i,1],v[i,0]))
 # convex boundary has only one star centre (the origin)
 for i in loop:verts.append([*v[i,:2],-3.362])
 n=len(v)
 for j,i in enumerate(loop):faces.append([i,loop[j-1],n+(j-1)%len(loop),n+j]);mat.append('Rock')
 faces.append(list(reversed(range(n,n+len(loop)))));mat.append('Rock')
 b.raw(verts,faces,mat)
 return b
def sea():
 b=Maker('00 • Sound');b.layer='Water'
 b.box((0,19,-2.96),(451,386,5.73),'Deep',2.081,True)
 b.box((0,19,-1.075),(450.84,385.85,2.15),'Water',.992,True)
 return b
def ribbon(b,plist,width,h,m,lip=0,slope=0):
 rows=[];w=width/2
 for j,(x,y,z) in enumerate(plist):
  p,q=plist[max(0,j-1)],plist[min(j+1,len(plist)-1)]
  a=atan2(q[1]-p[1],q[0]-p[0]);u=sin(a)*w;v=-cos(a)*w
  dz=w*slope*j/(len(plist)-1)
  rows.append([(x-u,y-v,z-h+lip-dz),(x+u,y+v,z-h+lip+dz),(x+u,y+v,z+lip+dz),(x-u,y-v,z+lip-dz)])
 b.loft([p[::-1] for p in rows],m)
def boardposts(b,p,z,r=.144,top=.14,deck=False):
 x,y,c=p
 b.cyl((x,y,(z+c+top)*.5),r,c+top-z,'Teak',8)
 b.cyl((x,y,c+top-.083),r+.026,.103,'Iron',8)
 if deck:b.cyl((x,y,c+top+.01),r*.854,.047,'Cut',8)
def flank(b,pts,s,width,rails=False,wood=False):
 nodes=[]
 for j,p in enumerate(pts):
  prev=pts[max(0,j-1)];nxt=pts[min(j+1,len(pts)-1)]
  a=atan2(nxt[1]-prev[1],nxt[0]-prev[0]);q=plus(p,xy(s*width/2,a))
  nodes.append(q)
 if rails:
  k=3 if wood else 4
  selected=[(i,v) for i,v in enumerate(nodes) if i%k==0 or i==len(nodes)-1];last=None
  for i,q in selected:
   n=plus(q,(0,0,.853))
   if wood:boardposts(b,q,-3.07,.137,.965,True)
   else:b.box(plus(q,(0,0,.356)),(.142,.142,1.15),'Teak')
   if last and xylen(n,last)>.05:b.bar(last,n,.067,'Cedar',6)
   last=n
 else:
  for j,(a,c) in enumerate(zip(nodes,nodes[1:])):
   b.timber(plus(a,(0,0,-.072)),plus(c,(0,0,-.072)),.213,.214,'Dune' if j%4!=2 else 'Sand',ref=(0,0,1))
def lane(t):
 b=Maker(t['name']);b.layer='Footway'
 ps=t['ps'];width=t['width']
 apron=t['name'].startswith('Apron')
 pier=t.get('ocean',False);stair=t.get('stair',False)
 if pier:
  ribbon(b,ps,width,.384,'Beam',-.102)
  for j,(p,q) in enumerate(zip(ps,ps[1:])):
   for k in range(3):
    a=tuple(lerp(u,v,k/3) for u,v in zip(p,q));z=tuple(lerp(u,v,(k+1)/3) for u,v in zip(p,q))
    b.timber(plus(a,(0,0,-.066)),plus(z,(0,0,-.066)),width,.132,'Cedar' if (j*3+k)%7 else 'Teak',ref=(0,0,1))
  flank(b,ps,1,width-.156,True,True)
  if t['name'] in ('Boatyard','Packet Pier'):flank(b,ps,-1,width-.156,True,True)
  else:
   for i in range(0,len(ps),4):boardposts(b,plus(ps[i],(0,.773,0)),-3.07,.155,-.191)
 elif stair:
  route=Route(ps,False);count=max(2,ceil(abs(ps[-1][2]-ps[0][2])/.196))
  for j in range(count):
   p=route.locate(route.length*j/count);q=route.locate(route.length*(j+1)/count)
   with b.at(((p[0]+q[0])/2,(p[1]+q[1])/2,max(p[2],q[2])-.664),atan2(q[1]-p[1],q[0]-p[0])):
    b.box((0,0,0),(xylen(p,q)+.024,width,1.342),'Pebble' if j%6 else 'Dune')
    b.box(((-.5*xylen(p,q)+.05)*(1 if q[2]>=p[2] else -1),0,.683),(.101,width,.035),'Ivory')
  for s in (-1,1):flank(b,ps,s,width-.187,True)
 else:
  face='Sand' if apron else 'Path' if width<4.25 else 'Paving'
  ribbon(b,ps,width,1.304,face,-.014 if apron else .005 if width==4.28 else 0,t.get('slope',0))
  if not apron:
   for s in (-1,1):flank(b,ps,s,width-.121)
   if width>4.25:
    # Bollards on the wide quay
    for p in ps[::7]:
     if abs(p[0])<15:continue
     b.cyl((p[0],p[1]-width/2+.327,p[2]+.23),.148,.538,'Iron',9)
     b.cyl((p[0],p[1]-width/2+.327,p[2]+.469),.201,.113,'Teak',9)
 return b
def plot(site):
 b=Maker('Pad '+str(site['id']));b.layer='Platform'
 w=site['w'];d=site['d'];pier=site['ocean']
 if pier:
  b.box((0,0,-.251),(w,d,.201),'Beam',.087,True)
  for p in range(1+int(d/.413)):
   k=1+int(d/.413);b.box((0,((p+.5)/k-.5)*d,-.08),(w,d/k-.012,.16),'Pinewood' if p%5==3 else 'Cedar')
  for k in (-1,1):
   for j in (-1,0,1):
    x=(w/2-.252)*k;y=(d/2-.252)*j
    boardposts(b,(x,y,0),-site['loc'][2]-3.07,.214,-.094 if j==0 else .348,True)
    if j==1:b.bar((-x,y,-1.967),(x,y,-.193),.092,'Beam',7)
  # Footbridges from the main jetty have open sides at each tower gate.
  p=site['loc'];q=site['lane'];a=site['rot']
  end=xf(sub(q,p),frame(-a));e=-end[1]-d/2
  with b.at((end[0]*.5,-d/2-e*.5,-.144)):
   b.box((0,0,0),(2.28,e+.148,.266),'Teak')
 else:
  b.box((0,0,-.476),(w-.103,d-.103,.813),'Ash',.228,True)
  b.box((0,0,-.109),(w,d,.218),'Dune' if site['id']%3 else 'Paving',.109,True)
 return b
def scenery(a):
 yield 'Sea',sea(),(0,0,0),0
 yield 'Ground',land(),(0,0,0),0
 for route in a['roads']+a['links']+a['aprons']:yield 'Ways',lane(route),(0,0,0),0
 for l in a['lots']:yield 'Plots',plot(l),l['loc'],l['rot']
