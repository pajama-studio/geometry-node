"""Canal Town crossings. The free-standing spans use the towpath plane as local zero."""
from waterways import *
def water(t):return STEP*pulse(t,.146,.408,.699,.899)
def gate(t,k):
 if k<0:return 1-pulse(t,.008,.135,.914,.996)
 return pulse(t,.429,.529,.578,.679)
def gantry(b,k):
 x=2.217*k;z=TOW+(STEP if k>0 else 0)
 name=mark(k);ceiling=4.086
 shift=1.938
 # Upper drums move the leaf on two independent vertical cables, anchored just below the overhead roller.
 for a in SIDES:
  y=2.008*a
  b.chamfer((x,y,z+.176),(.49,.453,.364),'LeadBlack',.069,.013)
  b.chamfer((x,y,z+.357),(.424,.411,.088),'Brass',.051,.011)
  b.chamfer((x,y,.5*(ceiling+z)),(.312,.312,ceiling-z+.025),'DutchGreen',.054,.013)
  for r in SIDES:
   b.block((x+.143*r,1.756*a,(.24+ceiling-.181)*.5),(.079,.222,ceiling-.421),'LeadBlack',.009)
  for d in [.078,.599,1.302]:
   b.block((x,y,z+d),(.341,.339,.085),'Marsh',.012)
  for d in SIDES:b.rivet((x+.162*d,y,z+1.302),.023,'Gold',X)
  b.disc((x,y,ceiling-.243),.173,.413,'LeadBlack',Y,bev=.022)
  b.disc((x,2.227*a,ceiling-.243),.102,.106,'Brass',Y,bev=.012)
  b.block((x,y,ceiling),(.491,.406,.161),'DutchGreen',.018)
  signal(b,(x,y,ceiling+.076),'Bunting'if k<0 else 'SageGreen',.746)
 b.block((x,0,ceiling),(.427,3.935,.127),'DutchGreen',.015)
 b.block((x,0,ceiling+.076),(.448,3.87,.053),'LeadBlack',.009)
 for r in SIDES:b.block((x+.194*r,0,ceiling-.021),(.071,4.151,.031),'Gold',.007)
 with b.link('Drum'+name,(x,0,ceiling-.243),lambda t:gate(t,k)*shift/.15/DEG,Y):
  b.disc((x,0,ceiling-.243),.052,4.296,'OldMetal',Y)
  for a in SIDES:
   b.disc((x,1.379*a,ceiling-.243),.155,.249,'Brass',Y,bev=.015)
   for j in SIDES:b.disc((x,1.379*a+j*.123,ceiling-.243),.182,.044,'LeadBlack',Y,bev=.011)
   for i in range(8 if b.detail else 3):b.disc((x,1.379*a+(i-3.5)*.021,ceiling-.243),.159,.018,'Manila',Y,bev=.005)
   b.disc((x,2.305*a,ceiling-.243),.133,.083,'Bunting',Y,bev=.014)
   b.block((x,2.345*a,ceiling-.243),(.186,.028,.042),'RiverMilk',.01)
 for a in SIDES:
  center=(x-.143,1.379*a,ceiling-.264);l=center[2]-1.426
  with b.link('Haul'+name+mark(a),center,size=lambda t,l=l:(1,1,1-gate(t,k)*shift/l)):
   b.rod2(center,zoff(center,-l),.021,'Manila')
 with b.link('Leaf'+name,(x,0,0),move=lambda t:(0,0,shift*gate(t,k))):
  b.block((x,0,.897),(.142,3.473,1.135),'DutchGreen',.016)
  for j in range(4):
   b.block((x,0,.483+j*.246),(.154,3.412,.231),'Teak'if j%2 else 'Teak2',.009)
  for z0 in [.434,.901,1.407]:
   b.block((x,0,z0),(.183,3.494,.078),'LeadBlack'if z0<1 else 'RailRed',.009)
  for j in [-1.585,-.541,.541,1.585]:
   for q in SIDES:
    b.block((x+q*.093,j,.90),(.037,.089,1.069),'LeadBlack',.008)
    for z0 in [.434,.903,1.411]:b.rivet((x+q*.113,j,z0),.023,'Brass',X)
  for a in SIDES:
   b.block((x-.091,a*1.379,1.427),(.202,.083,.073),'Brass',.012)
   b.disc((x-.143,1.379*a,1.447),.042,.104,'OldMetal',UP)
def lock(b):
 with b.stationary('LockStone'):
  pier(b,1,True)
  flatpart(b,-3,-2.217,-1.811,1.811,.152,WATER,'Shallows',.001)
  flatpart(b,2.217,3,-1.811,1.811,.152,WATER+STEP,'Shallows',.001)
  for k in SIDES:
   for a in SIDES:
    bollard(b,k*1.356,a*2.316,TOW+(STEP if k>0 else 0))
   b.rod2((-.694,3.576*k,TOW+.756),(.699,3.576*k,TOW+1.308),.032,'DutchGreen')
   for i in range(3):
    p=(-.547+.364*i,3.576*k,TOW+.106+.14*i)
    b.disc(zoff(p,.374),.034,.812,'LeadBlack',UP)
    b.disc(zoff(p,.061),.056,.264,'Brass',UP)
    b.peb(zoff(p,.771),.059,'Gold')
 with b.link('Chamber',(0,0,.16),size=lambda t:(1,1,1+water(t)/(WATER-.16))):
  flatpart(b,-2.217,2.217,-1.813,1.813,.156,WATER,'Shallows',.0007)
 with b.link('Pilot',(0,0,WATER-.223),move=lambda t:(0,0,water(t))):
  with b.local((-.064,0,WATER-.223)):
   for k in SIDES:
    ripples(b,-.423,k*.632,.223,.514,0 if k==1 else 180)
    ripples(b,.902,k*.509,.223,.477,-14 if k==1 else 194)
   height=runabout(b,3.377,1.398,'RailRed','RiverMilk',.522,.785,bow=.331,stern=.582)
   b.chamfer((-.226,0,height+.029),(1.626,.969,.08),'LeadBlack',.123,.009)
   top=passenger_cabin(b,1.571,.86,-.206,0,height+.061,.759,'BoatCream','DutchGreen')
   vent(b,-.702,0,top,.332)
   tire(b,(-.673,-.744,height-.156),.134)
   pennant(b,(.881,0,height),.705)
   for k in SIDES:bollard(b,.661,-.411*k,height,.58)
 for k in SIDES:
  gantry(b,k)
  for j in range(3):
   with b.local((k*(2.398+.08*j),.718*(-1)**j,WATER+(STEP if k>0 else 0)),yaw=90 if k<0 else -90):
    ripples(b,0,0,0,.344+j*.096,0,1)
  street_light(b,1.142*k,3.942,TOW+(STEP if k>0 else 0),1.483)
  bollard(b,k*2.584,-3.982,TOW+(STEP if k>0 else 0),.712)
 with b.stationary('LevelStaff'):
  b.block((.731,1.75,1.002),(.161,.146,1.266),'Overcoat',.013)
  for i in range(11):
   b.block((.73,1.677,.526+i*.09),(.122 if i%2==0 else .068,.021,.025),'AshWhite'if i!=7 else 'WornRed',.003)
def assemble(b,j):globals()[('lock','balance','swing','sky','slide')[j]](b)

def boards(b,y0,y1,z=0,w=1.37,m='DutchGreen',th=.076,spacing=.243):
 count=max(2,round((y1-y0)/spacing));d=(y1-y0)/count
 for i in range(count):
  yc=y0+(i+.5)*d
  b.block((0,yc,z+.029),(w,d-.006,.063),['Teak','Teak2','Biscuit','Teak','Teak2','Teak'][i%6],.007)
  if b.detail and i%2==0:
   for k in SIDES:b.rivet(((w/2-.099)*k,yc,z+.063),.012,'OldMetal',UP)
 for k in SIDES:
  b.block(((w/2-.091)*k,(y0+y1)/2,z-th*.42),((.094 if m=='ShadedGrey'else .157),y1-y0-.016,th),m,.009)
def posts(b,y0,y1,x,z,h,m='RiverMilk',hand='RailRed',lattice=False):
 n=max(2,round((y1-y0)/.766));d=(y1-y0)/n
 for k in SIDES:
  a=k*x
  for i in range(n+1):
   y=y0+d*i
   b.block((a,y,z+h*.477),(.072,.076,h*1.099),m,.009)
   b.disc((a,y,z+h),.053,.129,'Brass',UP,bev=.008)
   if i<n and lattice:
    for s in SIDES:b.rod2((a+s*.021,y,z+.081),(a+s*.021,y+d,z+h-.087),.026,m)if s>0 else b.rod2((a+s*.021,y,z+h-.087),(a+s*.021,y+d,z+.081),.026,m)
   elif i<n and not lattice:
    for j in range(3):b.rod2((a,y+d*.25*(j+1),z+.063),(a,y+d*.25*(j+1),z+h-.045),.014,'Brass')
  b.rod2((a,y0-.037,z+h),(a,y1+.037,z+h),.049,hand)
  for v in [.082,h-.083]:b.rod2((a,y0,z+v),(a,y1,z+v),.026,m)
def approach(b,y,z,n,w,m='BlueStone'):
 for i in range(n):
  a=z*(n-i)/n
  b.block((0,y-.154-.303*i,a*.5-.001),(w,.298,a+.002),m if not i%2 else 'StoneFace',.014)
  b.block((0,y-.281-.303*i,a-.017),(w+.009,.05,.051),'Coping',.007)
def balance(b):
 # Dutch lift bridge. Equal radius rods are children of the lower arm with the inverse rotation.
 for k in SIDES:
  key=mark(k);h=.121;top=2.155
  with b.local((0,k*1.863,0),yaw=180 if k>0 else 0):
   with b.stationary('Tower'+key):
    approach(b,-.129,h+.049,2,1.506)
    for a in SIDES:
     x=.994*a
     b.chamfer((x,-.097,.151),(.329,.376,.311),'LeadBlack',.048,.014)
     b.block((x,-.042,1.163),(.183,.199,2.089),'DutchGreen',.018)
     b.rod2((x,-.643,.107),(x,-.067,1.462),.069,'DutchGreen')
     b.block((x,-.64,.067),(.201,.208,.145),'Brass',.017)
     for u in [1.662,2.041,.497]:
      b.block((x,-.046,u),(.229,.238,.079),'RiverMilk',.013)
     for u in [h,top]:
      b.disc((x,0,u),.116,.881,'LeadBlack',X,bev=.013)
      b.disc((x+.442*a,0,u),.081,.041,'Brass',X,bev=.008)
     b.disc((a*.784,0,h),.086,.228,'Brass',X)
    b.block((0,-.065,1.788),(2.261,.19,.169),'DutchGreen',.016)
    for a in SIDES:
     b.rod2((a*.662,-.021,1.802),(a*.999,-.024,1.377),.06,'DutchGreen')
     signal(b,(a*.707,-.061,1.847),'SageGreen',.75)
   with b.link('Overhead'+key,(0,0,top),lambda t:63*arc(t),X):
    for a in SIDES:
     x=a*1.355
     b.block((x,.155,top),(.156,2.661,.183),'Bunting',.019)
     b.block((x,-.941,top-.076),(.374,.502,.36),'LeadBlack',.036)
     b.block((x,-.942,top-.081),(.39,.175,.379),'Brass',.025)
     b.disc((x,1.34,top),.075,.225,'Gold',X)
     b.disc((x,0,top),.127,.168,'RailRed',X,bev=.013)
    b.block((0,1.078,top+.032),(2.699,.164,.16),'RiverMilk',.016)
   with b.link('Leaf'+key,(0,0,h),lambda t:63*arc(t),X):
    boards(b,.004,1.852,h,1.536)
    posts(b,.134,1.739,.704,h,.629)
    for a in SIDES:
     x=a*1.355
     b.disc((a*.646,0,h),.095,.157,'DutchGreen',X)
     b.rod2((.602*a,1.34,h),(x,1.34,h),.048,'LeadBlack')
     b.disc((x,1.34,h),.079,.142,'Brass',X)
     with b.link('Tie'+key+mark(a),(x,1.34,h),lambda t:-63*arc(t),X):
      b.rod2((x,1.34,h+.004),(x,1.34,top-.008),.029,'Brass')
      b.disc((x,1.34,h+.318),.046,.227,'RailRed',UP)
def swing(b):
 z=.225
 with b.stationary('StoneIsland'):
  b.lathe(Z,[(-.882,.432),(-.576,.416),(-.458,.46),(-.415,.473),(-.388,.399),(-.164,.398),(-.101,.49),(-.081,.49),(.025,.438),(.066,.438),(.075,.351),(.131,.331)],['WetStone','BlueStone','Coping','Limestone','StoneFace','Coping','BlueStone','LeadBlack','Brass','LeadBlack','LeadBlack'])
  for a in SIDES:
   with b.local((0,2.318*a,0),yaw=180 if a>0 else 0):
    approach(b,0,.279,2,1.517)
    for k in SIDES:
     x=k*.907
     b.chamfer((x,-.211,.252),(.242,.227,.508),'Limestone',.053,.016)
     b.chamfer((x,-.209,.493),(.3,.291,.067),'Coping',.047,.012)
     if k>0:street_light(b,x,-.211,.515,1.261)
     else:bollard(b,x,-.211,.51,.805)
 with b.link('Turntable',Z,lambda t:90*arc(t),UP):
  b.disc((0,0,.108),.412,.106,'EngineRed',UP)
  for x,y,z0 in around(12,.381):b.rivet((x,y,.151),.028,'Gold',UP)
  boards(b,-2.166,2.166,z,1.349,'EngineBlue',.119)
  posts(b,-2.081,2.081,.611,z,.711,'EngineBlue','BoatCream',True)
  for a in SIDES:
   x=.604*a
   b.disc((x,0,.535),.104,.972,'EngineRed',UP,bev=.012)
   b.peb((x,0,1.059),.107,'Gold')
   for k in SIDES:b.rod2((x,.712*k,.146),(x,.075*k,-.291),.053,'EngineBlue')
   b.rod2((x,0,-.291),(x,0,.257),.057,'EngineBlue')
   b.rod2((x,0,-.201),(x*.633,0,.114),.044,'EngineBlue')
   with b.local((a*.711,0,.687),yaw=a*90):rope_ring(b,Z,.159)


def sky(b):
 z=.237;top=3.551;up=2.115
 with b.stationary('Lattice'):
  for k in SIDES:
   with b.local((0,k*2.109,0),yaw=180 if k>0 else 0):
    approach(b,.019,z+.047,2,1.45,'Teak')
    for a in SIDES:
     for d in SIDES:
      x=a*1.249;y=d*.328
      b.chamfer((x,y,.169),(.328,.324,.348),'EngineBlue',.061,.017)
      b.block((x,y,1.829),(.181,.185,3.58),'RailRed',.013)
      for h in [.373,1.68,2.979]:b.block((x,y,h),(.207,.211,.093),'RiverMilk',.01)
     for i in range(5):
      u=.262+.616*i
      for f in SIDES:
       x=1.247*a+f*.031
       b.rod2((x,-.338*f,u),(x,.338*f,u+.614),.044,'Bunting')
     b.block((1.261*a,0,top-.251),(.24,.922,.192),'EngineRed',.014)
     b.block((a*1.239,0,top),(.19,.968,.239),'EngineBlue',.019)
     b.disc((a*1.158,0,top),.058,.624,'LeadBlack',X)
     signal(b,(1.236*a,0,top+.653),'EngineRed',.966)
    for d in SIDES:b.block((1.232*d,0,top+.231),(.184,.25,.53),'RailRed',.013)
    b.block((0,0,top+.483),(2.658,.304,.216),'EngineBlue',.02)
    b.block((0,0,top+.602),(2.719,.183,.102),'RiverMilk',.018)
    b.rod2((-.998,0,top),(.998,0,top),.054,'Brass')
 for k in SIDES:
  for a in SIDES:
   name=mark(k)+mark(a);x=.924*a;y=2.109*k;r=.279
   with b.link('Sheave'+name,(x,y,top),lambda t,k=k:-k*up/r/DEG*arc(t),X):
    b.disc((x,y,top),.086,.177,'Gold',X)
    b.sleeve((x,y,top),.222,.268,.119,'LeadBlack',X,bead=.009)
    for u,v,w in around(6,.251):b.rod2((x,y+.08*u/.251,top+.08*v/.251),(x,y+u*.95,top+v*.95),.024,'EngineRed')
    for s in SIDES:b.sleeve((x+.049*s,y,top),.246,.311,.027,'Brass',X)
   b.arc((x,y,top),Y,UP,r,r,.024,'Manila',n=b.lod(21,11,7))
   for d in SIDES:
    c=(x,y+k*d*r,top)
    span=top-(z+.072 if d<0 else 2.839)
    with b.link('Cable'+name+mark(d),c,size=lambda t,d=d,span=span:(1,1,1+d*arc(t)*up/span)):
     b.rod2(c,zoff(c,-span),.021,'Manila')
   with b.link('Balance'+name,(x,y+k*r,2.839),move=lambda t:(0,0,-arc(t)*up)):
    b.disc((x,y+k*r,2.798),.049,.14,'Brass',UP)
    b.chamfer((x,y+k*r,2.606),(.229,.294,.328),'OldMetal',.063,.016)
    b.chamfer((x,y+k*r,2.64),(.247,.303,.061),'Gold',.057,.01)
 with b.link('SkyDeck',(0,0,z),move=lambda t:(0,0,arc(t)*up)):
  boards(b,-2.017,2.017,z,1.625,'EngineBlue',.148)
  posts(b,-1.937,1.937,.746,z,.783,'RiverMilk','Bunting',True)
  for a in SIDES:
   for k in SIDES:
    y=k*1.83
    b.disc((.924*a,y,z+.055),.061,.134,'Brass',UP)
    b.block((.832*a,y,z-.012),(.458,.157,.136),'RailRed',.012)
def slide(b):
 for k in SIDES:
  key=mark(k)
  with b.local((0,1.858*k,0),yaw=180 if k>0 else 0):
   with b.stationary('Shelter'+key):
    for side in SIDES:
     x=.973*side
     b.chamfer((x,-.658,.194),(.24,1.617,.39),'DutchGreen',.042,.017)
     b.block((x,-.699,.413),(.254,1.649,.064),'QuayGold',.013)
     for y in [-1.251,.036]:
      b.disc((x,y,.575),.057,.384,'Brass',UP)
      b.peb((x,y,.756),.091,'Gold')
     b.rod2((x,-1.247,.626),(x,.029,.626),.029,'Brass')
    b.chamfer((0,-.946,.395),(1.945,1.086,.079),'DutchGreen',.045,.011)
    b.chamfer((0,-.953,.45),(1.91,1.053,.061),'Teak2',.038,.007)
    approach(b,-1.505,.426,3,1.936)
    for x in [-.686,-.347,0,.347,.686]:
     b.block((x,-.983,.479),(.186,.083,.012),'RiverMilk',.004)
   with b.link('Outer'+key,Z,move=lambda t:(0,-.95*arc(t),0)):
    boards(b,-.487,.963,.277,1.664,'ShadedGrey',.069)
    for side in SIDES:
     x=side*.774
     b.block((x,.213,.179),(.08,1.428,.258),'EngineBlue',.013)
     b.block((x,.25,.079),(.162,1.432,.057),'QuayGold',.009)
     for y in [-.33,.252,.83]:b.disc((x+side*.043,y,.18),.059,.054,'Brass',X)
    b.block((0,.756,.056),(1.562,.173,.058),'LeadBlack',.011)
    with b.link('Inner'+key,Z,move=lambda t:(0,-1.006*arc(t),0)):
     boards(b, .704,1.85,.135,1.342,'Jetty',.057)
     for side in SIDES:
      x=side*.61
      b.block((x,1.237,.141),(.109,1.17,.114),'Bunting',.01)
      for y in [.861,1.627]:b.disc((x,y,.146),.04,.158,'LeadBlack',X)
      for i in range(3):b.block((x*.962,1.112+i*.274,.194),(.088,.103,.024),'RiverMilk',.004)

