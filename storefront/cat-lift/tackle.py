"""Tangent rope paths and a paired set of grooved bronze sheaves."""
from rig import *
def wheel(b,name,x):
 # Bronze cheek plates leave the running line in a centre groove. The cross pin stays fixed.
 with b.part(name,(x,0.,PC),note='Rotate around the axle, clockwise from the front. Effective radius 182 mm.'):
  with b.at(tilt=pi/2):
   sec=[(-.047,.190),(-.041,.1973),(-.028,.1973),(-.018,.1654),
        (-.014,.1642),(.014,.1642),(.018,.1654),(.028,.1973),(.041,.1973),(.047,.190),
        (.047,.147),(.039,.140),(-.039,.140),(-.047,.147)]
   b.turned(sec,['Brass','Gold','Matte','Oxide','Oxide','Oxide','Matte','Gold','Fillet','Brass','Gold','Matte','Gold','Brass'],32,seal=False)
   b.turned([(-.066,.052),(-.047,.059),(.036,.054),(.056,.059),(.068,.046),(.068,.025),(-.066,.025)],
     ['Oxide','Matte','Brass','Fillet','Brass','Oxide','Gold'],16,seal=False)
   for j in range(6):
    with b.at(rot=TAU*j/6):
     b.box((0.,.097,0.),(.033,.124,.034),'Matte'if j!=2 else'Patina',.005,True)
     if not j%2:b.cyl((0.,.106,.017),.007,.007,'Fillet',7)
   # A dark index on the flange makes rotation legible even at a distance.
   b.box((.004,.165,.047),(.024,.032,.005),'Rim',.002,True)
def running(b):
 with b.part('Bearings',note='Fixed forged plates, pivots and grease caps.'):
  for x in [LX,RX]:
   b.box((x,.108,PC),(.221,.061,.188),'Iron',.018)
   b.pin((x,.087,PC),.092,.032,'Matte',16)
   b.pin((x,.115,PC),.0237,.427,'Iron',14)
   b.pin((x,-.079,PC),.045,.017,'Rim',12)
   b.pin((x,-.098,PC),.033,.035,'Gold',6,bevel=.004)
   b.pin((x,.413,PC),.047,.042,'Oxide',10)
   b.pin((x,.435,PC),.031,.022,'Brass',7)
   for s in SIDES:b.stud((x+s*.088,.077,PC-.061),.013,'Gold')
 wheel(b,'PulleyLoad',LX);wheel(b,'PulleyReturn',RX)
 with b.part('CrownRope',note='One continuous line over both tangent arcs.'):
  # The two joints are scarfed into the vertical lengths below the tangency.
  pts=[(0.,0.,PC-.019)]
  pts+=[(LX+PR*cos(u),0.,PC+PR*sin(u))for u in graded(pi,pi/2,14)]
  pts+=[(RX+PR*cos(u),0.,PC+PR*sin(u))for u in graded(pi/2,0.,14)]
  pts.append((WX,0.,PC-.019))
  b.rope(pts,.0172,'Twine',8,guide=Y)
 for name,x in [('LoadLine',0.),('BalanceLine',WX)]:
  with b.part(name,(x,0.,PC),note='Local unit line points downward. Set vertical scale to the chord length in metres.'):
   b.cyl((0.,0.,-.5),ROPE,1.,'Twine',10,smooth=True)
def ballast(b):
 with b.part('Counterweight',(WX,0.,HIGH_PIN),note='Its origin is the return rope end. Move opposite the basket, one to one.'):
  b.ring((0.,0.,-.037),.039,.0115,'Brass',16,6,Y)
  b.cyl((0.,0.,.012),.022,.043,'Hemp',9)
  b.cyl((0.,0.,.028),.0226,.009,'Gold',9)
  b.turned([(-.477,.084),(-.451,.114),(-.422,.117),(-.160,.107),(-.115,.097),(-.098,.063),(-.068,.047)],
           ['Oxide','Blue','Rim','Sea','Teal','Brass'],16)
  for z,r,h in [(-.418,.124,.038),(-.174,.116,.027),(-.101,.078,.018)]:
   b.cyl((0.,0.,z),r,h,'Matte'if h>.03 else 'Brass',16,b=.005)
  for z in [-.288,-.323]:b.cyl((0.,0.,z),.114,.013,'Teal',16)
  b.pin((0.,-.108,-.23),.031,.021,'Brass',11)
  b.pin((0.,-.121,-.23),.017,.009,'Iron',7)
  for z in (-.377,-.198):
   b.box((-.001,.143,z),(.066,.104,.037),'Iron',.005,True)
   b.tube((-.001,.222,z),.026,.043,.063,'Patina',10)
 b.add('BalanceEnd',Z,'Counterweight','Attachment point for BalanceLine.')
def brake(b):
 with b.part('Brake',PIVOT,note='Short down stroke opens the sprung brake below the return rim.'):
  left=-ARM
  b.rod((left,0.,0.),(.006,0.,.0),.059,.038,'Sea',bevel=.008)
  b.pin((0.,0.,0.),.054,.068,'Matte',12,bevel=.006)
  b.pin((0.,-.033,.0),.036,.022,'Rim',10)
  b.pin((0.,-.049,.0),.024,.018,'Gold',6)
  b.pin((left,0.,.0),.033,.045,'Gold',10,bevel=.005)
  tip=PULL_Y-PIVOT[1]
  b.rod((left,.0,0.),(left,tip+.026,0.),.037,.043,'Sea',bevel=.006)
  b.rod((left+.166,.0,0.),(left,tip+.076,0.),.029,.026,'Patina',bevel=.003)
  b.pin((left,tip+.029,0.),.026,.021,'Matte',10)
  b.pin((left,tip,0.),.012,.055,'Iron',10)
  b.pin((left,tip-.026,0.),.021,.015,'Gold',10)
  # The shoe rolls clear of the lower flange as the long lever tips.
  dx=RX-PIVOT[0]
  b.box((dx,.094,.020),(.052,.228,.052),'Iron',.006)
  b.box((dx,.19,.061),(.067,.086,.065),'Oxide',.007)
  b.box((dx,.19,.088),(.126,.134,.026),'Matte',.006,True)
  with b.at((dx,.247,0.),tilt=pi*.5):
   b.poly([(-.045,.097),(.045,.097),(.045,.110),(.024,.1123),(0.,.1137),(-.024,.1123),(-.045,.110)],0.,.112,'Leather')
  b.stud((dx,-.019,.016),.015,'Gold')
def knot(b):
 with b.part('PullKnot',(PIVOT[0]-ARM,PULL_Y,KNOT),note='Red sailor knot and its catch loop. Pull no more than 68 mm.'):
  # A real trefoil with alternating over and under passes.
  path=[]
  for i in range(72):
   a=i*TAU/72
   path.append((.032*(2+cos(3*a))*sin(2*a),.032*sin(3*a),.032*(2+cos(3*a))*cos(2*a)))
  b.rope(path,.0217,'Red',8,True,guide=Y)
  # Folded purchase. The lowest part of the bight is accessible to a ground paw.
  path=[(-.032,-.006,-.037),(-.072,-.018,-.074),(-.093,-.032,-.104),(-.091,-.043,-.135),
        (-.065,-.052,-.165),(-.026,-.059,-.182),(.019,-.060,-.182),(.066,-.057,-.164),
        (.097,-.048,-.136),(.101,-.031,-.098),(.071,-.019,-.059),(.038,-.008,-.032)]
  b.rope(path,.0188,'Vermilion',8,guide=Y)
  for i,z in enumerate([.078,.093,.109]):
   b.cyl((0.,0.,z),.031-i*.003,.017,'Milk'if i!=1 else 'Gold',10,b=.002)
  b.cyl((0.,0.,.091),.024,.073,'RedShade',10)
  # Unequal bitter ends make the grip readable in the shop colours.
  for s in SIDES:
   end=(s*.097,.023,-.112 if s<0 else -.094)
   p=(s*.046,.003,-.027)
   b.rope([p,(s*.077,.019,-.056),end],.015,'Brick',7,guide=Y)
   b.bar(lerpv(p,end,.80),end,.018,'Soft',7)
 with b.part('TripCord',(0.,0.,.102),'PullKnot','A straight moving cord from the brake pin.'):
  h=PIVOT[2]-KNOT-.102
  b.bar(Z,(0.,0.,h-.022),.0113,'Hemp',8)
  b.ring((0.,0.,h-.00407),.021,.0058,'Matte',16,6,Y)
  b.cyl((0.,0.,h-.041),.015,.037,'Twine',9)
 b.add('PawTarget',(.005,-.06,-.182),'PullKnot','Lower bight contact centre. Use a short input radius.')
def mechanics(b):
 running(b);ballast(b);brake(b);knot(b)
