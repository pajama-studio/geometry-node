"""10 neighbourhoods on two ridges. Every lot is cut to the delivered model's bounds."""
from lights import *
PLOTS=[
 ('Float','West Jetty',[12,59,16,11,43],[(-137,-98,1.64),(-116,-104,1.64),(-93,-102,1.64),(-76,-100,1.64),(-55,-102,1.64)]),
 ('Float','East Jetty',[25,19,23,55,30],[(44,-102,1.64),(62,-106,1.64),(84,-108,1.64),(106,-105,1.64),(126,-99,1.64)]),
 ('Quay','Chandler Quay',[67,13,34,22,61,78,35,63,88,41],[(-162,-69,3.1),(-138,-72,3.12),(-109,-67,2.39),(-81,-64,2.22),(-50,-66,2.8),(-29,-56,3.24),(-7,-53,3.36)]),
 ('Pier','Mariners Row',[44,86,29,20,46,32,9,82,76,15],[(7,-53,3.36),(30,-64,2.88),(61,-67,2.31),(92,-74,2.4),(121,-73,2.57),(144,-70,3.46),(166,-55,5.14)]),
 ('Bay','Cottage Bend',[21,39,68,2,31,84,24,80,40,73],[(-173,-22,7.49),(-139,-34,14.79),(-106,-37,16.09),(-80,-33,14.62),(-43,-26,11.46),(-7,-16,9.23)]),
 ('Sail','Signal Gardens',[33,17,66,77,49,74,89,28,87,51],[(8,-21,10.41),(39,-27,11.17),(73,-40,14.74),(99,-40,18.25),(131,-33,15.01),(155,-16,11.48)]),
 ('Rose','Rosehip Rise',[83,4,64,6,26,37,62,79,45,69],[(-167,13,16.85),(-137,7,25.77),(-104,-1,32.46),(-69,4,27.63),(-40,13,20.56),(-6,14,18.75)]),
 ('Copper','Copperbank',[10,99,81,56,60,14,48,50,75,52],[(7,12,18.79),(33,7,22.44),(63,-3,31.09),(87,-6,35.82),(120,1,31.77),(149,15,21.28)]),
 ('High','Northlight',[27,65,38,7,47,53,42,94,18,36],[(-147,43,28.52),(-111,43,41.91),(-82,40,46.85),(-49,46,39.22),(-27,51,32.08),(-7,47,30.86)]),
 ('College','The Observatory',[100,72,54,90,3,71,93,58,70,57],[(8,46,30.23),(34,40,37.26),(65,31,48.35),(91,33,50.8),(130,51,30.42),(151,62,26.63)]),
 ('Crown','Crown Walk',[95,8,97,96,1,91,98,5,92,85],[(-98,76,48.16),(-75,81,54.26),(-51,85,58.72),(-11,80,62.37),(13,78,61.81),(45,74,56.69),(72,69,59.41),(102,76,46.09)])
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
 for a in range(2,10,2):
  A=routes[a]['ps'][-1];B=routes[a+1]['ps'][0]
  steps.append(dict(name='Court '+str(a//2),width=3.012,ps=Route([A,B],False).intervals(1.01)))
 for i,(a,b) in enumerate([(2,4),(3,5),(4,6),(5,7),(6,8),(7,9)]):
  j=0 if a%2==0 else -1;side=-1 if j==0 else 1
  A,B=routes[a]['ps'][j],routes[b]['ps'][j]
  profile=[A,(lerp(A[0],B[0],.47)+side*4.6,lerp(A[1],B[1],.54),lerp(A[2],B[2],.5)),B]
  steps.append(dict(name='Outer stair '+str(i+1),width=2.241,ps=Route(profile,False).intervals(.821),stair=True))
 for a in range(3):
  p=steps[a]['ps'];q=steps[a+1]['ps']
  A=p[len(p)//2];B=q[len(q)//2]
  steps.append(dict(name='Spine '+str(a+1),width=3.241,ps=Route([A,B],False).intervals(.732),stair=True))
 for i,(a,j) in enumerate([(8,4),(9,-4)]):
  A=routes[a]['ps'][j];B=routes[10]['ps'][0 if i==0 else -1]
  steps.append(dict(name='Hill climb '+str(i+1),width=2.397,ps=Route([A,(A[0]+(0 if i else -3),lerp(A[1],B[1],.465),lerp(A[2],B[2],.34)),B],False).intervals(.766),stair=True))
 spine=steps[-3]['ps'][-1];cap=min(routes[-1]['ps'],key=lambda p:xylen(p,spine))
 steps.append(dict(name='High Stair',width=3.448,ps=Route([spine,cap],False).intervals(.571),stair=True))
 for i in (0,1):
  p=routes[i]['ps'];a=p[0 if i==0 else -1]
  q=routes[i+2]['ps'];sgn=(-1 if i==0 else 1)
  t=min(q,key=lambda p:abs(p[0]-a[0]-sgn*9))
  tmp=(a[0]+sgn*6.4,a[1]+8.35,1.64)
  steps.append(dict(name='Boardwalk '+str(i+1),width=2.51,ps=Route([a,tmp,t],False).intervals(.784),ocean=True))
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

