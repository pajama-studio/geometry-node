"""Distant draw version. Shading and hand-reduced geometry stay independent of the editable kit."""
from city import *
def fresh(b):
 i=b.info['id'];q=Maker(b.name);q.info=b.info.copy()
 return q
def reduced_leg(b):
 i=b.info['id'];q=fresh(b)
 def pivot(r,w,m):
  face(q,Z,r,w,m,10)
  for t in [-1,1]:
   face(q,(0,t*(w/2+.137),0),r*.812,.278,'Brass',8)
   face(q,(0,t*(w/2+.286),0),r*.59,.104,'Bottle',8)
   face(q,(0,t*(w/2+.377),0),r*.354,.094,'LightBrass',6)
 if i==21:
  q.box(( -2.024,0,.09),(3.876,3.17,2.56),'Sea')
  q.cyl((-1.24,0,0),1.29,2.32,'Brass',10)
  for s in [-1,1]:q.timber((-3.27,s*2.15,1.92),(-.432,s*.968,.057),.48,.431,'Tarnish',C)
 if i==22:pivot(1.125,3.31,'Sea')
 if i==23:
  link(q,.854,UP-1.406,1.99,1.97,.196,['Sea','Ivory','Milk','Milk','Milk','Tile','Sea'])
  for s in [-1,1]:
   q.bar((.983,s*1.03,-.428),(UP-1.419,s*.707,-.389),.114,'Copper',5)
   face(q,(UP*.5,s*.93,-.221),.235,.783,'Tarnish',8)
   for j in range(3):bolt(q,(1.693+1.916*j,s*(.921-.059*j),.409),.119)
  q.box((UP*.768,0,.157),(.379,1.678,1.724),'Brass')
 if i==24:pivot(1.56,2.82,'Iron')
 if i==25:
  link(q,1.422,LOW-.597,1.747,1.955,.064,['Sea','Tile','Milk','Tile','Iron','Iron','Iron','Tarnish','Sea'])
  for s in [-1,1]:
   q.bar((1.531,s*.806,.66),(10.711,s*.538,.524),.127,'LightBrass',6)
   face(q,(LOW*.411,s*.89,-.09),.233,1.101,'Brass',8)
  for x,h,w in [(4.59,1.95,1.765),(9.75,1.516,1.54)]:q.box((x,0,.027),(.29,w,h),'Brass')
 if i==26:
  face(q,Z,.323,.457,'Dark',8)
  with q.at(axes=(B,C,A)):
   q.tube((0,0,1.952),.132,.218,3.568,'Copper',8)
   for x in [.349,3.624]:q.tube((0,0,x),.132,.266,.226,'LightBrass',8)
 if i==27:
  face(q,Z,.291,.513,'Brass',8)
  q.bar((.21,0,0),(3.476,0,0),.121,'Tin',6)
 if i==28:
  pivot(.792,2.162,'Sea')
  q.box((0,0,-.478),(.816,1.84,1.04),'Bottle')
 if i==29:elm(q,[(0,1.724,1.47),(.307,1.938,1.606),(.554,1.956,1.642),(.734,1.481,1.212)],['Dark','Brass','Bottle'],12);q.cyl((0,0,.759),1.117,.126,'Brass',12)
 if i==30:
  q.box((0,0,.212),(.918,.775,.424),'Dark')
  q.box((.11,0,.401),(.841,.85,.273),'Tile')
 return q
def small(b):
 i=b.info['id'];q=fresh(b)
 if i in range(21,31):return reduced_leg(b)
 if i==11:
  elm(q,[(-8.71,9,6),(-8.04,11,8),(-6.14,20.4,14.9),(-5.87,20.6,15.1),(-5.45,22,15.9),(-3.19,23.68,18.02),(-3.07,24.08,18.43),(-2.55,24.27,18.6),(-2.29,24.6,18.88),(-.57,RX-.47,RY-.47)],['Brass','Peacock','Copper','Jet','Hull','Dark','Brass','Sea','Ivory'])
  for j in range(48):
   if j%12 in [3,4,7,8]:continue
   u=boundary(j*TAU/48,-.93,-1.42);v=boundary((j+1)*TAU/48,-.93,-1.42)
   with q.at(linear(u,v,.5),rot=atan2(v[1]-u[1],v[0]-u[0])):
    if j%4==0:q.box((0,-.095,0),(norm(sub(v,u))*.881,.406,1.391),'Tile')
    else:
     face(q,(0,-.154,0),.502,.542,'Sea',8)
     face(q,(0,-.433,0),.332,.061,'Window' if j%5 else 'Dusk',8)
  return q
 if i==12:
  elm(q,[(-.61,RX,RY),(-.48,RX+.21,RY+.21),(-.22,RX+.21,RY+.21),(-.088,RX,RY),(0,RX,RY)],['Chestnut','Sea','LightBrass','Sanded'])
  elm(q,[(-.04,RX-.18,RY-.18),(.023,RX-.18,RY-.18),(.023,RX-2.251,RY-2.251),(-.04,RX-2.251,RY-2.251)],'Oak',seal=False)
  for j in range(48):
   u=boundary(j*TAU/48,-.37);v=boundary((j+1)*TAU/48,-.37)
   if j in (11,12,35,36):
    mid=linear(u,v,.5)
    if j in (11,35):v=mid
    else:u=mid
    q.cyl(plus(mid,(0,0,.57)),.11,1.14,'Dark',6)
   if j not in (12,36):q.cyl(plus(u,(0,0,.57)),.084,1.14,'Sea',5)
   q.bar(plus(u,(0,0,1.12)),plus(v,(0,0,1.12)),.078,'Bottle',5)
  return q
 if i==90:
  q.turned([(0,.248),(.621,.145),(.799,.103),(2.619,.085),(2.786,.239),(3.262,.299),(3.321,.367),(3.612,.029)],['Iron','Brass','Sea','Iron','Lamp','Bottle','Sea'],6);return q
 if i==94:
  elm(q,[(0,2.716,1.995),(.098,2.717,1.98),(.14,2.539,1.871)],['Stone','Grass'],16)
  return q
 if i==40 or i in [5,6,3,4,10,17,19,31,32,47,48,49,50,57,61,62,63,64,65,66,67,68,70,71,73,77,79,81,82,84,85,86,87,88,89,91,92,97,98,99,100]:return b
 for label,d in b.layers.items():
  q.layer=label
  if label=='Window display':
   continue
  for start,num,f,n in d.atom:
   vs=d.v[start:start+num];fs=[tuple(j-start for j in v) for v in d.f[f:f+n]]
   ms=d.codes[f:f+n];lo,hi=bounds(vs);size=sub(hi,lo);x,y,z=sorted(size)
   if i in [1,7,8,9,13,15,16] and z<.258 and label!="Lantern":continue
   if i==1 and label=='Service':continue
   if i in range(41,47) and ((z<.272) or (label=='Roof' and x<.072)):continue
   if i in [1,7,8,9,13,15,16,41,42,43,44,45,46] and y<.082 and z<2. and min(size[:2])<.078 and ms[0]=='Milk':continue
   if i in [7,8,9] and ms[0]=='Glass':continue
   if i in range(41,47) and label=='Body' and ms[0]=='Clear' and size[0]>1.72:ms=['Window']*n
   q.raw(vs,fs,ms)
 return q
