"""Walking pace. Animated harbour miniatures for either bank."""
from canalside import *
def chest(b,p):
 with b.local(p):
  b.chamfer((0,0,.203),(1.129,.66,.413),'Wicker',.083,.037)
  b.chamfer((0,0,.391),(1.133,.671,.107),'Jetty',.079,.022)
  # A raised wooden lid has its own semi-elliptical profile and metal straps.
  for x,w,m,t in [(0,1.119,'Teak2',1.),(-.344,.102,'Hazel',1.051),(.344,.102,'Hazel',1.051)]:
   with b.local((x,0,.427 if x==0 else .419),yaw=90,tip=0):
    with b.local(tip=90):
     b.fan([(cos(q)*.329*t,sin(q)*.163*t)for q in graded(0,pi,b.lod(26,12,8))],-w/2,w,m)
  for k in SIDES:
   for a in SIDES:
    b.block((k*.344,a*.331,.217),(.113,.043,.442),'Hazel',.008)
    b.rivet((k*.344,a*.353,.091),.026,'Brass')
    b.rivet((k*.344,a*.356,.371),.02,'Brass')
   b.plate((0,.342*k,.371),(.201,.066,.216),'Brass',.043,.011)
   b.disc((0,.378*k,.38),.04,.032,'OldMetal',Y)
   b.rod2((k*.334,-.081,.541),(k*.334,.081,.541),.048,'Hemp')
   b.bend([(k*.344,0,.522),(k*.332,0,.626),(k*.091,0,.836),(0,0,.901)],.026,'Hemp')
  b.loop((0,0,.936),.064,.021,'Brass',X)
def crane(b):
 x=-.763;hook=1.046
 for i in [-1,0,1]:
  b.block((hook+i*.529,0,.064),(.201,.971,.134),'Teak',.011)
 for i in range(5):
  b.block((hook,(i-2)*.193,.153),(1.477,.184,.059),'Wicker'if i%2 else'Teak2',.01)
 b.chamfer((x,0,.134),(1.361,1.079,.269),'BlueStone',.071,.021)
 b.disc((x,0,.281),.503,.126,'LeadBlack',UP,bev=.014)
 b.lathe((x,0,.329),[(0,.378),(.123,.368),(.143,.279),(.649,.246),(.827,.181),(2.55,.12),(2.57,.138),(2.678,.116)],['Brass','OldMetal','EngineBlue','OldMetal','GreenShut','Brass','GreenShut'])
 center=(hook+.112,0,3.314)
 for a in SIDES:
  y=.154*a
  b.rod((x,y,.827),(center[0],y,3.318),.117,.132,'Teak',bevel=.017)
  b.rod2((x,y,2.794),(center[0],y,3.318),.035,'Brass')
  b.rod2((x,y,1.982),(-.079,y,1.738),.036,'EngineRed')
  b.disc((center[0],y,center[2]),.079,.071,'OldMetal',Y)
 b.disc((x,0,.871),.127,.794,'LeadBlack',Y)
 b.disc((x,0,2.796),.107,.433,'OldMetal',Y)
 b.disc(center,.042,.498,'Brass',Y)
 b.rod2((x-.098,0,1.186),(-1.189,0,1.747),.081,'EngineRed')
 b.chamfer((-1.249,0,1.747),(.489,.806,.407),'LeadBlack',.048,.026)
 b.rod2((-1.217,0,1.761),(x-.024,0,2.811),.056,'ChimneyIron')
 b.rod2((-1.243,0,1.926),(.957,0,3.323),.021,'Hemp')
 def height(t):return 1.359*pulse(t,.068,.442,.582,.934)
 with b.link('Sheave',center,lambda t:height(t)/.103/DEG,Y):
  b.disc(center,.117,.231,'Brass',Y)
  for k in SIDES:
   b.disc(plus(center,(0,k*.114,0)),.146,.042,'WornRed',Y)
   b.block(plus(center,(0,k*.131,0)),(.198,.021,.057),'RiverMilk')
 with b.link('Crank',(x,-.421,.872),lambda t:height(t)/.181/DEG,Y):
  b.disc((x,-.399,.867),.201,.098,'Brass',Y,bev=.018)
  b.block((x,-.497,1.023),(.068,.168,.391),'EngineRed',.016)
  b.disc((x,-.595,1.211),.049,.256,'Hazel',Y)
 top=(hook,0,3.336)
 with b.link('Cable',top,size=lambda t:(1,1,1-height(t)/1.993)):
  b.rod2(top,zoff(top,-1.993),.018,'Hemp')
 with b.link('Trunk',(hook,0,.178),move=lambda t:(0,0,height(t))):
  chest(b,(hook,0,.178))
  b.disc((hook,0,1.347),.056,.172,'OldMetal',UP)
  b.bend(bezier([(hook,0,1.345),(hook,0,1.244),(hook+.087,0,1.257),(hook+.087,0,1.227)],6)+[(hook+.087*cos(a),0,1.227+.079*sin(a))for a in graded(0.,-2.987,b.lod(19,10,7))[1:]],.021,'CopperHull')
def assemble(b,j):globals()[('crane','heron','lamp','signalpost','canoe')[j]](b)


def bird_angles(t):
 # Planar two-link neck. A low, fast dive is followed by a slower recovery.
 k=pulse(t,.214,.431,.497,.786)
 a=.097*beat(t,1,-.08)+.649*k
 x=.229*cos(a)+.082*sin(a);z=-.229*sin(a)+.082*cos(a)
 dx=.421+.441*k+.027*beat(t,2)-x
 dz=.716-.989*k+.019*beat(t,2,.35)-z
 L=.491;d=.458;D=hypot(dx,dz)
 assert .1<D<L+d-.01,(t,D)
 u=atan2(-dz,dx)-math.acos((D*D+L*L-d*d)/(2*L*D))
 v=atan2(-dz-L*sin(u),dx-L*cos(u))
 w=.114+.777*k+.086*beat(t,3)
 return [q/DEG for q in (a,u-a,v-u,w-v)]
def heron(b):
 b.chamfer((0,0,.046),(2.381,1.48,.092),'WetStone',.496,.019)
 b.chamfer((0,0,.092),(2.239,1.39,.076),'Shallows',.489,.015)
 b.chamfer((-.588,0,.118),(.993,1.113,.11),'Flagstone',.268,.023)
 for j in range(4):
  with b.local((-.874+.156*j,.412+.061*beat(j*.39),.094),yaw=j*79):
   b.oval((0,0,.044),(.107,.098,.116),'WetStone'if j%2 else 'MossBrick')
   for i in range(3):
    with b.local(yaw=121*i):b.leaf((0,0,.052),(.128,.037,.245+.127*i),.044,'Leaf'if i else'Sprout',Y,.067)
 for i in range(2):ripples(b,.638,.082 if i==0 else -.09,.131,.314+.116*i,5 if i==0 else 182,1)
 with b.link('Minnow',(.647,0,.124),move=lambda t:(.271*pulse(t,.336,.433,.749,.976),-.058*beat(t,3),0)):
  b.oval((.651,.001,.126),(.122,.047,.044),'Nickel')
  b.peb((.714,-.029,.153),.012,'LeadBlack')
  for s in SIDES:b.leaf((.559,0,.134),(.492,s*.064,.147),.021,'Cloud',UP,.011)
 # Work along +X. The feet remain planted while the long neck folds in two.
 hip=(-.478,0,.807)
 for k in SIDES:
  y=k*.11;x=hip[0]+k*.043
  b.bend([(x,y,.801),(x+.031,y,.643),(x-.029,y,.502),(x-.072,y,.422),(x-.041,y,.18)],[.041,.033,.025,.025,.022],'Wicker')
  b.peb((x-.068,y,.422),.033,'Jetty')
  for j in [-1,0,1]:
   b.bend([(x-.039,y,.193),(x+.034,y+.022*j,.187),(x+.115-.017*abs(j),y+.067*j,.169)],.014,'QuayGold')
 def rot(i):return lambda t:bird_angles(t)[i]
 with b.local(hip):
  with b.link('Breast',Z,rot(0),Y):
   b.oval((-.117,0,.011),(.419,.211,.206),'GullFeather')
   for k in SIDES:
    with b.local((-.164,k*.132,.048),roll=-9):
     b.oval(Z,(.336,.108,.165),'ShadedGrey')
     for i in range(4):
      p=(.08-i*.029,k*.048,.098-i*.038)
      b.leaf(p,(-.419+i*.042,k*.025,.101-i*.074),.056,'Nautical'if i<2 else 'ShadedGrey',scale(Y,k),.056)
   b.oval((.169,0,.039),(.181,.142,.186),'RiverMilk')
   # Round off the virtual elbow using an arc of constant 170 mm tangent setbacks.
   # Re-evaluate every arc segment from the hand-authored neck angles, including the Mid mesh.
   count=b.lod(9,6,5)
   def neck_point(t,j):
    _,first,turn,_=bird_angles(t)
    first*=DEG;turn*=DEG
    start=(.229+.321*cos(first),0,.082-.321*sin(first))
    span=.34*cos(.5*turn)*sin(.5*turn/count)/sin(.5*turn)
    for i in range(j):
     a=first+turn*(i+.5)/count
     start=plus(start,(span*cos(a),0,-span*sin(a)))
    return start,span,first+turn*(j+.5)/count
   for j in range(count):
    with b.link('Throat'+str(j+1),Z,lambda t,j=j:neck_point(t,j)[2]/DEG,Y,move=lambda t,j=j:neck_point(t,j)[0],size=lambda t:(neck_point(t,0)[1]/.043,1,1)):
     b.rod2((-.00041,0,0),(.04337,0,0),.066-j*.0092/count,'RiverMilk',.066-(j+1)*.0092/count)
    with b.link('Plume'+str(j+1),Z,move=lambda t,j=j:neck_point(t,j)[0]):
     with b.local(roll=j*32.475,tip=9+21.06*j,yaw=17.166*j):b.oval(Z,.0662-j*.0092/count,'RiverMilk')
   with b.link('NeckRoot',(.229,0,.082),rot(1),Y):
    b.bend([(.229,0,.082),(.31,0,.073),(.403,0,.078),(.467,0,.082),(.555,0,.082)],[.105,.096,.077,.069,.064],'RiverMilk')
    with b.link('NeckTip',(.72,0,.082),rot(2),Y):
     b.oval((.89,0,.082),.0572,'RiverMilk')
     b.bend([(.884,0,.082),(.942,0,.082),(.991,0,.089),(1.087,0,.103),(1.178,0,.082)],[.0567,.0581,.059,.064,.077],'RiverMilk')
     with b.link('Head',(1.178,0,.082),rot(3),Y):
      with b.local((1.178,0,.082)):
       b.oval(Z,(.171,.119,.118),'GullFeather')
       b.oval((-.031,0,.062),(.143,.114,.084),'RiverMilk')
       for k in SIDES:
        b.leaf((.067,k*.107,.065),(-.347,k*.062,.025),.034,'LeadBlack',scale(Y,k),.025)
        b.oval((.081,k*.098,.024),(.037,.026,.036),'QuayGold')
        b.oval((.089,k*.117,.018),(.021,.011,.023),'LeadBlack')
        if b.detail:b.peb((.101,k*.126,.029),.006,'RiverMilk')
       b.rod2((.085,0,-.004),(.498,0,-.016),.063,'LemonPaint',.005)
       b.rod2((.108,0,-.037),(.49,0,-.019),.043,'QuayGold',.005)
def lamp(b):
 b.chamfer((0,0,.103),(1.426,1.275,.21),'BlueStone',.211,.024)
 b.lathe(Z,[(.172,.539),(.28,.564),(.339,.433),(.496,.387),(.539,.343),(.636,.222),(1.533,.141),(1.641,.19),(1.693,.289),(1.734,.444),(1.788,.538),(1.823,.536)],['GreenShut','Brass','Marsh','LeadBlack','DutchGreen','GreenShut','Brass','OldMetal','DutchGreen','GreenShut','Brass'])
 for a in SIDES:
  for k in SIDES:
   b.disc((.331*a,.326*k,2.247),.039,.972,'GreenShut',UP)
   b.rivet((.419*a,.413*k,.193),.043,'Brass',UP)
  b.block((a*.329,0,2.243),(.047,.617,.86),'Glazing',.013)
 b.block((0,.326,2.243),(.587,.027,.838),'Glazing',.006)
 b.lathe(Z,[(2.661,.53),(2.709,.581),(2.762,.586),(2.814,.476),(2.853,.371),(3.051,.184),(3.115,.081),(3.244,.047)],['Brass','GreenShut','LeadBlack','DutchGreen','GreenShut','Brass','LeadBlack'])
 b.peb((0,0,3.231),.088,'Gold')
 with b.link('Lantern',(.0,.0,2.219),lambda t:360*cycle(t),UP):
  b.disc((0,0,2.216),.092,.917,'Brass',UP)
  b.lathe((0,0,2.009),[(0,.069),(.053,.188),(.341,.189),(.466,.123),(.479,.067)],['LemonPaint','BrightWick','LightBulb','Gold'])
  for j in range(5):b.loop((0,0,2.092+j*.068),.189,.012,'Gold',UP)
  b.arc((0,0,2.231),X,Y,.227,.227,.041,'CopperHull',11,169)
  for i in [-1,1]:
   with b.local((0,0,2.232),yaw=i*51):
    b.plate((0,.179,0),(.188,.054,.511),'CopperHull',.084,.012)
    b.disc((0,.131,.217),.023,.144,'Brass',Y)
 for k in SIDES:
  a=.337*k
  b.disc((a,-.393,2.248),.032,.931,'Brass',UP)
  with b.link('Storm'+mark(k),(a,-.393,2.247),lambda t,k=k:113*k*arc(t),UP):
   x=.168*k
   b.plate((x,-.409,2.246),(.321,.051,.797),'Nautical',.032,.013)
   for j in range(6):
    b.block((x,-.439,1.991+j*.106),(.266,.043,.059),'HouseBlue',.009)
   for m in [1.901,2.578]:b.block((k*.211,-.441,m),(.289,.076,.064),'Brass',.013)


def signalpost(b):
 b.chamfer((0,0,.132),(1.072,.978,.264),'StoneFace',.083,.015)
 b.lathe(Z,[(.24,.324),(.324,.377),(.458,.313),(.515,.193),(1.106,.172),(1.244,.139),(2.216,.106),(2.63,.119),(2.68,.137),(3.273,.12),(3.334,.081)],['LeadBlack','EngineBlue','QuayGold','RiverMilk','EngineBlue','RiverMilk','EngineBlue','QuayGold','LeadBlack','Brass'])
 for i in range(4):
  b.disc((0,0,1.351+i*.187),.161-i*.004,.056,'RailRed',UP)
 b.block((0,0,2.571),(1.566,.196,.137),'DutchGreen',.017)
 for k in SIDES:
  x=k*.648
  b.rod2((0,0,2.016),(x,0,2.565),.052,'GreenShut')
  b.disc((x,-.052,2.616),.202,.181,'OldMetal',Y,bev=.022)
  b.disc((x,-.116,2.616),.113,.422,'Brass',Y)
  b.disc((x,.131,2.611),.079,.382,'WornRed',Y)
  # Four timed poses. Rest, warning, invitation and release.
  def arm(t,k=k):return -k*seqkey(t,(0,-72),(.118,0),(.226,0),(.353,44 if k<0 else -72),(.442,44 if k<0 else -72),(.569,-20 if k<0 else 28),(.721,-20 if k<0 else 28),(.833,0),(.936,-72),(1,-72))
  with b.link('Flag'+mark(k),(x,-.224,2.616),arm,Y):
   b.plate((x+.464*k,-.223,2.616),(1.245,.106,.211),'EngineRed'if k<0 else 'SkyTile',.066)
   b.plate((x+.817*k,-.223,2.616),(.208,.117,.219),'RiverMilk',.029)
   b.disc((x,-.268,2.616),.133,.114,'Brass',Y,bev=.012)
   for j in SIDES:b.rivet((x+j*.091,-.324,2.616),.021,'WornRed')
   b.rod2((x,.191,2.616),(x,.19,2.483),.034,'Brass')
  b.disc((.156*k,-.084,.814),.123,.162,'LeadBlack',Y)
  with b.link('Dial'+mark(k),(.156*k,-.194,.814),arm,Y):
   b.disc((.156*k,-.187,.814),.094,.084,'RiverMilk',Y)
   b.block((.193*k,-.237,.814),(.102,.044,.023),'WornRed',.003)
  b.block((.277*k,.309,1.392),(.047,.053,2.308),'Teak2',.009)
 for j in range(8):b.rod2((-.319,.306,.446+j*.274),(.319,.306,.446+j*.274),.026,'Jetty')
 b.block((0,.211,1.862),(.619,.232,.092),'DutchGreen',.013)
 signal(b,(0,0,3.319),'BrightWick',1.283)
def boat_shell(b):
 n=b.lod(54,27,19)
 def waterline(f,h,s,rock):
  return [(2.036*f*cos(t),.433*s*sin(t)*(.552+.448*abs(sin(t))),h+rock*cos(t)**4)for t in graded(0,TAU,n)[:-1]]
 rows=[waterline(*u)for u in [(.862,0,.159,.139),(.897,.028,.413,.148),(.972,.134,.846,.171),(.996,.239,.978,.187),(1,.314,1,.196),(1.008,.328,1.037,.2),(1.01,.369,1.035,.201),(1,.381,.98,.201),(.975,.37,.918,.181),(.952,.196,.827,.17),(.91,.122,.686,.153),(.86,.077,.314,.137)]]
 with b.direct():b.loft(rows,['CopperHull','EngineRed','Bunting','EngineRed','CreamBrick','BoatCream','BoatCream','Jetty','Teak','Teak2','Wicker'],True)
 for k in SIDES:
  b.block((.663*k,0,.288),(.263,.813,.079),'Teak',.012)
  for a in SIDES:b.rivet((.663*k,.281*a,.33),.023,'Brass',UP)
  b.rod2((1.243*k,-.29,.304),(1.243*k,.29,.304),.029,'Jetty')
 b.disc((.127,0,.33),.019,2.343,'Wicker',X,bev=.005)
 b.oval((-.913,0,.352),(.376,.099,.025),'SkyTile')
 b.rod2((1.234,-.107,.33),(1.234,.107,.33),.036,'Caramel')
def canoe(b):
 axis=(0,.426,.874);end=(0,-.129,1.744)
 def swing(t):return 83*arc(t)
 for k in SIDES:
  x=k*1.045
  b.chamfer((x,.343,.059),(.466,1.339,.118),'Jetty',.044,.013)
  b.block((x,.428,.492),(.186,.178,.824),'Marsh',.017)
  b.rod2((x,.854,.113),(x,.441,.816),.064,'GreenShut')
  b.disc((x,.426,.874),.154,.317,'OldMetal',X)
  b.disc((x+.154*k,.426,.874),.106,.083,'Brass',X)
 b.disc((0,.426,.874),.066,2.659,'LeadBlack',X)
 b.block((0,.737,.139),(2.313,.156,.147),'Teak2',.013)
 with b.link('Parallels',axis,swing,X):
  for k in SIDES:
   x=k*1.259
   b.rod((x,axis[1],axis[2]),(x,end[1],end[2]),.141,.139,'Wicker',ref=X,bevel=.013)
   b.disc((x-.131*k,end[1],end[2]),.093,.447,'Brass',X)
   b.block((x,.426,.848),(.211,.167,.263),'RailRed',.01)
  with b.link('Cradles',end,lambda t:-swing(t),X):
   for k in SIDES:b.disc((k*1.045,end[1],end[2]+.104),.048,.216,'Teak',UP)
   with b.local(zoff(end,.195)):
    for k in SIDES:
     x=k*1.045
     b.bend([(x,-.407,.436),(x,-.371,.269),(x,-.229,.139),(x,0,.088),(x,.239,.143),(x,.376,.274),(x,.403,.407)],.043,'Manila')
     b.disc((x,0,.041),.072,.119,'Nautical',UP)
    with b.stationary('Canoe'):
     with b.local((0,0,.091)):boat_shell(b)

