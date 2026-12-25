"""Working boats. The moving keel, a crosshead and a clamshell use separate moving parts."""
from canalside import *
def cycle_frame(b,p):
 with b.local(p,s=.917):
  A=(-.512,0,.329);B=(.505,0,.329);C=(-.041,0,.304);D=(.341,0,.773);E=(-.143,0,.778)
  for x,y,z in (A,B):
   b.loop((x,y,z),.303,.029,'Gasket',Y,n=40)
   b.loop((x,y,z),.275,.019,'Brass',Y,n=36)
   b.disc((x,y,z),.043,.174,'Nickel',Y)
   for u,v in circ(b.lod(14,7,5)):
    b.rod2((x+.036*u,.026,z+.036*v),(x+.274*u,.001,z+.274*v),.008,'Steel')
  for a,c in [(D,E),(E,C),(C,D)]:b.rod2(a,c,.032,'EngineRed')
  for k in SIDES:
   for v in (C,E):b.rod2((A[0],.063*k,.329),(v[0],k*.027,v[2]),.018,'EngineRed')
   b.bend([(.505,k*.061,.33),(.391,k*.059,.544),(.342,k*.017,.791)],.021,'EngineRed')
  b.sleeve((-.041,-.069,.304),.082,.102,.023,'LeadBlack',Y)
  b.disc((-.041,-.069,.304),.023,.189,'Brass',Y)
  for k in SIDES:
   b.rod2((-.04,-.068,.304+.099*k),(-.512,-.067,.329+.038*k),.012,'LeadBlack')
   b.rod2((-.04,-.068,.304),(-.04,-.068,.304+.139*k),.018,'Steel')
   b.block((-.041,-.069,.304+.137*k),(.086,.113,.034),'LeadBlack',.009)
  b.rod2(E,(-.178,0,.928),.023,'Brass')
  b.oval((-.178,0,.917),(.144,.089,.039),'Hazel')
  b.rod2(D,(.296,0,.959),.021,'Steel')
  b.bend([(.165,-.244,1.01),(.266,-.183,.99),(.303,-.098,.96),(.298,.095,.96),(.263,.184,.99),(.162,.246,1.01)],.021,'Brass')
  for a in SIDES:b.rod2((.211,a*.215,1.001),(.124,a*.266,1.018),.029,'Cill')
def ferry(b):
 # Mooring ropes are fixed to the landing pilings. The catwalk runs across the grain.
 z=.509;travel=1.776
 with b.stationary('Landings'):
  for k in SIDES:
   y=1.687*k
   b.chamfer((0,1.705*k,.811),(2.53,.188,.103),'Jetty',.027,.009)
   for a in SIDES:
    x=1.119*a
    b.lathe((x,y,0),[(.007,.09),(.796,.087),(.821,.091),(1.181,.096),(1.201,.082)],['Jetty','OldMetal','LeadBlack','Brass'])
    b.disc((x,y,.951),.102,.056,'Gold',UP)
   # A small lamp on each landing marks the endpoints.
   signal(b,(k*1.119,y,1.19),'SageGreen'if k>0 else 'Bunting',.701)
  for k in SIDES:b.rod2((k*1.119,-1.689,.952),(k*1.119,1.689,.952),.018,'Hemp')
 with b.link('ChainFerry',Z,move=lambda t:(0,(arc(t)-.5)*travel,0)):
  b.chamfer((0,0,.188),(2.461,1.281,.376),'EngineBlue',.248,.046)
  b.chamfer((0,0,.341),(2.514,1.312,.094),'QuayGold',.271,.014)
  b.chamfer((0,0,.421),(2.481,1.288,.133),'EngineRed',.173,.016)
  b.chamfer((0,0,.578),(2.363,1.233,.267),'RiverMilk',.185,.017)
  b.chamfer((0,0,.741),(2.496,1.305,.152),'EngineBlue',.179,.016)
  for k in SIDES:
   with b.local((0,k*.625,.612),yaw=0 if k<0 else 180):
    for x in [-.856,-.508,.593,.899]:portlight(b,(x,0,0),.096,'DeepCanal')
    rope_ring(b,(-.039,-.035,.002),.146)
  with b.local((0,0,.344)):
   for i in range(9):b.block((0,(i-4)*.135,.491),(2.34,.129,.048),'Teak'if i%3 else'Teak2',.011)
   cycle_frame(b,(.034,-.036,.513))
   for k in SIDES:
    x=1.119*k
    b.block((x-k*.084,0,.645),(.049,.184,.288),'Nautical',.008)
    for a in SIDES:
     b.sleeve((x,.298*a,.608),.039,.119,.184,'LeadBlack',Y)
     b.sleeve((x,.379*a,.608),.038,.128,.061,'Gold',Y,bead=.01)
     b.disc((x,.494*a,.747),.029,.497,'Nautical',UP)
     b.block((k*.512,a*.105,.564),(.275,.052,.105),'Brass',.008)
    b.rod2((x,-.538,.984),(x,.529,.984),.035,'RiverMilk')
   # The line rolls around the two capstans with the same travel.
   for k in SIDES:
    x=1.119*k
    with b.link('RunningWheel'+mark(k),(x,0,.764),lambda t:-travel*arc(t)/.15/DEG,X):
     b.disc((x,0,.764),.144,.089,'Brass',X,bev=.014)
     b.block((x+k*.039,0,.764),(.029,.069,.244),'RailRed',.012)
     b.disc((x,0,.764),.047,.171,'Nautical',X)
def tug(b):
 b.steps=288  # crank phase and both pins converge even on a large close-up
 depth=runabout(b,5.094,2.004,'EngineBlue','Bunting',.593,.757,bow=.388)
 top=passenger_cabin(b,1.795,1.379,-.895,.068,depth,1.326,'BoatCream','RailRed')
 b.lathe((.593,.135,depth-.029),[(0,.331),(.277,.328),(.331,.306),(.393,.207),(1.432,.193),(1.504,.221),(1.627,.223),(1.665,.247),(1.719,.247),(1.725,.189)],['CopperHull','Brass','ChimneyIron','LeadBlack','QuayGold','Bunting','Brass','LeadBlack','LeadBlack'])
 b.disc((.593,.135,depth+1.693),.151,.029,'Gasket',UP)
 b.chamfer((.719,-.639,.772),(2.443,.643,.394),'DutchGreen',.12,.018)
 b.plate((-.069,-.909,.947),(1.078,.093,.623),'LeadBlack',.14)
 # A planar crank drives an actual slider, with a rod of constant length.
 v=(-.188,-1.032,1.009);r=.216;d=1.174
 def angle(t):return t*TAU*2
 def offset(t):return (r*cos(angle(t)),0,-r*sin(angle(t)))
 def stroke(t):return r*cos(angle(t))+sqrt(d*d-(r*sin(angle(t)))**2)
 with b.link('Flywheel',v,lambda t:720*t,Y):
  b.sleeve(v,.27,.35,.103,'Bunting',Y,bead=.01)
  b.disc(v,.098,.242,'Brass',Y,bev=.011)
  for a,c in circ(8):
   b.rod2(plus(v,(a*.066,0,c*.066)),plus(v,(a*.293,0,c*.293)),.029,'EngineRed')
  b.disc(plus(v,(r,-.096,0)),.049,.239,'Gold',Y)
 with b.link('Rod',v,lambda t:-math.asin(r*sin(angle(t))/d)/DEG,Y,move=offset):
  b.plate(plus(v,(d*.5,-.184,0)),(d+.137,.086,.106),'Steel',.046,.012)
  for u in [0,d]:b.disc(plus(v,(u,-.184,0)),.069,.136,'Brass',Y,bev=.009)
 with b.link('Crosshead',v,move=lambda t:(stroke(t),0,0)):
  b.block(plus(v,(0,-.062,0)),(.101,.149,.115),'Biscuit',.016)
  b.disc(plus(v,(.356,-.013,0)),.041,.701,'Steel',X)
 b.sleeve((1.647,-1.045,1.009),.048,.142,.642,'CopperHull',X,bead=.015)
 b.disc((1.949,-1.045,1.009),.111,.063,'Brass',X)
 b.block((1.036,-1.069,.918),(.691,.147,.072),'OldMetal',.009)
 b.block((.822,-.928,.901),(.136,.243,.082),'DutchGreen',.013)
 for x in [1.377,1.916]:
  b.sleeve((x,-1.045,1.009),.102,.161,.061,'Brass',X)
  b.block((x,-.854,.871),(.094,.359,.117),'ChimneyIron',.016)
 vent(b,-1.237,.366,top,.457)
 tire(b,(-1.512,-1.002,.389))
 with b.local((0,1.016,.425),yaw=180):tire(b,Z,.161)
 railing(b,-1.981,.172,.888,.592,.426)
 for k in SIDES:bollard(b,1.956,k*.379,.586,.706)
 pennant(b,(1.683,.243,depth),1.048,'LemonPaint')
def assemble(b,j):globals()[('ferry','tug','silt','sternwheel','bus')[j]](b)


def silt(b):
 depth=runabout(b,4.824,1.692,'QuayGold','LeadBlack',.571,bow=.554,stern=.737)
 top=passenger_cabin(b,1.462,1.241,-1.017,0,depth,1.137,'BoatCream','EngineBlue')
 vent(b,-1.345,.195,top,.738)
 for k in SIDES:
  bollard(b,1.974,k*.312,depth,.655)
  tire(b,(-1.416,-.858 if k<0 else .858,.391),.139)if k<0 else bollard(b,-2.074,.376,depth,.742)
 x=.952;end=-1.258;ceiling=2.921
 b.chamfer((.79,0,depth+.116),(1.649,1.257,.234),'ChimneyIron',.183,.023)
 b.disc((x,0,depth+.248),.53,.191,'Brass',UP,bev=.024)
 for k in SIDES:
  a=x+k*.292
  b.rod((a,-.157,depth+.319),(a,end,ceiling),.102,.139,'QuayGold',ref=X,bevel=.017)
  b.rod((a,.341,depth+.319),(a,.281,ceiling-.326),.122,.121,'WornRed',ref=X,bevel=.013)
  b.rod2((a,.279,ceiling-.364),(a,end,ceiling),.035,'LeadBlack')
  b.rod2((a,.281,ceiling-.306),(a,-.728,ceiling-1.028),.053,'Brass')
  b.disc((a,end,ceiling),.091,.171,'OldMetal',X)
  b.disc((a,end,ceiling),.044,.213,'Gold',X)
 b.chamfer((x,.484,1.093),(.759,.49,.386),'Nautical',.046,.024)
 b.rod2((x-.324,end,ceiling),(x+.324,end,ceiling),.041,'LeadBlack')
 b.rod2((x-.316,.274,ceiling-.316),(x+.316,.274,ceiling-.316),.039,'RailRed')
 # The bail hangs on two flexible tails from a common twin-groove drum.
 def lower(t):return 1.566*pulse(t,.058,.38,.539,.861)
 def openjaw(t):return pulse(t,.028,.247,.386,.522)+pulse(t,.873,.936,.944,.989)*.226
 with b.link('Winch',(x,end,ceiling),lambda t:lower(t)/.132/DEG,X):
  b.disc((x,end,ceiling),.139,.409,'Brass',X)
  for k in SIDES:
   b.disc((x+k*.199,end,ceiling),.173,.043,'RailRed',X)
   b.block((x+k*.221,end,ceiling),(.021,.093,.256),'BoatCream',.007)
 a=end-.135;drop=.518
 for k in SIDES:
  with b.link('Tail'+mark(k),(x+k*.146,a,ceiling),size=lambda t:(1,1,1+lower(t)/drop)):
   b.rod2((x+k*.146,a,ceiling),(x+k*.146,a,ceiling-drop),.017,'Hemp')
 with b.link('Bucket',(x,a,ceiling-drop),move=lambda t:(0,0,-lower(t))):
  with b.local((x,a,ceiling-drop)):
   b.chamfer(Z,(.549,.224,.164),'EngineRed',.031,.014)
   b.disc((0,0,-.124),.096,.496,'Brass',Y,bev=.01)
   for k in SIDES:
    b.block((k*.074,0,-.052),(.121,.369,.161),'OldMetal',.024)
    with b.link('Jaw'+mark(k),(k*.095,0,-.119),lambda t,k=k:-k*48*openjaw(t),Y):
     with b.local((k*.095,0,-.119),yaw=0 if k>0 else 180):
      for side in SIDES:b.rod2((0,side*.177,0),(.286,side*.177,-.322),.047,'LeadBlack')
      # Nested, curved shovel plates. One uninterrupted sweeping rim, with three tip teeth.
      with b.local((-.037,0,-.253),tip=90):
       outer=[(.393*cos(t),.336*sin(t))for t in graded(-pi*.5,.027,b.lod(22,9,6))]
       inner=[(.358*cos(t),.284*sin(t))for t in graded(-pi*.5,.027,b.lod(22,9,6))]
       loops=[[(v,w,-.214),(v,w,.214),(u,c,.214),(u,c,-.214)]for (v,w),(u,c)in zip(outer,inner)]
       with b.direct():b.loft([w[::-1]for w in loops],'OldMetal',True)
       for side in SIDES:
        b.fan([(.009,.007)]+[(v*.94+.012,w*.964)for v,w in outer],side*.187-.024,.048,'QuayGold')
        b.disc((.273,-.083,.215*side),.038,.047,'Brass',UP)
       for j in [-1,0,1]:b.block((.014,-.314,j*.155),(.124,.09,.061),'Jetty',.009)
def sternwheel(b):
 with b.local((.561,0,0)):
  d=runabout(b,3.934,1.866,'RiverMilk','EngineRed',.614,.83,bow=.367,stern=.814)
  top=passenger_cabin(b,2.151,1.421,-.222,0,d,1.139,'BoatCream','Marsh')
  for k in SIDES:
   vent(b,-.822,k*.39,top,.716,'EngineRed')
   bollard(b,1.385,k*.337,d,.749)
   railing(b,-1.278,.946,k*.83,.603,.345,'RailRed')
  pennant(b,(.023,0,top),.544,'EngineBlue')
 a=-2.105;h=.609
 for k in SIDES:
  y=k*.753
  b.block((-1.636,y,.524),(1.196,.134,.137),'DutchGreen',.018)
  b.rod2((-1.119,y,.934),(a,y,h),.052,'Jetty')
  b.block((-1.118,y,.722),(.113,.133,.506),'DutchGreen',.018)
  b.disc((a,y,h),.146,.182,'LeadBlack',Y,bev=.013)
  b.disc((a,y+k*.093,h),.103,.067,'Brass',Y)
 with b.link('Paddles',(a,0,h),lambda t:-720*t,Y):
  b.disc((a,0,h),.073,1.864,'Steel',Y)
  for s in SIDES:
   y=.413*s
   b.sleeve((a,y,h),.399,.456,.098,'Bunting',Y,bead=.015)
   b.disc((a,y,h),.118,.153,'Brass',Y)
  for i in range(10):
   with b.local((a,0,h),roll=36*i):
    for k in SIDES:
     b.block((.312,.413*k,0),(.448,.068,.059),'RailRed',.009)
     b.rivet((.426,.464*k,0),.024,'Brass',Y)
    b.block((.548,0,0),(.065,1.173,.168),'EngineRed'if i%2 else'Bunting',.013)
    b.block((.583,0,-.061),(.017,1.177,.044),'BoatCream',.003)
def bus(b):
 depth=runabout(b,5.437,2.167,'Marsh','QuayGold',.534,.818,bow=.555,stern=.838)
 with b.local((-.13,0,depth)):
  h=1.488
  b.chamfer((0,0,.039),(4.003,1.713,.084),'Jetty',.036,.013)
  for k in SIDES:
   with b.local((0,.802*k,0),yaw=0 if k<0 else 180):
    for x in [-1.31,-.0,1.31]:
     if x or k>0:bay(b,(x,0,.067),1.31,h-.067,'RiverMilk','DutchGreen',bottom=.544,head=1.345,posts=1,panes=0)
    if k<0:
     b.block((0,0,h-.096),(1.38,.119,.157),'DutchGreen',.009)
     for z in [.073,1.329]:b.disc((0,-.231,z),.043,2.692,'Brass',X,bev=.007)
   with b.local((1.917*k,0,.051),yaw=90*k):
    bay(b,Z,1.677,1.427,'QuayGold','DutchGreen',bottom=.367,head=1.307,posts=1,panes=1)
   b.block((1.033*k,.39,.297),(1.052,.466,.459),'Cill',.018)
   b.chamfer((1.033*k,.39,.54),(1.062,.491,.133),'WornRed',.051,.034)
   b.plate((1.033*k,.578,.714),(1.061,.129,.583),'RailRed',.058,.019)
   b.disc((k*.429,.571,.735),.028,1.422,'Brass',UP)
  for k in SIDES:
   with b.link('Door'+mark(k),(k*.327,-1.026,.689),move=lambda t,k=k:(.634*k*arc(t),0,0)):
    with b.local((.326*k,-1.028,.086)):
     b.block((0,0,.217),(.641,.064,.438),'Marsh',.009)
     b.block((0,.011,.819),(.616,.028,.831),'Glazing',.008)
     for i in SIDES:b.block((.293*i,0,.626),(.056,.081,1.258),'EngineBlue',.009)
     for u in [.411,1.219]:b.block((0,-.012,u),(.637,.077,.061),'DutchGreen',.008)
     b.disc((-.237*k,-.046,.527),.016,.325,'Brass',UP)
  with b.stationary('Lid'):
   b.chamfer((0,0,h-.031),(4.016,2.071,.139),'RiverMilk',.123,.022)
   b.chamfer((0,0,h+.072),(4.071,2.096,.121),'Marsh',.153,.027)
   b.chamfer((-.451,0,h+.134),(1.696,.726,.101),'BoatCream',.198,.017)
  for k in SIDES:signal(b,(1.65*k,.296,h+.132),'EngineRed'if k<0 else 'SageGreen',.698)
  b.chamfer((0,-1.047,.012),(1.389,.303,.078),'QuayGold',.051,.012)
  rope_ring(b,(-1.603,-.867,.332),.197)
 for k in SIDES:bollard(b,2.201,k*.288,depth,.723)

