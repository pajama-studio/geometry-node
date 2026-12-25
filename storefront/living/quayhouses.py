"""Complete, shallow canalside buildings. Roof groups lift together. Each floor is a vignette."""
from canalside import *
from residents import face
B=('--','--')
def plinth(b,L,D,t=.167,m='BlueStone'):
 b.chamfer((0,0,t*.46),(L+.247,D+.262,t*.92),m,.044,.011)
 b.chamfer((0,0,t-.026),(L+.207,D+.23,.081),'Coping',.039,.009)
 # Individual end stones. No printed panel hiding a hollow back.
 for k in SIDES:
  n=max(3,round(L/.65));d=(L+.223)/n
  for j in range(n):b.block(((j+.5-n*.5)*d,k*(D*.5+.127),.061),(d-.009,.045,.113),['Limestone','StoneFace','WetStone'][(j+int(k>0))%3],.009)
def storey(b,L,D,z,h,paint,trim,facades,frame=False,shutters=False):
 # Front, rear, west and east faces have independent rhythms. '-' is a deliberate open bay.
 with b.local((0,0,z)):
  b.chamfer((0,0,.048),(L+.094,D+.09,.125),'Teak',.024,.008)
  for j,(s,width,depth)in enumerate([(0,L,D),(180,L,D),(-90,D-.081,L),(90,D-.081,L)]):
   motif=facades[j]
   with b.local(yaw=s):
    n=len(motif);w=width/n
    for r,g in enumerate(motif):
     if g=='-':continue
     x=(r+.5-n*.5)*w
     placing=(x,-depth*.5,.072 if j<2 else .091)
     a=h-(.092 if j<2 else .096)
     style=dict(S='solid',D='door',E='empty').get(g,'light')
     if g=='P':porthole_wall(b,(x,-depth*.5,h*.505),w-.007,h-.058,min(.321,w*.301),paint,.104)
     else:
      bay(b,placing,w,a,paint,trim,style=style,posts=0 if g in 'Qd'or w<.901 or g=='D' else 1,panes=0 if g=='D'else 1,bottom=.302*h if g=='E'else .284*h if g=='M' else .095 if g=='D'else .341*h,head=a*.904,th=.118 if j<2 else .107,side=.098 if g=='E' else min(w*.242,.241 if shutters else .163),sill='Teak'if frame else'Coping')
     if g=='D'and j==0:
      b.chamfer((x,-depth*.5-.173,.031),(w-.045,.317,.104),'Limestone',.029,.009)
      b.chamfer((x,-depth*.5-.101,.122),(w-.096,.252,.112),'Teak',.023,.012)
     if g not in '-SDPE'and j<2 and shutters:
      for k in SIDES:
       x0=x+k*(w*.5-.143)
       b.plate((x0,-depth*.5-.071,h*.619),(.166,.063,h*.51),'Marsh',.027)
       if b.detail:
        for m in range(5):
         b.block((x0,-depth*.5-.111,h*(.432+.085*m)),(.145,.028,.043),'GreenShut',.006)
    if frame:
     for r in range(1,n):
      if '-'in motif[r-1:r+1]:continue
      x=(r-n*.5)*w
      b.block((x,-depth*.5-.047,h*.486),(.126,.128,h*.966),'Hazel',.012)
    b.block((0,-depth*.5-.017,h-.051),(width+.137,.172,.15 if j<2 else .137),'Hazel'if frame else trim,.014)
  for x in SIDES:
   for y in SIDES:
    p=(L*.5*x,D*.5*y)
    b.block((*p,.49*h),(.201,.197,h*.988),'Jetty'if frame else 'Limestone',.013)
    for c in range(4 if not frame else 2):
     b.block((*p,h*([.11,.318,.69,.881]if not frame else [.129,.841])[c]),(.231,.214,.153),'CreamBrick'if not frame else 'Teak2',.01)
  b.chamfer((0,0,h+.003),(L+.226,D+.227,.129),'Cill'if frame else 'CreamBrick',.033,.014)
def gable(b,L,D,z,rise=.942,wall='RiverMilk',tin='Shingle',rim='CreamBrick',short=False,over=.169):
 # Ridge along Y normally. A rotation turns the loft into an X-long boathouse.
 with b.local((0,0,z),yaw=90 if short else 0):
  if short:L,D=D,L
  x=L*.5;y=D*.5;angle=atan2(rise,x);a=(x+over)/cos(angle)
  for k in SIDES:
   with b.local((0,k*y,.012),tip=90):
    b.fan([(-x-.051,0),(x+.051,0),(0,rise+.036)],-.063,.126,wall)
    if b.detail:b.block((0,.296*rise,k*-.059),(.098,.642*rise,.076),rim,.009)
   with b.local((0,0,rise+.063),roll=k*angle/DEG):
    b.block((k*(a/2+.012),0,0),(a-.027,D+.316+k*.011,.114),'Jetty',.014)
    b.block((k*(a*.5+.034),0,.068),(a-.036,D+.331,.068),tin,.013)
    for u in SIDES:b.block((k*(a*.5+.026),u*(y+.16+k*.008),.061),(a-.024,.087,.129),rim,.014)
    count=max(3,round(D/.462));n=max(2,round(a/.464))
    if b.detail:
     for i in range(1,count):
      b.rod2((k*.063,D*(i/count-.5),.105),(k*(a-.009),D*(i/count-.5),.105),.021,rim if tin=='SkyTile' else 'WineRoof')
     for i in range(1,n):b.block((k*a*i/n,0,.107),(.031,D+.232,.019),'CopperHull' if tin!='SkyTile' else 'EngineBlue',.007)
    b.disc((k*a,0,.018),.071,D+.409,'LeadBlack',Y,bev=.014)
  b.block((0,0,rise+.039),(.171,D+.29,.143),'Cill',.011)
  b.disc((0,0,rise+.151),.09,D+.482,rim,Y,bev=.012)
 return z+rise+.177
def dial(b,p,r=.42):
 with b.local(p,s=r):
  b.disc(Z,1.062,.169,'LeadBlack',Y,bev=.042)
  b.disc((0,-.089,0),.971,.069,'RiverMilk',Y)
  b.sleeve((0,-.131,0),.894,1.006,.093,'Brass',Y,bead=.018)
  for a in range(12):
   with b.local(roll=a*30):b.block((0,-.147,.788),(.083,.091,.196 if a%3==0 else .121),'LeadBlack',.012)
  for a,L in [(61,.751),(-59,.531)]:
   with b.local(roll=a):
    b.rod2((0,-.218+L*.093,-.086),(0,-.218+L*.093,L),.043,'EngineBlue')
    b.peb((0,-.218+L*.093,L*.831),(.079,.044,.092),'Nautical')
  b.disc((0,-.233,0),.123,.267,'EngineRed',Y)
def copper_bell(b,p):
 with b.local(p):
  for k in SIDES:
   for a in SIDES:
    b.disc((k*.471,a*.399,.642),.077,1.429,'GreenShut',UP)
    for z in [.1,1.09]:b.disc((k*.471,a*.399,z),.109,.074,'Brass',UP)
  b.block((0,0,1.167),(1.277,1.203,.168),'DutchGreen',.019)
  b.disc((0,0,.958),.069,1.156,'LeadBlack',X)
  for k in SIDES:b.block((.465*k,0,1.037),(.149,.814,.185),'Teak',.009)
  def count(t):return 26*sin(t*TAU*3)*(1-.271*sin(t*TAU))
  with b.link('Yoke',(0,0,.958),count,X):
   b.block((0,0,.912),(.66,.252,.178),'Jetty',.016)
   b.lathe(Z,[(.319,.328),(.346,.362),(.398,.341),(.451,.279),(.542,.231),(.691,.183),(.766,.149),(.791,.093),(.843,.063),(.833,.047),(.738,.104),(.688,.153),(.533,.199),(.426,.254),(.372,.289),(.333,.299)],['OldMetal','Gold','Brass','Brass','Brass','Brass','Brass','Brass','OldMetal','Horn','Horn','Horn','Horn','Horn','Horn','OldMetal'],seal=False)
   with b.link('Clapper',(0,0,.762),lambda t:-24.4*sin(t*TAU*3-.617),X):
    b.disc((0,0,.539),.022,.623,'ChimneyIron',UP)
    b.peb((0,0,.251),.088,'CopperHull')
  b.chamfer((0,0,1.242),(1.301,1.237,.094),'Brass',.075,.013)
  b.loft([[(q*w,a*d,h)for q,a in [(-1,-1),(1,-1),(1,1),(-1,1)]]for w,d,h in [(.652,.626,1.261),(.521,.493,1.378),(.113,.098,1.817)]],'DutchGreen')
  b.disc((0,0,1.857),.06,.244,'Brass',UP)
  b.peb((0,0,1.974),.106,'Gold')
def bells(b):
 l=3.26;w=1.806;h=2.347
 plinth(b,l,w)
 with b.stationary('ClockRoom'):
  storey(b,l,w,.146,h,'CreamBrick','Marsh',('QDQ','QWQ','P','W'))
  cupboard(b,(-.712,.481,.248),.978,.779,.401,'Jetty','Wicker')
  mug(b,(-.592,.391,1.062))
  stool(b,(-.707,-.103,.251),.526,.231,'WornRed')
  for k in SIDES:
   b.block((k*1.373,.473,1.284),(.098,.474,2.092),'Teak',.012)
   for d in range(3):b.block((k*1.245,.469,.624+.592*d),(.431,.511,.071),'Teak2',.009)
   for j in range(4):
    y=.298+.122*j
    b.block((k*1.204,y,.792),(.219,.099,.321+(j%3)*.063),['Marsh','Bunting','Wicker','Cornflower'][j],.015)
  b.disc((0,.164,1.861),.021,1.223,'Hemp',UP)
  b.loop((0,.164,1.198),.099,.031,'Bunting',Y)
  for k in SIDES:
   b.chamfer((k*1.027,-1.002,1.03),(.887,.21,.159),'CopperHull',.029,.008)
   for j in range(3):pennypot(b,1.027*k+(j-1)*.283,-1.021,1.092,.081)
 with b.stationary('BellRoof'):
  peak=gable(b,l,w,h+.136,1.291,'CreamBrick','Shingle','RiverMilk')
  dial(b,(0,-w*.5-.105,h+.604),.436)
  b.block((0,0,peak-.135),(1.037,1.05,.613),'Limestone',.032)
  b.chamfer((0,0,peak+.164),(1.201,1.166,.146),'Cill',.061,.016)
  copper_bell(b,(0,0,peak+.212))
def assemble(b,j):globals()[('bells','mill','loft','parasol','keeper')[j]](b)


def sack(b,p,tone='Manila',s=1):
 with b.local(p,s=s):
  b.lathe(Z,[(-.012,.198),(.051,.235),(.263,.237),(.425,.183),(.512,.064),(.559,.06),(.633,.107),(.646,.082)],[tone,tone,tone,tone,'Hemp',tone,'Cill'])
  b.loop((0,0,.526),.071,.018,'Bunting',UP)
  if b.detail:
   for k in SIDES:b.bend([(k*.083,-.163,.124),(k*.139,-.19,.23),(k*.117,-.121,.428),(k*.044,-.064,.525)],.012,'Wicker')
def mill(b):
 plinth(b,4.768,1.852)
 with b.local((-1.179,.052,0)):
  with b.stationary('Stoneyard'):
   storey(b,2.197,1.665,.149,2.027,'FaceBrick','BoatCream',('DQ','WQ','P','S'),True)
   for k in SIDES:
    b.disc((k*.491,.226,.328),.401,.179,'BlueStone',UP,bev=.017)
    b.disc((k*.491,.226,.457),.367,.144,'Coping',UP,bev=.023)
    b.disc((k*.491,.226,.676),.053,.436,'Jetty',UP)
   for s in SIDES:b.block((.838*s,.438,.61),(.101,.178,.749),'Hazel',.015)
   b.block((0,.481,1.137),(1.87,.259,.59),'Wicker',.017)
   b.chamfer((0,.491,1.427),(1.902,.356,.084),'Teak',.037,.009)
   for j in range(5):b.block(((j-2)*.346,.342,1.213),(.27,.038,.329),'Jetty',.01)
  with b.stationary('GrainRoom'):
   storey(b,2.186,1.728,2.211,1.729,'CreamBrick','Marsh',('WQ','WQ','W','W'),True)
   for i in [-1,0,1]:sack(b,(.501*i,.323,2.316),'Wicker'if i==0 else'Manila',1.074)
   b.rod((-.977,-.899,2.938),(-.104,-.903,2.329),.072,.115,'Teak')
   b.rod((.972,-.898,2.938),(.113,-.903,2.329),.072,.115,'Teak')
  with b.stationary('MillRoof'):
   gable(b,2.21,1.729,3.926,.857,'Biscuit','SkyTile','AshWhite',True)
   b.block((-.724,.341,4.681),(.467,.413,1.163),'FaceBrick',.019)
   b.chamfer((-.724,.341,5.251),(.568,.504,.115),'Limestone',.033,.009)
   vent(b,-.719,.343,5.291,.469)
 with b.local((1.188,.467,0)):
  with b.stationary('Hopper'):
   storey(b,2.103,1.052,.149,2.487,'Teak2','DutchGreen',('SQ','WQ','S','P'),True)
   cupboard(b,(0,.173,.252),1.417,.706,.419)
   for i in SIDES:sack(b,(i*.399,.121,.999),'Biscuit')
   # A coat of tin over a lean-to roof, higher at the back.
   with b.local((0,0,2.722),tip=8):
    b.chamfer(Z,(2.361,1.404,.164),'Shingle',.045,.022)
    for j in range(6):b.rod2((-.997+.376*j,-.699,.078),(-.997+.376*j,.714,.078),.029,'WineRoof')
  with b.stationary('Flume'):
   b.chamfer((0,-1.039,.213),(2.22,.799,.156),'BlueStone',.071,.023)
   b.chamfer((0,-1.065,.241),(2.051,.676,.133),'Shallows',.051,.008)
   for a in SIDES:
    b.block((a*.552,-1.541,.254),(1.104,.163,.191),'Cill',.011)
    b.rod((a*.681,-1.543,.276),(a*.041,-1.545,1.302),.119,.14,'Teak2')
   b.chamfer((0,-1.548,1.303),(.329,.216,.391),'Jetty',.036,.024)
   b.disc((0,-.989,1.308),.091,1.489,'OldMetal',Y)
   b.disc((0,-1.687,1.308),.133,.073,'Brass',Y,bev=.018)
  with b.link('Waterwheel',(0,-1.086,1.308),lambda t:-360*t,Y):
   with b.local((0,-1.086,1.308)):
    b.disc(Z,.201,.653,'Brass',Y,bev=.016)
    for k in SIDES:
     b.sleeve((0,k*.218,0),.771,.865,.119,'Teak',Y,bead=.018)
     b.sleeve((0,k*.274,0),.811,.843,.039,'CopperHull',Y)
    for i in range(16):
     with b.local(roll=i*22.5):
      for k in SIDES:
       if i%2==0:b.block((.478,k*.199,0),(.718,.09,.086),'Teak2',.012)
       b.rivet((.821,k*.294,0),.024,'Brass',Y)
      b.block((.846,0,0),(.194,.464,.071),'Wicker'if i%3 else'Jetty',.011)
      b.block((.928,0,.042),(.034,.496,.078),'Bunting'if not i%4 else'QuayGold',.009)
def loft(b):
 L=4.796;D=1.787;h=2.641
 plinth(b,L,D)
 with b.stationary('NetShed'):
  storey(b,L,D,.152,h,'DuskWall','RiverMilk',('W--W','PDW','P','W'),True)
  b.block((0,-.883,2.525),(2.429,.133,.499),'DuskWall',.02)
  for k in SIDES:
   b.block((k*1.163,-.901,1.266),(.163,.17,2.171),'Hazel',.014)
   b.block((k*1.163,-.919,2.249),(.242,.234,.068),'Coping',.012)
  b.disc((0,-1.073,2.409),.051,4.626,'OldMetal',X)
  b.block((0,-1.051,.209),(4.515,.128,.077),'LeadBlack',.014)
  for i in [-1,0,1]:b.block((2.266*i,-1.,2.415),(.087,.212,.184),'CopperHull',.013)
  for j in SIDES:
   b.chamfer((j*1.916,.197,.727),(.647,.811,1.006),'Teak',.056,.019)
   b.chamfer((j*1.916,.211,1.242),(.712,.882,.131),'Teak2',.038,.011)
   b.rod2((j*1.254,.201,.196),(j*1.254,.201,2.728),.058,'Cill')
  # A net drapes between two posts. Twine is thick enough to read even on the medium mesh.
  b.rod2((-1.279,.198,1.973),(1.279,.198,1.973),.047,'Teak')
  def point(u,v):
   q=4*u*(1-u)
   return ((u-.5)*2.328,.193-.074*q-(1-v)*.113*v-.027*q*v,1.967-.226*q-.776*v-.225*v*q)
  for j in range(9 if b.detail else 6):
   v=j/(8 if b.detail else 5)
   b.bend([point(i,v)for i in graded(0.,1.,14)],.012 if j else .025,'Hemp')
  for i in range(19 if b.detail else 10):
   u=i/(18 if b.detail else 9)
   b.bend([point(u,v)for v in graded(0.,1.,8)],.012,'Hemp')
  for i in range(9):
   u=i/8
   p=point(u,0)
   b.oval(p,(.093,.062,.071),'WornRed' if i%2 else 'CreamBrick')
   b.peb(point(u,1),(.046,.053,.066),'OldMetal')
  for k in SIDES:
   b.chamfer((k*.768,-.207,.415),(.558,.613,.347),'EngineBlue',.048,.016)
   b.chamfer((k*.768,-.208,.58),(.573,.637,.06),'Jetty',.038,.009)
   for i in range(4):b.loop((k*.768,-.218,.621+i*.061),.224-i*.014,.035,'Manila',UP)
  for k in SIDES:
   with b.link('Shutter'+mark(k),(k*.558,-1.086,.346),move=lambda t,k=k:(k*1.071*arc(t),0,0)):
    x=k*.564
    b.plate((x,-1.092,1.281),(1.117,.092,2.028),'GreenShut',.039)
    for i in range(5):
     b.block((x+(i-2)*.213,-1.144,1.292),(.201,.034,1.931),'DutchGreen'if i%2 else 'Marsh',.007)
    for a in SIDES:
     b.block((x,-1.173,1.297+.771*a),(1.094,.054,.114),'BoatCream',.009)
     b.block((x+.383*a,-1.094,2.302),(.096,.086,.234),'LeadBlack',.012)
     b.disc((x+.383*a,-1.077,2.427),.094,.153,'Brass',Y)
    b.rod((x-.479*k,-1.179,.536),(x+.484*k,-1.178,2.052),.084,.089,'BoatCream')
    b.disc((x-.432*k,-1.187,1.278),.079,.117,'CopperHull',Y)
    b.loop((x-.432*k,-1.238,1.203),.071,.013,'Brass',Y)
 with b.stationary('ShedRoof'):
  gable(b,L,D,h+.141,.783,'FaceBrick','SkyTile','CreamBrick',True)
  for i in [-1,1]:vent(b,i*1.679,.383,3.217,.478,'EngineRed')


def umbrella(b,p,r=.941):
 with b.local(p):
  h=.381
  b.disc((0,0,-1.023),.029,2.159,'Jetty',UP)
  b.peb((0,0,.065),.068,'Gold')
  def opening(t):return .219+.781*arc(t)
  def drop(t):return sqrt(h*h+r*r-(r*opening(t))**2)
  with b.link('Canopy',Z,size=lambda t:(opening(t),opening(t),drop(t)/h)):
   n=12;k=b.lod(4,2,2)
   # A curved scallop runs continuously across each alternating panel.
   rows=[];panels=['EngineRed' if (j//k)%2==0 else 'BoatCream' for j in range(k*n)]
   for ring,depth in [(.048,-.039),(.777,-.848),(1.,-1.),(1.,-.912),(.777,-.782),(.331,-.289),(.048,.019)]:
    rows.append([(r*ring*x,r*ring*y,h*depth-.045*ring**5*sin(pi*(j%k)/k))for j,(x,y)in enumerate(circ(n*k))])
   with b.direct():b.loft(rows,[panels]*6+[panels],[False,False,False,False,True,True,False],False)
   for a,c in circ(n):
    # The centre and tip of each rib coincide with the canopy's own moving profile.
    b.bend([(a*r*u,c*r*u,v*h)for u,v in [(.031,-.058),(.342,-.374),(.776,-.868),(1.008,-1.031)]],.013,'Brass')
    b.peb((r*1.008*a,r*1.008*c,-1.031*h),.022,'Gold')
   b.disc((0,0,-.023),.063,.081,'Brass',UP)
  with b.link('Runner',Z,move=lambda t:(0,0,-drop(t)*.84)):
   b.disc(Z,.067,.114,'Brass',UP)
   b.disc((0,0,-.053),.077,.035,'WornRed',UP)
def parasol(b):
 L=3.979;D=1.742;h=2.309
 plinth(b,L,D)
 with b.stationary('Cafe'):
  storey(b,L,D,.143,h,'OchreWall','GreenShut',('MDM','WDQ','W','P'))
  cupboard(b,(-1.169,.349,.25),1.201,.641,.424,'Cill','RailRed')
  mug(b,(-1.059,.291,.929))
  stool(b,(1.495,.103,.249),.57,.211)
  b.disc((1.071,.061,.555),.057,.61,'Brass',UP)
  b.disc((1.071,.061,.829),.342,.119,'Teak',UP)
  mug(b,(1.045,.048,.886),'RiverMilk')
  b.plate((0,-.951,2.258),(1.565,.081,.309),'GreenShut',.086)
  for k in [-1,0,1]:
   with b.local((k*.308,-.99,2.267),tip=90,roll=21):
    b.oval(Z,(.063,.108,.049),'Wheat')
    b.bend([(0,-.089,.033),(.017,0,.047),(-.013,.091,.033)],.008,'Teak')
  for k in SIDES:
   x=k*1.381
   b.chamfer((x,-1.027,.613),(.829,.251,.204),'Terracotta'if 'Terracotta'in P else'ClayPot',.043,.013)
   for i in [-1,0,1]:pennypot(b,x+i*.234,-1.039,.667,.096)
 with b.stationary('SunDeck'):
  b.chamfer((0,0,h+.179),(L+.374,D+.334,.187),'RiverMilk',.069,.014)
  b.chamfer((0,0,h+.244),(L+.395,D+.352,.036),'Marsh',.054,.008)
  floor=h+.319
  for j in range(9):b.block((0,.222*(j-4),floor-.037),(L+.201,.219,.074),'Teak'if j%3 else'Wicker',.005)
  for k in SIDES:
   with b.local((k*2.031,0,floor-.013),yaw=90*k):railing(b,-.969,.97,0,0,.617,'GreenShut')
   railing(b,-1.966,1.966,.955*k,floor-.027,.571,'GreenShut')
  with b.local((-.379,0,floor)):
   b.disc((0,0,.039),.252,.092,'LeadBlack',UP)
   b.disc((0,0,.385),.086,.737,'Marsh',UP)
   b.disc((0,0,.729),.439,.094,'BoatCream',UP,bev=.021)
   for k in SIDES:
    stool(b,(k*.667,.007,-.006),.472,.238,'Bunting')
    mug(b,(k*.219,-.129,.774),'RiverMilk'if k>0 else 'Cornflower',.785)
   umbrella(b,(0,0,2.086),.911)
  # A fixed access hatch leads down to the counter room in the vignette.
  b.chamfer((1.485,0,floor+.038),(.756,1.171,.104),'GreenShut',.065,.016)
  for a in SIDES:b.block((1.477,a*.416,floor+.087),(.697,.049,.051),'Gold',.008)
  b.disc((1.269,.003,floor+.114),.076,.059,'Brass',UP)
  pennypot(b,-1.673,.529,floor-.013,.171)
def keeper_figure(b,p):
 # The whole upper body flexes at the hips. The free arm shades the eyes. The other carries the signal keys.
 with b.local(p):
  for k in SIDES:
   with b.local((k*.126,k*.076,.002),yaw=k*7):
    b.chamfer((0,-.041,.018),(.181,.306,.05),'Gasket',.078,.009)
    b.chamfer((0,-.039,.074),(.171,.291,.097),'Jetty',.075,.027)
    b.oval((0,.018,.124),(.088,.119,.074),'Jetty')
    b.bend([(0,.031,.127),(0,.006,.29),(0,-.04,.429),(0,-.027,.514),(-k*.011,-k*.061,.73),(-k*.012,-k*.07,.864)],[.078,.083,.091,.092,.103,.103],'Overcoat')
  pivot=(0,0,.753)
  def lean(t):return 3+17*arc(t)
  with b.link('Lean',pivot,lean,X):
   b.lathe(Z,[(.631,.187),(.712,.218),(.796,.211),(.923,.216),(1.104,.248),(1.209,.219),(1.272,.124)],['Overcoat','EngineBlue','EngineBlue','EngineBlue','EngineBlue','EngineBlue'])
   b.disc((0,0,1.279),.108,.167,'Skin',UP)
   b.lathe(Z,[(1.212,.168),(1.256,.175),(1.288,.121)],'RiverMilk')
   b.lathe(Z,[(.748,.224),(.797,.221)],'Jetty')
   for i in range(4):b.rivet((0,-.223-.008*i,.875+.091*i),.023,'Gold')
   with b.link('Look',(0,0,1.307),lambda t:13*beat(t,1,-.051),UP):
    with b.link('Chin',(0,0,1.302),lambda t:-.537*lean(t)+5.3*beat(t,2),X):
     face(b,(0,-.067,1.535),'harbour','Skin','Hazel','Nautical',False)
     with b.local((0,-.067,1.535)):
      b.oval((0,.015,.245),(.261,.226,.137),'Nautical')
      with b.local((0,-.165,.173),tip=4):
       b.chamfer(Z,(.371,.212,.044),'Overcoat',.097,.013)
      b.oval((0,-.202,.25),(.046,.017,.044),'Brass')
      b.oval((0,-.214,.249),(.028,.013,.025),'QuayGold')
      for s in SIDES:
       b.loop((s*.089,-.218,-.016),.061,.006,'Ink')
       b.rod2((s*.151,-.216,.0),(s*.224,-.013,.019),.006,'Ink')
      b.arc((0,-.219,-.005),X,UP,.031,.014,.006,'Ink',8,172)
   # Tapered rounded finger pads, articulated as a unit with the coat around each wrist.
   with b.link('VisorHand',(.211,0,1.145),lambda t:8-11*arc(t),X):
    points=bezier([(.161,.005,1.141),(.388,.017,1.13),(.421,-.116,1.237),(.392,-.336,1.566),(.31,-.418,1.682)],b.lod(21,12,9))
    b.bend(points,graded(.106,.061,len(points)-1),'Nautical')
    b.mount2((.333,-.406,1.653),(.299,-.423,1.696),.069,'Bunting','Wheat')
    b.oval((.256,-.421,1.717),(.083,.055,.043),'Skin')
    for j in range(4):
     y=-.459+.025*j;z=1.715+.0042*j;end=(.097+.011*abs(j-1),y-.009+.008*(j-1),z+.014-.004*j)
     path=bezier([(.249,y+.011,z),(.204,y-.001,z+.004),(.147,y-.009,z+.027),end],b.lod(8,4,3))
     b.bend(path,graded(.0156,.011,len(path)-1),'Skin')
     b.peb(end,.013,'Skin')
    b.bend([(.291,-.416,1.716),(.25,-.403,1.679),(.217,-.411,1.655)],[.021,.018,.016],'Skin')
   with b.local((0,0,.161)):
    pt=bezier([(-.153,.011,.972),(-.384,-.037,1.013),(-.417,-.391,1.069),(-.362,-.427,1.203),(-.258,-.462,1.2)],b.lod(18,11,7))
    b.bend(pt,graded(.112,.061,len(pt)-1),'Nautical')
    b.mount2((-.292,-.449,1.205),(-.239,-.468,1.19),.071,'Bunting','Wheat')
    b.oval((-.212,-.458,1.185),(.071,.078,.056),'Skin')
    for j in range(4):
     x=-.246+.0295*j
     r=.041+.0025*j
     fingers=[(x+.002*sin(a),-.479-r*sin(a),1.153+r*cos(a))for a in graded(.08,pi+.174,b.lod(10,6,4))]
     end=fingers[-1]
     b.bend(fingers,graded(.015,.0125,len(fingers)-1),'Skin')
     b.peb(end,.014,'Skin')
    b.bend([(-.228,-.41,1.208),(-.173,-.44,1.206),(-.157,-.49,1.172)],.021,'Skin')
    with b.link('Keys',(-.201,-.479,1.135),lambda t:-lean(t)+3*beat(t,3),X):
     b.loop((-.201,-.481,1.068),.077,.012,'Gold',Y)
     for j in SIDES:
      x=-.201+j*.035
      b.rod2((x,-.482,1.013),(x+.011*j,-.478,.892),.012,'Brass')
      b.block((x+j*.024,-.479,.899),(.046,.028,.029),'Brass',.003)
def keeper(b):
 L=3.813;D=1.649;h=2.153
 plinth(b,L,D)
 with b.stationary('Office'):
  storey(b,L,D,.15,h,'HouseBlue','BoatCream',('DQW','WSQ','W','D'),False,True)
  cupboard(b,(.617,-.334,.25),1.873,.835,.632,'Jetty','DutchGreen')
  mug(b,(.448,-.301,1.124))
  for i in range(4):
   b.chamfer((.993,-.361,1.141+i*.046),(.394-.023*i,.373-.021*i,.048),'RiverMilk'if i%2 else 'Teak',.021,.007)
  stool(b,(.515,.332,.252),.612,.244,'WornRed')
  dial(b,(-1.439,.714,1.546),.299)
  b.block((-1.438,.692,1.541),(.673,.126,.762),'Teak',.011)
  # Harbour sign and a storm lantern at the door.
  b.plate((-.022,-.879,.647),(.728,.074,.383),'DutchGreen',.11)
  with b.local((-.022,-.936,.661),s=.487):rope_ring(b,Z,.282)
  signal(b,(-.781,-.98,1.367),'QuayGold',.747)
  b.block((-.779,-.935,1.312),(.238,.277,.139),'Brass',.017)
 with b.stationary('WatchRoom'):
  upper=2.345
  storey(b,L,1.672,upper,2.367,'Biscuit','GreenShut',('WEW','PDQ','W','Q'),True)
  cupboard(b,(-1.115,.291,upper+.107),.684,.694,.563)
  mug(b,(-1.198,.263,upper+.839))
  stool(b,(1.127,.169,upper+.104),.565,.225,'EngineRed')
  b.chamfer((0,-.947,upper+.789),(1.263,.268,.086),'Teak',.032,.011)
  keeper_figure(b,(0,-.432,upper+.111))
 with b.stationary('RedRoof'):
  gable(b,L,1.691,4.703,.866,'Biscuit','Shingle','RiverMilk',True)
  b.block((1.186,.391,5.338),(.39,.402,1.103),'FaceBrick',.023)
  b.block((1.183,.391,5.836),(.431,.455,.13),'Teak',.023)
  vent(b,1.163,.401,5.886,.307)

