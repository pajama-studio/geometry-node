from canalside import *

def towel(b,x,col,width=.336,depth=.571,sock=False):
 with b.local((x,0,0)):
  if sock:
   b.plate((.009,0,-depth*.449),(.179,.062,depth*.927),col,.053)
   b.plate((-.049,-.002,-depth*.88),(.284,.071,.129),col,.061,.009)
   b.plate((.011,0,-.072),(.217,.083,.111),'RiverMilk',.032)
  else:
   rows=[]
   for i in range(7 if b.detail else 5):
    u=i/(6 if b.detail else 4);w=width*(1-.047*u)
    z=-depth+u*(depth-.017);y=.029*sin(u*TAU-.061)+.023*(1-u)
    rows.append([(w*.5*a,y+.026*c,z)for a,c in [(-.907,-1),(.924,-1),(1,-.55),(1,.63),(.901,1),(-.916,1),(-1,.622),(-1,-.655)]])
   b.loft(rows,[col,'AshWhite']+[col]*(len(rows)-3),True)
  for k in ([-1,1]if not sock else[0]):
   b.block((k*width*.348,0,-.022),(.039,.081,.123),'Wicker',.01)
   b.rivet((k*width*.348,-.041,-.003),.016,'Brass')
def wash(b):
 z=deck(b,2,5.55,1.928,.518)
 top=cabin(b,(-.155,.065,z),3.29,1.423,1.221,'HouseBlue','BoatCream','Cornflower','light',2,3)
 pennypot(b,1.892,.434,z,.121)
 pennypot(b,1.712,-.498,z,.098)
 with b.local((-.164,-.348,top)):
  r=.133;h=1.037;d=1.417
  def shift(t):return 1.189*arc(t)
  for k in SIDES:
   x=d*k
   b.disc((x,.086,h*.5),.051,h+.101,'Jetty',UP)
   b.disc((x,.086,.038),.099,.109,'Brass',UP)
   b.disc((x,0,h),.052,.267,'LeadBlack',Y)
   with b.link('Pulley'+mark(k),(x,0,h),lambda t:-shift(t)/r/DEG,Y):
    b.sleeve((x,0,h),.081,.125,.068,'Bunting',Y)
    b.disc((x,0,h),.069,.112,'Brass',Y)
    b.block((x,0,h),(.227,.052,.037),'Bunting',.008)
  b.rope([(k*d+r*cos(a),0,h+r*sin(a))for k in [1,-1]for a in graded(-pi*.5 if k>0 else pi*.5,pi*.5 if k>0 else pi*1.5,b.lod(20,11,7))],.014,'Manila',9,True)
  with b.link('Washing',Z,move=lambda t:(shift(t),0,0)):
   for i,(x,w,depth,pigment)in enumerate([(-1.122,.398,.557,'RiverMilk'),(-.681,.338,.619,'GreenWall'),(-.343,.197,.396,'EngineRed'),(-.036,.192,.433,'Cornflower')]):
    with b.link('Peg'+str(i+1),(x,0,h-r),lambda t,i=i:8*beat(t,2,i*.14)+3.22*beat(t,4),X):
     with b.local((0,0,h-r)):towel(b,x,pigment,w,depth,i>=2)
 # Spare linen on the warm roof, and a small turned wash tub.
 with b.local((-.228,.482,top)):
  for j,m in enumerate(['WornRed','RiverMilk','DuckEgg']):
   with b.local((0,.001,.047+j*.085),yaw=1+j*3.27):
    b.chamfer(Z,(.657-.043*j,.428-.019*j,.099),m,.067,.031)
    b.block((.209,0,.001),(.044,.44-.019*j,.111),'Cill',.007)
 with b.local((.791,.28,top-.011)):
  b.lathe(Z,[(0,.227),(.026,.234),(.047,.243),(.257,.277),(.285,.288),(.311,.29),(.315,.254),(.234,.246)],['Cill','Brass','Wicker','Brass','Jetty','Jetty','Shallows'])
  b.disc((0,0,.245),.255,.024,'Shallows',UP)
  b.plate((0,-.262,.193),(.223,.083,.29),'RiverMilk',.037)
  for k in SIDES:b.disc((k*.271,-.009,.242),.039,.069,'Brass',X)
def coffee(b):
 z=deck(b,3,4.97,2.279,.541)
 roof=cabin(b,(-.251,.154,z),2.729,1.546,1.713,'RiverMilk','EngineBlue','Nautical','empty',2,1,'door')
 with b.local((-.251,-.619,z)):
  cupboard(b,(0,.221,.121),2.433,.494,.467,'Teak','HouseBlue')
  b.chamfer((0,-.161,.624),(2.687,.424,.084),'Wicker',.053,.012)
  awning(b,(0,-.103,1.564),2.716,.898,'RailRed',14,'Shade',11,box=.201)
  for k in SIDES:
   mug(b,(k*.738,-.173,.667),'RiverMilk'if k==1 else 'Cornflower',1.089)
   b.disc((k*.738,-.174,.676),.151,.022,'BoatCream',UP)
  # Brass urn, side tap, tray and spoons.
  b.lathe((-.083,.212,.645),[(0,.189),(.073,.197),(.104,.144),(.476,.14),(.49,.173),(.526,.174),(.56,.127),(.592,.047),(.626,.043)],['Cill','Brass','CopperHull','Brass','OldMetal','Brass','Gold','Brass'])
  b.bend([(-.083,.09,.862),(-.083,.006,.862),(-.083,-.038,.841),(-.083,-.061,.79)],.014,'Brass')
  for i in range(3):b.disc((.613,.284,.672+i*.034),.165-.007*i,.036,'RiverMilk',UP,bev=.008)
 with b.local((1.439,0,z+.062)):
  stool(b,(.096,-.278,-.06),.477,.219,'HouseBlue')
 vent(b,-1.211,.564,roof,.446)
 with b.local((-.304,-.346,roof)):
  b.block((0,0,.138),(.151,.251,.287),'Cill')
  b.disc((0,0,.409),.372,.117,'Brass',Y,bev=.021)
  b.disc((0,-.048,.409),.325,.059,'CreamBrick',Y)
  with b.local((0,-.091,.415),tip=90,roll=21):
   b.oval(Z,(.161,.235,.063),'Chocolate')
   b.bend([(.039,-.207,.029),(.008,-.091,.06),(-.034,.038,.064),(.017,.212,.031)],.013,'Biscuit')
def postal(b):
 z=deck(b,4,5.287,2.252,.617)
 x=-.176
 h=1.583;L=3.124;W=1.64
 cabin(b,(x,0,z),L,W,h,'RailRed','RiverMilk','Bunting','light',3,3,'door',False)
 with b.local((x,0,z+h)):
  # A daylight shaft for the mail lift with two timber runners and a clear tether from above.
  with b.stationary('HatchRim'):
   for k in SIDES:
    b.chamfer((k*1.073,0,.019),(1.223,1.945,.176),'EngineBlue',.051,.019)
    b.block((0,k*.708,.026),(.912,.531,.168),'Nautical',.018)
    b.block((-.549,k*.454,.115),(2.218,.04,.026),'OldMetal',.005)
    b.block((0,k*.944,.018),(3.319,.094,.096),'Gold',.014)
    b.chamfer((k*.571,.621,.523),(.141,.177,1.393),'Teak2',.024,.01)
    b.rod2((k*.983,.622,.104),(k*.572,.621,.678),.04,'Brass')
   b.block((0,.622,1.192),(1.442,.216,.167),'Teak2',.014)
   b.disc((0,0,1.189),.188,.128,'Brass',Y)
   b.disc((0,.313,1.189),.058,.842,'LeadBlack',Y)
   b.block((0,.285,1.181),(.126,.448,.118),'Nautical',.009)
  # Sliding hatch sinks into the aft hood without a false back.
  with b.link('MailLid',Z,move=lambda t:(-1.087*pulse(t,.02,.208,.791,.964),0,0)):
   for k in SIDES:b.chamfer((0,k*.257,.169),(1.014,.455,.086),'DutchGreen',.044,.009)
   for k in SIDES:b.block((0,k*.401,.213),(.904,.065,.019),'Brass',.005)
   b.chamfer((-.29,.169,.233),(.178,.095,.076),'LeadBlack',.027,.008)
  def lift(t):return .987*pulse(t,.237,.443,.581,.772)
  with b.link('MailHoist',(.154,0,1.196),size=lambda t:(1,1,1-lift(t)/1.387)):
   b.rod2((.154,0,1.192),(.154,0,-.191),.016,'Hemp')
  with b.link('MailBag',(.154,0,-.172),move=lambda t:(0,0,lift(t))):
   with b.local((.123,0,-.817)):
    b.lathe(Z,[(0,.165),(.059,.248),(.152,.278),(.363,.267),(.469,.204),(.55,.083),(.581,.065),(.633,.122),(.65,.132)],['Biscuit','Manila','Manila','Manila','Manila','RailRed','Manila','Manila'])
    b.disc((0,0,.554),.095,.066,'Bunting',UP)
    b.plate((0,-.256,.294),(.323,.041,.208),'RiverMilk',.029)
    for k in SIDES:b.rod2((.139*k,-.278,.361),(0,-.279,.273),.011,'EngineRed')
    b.disc((0,-.28,.278),.028,.019,'RailRed',Y)
 for i in range(3):
  x1=1.785+.053*i
  b.chamfer((x1,-.105,z+.099+.199*i),(.477-.07*i,.578-.043*i,.207),'Wheat',.024,.01)
  b.block((x1,-.105,z+.099+.199*i),(.062,.587-.043*i,.219),'Jetty',.008)

def assemble(b,j):globals()[('bakery','petals','wash','coffee','postal')[j]](b)
def deck(b,i,L=5.231,W=2.224,base=.647):
 hull=['RailRed','DutchGreen','EngineBlue','CopperHull','EngineRed'][i];trim=['BoatCream','QuayGold','Bunting','Cornflower','Nautical'][i]
 with b.stationary('Keel'):
  runabout(b,L,W,hull,trim,base,.825,'Teak',.492,.787)
  for k in SIDES:
   y=k*(W*.5+.017)
   with b.local((0,y,0),yaw=0 if k<0 else 180):
    for a in SIDES:
     if a>0 or i%2==0:tire(b,(a*1.213,0,base-.203),.132)
     else:portlight(b,(a*.943,.003,base-.217),.101,'HouseBlue','Gold')
   bollard(b,L*.396,k*.407,base,.694)
   bollard(b,-L*.434,k*.714,base,.678)
  pennant(b,(L*.44,.013,base),.61,hull if hull!='DutchGreen'else 'Bunting')
  railing(b,-L*.435,-L*.334,W*.386,base,.482)
  signal(b,(-L*.426,-.006,base),'Bunting',.732)
 return base


def loaf(b,p,s=1,m='Ginger'):
 with b.local(p,s=s):
  b.oval(Z,(.106,.208,.086),m)
  if b.detail:
   for i in range(3):
    y=-.081+i*.081
    b.bend([(x,y+x*.393,.086*sqrt(1-(x/.106)**2-((y+x*.393)/.208)**2))for x in graded(-.064,.064,7)],.009,'Wheat')
def bakery(b):
 z=deck(b,0)
 x=-.137
 top=cabin(b,(x,0,z),2.836,1.491,1.516,'BoatCream','RailRed','EngineRed','empty',3,1)
 vent(b,-1.178,.313,top,.693,'EngineRed')
 # The glazed serving sash is hinged on the outer edge. Rolls stay behind the lowered sash.
 with b.local((x,-.91,z+1.334)):
  for side in SIDES:b.block((side*1.301,.081,-.008),(.16,.196,.089),'RailRed',.012)
  b.disc(Z,.052,2.816,'Brass',X)
  with b.link('ServingWindow',Z,lambda t:-77*arc(t),X):
   b.block((0,0,-.374),(2.605,.026,.719),'Glazing',.009)
   for xx in [-1.317,-.458,.458,1.317]:b.block((xx,0,-.382),(.067,.079,.777),'RailRed',.01)
   b.block((0,-.012,-.743),(2.698,.093,.065),'RailRed',.009)
   for k in SIDES:b.rod2((k*.282,-.04,-.741),(k*.281,-.081,-.741),.014,'Brass')
   b.rod2((-.286,-.081,-.741),(.286,-.081,-.741),.019,'Brass')
  b.chamfer((0,.378,-.812),(2.659,.645,.068),'Hazel',.047,.013)
  for j in SIDES:
   tray(b,(.672*j,.38,-.783),1.154,.52)
   for n in range(4 if j>0 else 3):loaf(b,(.672*j+(n-1.5)*.254,.379,-.674),1.06 if j<0 else .959,'Biscuit' if j<0 else 'Caramel')
  for k in SIDES:b.block((k*1.197,.55,-1.003),(.117,.32,.463),'Jetty')
 b.plate((x,-.768,z+.34),(1.156,.067,.322),'RailRed',.132)
 with b.local((x,-.83,z+.343),tip=88):
  with b.local(yaw=72):loaf(b,Z,1.38,'Biscuit')
 for k in SIDES:b.rivet((x+.474*k,-.811,z+.336),.038,'Gold')
 b.block((-.995,.356,z+.402),(.642,.469,.556),'ChimneyIron',.038)
 b.plate((-.995,.112,z+.392),(.51,.048,.328),'Brass',.093)
 b.plate((-.995,.079,z+.392),(.447,.031,.247),'LeadBlack',.077)
 b.disc((-.956,.374,z+1.063),.091,.842,'ChimneyIron',UP)
 b.lathe((.325,.586,z+.569),[(0,.094),(.061,.112),(.208,.124),(.238,.059),(.259,.06)],'RiverMilk')
 pennypot(b,1.598,.552,z,.114)
def rosebox(b,p,c,r=.406):
 with b.local(p):
  b.lathe(Z,[(-.023,.127),(.247,.171),(.261,.192),(.301,.191),(.302,.161)],['CopperHull','ClayPot','ClayPot','Chocolate'])
  for j in range(4):
   with b.local((0,0,.285),yaw=j*138):
    d=r*(1-.157*j)
    b.leaf(Z,(.142,.051,.192),.052,'Leaf',Y,.027)
    b.bend([Z,(.047,.008,.097),(.076,.017,d*.702),(.122,0,d)],.011,'Marsh')
    if j<2 or b.detail:blossom(b,(.122,0,d),.097,c,'QuayGold',5,(.313,-.524,.8))
    else:b.peb((.122,0,d),.085,c)
def petals(b):
 z=deck(b,1,5.462,2.326,.578)
 l=3.152;w=1.969;h=1.351;x=-.106
 with b.local((x,0,z)):
  for k in SIDES:
   y=w*.5*k
   with b.local((0,y,0),yaw=180 if k>0 else 0):
    for i in [-1,0,1]:bay(b,(l/3*i,0,.014),l/3,h-.014,'Marsh','BoatCream',bottom=.316,head=h-.102,posts=1,panes=0,th=.054)
    b.block((0,.405,.143),(l-.138,.651,.296),'Jetty',.02)
    for j in range(4):rosebox(b,((j-1.5)*.682,.394,.281),['Wheat','Poppy','Porcelain','Petal'][(j+2*(k>0))%4],.692 if j==1 else .433)
   with b.local((l*k/2,0,.013),yaw=90*k):
    bay(b,Z,w-.031,h-.008,'SageGreen','BoatCream',style='door' if k>0 else 'light',bottom=.092,head=1.225)
    with b.local((0,0,h-.046),tip=90):
     b.fan([(-.978,0),(.978,0),(0,.587)],-.019,.038,'Glazing')
     for j in SIDES:b.rod2((.981*j,0,0),(0,.585,0),.043,'Brass')
    for j in SIDES:b.block((.969*j,-.017,.677),(.139,.131,1.389),'Marsh',.012)
  peak=h+.609
  b.disc((0,0,peak),.094,l+.243,'Brass',X,bev=.014)
  for k in SIDES:
   with b.local((0,0,peak),yaw=0 if k<0 else 180):
    with b.link('Vent'+mark(k),Z,lambda t:-53*arc(t),X):
     with b.local(tip=28.6):
      for i in [-1,0,1]:
       b.block((l*.333*i,-.62,.043),(l/3-.019,1.142,.034),'Glazing',.003)
       if b.detail:
        for j in range(2):
         a=l*.333*i-.28+j*.141
         b.rod2((a,-.961,.06),(a+.339,-.655,.06),.011 if j==0 else .007,'LightBulb')
      for i in [-1.5,-.5,.5,1.5]:b.block((l/3*i,-.637,.048),(.073,1.113,.067),'CopperHull',.006)
      b.block((0,-1.182,.027),(l+.189,.079,.115),'Marsh',.013)
      b.block((0,-.088,.04),(l+.09,.036,.054),'DutchGreen',.007)
      b.block((0,-.637,.049),(l+.067,.038,.063),'SageGreen',.008)
  for k in SIDES:b.rod2((-l*.532,k*.988,h),(l*.532,k*.988,h),.062,'Marsh')
 rosebox(b,(1.936,.132,z),'Bunting',.553)
 b.chamfer((-2.011,-.249,z+.168),(.583,.547,.373),'Wicker',.034,.012)
 b.chamfer((-2.011,-.249,z+.363),(.586,.565,.087),'Jetty',.042,.01)

