"""10 neighbourhoods on two ridges. Every lot is cut to the delivered model's bounds."""
from lights import *
PLOTS=[
 ('Float', 'West Jetty', [12, 59, 16, 11, 43], [(-124, -135, 1.56), (-101, -133, 1.56), (-86, -123, 1.56), (-69, -109, 1.56), (-47, -104, 1.56), (-31, -103, 1.56)]),
 ('Float', 'East Jetty', [25, 19, 23, 55, 30], [(24, -80, 1.56), (48, -79, 1.56), (59, -92, 1.56), (67, -110, 1.56), (88, -122, 1.56), (103, -122, 1.56)]),
 ('Quay', 'Chandler Quay', [67, 13, 34, 22, 61, 78, 35, 63, 88, 41], [(-157, -104, 6.14), (-131, -82, 3.88), (-111, -70, 2.68), (-79, -61, 2.85), (-65, -37, 3.23), (-53, -22, 2.96), (-30, -8, 2.7)]),
 ('Pier', 'Mariners Row', [44, 86, 29, 20, 46, 32, 9, 82, 76, 15], [(-21, -6, 2.73), (5, -3, 2.66), (40, -10, 2.24), (57, -23, 2.72), (69, -42, 2.46), (97, -54, 3.32), (114, -79, 4.01), (128, -99, 5.59)]),
 ('Bay', 'Cottage Bend', [21, 39, 68, 2, 31, 84, 24, 80, 40, 73], [(-170, -55, 16.14), (-145, -48, 17.79), (-124, -30, 21.05), (-102, -4, 19.06), (-75, 5, 16.79), (-51, 17, 11.11), (-28, 22, 10.09)]),
 ('Sail', 'Signal Gardens', [33, 17, 66, 77, 49, 74, 89, 28, 87, 51], [(16, 24, 12.85), (47, 17, 14.61), (82, 7, 22.25), (106, -21, 26.12), (139, -42, 16.36), (155, -66, 11.24)]),
 ('Rose', 'Rosehip Rise', [83, 4, 64, 6, 26, 37, 62, 79, 45, 69], [(-172, -17, 21.86), (-151, 6, 31.78), (-150, 40, 40.14), (-125, 65, 46.48), (-100, 75, 45.02), (-74, 71, 41.69), (-59, 68, 40.27)]),
 ('Copper', 'Copperbank', [10, 99, 81, 56, 60, 14, 48, 50, 75, 52], [(31, 73, 31.67), (60, 61, 35.57), (88, 60, 42.42), (111, 48, 38.16), (134, 30, 31.95), (155, 27, 24.71), (171, 8, 15.48)]),
 ('High', 'Northlight', [27, 65, 38, 7, 47, 53, 42, 94, 18, 36], [(-118, 30, 29.33), (-91, 42, 29.91), (-57, 45, 27.51), (-33, 51, 25.32), (-9, 45, 20.69), (14, 42, 21.46), (41, 39, 23.35)]),
 ('College', 'The Observatory', [100, 72, 54, 90, 3, 71, 93, 58, 70, 57], [(-136, 94, 45.29), (-107, 107, 58.66), (-77, 108, 66.36), (-51, 98, 55.89), (-29, 83, 42.18), (0, 80, 35.62)]),
 ('Crown', 'Crown Walk', [95, 8, 97, 96, 1, 91, 98, 5, 92, 85], [(-9, 106, 44.58), (9, 119, 51.62), (42, 112, 53.13), (73, 93, 58.69), (99, 92, 61.42), (132, 90, 44.63), (151, 70, 37.17)]),
]
def spline(c,steps=26):
 out=[]
 for i in range(len(c)-1):
  A=c[max(0,i-1)];B=c[i];C=c[i+1];E=c[min(len(c)-1,i+2)]
  for j in range(steps):
   t=j/steps
   out.append(tuple(.5*(2*b+(-a+g)*t+(2*a-5*b+4*g-h)*t*t+(-a+3*b-3*g+h)*t**3) for a,b,g,h in zip(A,B,C,E)))
 return out+[c[-1]]
def xylen(i,j):return hypot(i[0]-j[0],i[1]-j[1])
class Route:
 def __init__(self,c,curved=True):
  self.ps=spline(c) if curved else c;self.dist=[0.]
  for a,b in zip(self.ps[:-1],self.ps[1:]):self.dist.append(self.dist[-1]+xylen(a,b))
  self.length=self.dist[-1]
 def locate(self,v):
  from bisect import bisect_right
  i=min(len(self.ps)-2,max(0,bisect_right(self.dist,v)-1))
  t=(v-self.dist[i])/(self.dist[i+1]-self.dist[i])
  p,q=self.ps[i],self.ps[i+1]
  return tuple(lerp(x,y,t) for x,y in zip(p,q))
 def tangent(self,v,r=1.5):
  a,b=self.locate(v-r),self.locate(v+r)
  return atan2(b[1]-a[1],b[0]-a[0])
 def intervals(self,step=1.72):
  n=ceil(self.length/step)
  return [self.locate(i*self.length/n) for i in range(n+1)]
def inside(x,y,box,margin=0):
 a,b,z=box['loc'];c=cos(box['rot']);s=sin(box['rot'])
 return abs((x-a)*c+(y-b)*s)<box['w']/2+margin and abs(-(x-a)*s+(y-b)*c)<box['d']/2+margin
def rect(centre,w,d,ang):
 return [plus(centre,xf((x*w*.5,y*d*.5,0),frame(ang))) for x,y in [(-1,-1),(1,-1),(1,1),(-1,1)]]
def sep(A,B):
 q=[]
 for f in (A,B):
  for a,b in zip(f[:2],f[1:]):
   x,y=(a[0]-b[0])/xylen(a,b),(a[1]-b[1])/xylen(a,b)
   u,v=([x*p[0]+y*p[1] for p in t] for t in (A,B))
   q.append(max(min(u)-max(v),min(v)-max(u)))
 return max(q)
def rectangle(lot,extra=0):return rect(lot['loc'],lot['w']+2*extra,lot['d']+2*extra,lot['rot'])
def plan(designs,measurements):
 allids=sum([f[2] for f in PLOTS],[])
 assert sorted(allids)==list(range(1,101)),(set(range(1,101))-set(allids),[u for u in allids if allids.count(u)>1])
 routes=[];lots=[];steps=[]
 for i,(key,title,ids,path) in enumerate(PLOTS):
  rng=random.Random(257*i+518)
  route=Route(path);marina=i<=1
  depth=2.578 if marina else 3.444 if i>3 else 4.637
  spaces=[]
  for k in ids:
   st=measurements[k-1];a,c=st['min'],st['max']
   spaces.append((c[0]-a[0]+1.074,c[1]-a[1]+1.117))
  slack=route.length-sum(w for w,d in spaces)
  variable=[rng.uniform(.438,1.701) for _ in range(1+len(ids))]
  variable[0]=variable[-1]=1.333
  t=0
  for l,(k,(w,d)) in enumerate(zip(ids,spaces)):
   t+=w/2+slack*variable[l]/sum(variable)
   a=route.tangent(t,3);rr=rng.uniform(-.32,.32) if not marina else rng.uniform(-.12,.12)
   offset=depth/2+d/2+abs(sin(rr))*w*.51+(rng.uniform(1.079,7.797) if not marina else .687)
   c=route.locate(t);ang=a+rr
   pos=plus(c,xf((0,offset,0),frame(a)))
   st=measurements[k-1];v=st['min'];q=st['max']
   loc=plus(pos,xf((-(v[0]+q[0])/2,-(v[1]+q[1])/2,0),frame(ang)))
   lots.append(dict(id=k,district=key,street=title,index=i,loc=pos,anchor=loc,rot=ang,w=w,d=d,station=t,lane=c,delta=rr,ocean=marina))
   t+=w*.5
  routes.append(dict(name=title,key=key,ps=route.intervals(1.12),width=depth,ocean=marina))
 def link(name,i,j,x,y,width=2.456,via=(),pier=False):
  A=routes[i]['ps'][round((len(routes[i]['ps'])-1)*x)];B=routes[j]['ps'][round((len(routes[j]['ps'])-1)*y)]
  profile=[A]+list(via)+[B];obj=Route(profile,bool(via))
  ps=obj.intervals(.681)
  if not pier:
   # Leave an entry landing where the link reaches the edge of each road.
   for n in range(len(ps)):
    x1,y1,z1=ps[n];ps[n]=(x1,y1,lerp(A[2],B[2],max(0,min(1,(obj.length*n/(len(ps)-1)-2.172)/(obj.length-4.344)))))
  steps.append(dict(name=name,width=width,ps=ps,stair=abs(A[2]-B[2])>4.8 and not pier,ocean=pier))
 link('Salt Square',2,3,1,0,4.28)
 link('East Court',4,5,1,0,3.436,((-10,22,10.4),(0,19,11.024)))
 link('Ferry Lane',2,4,0,0,2.58,((-168,-82,9.81),(-166,-70,12.14)))
 link('Bowl Steps',2,4,1,1,3.0,((-27,3,5.78),))
 link('Ropewalk',3,5,.174,0,2.53,((14.9,9.6,7.453),(15.92,16.5,8.465)))
 link('Windward Steps',3,5,1,1,2.4,((149,-92,8.37),))
 link('Cedar incline',4,6,0,0,2.76,((-174,-34,18.27),))
 link('Rose Stair',6,8,.383,0,2.47,((-131,35,33.76),))
 link('Creek Stair',4,8,1,.539,2.48,((-19,37,15.393),))
 link('Pine Stair',5,8,0,.825,2.42)
 link('Old Cart Road',5,7,1,1,2.63,((166,-44,12.15),(173,-25,14.1)))
 link('Copper Cutting',5,7,.57,.65,2.38,((109,9,28.519),))
 link('Orchard Walk',6,9,.549,0,2.47)
 link('Chapel Steps',6,8,1,.37,2.438)
 link('Saddle Path',6,9,1,.83,2.242,((-42,74.5,40.463),(-30.1,74.19,40.52),(-25.7,76.6,40.61)))
 link('Moss Lane',7,8,0,1,2.42)
 link('Foundry Way',7,9,0,1,2.45)
 link('Crown Steps',9,10,1,0,2.645)
 link('Boatyard',0,2,0,.147,2.59,((-135,-127,2.34),(-143,-110,3.737)),True)
 link('Packet Pier',1,3,1,1,2.56,((118,-120,3.58),),True)
 return dict(roads=routes,links=steps,lots=lots)
def conflicts(a):
 bad=[]
 for i,p in enumerate(a['lots']):
  A=rectangle(p)
  for q in a['lots'][:i]:
   if xylen(p['loc'],q['loc'])>28:continue
   z=sep(A,rectangle(q))
   if z<.384:bad.append((p['id'],q['id'],round(z,2)))
  for t in a['roads']+a['links']:
   if any(inside(x,y,p,t['width']/2+.114) for x,y,z in t['ps']):bad.append((p['id'],t['name']))
 return bad
if __name__=='__main__':
 a=catalog();spec=[make(d).spec() for d in a]
 tm=plan(a,spec)
 (W/'design.json').write_text(json.dumps(spec))
 (W/'plan.json').write_text(json.dumps(tm))
 print('conflicts:',conflicts(tm))
 print([(r['name'],round(r['ps'][0][2],1),round(r['ps'][-1][2],1)) for r in tm['roads']])

