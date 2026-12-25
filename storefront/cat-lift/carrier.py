"""The cat carrier. Interlaced reeds and lashing, with open low sills on both sides."""
from rig import *
STAKES=24;RINGS=6
def crown(a):
 # Saddled opening: both sills are deliberately low, the cheeks support the sling.
 return .192+.164*(abs(sin(a))**2.25)
def oval(a,t,r=0.):
 x=lerp(.452,.517,t);y=lerp(.513,.586,t)
 return ((x+r)*sin(a),-(y+r)*cos(a),lerp(.077,crown(a),t))
def willow(b):
 with b.part('Wicker',par='Basket',note='Open woven shell. Front and back dip to a low step.'):
  for s in SIDES:
   b.box((s*.219,0.,.031),(.08,.719,.062),'Timber',.009)
   b.box((s*.219,0.,.048),(.096,.691,.027),'Rim',.005,True)
  def circle(x,y,h,n=32):
   return [(x*sin(a*TAU/n),-y*cos(a*TAU/n),h)for a in range(n)]
  b.loft([circle(x,y,h) for x,y,h in [(.401,.456,.044),(.454,.521,.056),(.459,.526,.073),(.446,.512,.090),(.428,.49,FLOOR)]],['Old','Sea','Oak','Straw'])
  # Each strip turns once around the oval. Its displacement reverses at the next course.
  for j in range(RINGS):
   t=(j+.5)/RINGS;offset=.434/RINGS
   def fold(v,dr):
    ring=[]
    for u in range(STAKES*4):
     a=u*TAU/(STAKES*4)
     r=.0126*cos(a*STAKES/2+pi*j)+dr+.0016*sin(3*a+t*2)
     ring.append(oval(a,t+v,r))
    return ring
   tone=['Rush','Cane','Reed','Straw','Cane','Ash'][j]
   # Canted edges admit a thin line of real light between adjacent courses.
   b.loft([fold(-offset,.0047),fold(offset,.0047),fold(offset,-.0047),fold(-offset,-.0047)],
          [tone,'Reed',tone,'Honey'],soft=[True,False,True,False],seal=False)
  for i in range(STAKES):
   a=i*TAU/STAKES
   b.bar(oval(a,-.042),oval(a,1.022),.0097,'Rush'if i%3 else 'Willow',6,r2=.012)
  # Two helices around a reed core give a visibly bound rim, not a flat hoop.
  for side in SIDES:
   path=[]
   for i in range(168):
    a=i*TAU/168
    p=oval(a,1.,.0092*side*cos(21*a))
    path.append((p[0],p[1],p[2]+.0092*side*sin(21*a)))
   b.rope(path,.0112,'Reed'if side==1 else 'Honey',5,True,guide=UP)
  # The leather at each corner is a load strap, below its own bronze eye.
  for i in [4,8,16,20]:
   a=i*TAU/STAKES;x,y,h=oval(a,1,.012)
   b.rod(oval(a,.028,.014),oval(a,1.017,.014),.063,.023,'Leather',(sin(a),-cos(a),0),bevel=.004)
   b.ring((x,y,h+.031),.033,.0083,'Matte',12,6,(sin(a),-cos(a),0))
   for t in (.176,.816):
    c=oval(a,t,.026)
    b.bar(plus(c,(-.007*sin(a),.007*cos(a),0)),plus(c,(.008*sin(a),-.008*cos(a),0)),.0105,'Gold',8)
  # A small workshop post badge, held to the wicker by two short keepers.
  for s in SIDES:
   b.rod((s*.101,-.527,.078),(s*.101,-.575,.181),.023,.032,'Old')
  b.box((0.,-.585,.137),(.274,.049,.132),'Rim',.018)
  b.box((0.,-.611,.138),(.229,.012,.108),'Sea',.011,True)
  b.box((0.,-.62,.137),(.139,.011,.081),'Milk',.006,True)
  for s in SIDES:
   b.rod((s*.065,-.625,.17),(s*.006,-.625,.133),.009,.010,'RedShade')
   b.stud((s*.095,-.615,.138),.01,'Gold')
  b.pin((0.,-.631,.134),.016,.012,'Red',10)
def sling(b):
 with b.part('Sling',par='Basket',note='Four shoulder ropes leave the centre and both boarding lips open.'):
  # A single arched, chamfered yoke.
  path=[(-.513,.890),(-.469,.909),(-.279,.934),(0.,.946),(.279,.934),(.469,.909),(.513,.890)]
  rings=[]
  for x,z in path:
   rings.append([(x,y,z+v)for y,v in [(-.041,-.026),(-.032,-.035),(.032,-.035),(.041,-.026),(.041,.026),(.032,.035),(-.032,.035),(-.041,.026)]])
  b.loft(rings,['Rim','Sea','Oak','Grain','Sea','Rim'])
  for s in SIDES:
   b.box((s*.463,0.,.908),(.058,.098,.086),'Matte',.009)
   b.pin((s*.463,0.,.906),.018,.123,'Iron',8)
   b.stud((s*.463,-.063,.906),.014,'Gold')
   for r in SIDES:
    p=oval(({(1,-1):4,(1,1):8,(-1,1):16,(-1,-1):20}[s,r])*TAU/STAKES,1,.012)
    a=plus(p,(0.,0.,.061))
    end=(s*.463,r*.05,.906)
    b.bar(a,end,.0135,'Hemp',8)
    for lo,hi,m in [(-.006,.046,'Sea'),(.047,.092,'Soft'),(.88,.956,'Twine')]:
     b.bar(lerpv(a,end,lo),lerpv(a,end,hi),.018,m,8)
   # Guide carriage on the high shoulder.
   b.box((s*.5,GY,.364),(.061,.094,.111),'Old',.011)
   b.box((s*.561,GY,.391),(.139,.068,.044),'Sea',.008)
   b.tube((s*GUIDE,GY,.391),.025,.047,.075,'Brass',12)
   b.tube((s*GUIDE,GY,.392),.044,.053,.038,'Rim',12,off=.067)
   b.stud((s*.504,GY-.044,.369),.016,'Gold')
  b.box((0.,0.,.947),(.111,.098,.082),'Rim',.008)
  b.stud((0.,-.051,.944),.018,'Gold')
  b.ring((0.,0.,1.011),.038,.011,'Brass',14,7,Y)
  b.cyl((0.,0.,LOW_PIN+.018),.022,.049,'Sea',10,b=.003)
  b.cyl((0.,0.,LOW_PIN+.037),.024,.012,'Gold',10)
def carrier(b):
 b.add('Basket',note='Translate vertically from 0 to the selected floor difference.')
 b.add('Passenger',(0.,0.,FLOOR),'Basket','Paws on the basket floor. Front points out to the yard.')
 b.add('LoadEnd',(0.,0.,LOW_PIN),'Basket','Termination of LoadLine.')
 willow(b);sling(b)
