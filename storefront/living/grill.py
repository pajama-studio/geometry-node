"""An open trough, fanning embers, cast iron, an egg roller and a ball griddle."""
from crockery import *
def char(b,j):[skewer,paper,fish,eggroll,fritters][j](b)
def skewer(b):
 pressed(b,.467,.312,.069,'PlumPot',dial=True)
 b.chamfer((0,0,.1),(.447,.29,.087),'IronPan',.023,.006)
 b.chamfer((0,0,.144),(.441,.295,.023),'CoalPan',.025,.005)
 for k in SIDES:
  b.block((k*.202,0,.177),(.022,.283,.071),'IronPan',.004)
  b.plate((0,.139*k,.179),(.419,.022,.087),'Dune',.012,.004)
  b.block((0,.139*k,.22),(.444,.026,.012),'IronPan',.003)
  for r in range(6):b.plate((-.155+.063*r,.15*k,.182),(.031,.006,.011),'Mortise',.005,.001)
 for j in range(3):
  for i in range(7):
   with b.local((-.154+i*.051,j*.071-.071,.161+.005*sin(2*i+j)),yaw=16*cos(i*3-j),tip=-9+3*i):
    b.chamfer(Z,(.047,.067,.041),'CoalPan',.013,.008)
    b.chamfer((0,0,.014),(.05,.053,.012),'GlowAmber' if (i+2*j)%3==0 else 'Brick',.006,.002)
 for j in range(3):
  x=(j-1)*.134;z=.239
  for k in SIDES:b.disc((x,.139*k,z),.022,.03,'Brass',Y)
  with mover(b,'Skewer'+str(j+1),(x,0,z),lambda t,j=j:360*(t+j/3)+12*beat(t,3,j*.272),Y):
   b.rod2((x,-.231,z),(x,.186,z),.0063,'BambooTip')
   b.disc((x,-.213,z),.011,.079,'Chestnut')
   b.disc((x,-.179,z),.012,.015,'Brass')
   for i in range(3):
    y=(i-1)*.073
    with b.local((x,y,z),tip=2*(i-1),roll=46*i+23*j):
     if j==0:
      b.chamfer(Z,(.072,.047,.057),'HoneyPork',.017,.01)
      b.chamfer((0,.021,0),(.057,.01,.039),'Fat',.005,.002)
      b.disc((0,-.029,0),.026,.019,'Chive',Y)
     if j==1:
      b.oval(Z,(.039,.036,.037),'Cinnamon')
      b.loop((0,.006,0),.036,.0049,'Caramel',Y)
      if b.detail:
       for a in range(3):b.peb(((-1+a)*.013,.005,.036-abs(a-1)*.003),.004,'Sesame')
     if j==2:
      b.oval(Z,(.044,.024,.038),['Prawn','Leaf','Curry'][i])
      b.disc((0,.031,0),.032,.021,'BambooTip',Y)
 b.chamfer((0,.189,.224),(.4,.052,.072),'VermilionPan',.02,.008)
def paper(b):
 pressed(b,.439,.488,.049,'CobaltBowl','Gold')
 b.lathe((0,-.049,.047),[(0,.106),(.025,.112),(.048,.157),(.107,.171),(.131,.18),(.142,.174),(.145,.153),(.094,.136)],['IronPan','RedShade','CobaltBowl','BlueTile','Pearl','CobaltBowl','IronPan'])
 for i in range(7):
  with b.local((0,-.049,.14),yaw=i*360/7):
   b.chamfer((.086,0,.0),(.076,.04,.052),'CoalPan',.018,.008)
   with mover(b,'Cinder'+str(i),(.086,0,.026),size=lambda t,i=i:(1,1,.596+.399*beat(t,4,i*.052))):
    b.oval((.086,0,.028),(.033,.017,.0148),'GlowAmber')
 for i in [-1,0,1]:
  x=i*.08
  b.rod2((x,-.202,.191),(x,.105,.191),.006,'IronPan')
 b.rod2((-.152,-.061,.196),(.152,-.061,.196),.006,'IronPan')
 # A scalloped paper fan with radial ribs pivots just behind the grill.
 b.plate((0,.189,.17),(.107,.052,.26),'JadePan',.038,.008)
 p=(0,.16,.219)
 hinge(b,p,.103,.021,Y)
 with mover(b,'PaperFan',p,lambda t:26*beat(t,4),Y):
  b.disc((0,.147,.278),.014,.189,'Bamboo',UP)
  b.disc((0,.136,.388),.092,.011,'Pearl',Y)
  b.oval((0,.141,.447),(.172,.011,.141),'VermilionCloth')
  b.oval((0,.133,.46),(.153,.006,.106),'Pearl')
  b.oval((0,.126,.473),(.066,.006,.061),'VermilionPan')
  for j in range(9):
   a=(j-4)*.219
   v=(.172*sin(1.57*a),.145+.0008*j,.449+.137*cos(1.57*a))
   b.rod2((.0086*(j-4),.1415+.0009*j,.315),v,.0033,'BambooTip')
  b.disc((0,.115,.221),.018,.024,'Gold',Y)
def embossed(b,p,colour='Curry',ink='Miso',cast=False):
 with b.local(p):
  b.oval((-.033,0,0),(.118,.081,.018 if cast else .033),colour)
  for k in SIDES:
   with b.local((.098,.027*k,0),yaw=34*k):
    b.oval(Z,(.066,.031,.011 if cast else .023),colour)
   with b.local((-.013,.066*k,0),yaw=34*k):
    b.oval(Z,(.041,.016,.01 if cast else .019),ink)
  b.oval((-.096,-.024,.013 if cast else .027),(.013,.013,.006),ink)
  b.arc((-.106,0,.008 if cast else .019),X,Y,.051,.064,.004,ink,-74,74)
  if b.detail:
   for i in range(3):
    for j in range(3):
     x=-.034+i*.033;y=(j-1)*.039+.009*(i%2)
     r=.033*sqrt(max(.12,1-((x+.033)/.118)**2-(y/.081)**2))
     b.arc((x,y,r*(.49 if cast else .929)),X,Y,.014,.016,.0028,ink,-93,93,n=9)
def fish(b):
 pressed(b,.431,.323,.077,'VermilionPan',dial=True)
 b.chamfer((0,0,.095),(.396,.263,.051),'IronPan',.041,.009)
 b.chamfer((0,0,.124),(.364,.23,.021),'CoalPan',.055,.004)
 embossed(b,(.007,0,.146))
 p=(0,.128,.209)
 for k in SIDES:
  b.block((k*.182,0,.157),(.025,.222,.079),'IronPan',.007)
  b.block((0,k*.11,.154),(.351,.012,.077),'IronPan',.006)
 for k in SIDES:b.block((.136*k,.128,.145),(.037,.035,.137),'IronPan')
 hinge(b,p,.338,.014)
 with mover(b,'OpenMould',p,lambda t:-112*glide(t),X):
  b.chamfer((0,0,.222),(.387,.271,.041),'IronPan',.043,.009)
  b.chamfer((0,0,.243),(.346,.211,.021),'VermilionPan',.034,.008)
  grab(b,(0,-.087,.252),.105)
  with b.local((.008,0,.205),tip=180):embossed(b,Z,'CoalPan','Nickel',True)
  if b.detail:
   for k in SIDES:
    for i in range(4):b.disc((k*.131,.014+i*.021,.253),.004,.057,'Gold',X,bev=.001)
def eggroll(b):
 b.chamfer((-.066,0,.024),(.487,.312,.048),'JadePan',.032,.01)
 b.chamfer((-.066,0,.052),(.504,.304,.017),'IronPan',.021,.004)
 b.rod2((.171,0,.045),(.304,0,.067),.014,'Brass')
 b.mount2((.235,0,.056),(.425,0,.086),.027,'Chestnut','Gold',.046)
 for k in SIDES:
  b.block((-.066+k*.243,0,.069),(.017,.295,.041),'CoalPan',.006)
  b.block((-.066,k*.135,.078),(.491,.016,.056),'IronPan',.004)
  b.rod2((-.283,k*.133,.114),(.152,k*.133,.114),.009,'Brass')
  for i in SIDES:b.plate((-.066+.212*i,k*.136,.106),(.027,.024,.048),'Gold',.012,.003)
 # Constant-radius spiral on both ends catches the direction of the turn.
 b.chamfer((-.066,0,.062),(.398,.196,.009),'Yuzu',.028,.002)
 p=(-.212,0,.114)
 with mover(b,'PanTravel',p,move=lambda t:(.29*glide(t),0,0)):
  for k in SIDES:
   b.sleeve((p[0],.133*k,p[2]),.0094,.017,.046,'Teak',X,bead=.002)
   b.disc((p[0],.117*k,p[2]),.013,.035,'Brass',Y)
  with mover(b,'RollEgg',p,lambda t:346*glide(t),Y):
   b.disc(p,.047,.198,'Curry',Y,bev=.008)
   b.disc(p,.006,.273,'Brass',Y)
   for k in SIDES:
    b.disc((-.212,.098*k,.114),.042,.006,'Dough',Y,bev=.001)
    pts=[]
    for t in graded(0,1,b.lod(36,23,12)):
     a=2*pi*1.89*t;r=.013+.026*t
     pts.append((-.212+r*cos(a),.101*k,.114+r*sin(a)))
    b.bend(pts,.0026,'Caramel')
   for j in range(4):
    with b.local(p,roll=90*j):b.oval((0,.022*sin(j*3),.045),(.01,.047,.003),'Ochre')
def fritters(b):
 pressed(b,.408,.307,.095,'JadePan',dial=True)
 b.chamfer((0,0,.1),(.414,.313,.016),'CoalPan',.045,.004)
 for k in SIDES:
  for j in range(3):
   x=(j-1)*.123;y=k*.067
   b.sleeve((x,y,.134),.0557,.0592,.06,'IronPan',bead=.002)
   p=(x,y,.162)
   b.disc(p,.006,.119,'Brass',Y)
   with mover(b,'Fritter'+str(2*j+(k+1)//2+1),p,lambda t,j=j,k=k:360*smooth((t-.092*j-.29*(k+1)/2)/.398),Y):
    b.oval(p,.042,'Toffee')
    b.oval((x,y,.185),(.039,.035,.026),'Shoyu')
    b.oval((x,y,.135),(.031,.031,.017),'HoneyPork')
    b.bend([(x+.022*sin(j*2.1),y-.021+j*.007,.205-.005*abs(sin(j*2.1)))for j in range(7)],.0029,'Mochi')
    for i in range(3):
     b.peb((x-.011+i*.01,y-.006+.014*sin(i*2.52),.2064),(.005,.005,.0056),'Leaf')

