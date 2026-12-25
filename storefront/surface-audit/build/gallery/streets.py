"""The post round, lookouts and working lights along the shore."""
from ecology import *
def fitting(i):
 title=['Quay Lamp','Lookout Bench','Harbour Telescope','Hill Signpost','Pillar Box','Regatta Flags'][i]
 b=Maker(title);b.layer='Foot'
 b.info['kind']=['Street light','Seat','Telescope','Wayfinding','Post','Flags'][i]
 if i==0:
  b.turned([(0,.264),(.087,.256),(.118,.177),(.311,.141),(.425,.138),(.51,.086),(2.582,.058),(2.715,.181)],['Iron','Iron','Bottle','Brass','Bottle','Bottle','Bottle'],8)
  b.layer='Glasshouse'
  b.turned([(2.65,.106),(2.722,.254),(2.761,.261),(2.81,.228),(3.278,.307),(3.329,.33),(3.381,.352),(3.578,.068)],['Bottle','Brass','Bottle','Glass','Bottle','Brass','Bottle'],4)
  b.globe((0,0,3.028),.176,'Light',8,1.447)
  b.cyl((0,0,2.804),.051,.176,'Brass',7)
  for p,q in zip(ring(.217,2.759,4),ring(.286,3.341,4)):b.bar(p,q,.022,'Iron',6)
  b.cyl((0,0,3.596),.056,.112,'Iron',7);b.globe((0,0,3.676),.079,'Brass',7)
 if i==1:
  for x in (-.678,.678):
   b.box((x,0,.039),(.119,.662,.078),'Iron',.018,True)
   for j in (-1,1):b.timber((x,.222*j,.056),(x,.198*j,.418),.081,.085,'Bottle',ref=(1,0,0))
   b.box((x,0,.398),(.091,.611,.08),'Bottle')
   b.timber((x,.223,.249),(x,.378,1.063),.076,.076,'Bottle',ref=(1,0,0))
   b.timber((x,-.234,.442),(x,-.256,.708),.059,.063,'Iron')
   b.box((x,.014,.713),(.086,.578,.057),'Honey',.014,True)
  b.layer='Seat'
  for j in (-1,0,1):b.box((0,.171*j,.465),(1.716,.152,.065),'Cedar' if j==1 else 'Cut',.016,True)
  for j in (0,1):
   with b.at((0,.288+.032*j,.815+.176*j),tilt=-.197):
    b.box((0,0,0),(1.739,.075,.144),'Cedar' if j==0 else 'Cut',.012,True)
    if j:b.box((0,-.04,0),(.311,.014,.076),'Brass')
 if i==2:
  b.turned([(0,.331),(.083,.334),(.153,.176),(.21,.146),(1.226,.114),(1.271,.151),(1.407,.146)],['Iron','Iron','Brass','Lake','Brass','Iron'],10)
  for s in (-1,1):
   b.box((s*.145,0,1.48),(.06,.147,.306),'Lake')
   b.bar((s*.139,0,1.53),(s*.226,0,1.53),.062,'Brass',10)
  b.layer='Optics'
  with b.at((0,0,1.545),tilt=pi/2+.124):
   b.turned([(-.422,.082),(-.383,.092),(-.36,.052),(-.122,.054),(-.114,.122),(.34,.147),(.367,.158),(.411,.158),(.437,.174),(.509,.176)],['Iron','Iron','Brass','Brass','Lake','Brass','Honey','Brass','Iron'],12)
   b.cyl((0,0,.505),.149,.03,'Navy',12);b.cyl((0,0,.522),.141,.012,'Glass',12)
   b.cyl((0,0,-.419),.052,.032,'Glass',9)
 if i==3:
  b.cyl((0,0,.074),.217,.148,'Ash',8);b.box((0,0,1.387),(.171,.165,2.65),'Teak',.018,True);b.globe((0,0,2.727),.124,'Honey',7)
  b.layer='Arrows'
  for j in range(2):
   with b.at((0,-.076,2.401-j*.406),.216 if j else 0):
    with b.at((0,-.014,0),rot=pi*j,tilt=pi/2):
     b.poly([(-.109,-.139),(.912,-.139),(1.145,0),(.912,.139),(-.109,.139)],-.054,.096,'Bottle' if j else 'Poppy')
     for side in (-1,1):
      y=.045*side
      b.box((.474,0,y),(.624,.044,.022),'Milk')
      b.poly([(.745,-.092),(.927,0),(.745,.092)],y-.014,.032,'Milk')
      b.cyl((0,0,y),.042,.044,'Brass',6)
 if i==4:
  b.turned([(0,.291),(.112,.292),(.177,.257),(.418,.256),(.436,.262),(1.225,.268),(1.257,.313),(1.302,.308),(1.407,.171),(1.443,.026)],['Iron','Iron','Iron','Cherry','Poppy','Cherry','Cherry','Poppy','Poppy'],12)
  b.layer='Post'
  b.box((0,-.239,1.09),(.394,.103,.098),'Iron',.021,True)
  b.box((0,-.259,1.181),(.44,.193,.046),'Cherry')
  b.box((0,-.239,.829),(.227,.086,.238),'Ivory',.032,True)
  for j in range(3):b.box((0,-.283,.894-.059*j),(.139-.018*j,.018,.027),'Teak')
 if i==5:
  for x in (-3,3):
   b.cyl((x,0,.173),.203,.346,'Iron',8,.152)
   b.cyl((x,0,2.099),.093,4.02,'Pinewood',9,.067)
   b.globe((x,0,4.139),.115,'Gold',7)
  b.layer='Flags'
  def line(t):return (6*t-3,-.137*sin(t*pi),3.976-.672*sin(t*pi))
  for j in range(12):
   p,q=line(j/12),line((j+1)/12);b.bar(p,q,.025,'Cord',6)
   if j==0 or j==11:continue
   u=unit(sub(q,p));v=unit(cross((0,-1,0),u));n=cross(u,v)
   with b.at(scale(plus(p,q),.5),axes=(u,v,n)):
    b.poly([(-.201,.002),(.036,-.576),(.201,.002)],-.017,.032,['Milk','Poppy','Lake','Saffron','Verdigris'][j%5])
 return b
def amenities(a):
 surf=Surface();clip=KeepClear(a);out=[]
 for k,t,(x,y,z),az in json.loads((W/'groves.json').read_text()):
  clip.hold(x,y,2.54 if k=='Rocks' else 2.13 if k=='Trees' else 1.19)
 rng=random.Random(7421);taken=[]
 # Street furniture uses short masonry plinths adapted to the road grade.
 for i,r in enumerate(a['roads'][2:]):
  street=Route(r['ps'],False)
  for j in range(3,ceil(street.length)-3,4):
   seq=[0,1,0,3,0,2,0,0,4,1,0];tag=(j//4+3*i)%len(seq);kind=seq[tag]
   if kind==2 and i<2:kind=1
   if kind==0 and sum(1 for k,*v in out if k==0)>=52:continue
   if any(xylen(street.locate(j),p)<12.5 for p in taken):continue
   t=j+rng.uniform(-1,1);p=street.locate(t);angle=street.tangent(t,.73)
   bounds=[(.788,.867),(2.086,1.127),(1.208,1.307),(1.019,.968),(.886,.948)][kind]
   w,d=bounds
   if abs(street.locate(t+1)[2]-street.locate(t-1)[2])>.547:continue
   for sign in [-1,1]:
    pos=plus(p,xy(sign*(r['width']*.5+.88+d/2.0),angle))
    x,y,z=pos;rot=angle+(pi if sign==1 and kind!=2 or sign==-1 and kind==2 else 0)
    if not clip.clear(x,y,.605 if kind==0 else 1.14 if kind==3 else .851):continue
    levels=[surf.height(*v[:2]) for v in rect(pos,w,d,rot)]+[surf.height(x,y)]
    if min(levels)<max(1,z-.815) or max(levels)>z+.174:continue
    if max(levels)-min(levels)>.512:continue
    ground=max(z+.074,max(levels)+.031)
    if any(xylen(pos,m)<10.191 for m in taken):continue
    out.append((kind,(x,y,ground),rot,bounds,ground-min(levels)+.168))
    taken.append(pos);break
 out.append((5,(1.974,-10.186,2.727),.027,None,None))
 return out
def furniture(a):
 seats=[fitting(i) for i in range(6)]
 for j,(kind,p,rot,bounds,h) in enumerate(amenities(a)):
  if bounds:
   b=Maker('Street footing %02d'%j);b.layer='Stone'
   b.box((0,0,-h/2),(bounds[0],bounds[1],h),'Paving',.084,True)
   yield 'Bases',b,p,rot
  yield 'Street',seats[kind],p,rot
if __name__=='__main__':
 a=json.loads((W/'map.json').read_text());q=amenities(a)
 from collections import Counter
 print(Counter(m[0] for m in q))
 (W/'amenities.json').write_text(json.dumps(q))
