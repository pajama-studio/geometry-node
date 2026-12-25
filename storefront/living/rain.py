"""Rainy Day · 25 articulated outdoor scenes. Local Z up, road towards -Y."""
from art import *
from mascots import pet_head,button_eye,sit
P.update(StoneBlue='748594',RainStone='97A0A7',RainEdge='606E78',RainCloud='CED7D8',Citrus='F8B82B',BrickLake='2B5356',Drop='83BFCB',Shallow='588B9B',Bottle='297461',Ripple='C0E5E3',Geranium='D8563E',Lavender='9692AE',Violet='695C89',Marine='24576D',Delft='357CA5',Coat='F7B53C',Apricot='E99859',CatGrey='788587',WetWood='875037',Wax='FFDC85')
DESCRIPTOR=dict(id='LW02',name='Rainy Day',price=3,tagline='The street changes when it rains.',subtitle='25 animated rainy-day miniatures',levels=2,step=3.4,groups=['Seeking shelter','A useful downpour','On the pavement','Between showers','Small neighbours'])
STORIES=[
 ('Last edition','A newsstand winds its striped canopy out along two guide arms.'),
 ('Parasol for two','A café parasol opens above the waiting stools.'),
 ('The flower hatch','A hinged slatted shutter becomes a roof for the flower stall.'),
 ('The fogged stop','A wiper sweeps across a sheltered tram route board.'),
 ('Pleated porch','A folding fabric roof runs out along the two courtyard rails.'),
 ('Barrel diverter','A copper tongue swings the gutter stream between the barrel and drain.'),
 ('Cup to cup','A rain chain feeds its last copper tulip into a stone bowl.'),
 ('Tipping carp','An overbalanced fish empties its mouth into a tiled trough.'),
 ('High water mark','A cork rises with the water and slides the arrow up a graduated gauge.'),
 ('The alley turbine','Five spoon paddles turn under the end of a gutter.'),
 ('The lost button','A button wobbles as runoff sinks through a street drain.'),
 ('One more square','Drops land on a chalk hopscotch board and rings spread across a puddle.'),
 ('Packet boat','A folded paper boat drifts past a half-submerged autumn leaf.'),
 ('Catching pearls','A broad leaf dips under a bead of water and flicks it away.'),
 ('Plink','A drip from a patched roof hits a spoon balanced over a pail.'),
 ('Take it in','A backyard pulley hauls a line of laundry towards the dry end.'),
 ('Upside down','A hinged boot dryer tips a pair of yellow wellies over the grate.'),
 ('Wet weather rack','A slicker and a folded umbrella swing independently from the stand.'),
 ('The dry post','A rising lid uncovers the sloping parcel shelf inside a weatherproof box.'),
 ('The rug wringer','A wet striped mat feeds between two counter-rotating rollers.'),
 ('A dry paw','A cat under a bench reaches out to test the edge of a puddle.'),
 ('Lantern visitor','A reed frog turns to follow a gnat beside a garden lantern.'),
 ('Make way','A duckling leaves the shelter of a cattail and bobs back.'),
 ('The slow crossing','A snail stretches its feelers on a mossy stepping stone.'),
 ('The doorway shake','A small dog shakes rain off its ears beneath a hanging towel.')]
INDEX=[(i+1,i//5,s) for i,s in enumerate(STORIES)]
def build(i,story,l):
 b=Art('Rain'+str(i).zfill(3),l,clip=slug(story[0]))
 globals()['model'+str(i)](b)
 return b
def spread(t):return pulse(t,.05,.377,.648,.971)
def turn(t):return beat(t,2)*14
def shell(b,p,d,m,w=.04,r=.009):
 x,y,z=p;u,v,h=d
 b.block((x,y,z+w/2),(u-.008,v-.008,w),m,r)
 for k in SIDES:
  b.block((x+(u-w)/2*k,y,z+h/2+.004),(w,v-.004,h-.008),m,r)
  b.block((x,y+k*(v-w)/2,z+h/2),(u-w*2+.004,w,h-.015),m,r)
def slab(b,p,d,mat='StoneBlue',r=.044):
 b.chamfer((p[0],p[1],p[2]+d[2]/2),d,mat,r,.009)
def counter(b,w,wood,base,high=1.04):
 b.block((0,.259,high*.5),(w,.666,high-.037),wood,.026)
 b.block((0,.259,.055),(w+.049,.714,.11),'Iron',.015)
 for x in [-w*.448,w*.448]:b.block((x,-.086,high*.51),(.089,.068,high-.085),base,.011)
 b.plate((0,-.076,high*.518),(w-.36,.046,high-.28),base,.025,.01)
 b.plate((0,-.1,high*.518),(w-.44,.016,high-.377),wood,.022,.005)
 b.block((0,.239,high-.016),(w+.169,.803,.08),'Teak',.021)
def uprights(b,w,y,h,m='Pine',z=0,r=.104):
 for k in SIDES:
  x=w*.5*k
  b.block((x,y,(h+z+.024)*.5),(r,r,h-z-.024),m,min(r*.12,.013))
  b.block((x,y,z+.074+(.005 if w in (1.97,2.177,2.189) else 0)),(r+.025,r+.025,.148),'Iron',.011)
  b.block((x,y,h-.114),(r+.022,r+.022,.043),'Brass',.005)
def sill(b,p,d,m='Teak'):
 x,y,z=p;w,v,h=d
 b.block(p,d,m,.011)
 b.block((x,y-v*.499,z-.005),(w-.066,.016,h*.4),'Honey',.006)
def board(b,p,w,h,name='Marine',base='Cream',rows=3):
 x,y,z=p
 b.plate(p,(w,.058,h),name,.034,.006);b.plate((x,y-.031,z),(w-.066,.018,h-.066),base,.022,.004)
 for j in range(rows):
  z1=z+h*.32-(j+.5)*h*.64/rows
  b.block((x,y-.044,z1),(w*.56,.01,min(.025,h*.22/rows)),name,.003)
  if b.detail:b.disc((x-w*.347,y-.044,z1),.014,.012,'Geranium',Y,9,.003)
def squarecanopy(b,w,v,level,front=0):
 y=front+v*.5
 b.block((0,y,level),(w,v,.094),'Rim',.017)
 b.block((0,y,level+.059),(w+.043,v+.047,.052),'Patina',.014)
 b.block((0,front,level-.08),(w-.06,.066,.094),'Paint',.011)
 for k in SIDES:b.block((k*(w*.5-.055),y,level-.068),(.077,v-.084,.075),'Teak',.01)
def model1(b):
 counter(b,2.08,'Marine','Flake')
 uprights(b,1.97,.512,2.482,'Marine');squarecanopy(b,2.393,.926,2.472,-.239)
 b.block((0,.551,1.738),(1.963,.054,1.382),'Teak',.01)
 b.block((0,.508,1.738),(1.796,.053,1.244),'Sea',.007)
 for j in range(2):
  z=1.107+.599*j
  for i in range(4):
   with b.local(((i-1.5)*.417,.299,z+.217),tip=-12):
    b.block(Z,(.367,.048,.471),pick(['Milk','Shell','Oyster','Dune'],i+j),.009)
    b.block((0,-.023,.148),(.288,.014,.055),pick(['Flag','BrickLake','Coffee','Marine'],i),.004)
    b.block((-.064,-.026,.008),(.139,.014,.127),pick(['Rain','Moss','Rose','Teak'],i+j),.003)
    if b.detail:
     for l in range(4):
      b.block((.083 if l<2 else 0,-.029,.059-.078*l),(.119 if l<2 else .257,.014,.014),'Slate',.002)
  b.block((0,.336,z-.025),(1.861,.316,.057),'Chestnut',.011)
  b.block((0,.173,z+.038),(1.862,.044,.13),'Teak',.009)
 for j in range(3):
  b.block((-.429+.008*j,-.006,1.047+j*.042),(.641,.302+j*.003,.047),'Linen'if j==1 else 'Oyster',.01)
 b.block((-.43,-.008,1.135),(.047,.322,.087),'Sisal',.005)
 b.plate((.55,-.004,1.168),(.424,.073,.303),'Marine',.023)
 b.plate((.55,-.051,1.177),(.386,.028,.253),'Honey',.013)
 b.disc((.55,-.072,1.167),.082,.034,'Milk');b.star((.55,-.087,1.167),.07,.013,'Geranium')
 b.disc((0,-.127,.556),.215,.05,'Cream');b.star((0,-.156,.556),.18,.024,'Geranium')
 y0=-.142;z0=2.332
 p=(0,y0,z0)
 with b.moving('CanvasRoll',p,lambda t:-293*spread(t),X):
  b.disc(p,.097,2.255,'Wheat',X,24)
  for k in SIDES:b.disc((k*1.11,y0,z0),.109,.054,'Brass',X)
 for k in SIDES:
  x=1.067*k
  b.block((x,y0,2.377),(.066,.20,.236),'Rim',.008)
  b.rod2((x,y0,z0-.028),(x,y0-1.168,z0-.318),.026,'Iron')
  b.rod2((x,y0-.012,2.447),(x,y0-.512,z0-.154),.019,'Brass')
  b.peb((x,y0-1.168,z0-.318),.036,'Gold')
 # The roll stays put. Fabric grows only in its extension direction.
 move=lambda t:.845*spread(t)
 with b.moving('Canvas',p,size=lambda t:(1,1+move(t)/.271,1+move(t)/.271)):
  for i in range(11):
   x=(i-5)*.186
   b.rod((x,y0,z0),(x,y0-.271,z0-.0673),.186,.028+.003*(i%2),('RedShade'if i%2==0 else 'Canvas'),ref=UP,bevel=.004)
 with b.moving('Batten',(0,y0-.271,z0-.0673),move=lambda t:(0,-move(t),-.2483*move(t))):
  b.disc((0,y0-.271,z0-.0673),.034,2.238,'Teak',X)
  for i in range(11):
   x=(i-5)*.186;col=('RedShade'if i%2==0 else 'Canvas')
   b.plate((x,y0-.282,z0-.129),(.1854,.035,.145),col,.038)
   b.disc((x,y0-.284,z0-.161),.091,.032,col,Y,16,.004)
def model2(b):
 slab(b,Z,(.671,.671,.06),'Iron',.145)
 b.disc((0,0,.085),.252,.11,'Sea',UP,20)
 b.disc((0,0,1.263),.042,2.51,'Teak',UP)
 b.disc((0,0,.836),.536,.074,'Teak',UP,26)
 b.disc((0,0,.789),.468,.054,'Honey',UP,26)
 for i,a in enumerate((-.66,1.13,3.616)):
  x,y=.761*cos(a),.761*sin(a)
  for k in range(3):
   u,v=cos(k*TAU/3),sin(k*TAU/3)
   b.disc((x+.191*u,y+.191*v,.018),.026,.036,'Brass',UP,9)
   b.rod2((x+.191*u,y+.191*v,.016),(x+.138*u,y+.138*v,.456),.023,'Rim')
  b.disc((x,y,.47),.227,.07,'Teak2',UP,20)
  b.disc((x,y,.514),.214,.036,'Vermilion'if i else 'Honey',UP,20)
  b.loop((x,y,.19),.171,.016,'Brass',UP)
 b.disc((0,0,2.486),.069,.145,'Brass',UP)
 b.oval((0,0,2.586),(.068,.068,.067),'Teak')
 pivot=(0,0,2.505)
 with b.moving('Canopy',pivot,size=lambda t:(.24+.76*spread(t),.24+.76*spread(t),2.25-1.23*spread(t))):
  count=12
  for i in range(count):
   a=i*TAU/count
   b.rod2((0,0,2.47),(1.103*cos(a),1.103*sin(a),2.027),.014,'Honey')
   b.peb((1.102*cos(a),1.102*sin(a),2.026),.024,'Brass')
   # Individual bent fabric sectors with a low scalloped hem. Solid along radial length.
   loops=[]
   for t in [.035,.43,.83,1.]:
    def point(u,z):
     ang=a+(u-.003)*TAU/count
     return (cos(ang)*1.102*t,sin(ang)*1.102*t,2.502-.458*t+.059*sin(pi*t)-.049*t**4*sin(pi*u)+z)
    loops.append([point(u,-.018) for u in (-.002,.5,1.006)]+[point(u,.0)for u in (1.006,.5,-.002)])
   faces=[]
   for k in range(len(loops)-1):
    for j in range(6):
     f=k*6+j;u=k*6+(j+1)%6;faces.append((f,u,u+6,f+6))
   faces.extend([(5,4,1,0),(4,3,2,1),(18,19,22,23),(19,20,21,22)])
   b.raw([v for L in loops for v in L],faces,'Canvas'if i%2 else 'Sea',soft=True)
 with b.moving('Lock',(0,0,1.426),move=lambda t:(0,0,.657*spread(t))):
  b.disc((0,0,1.426),.061,.139,'Gold',UP)


def model3(b):
 counter(b,2.264,'Fir','Patina',.815)
 uprights(b,2.177,-.072,2.557,'Fir')
 uprights(b,2.189,.537,2.536,'Fir')
 squarecanopy(b,2.477,.92,2.569,-.206)
 b.block((0,.572,1.592),(2.118,.061,1.783),'Wedge',.019)
 b.block((0,.3,1.39),(2.164,.529,.068),'Teak',.008)
 for j in range(4):
  x=(j-1.5)*.487
  sprig(b,(x,.146,.839),.79+.135*(j%2),['Petal','Peony','Milk','Amber'][j],['Teak','Sea','Clay','Glaze'][j],j)
  sprig(b,(x,.245,1.424),.782,['Wheat','Petal','Shell','Peony'][j],['Teak','Cream','Clay','Sea'][j],6+j)
 for i in range(3):
  b.rod2(((i-1)*.526,-.116,.338),((i-1)*.526,-.116,.555),.012,'Honey')
  blossom(b,((i-1)*.526,-.124,.546),.108,'Porcelain',count=6)
 y=-.181;z=2.391
 b.disc((0,y,z),.046,2.329,'Rim',X)
 with b.moving('FlowerHatch',(0,y,z),lambda t:-(3+71*spread(t)),X):
  for j in range(8):
   b.block((0,y,z-.098-j*.176),(2.117,.066,.174),pick(['Teal','Fir','Fir'],j),.012)
  for side in SIDES:
   b.block((side*.968,y-.036,z-.713),(.077,.063,1.406),'Rim',.013)
   b.disc((side*.968,y-.069,z-1.317),.019,.02,'Gold')
  b.plate((0,y-.060,z-.717),(.849,.066,.595),'Milk',.079)
  b.rod2((0,y-.099,z-.926),(0,y-.099,z-.613),.012,'Pine')
  b.leaf((0,y-.098,z-.862),(.187,y-.09,z-.779),.05,'Leaf')
  b.leaf((0,y-.098,z-.832),(-.181,y-.09,z-.751),.046,'Ivy')
  blossom(b,(0,y-.107,z-.607),.146,'Poppy')
  b.block((0,y-.016,z-1.414),(2.159,.094,.054),'Honey',.01)
 for k in SIDES:
  b.disc((k*1.116,y,z),.092,.086,'Brass',X)
  b.block((k*1.108,-.152,z),(.115,.161,.136),'Gold',.006)
def model4(b):
 uprights(b,2.331,.313,2.455,'Marine',0,.127)
 squarecanopy(b,2.652,1.38,2.461,-.853)
 b.block((0,.354,1.462),(2.281,.051,1.892),'SlateBlue',.01)
 for z in (.531,2.29):b.block((0,.266,z),(2.391,.122,.106),'Marine',.011)
 # Tram map formed from enamel plates with raised brass stops.
 b.plate((0,.264,1.591),(1.922,.169,1.104),'Wheat',.063)
 b.plate((0,.174,1.591),(1.818,.038,1.033),'Shell',.041)
 for j,mat in enumerate(['Sea','RedShade','Ochre']):
  z=1.335+j*.242
  pts=[(-.761,.149,z),(-.348+.106*j,.149,z),(-.192+.106*j,.149,z+.148),(.722,.149,z+.148)]
  b.bend(pts,.023,mat)
  for k in [0,1,3]:b.disc(pts[k],.042,.054,'Brass',Y,12)
  for k in range(3):
   b.disc((.12+.182*k,.144,z+.148),.041,.056,mat)
   b.disc((.12+.182*k,.115,z+.148),.022,.01,'Milk',Y,9,.002)
 b.plate((0,.105,1.591),(1.846,.011,1.039),'Glazing',.042,.002)
 for side in SIDES:
  b.block((side*.91,.103,1.591),(.047,.044,1.058),'Marine',.004)
  b.block((0,.101,1.591+.515*side),(1.841,.046,.047),'Marine',.005)
  b.block((side*.724,.221,.494),(.116,.329,.091),'Iron',.01)
  b.block((side*.724,-.092,.251),(.112,.45,.45),'Rim',.018)
  b.block((side*.724,-.092,.044),(.213,.54,.088),'Iron',.016)
 for i in range(5):b.block((0,-.33+i*.132,.489),(2.101,.128,.082),'Teak'if i%2 else 'Teak2',.014)
 p=(0,.061,1.04)
 b.disc((0,.119,1.04),.086,.246,'Rim')
 def swing(t):return -52+104*pulse((t*2)%1,.087,.427,.564,.898)
 with b.moving('Wiper',p,swing,Y):
  b.rod2(p,(0,.054,1.752),.018,'Brass')
  b.disc((0,.029,1.04),.05,.068,'Gold')
  b.block((0,.075,1.66),(.053,.036,.632),'Iron',.012)
  b.block((0,.085,1.667),(.034,.029,.617),'Coffee',.006)
 b.block((0,-.877,2.37),(.681,.057,.188),'Cream',.011)
 for x in [-.178,.178]:b.disc((x,-.914,2.373),.061,.038,'BrickLake')
 b.plate((0,-.915,2.377),(.206,.029,.118),'Glaze',.021,.004)
def model5(b):
 for y in (-.991,.986):
  uprights(b,2.316,y,2.51,'Teak',0,.128)
  b.block((0,y,2.349),(2.456,.114,.194),'Teak',.017)
  b.block((0,y,2.246),(2.364,.086,.057),'Brass',.01)
  for k in SIDES:
   b.rod((k*1.161,y,1.936),(k*.756,y,2.356),.091,.085,'Teak',bevel=.009)
   b.disc((k*1.157,y-.075,2.341),.031,.043,'Brass')
 for k in SIDES:
  b.block((k*1.157,0,2.474),(.136,2.361,.164),'Fir',.012)
  b.disc((k*1.066,0,2.507),.036,2.239,'Iron')
  for y in [-1.034,1.014]:b.block((k*1.094,y,2.5),(.188,.099,.099),'Brass',.012)
 depth=lambda t:.059+.224*spread(t);start=.865;z=2.538
 for j in range(7):
  y=start-.059*j
  with b.moving('Guide'+str(j),(0,y,z),move=lambda t,j=j:(0,-j*(depth(t)-.059),0)):
   b.disc((0,y,z),.016,2.214,'Brass',X)
   for k in SIDES:b.disc((k*1.062,y,z-.026),.051,.045,'Brass')
  if j==6:break
  # Height follows the horizontal extension of a fixed-length panel.
  sag=lambda t:math.sqrt(.187**2-(.5*depth(t))**2)
  with b.moving('Pleat'+str(j),(0,y,z),move=lambda t,j=j:(0,-j*(depth(t)-.059),0),size=lambda t:(1.,depth(t)/.059,sag(t)/sag(0))):
   for k in (-1,1):
    p=(0,y-.0295,z-sag(0));q=(0,y-.0295-k*.0295,z)
    b.rod(p,q,2.028+.002*k,.0085,'Canvas'if j%2 else 'Tangerine',ref=Y)


def drip(b,key,p,h,loops=2,phase=0,r=.031,face='Drop',step=None,travel=(0,0)):
 # Grow near a lip, accelerate on release, flatten at impact, then return inside the source.
 u=step or (lambda t:(loops*t+phase)%1)
 f=lambda t:clamp((u(t)-.28)/.413)
 def size(t):
  a=u(t)
  v=.056+.944*pulse(a,.027,.255,.695,.776)
  return (v,v,v*(.86+.48*pulse(a,.209,.333,.633,.691)))
 with b.moving(key,p,move=lambda t:(travel[0]*f(t),travel[1]*f(t),-h*f(t)**2),size=size):
  b.lathe(p,[(-r,r*.32),(-r*.72,r*.79),(-r*.11,r),(.66*r,.74*r),(1.74*r,r*.137)],face,b.lod(11,7,6))
def ringwave(b,key,p,r,loops=2,phase=0,step=None):
 u=step or (lambda t:(loops*t+phase)%1)
 # The ripple emerges from just below the water surface and sinks back out at the end.
 a=lambda t:.094+.906*clamp((u(t)-.19)/.676)*(1-smooth((u(t)-.876)/.123))
 with b.moving(key,p,move=lambda t:(0,0,-.013+.014*pulse(u(t),.16,.246,.764,.86)),size=lambda t:(a(t),a(t),.8)):
  b.loop(p,r,min(r*.056,.0091),'Ripple',UP,b.lod(28,16,12))
def trough(b,p,d=(1.166,.811,.261),wall='Sea',shade='Shallow',edge=.057):
 x,y,z=p;w,v,h=d
 shell(b,p,d,wall,edge,.009)
 slab(b,(x,y,z+.053),(w-1.94*edge,v-1.93*edge,h-.119),shade,.041)
 return z+h-.066
def post(b,x=.0,y=.24,h=2.02,arm=.56,m='WetWood',end='Honey'):
 b.block((x,y,h/2+.012),(.106,.111,h-.024),m,.012)
 slab(b,(x,y,0),(.286,.247,.093),'StoneBlue')
 b.block((x,y,.123),(.126,.132,.113),'Rim',.012)
 b.block((x,y-arm*.5+.067,h-.056),(.122,arm+.236,.114),end,.014)
 b.rod((x,y-.019,h-.475),(x,y-arm*.67,h-.046),.062,.08,m,ref=X,bevel=.009)
 b.disc((x+.062,y,h-.051),.025,.016,'Brass',X)
def tap(b,p):
 x,y,z=p;b.disc((x,y,z),.053,.112,'Brass')
 b.bend([(x,y-.033,z),(x,y-.108,z),(x,y-.14,z-.016),(x,y-.16,z-.054),(x,y-.16,z-.105)],.027,'Gold')
 b.disc((x,y-.16,z-.105),.034,.038,'Brass',UP)
 b.disc((x,y-.078,z+.047),.016,.115,'Brass',UP)
 b.disc((x,y-.078,z+.093),.022,.125,'Geranium',X)
def model6(b):
 # A pivot sits over the gap between the saved water and the drain.
 slab(b,Z,(1.59,.926,.092),'RainStone',.109)
 b.block((0,.357,1.158),(.146,.14,2.186),'Fir',.011)
 for z in (1.757,2.089):
  b.block((0,.181,z),(.119,.379,.096),'Brass',.01)
  b.disc((0,.0,z),.117,.076,'Gold',UP)
 b.disc((0,0,2.026),.096,.812,'Oxide',UP)
 b.mount((0,0,2.41),.069,.123,.067,'Brass',UP)
 b.disc((0,0,1.649),.105,.051,'Brass',UP)
 b.disc((0,0,1.62),.077,.017,'Iron',UP)
 b.disc((0,0,1.462),.034,.813,'Brass',Y)
 b.block((0,-.338,1.461),(.132,.124,.146),'Teak',.012)
 b.block((0,-.334,.774),(.098,.093,1.385),'Fir',.014)
 b.disc((0,-.413,1.462),.059,.034,'Brass')
 def angle(t):return -28+56*pulse(t,.17,.314,.649,.801)
 with b.moving('Diverter',(0,0,1.462),angle,Y):
  b.block((0,0,1.48),(1.084,.216,.053),'Oxide',.013)
  for k in SIDES:b.block((0,k*.115,1.513),(1.079,.036,.097),'Brass',.008)
  b.block((0,-.203,1.454),(.332,.041,.052),'Gold',.01)
  b.disc((.145,-.244,1.453),.031,.119,'Geranium')
 b.disc((0,0,1.574),.022,.129,'Drop',UP,10)
 x=-.43
 b.lathe((x,0,.091),[(0,.251),(.049,.283),(.18,.302),(.326,.325),(.508,.324),(.767,.285),(.821,.289),(.835,.277),(.835,.244),(.654,.231)],'Teak',b.lod(24,15,12))
 for z,r in ((.176,.293),(.456,.329),(.796,.297)):
  b.disc((x,0,z),r,.064,'Rim',UP,b.lod(28,16,12))
  for dx in [-.059,.059]:b.nail((x+dx,-r+.004,z),.011)
 b.disc((x,0,.874),.266,.069,'Shallow',UP,24)
 tap(b,(x,-.319,.349))
 slab(b,(.447,0,.091),(.551,.571,.056),'Iron')
 for j in range(6):
  b.block((.232+.087*j,0,.138),(.05,.546,.065),'RainEdge',.011)
 for x,key,h,a in [(-.473,'BarrelFeed',.362,0),(.473,'DrainFeed',1.124,1)]:
  v=lambda t,a=a:.034+.966*max(0,angle(t)*(-1 if not a else 1)/28)**5
  with b.moving(key,(x,0,1.27),move=lambda t,f=v,a=a:((.47 if not a else -.47)*(1-f(t)),0,.184*(1-f(t))),size=lambda t,f=v:(f(t),f(t),f(t))):
   b.rod2((x,0,1.291),(x,0,1.26-h),.022,'Drop',.015)
 ringwave(b,'BarrelRing',(-.459,0,.908),.16,step=lambda t:clamp(((t-.804)%1)/.369))
def model7(b):
 post(b,.0,.451,2.274,.61,'Fir')
 y=-.118
 b.disc((0,y,2.156),.063,.097,'Brass',UP)
 b.disc((0,y,1.382),.011,1.526,'Oxide',UP)
 for j in range(5):
  z=1.89-.313*j
  b.lathe((0,y,z),[(-.094,.029),(-.059,.043),(.025,.104),(.059,.122),(.069,.125),(.068,.104),(.031,.09),(-.056,.028)],'Brass')
  b.loop((0,y,z+.055),.12,.009,'Gold',UP)
  b.disc((0,y,z+.028),.095,.028,'Shallow',UP)
  if j<4:
   b.loop((0,y,z-.171),.082,.008,'Oxide',Y if j%2 else X)
   drip(b,'Bead'+str(j),(.011,y-.028,z-.102),.167,3,-j*.155,.018)
 b.lathe((0,y,0),[(0,.191),(.085,.216),(.109,.333),(.231,.41),(.279,.417),(.298,.399),(.293,.359),(.18,.278)],'StoneBlue',26)
 b.disc((0,y,.218),.344,.083,'Shallow',UP,26)
 drip(b,'LastDrop',(.0,y,.551),.295,3,-.62,.03)
 ringwave(b,'Pool',(0,y,.259),.305,3,-.62-.469)
def model8(b):
 h=trough(b,(0,-.081,0),(1.544,.957,.239),'Delft')
 for j in range(9):b.plate(((j-4)*.16,-.565,.121),(.148,.034,.132),'Milk'if j%2 else 'Marine',.011)
 post(b,-.36,.546,1.425,.63,'Teak')
 b.block((-.352,.341,.106),(.129,.456,.089),'Marine',.012)
 for y in (-.317,.149):
  b.block((0,y,.381),(.104,.088,.674),'Teak',.012)
  b.disc((0,y,.668),.095,.123,'Brass')
 b.disc((0,-.082,.674),.039,.696,'Rim')
 b.disc((-.393,-.081,1.302),.052,.109,'Oxide',UP)
 u=lambda t:(t*2)%1
 tip=lambda t:-8+50*pulse(u(t),.355,.527,.719,.925)
 with b.moving('Carp',(0,-.081,.674),tip,Y):
  b.oval((-.019,-.08,.692),(.424,.151,.131),'Geranium')
  b.peb((-.095,-.072,.779),(.213,.085,.094),'Tangerine')
  b.loop((.373,-.08,.704),.113,.022,'Brass',X)
  b.disc((.372,-.08,.704),.105,.046,'Coffee',X)
  for k in SIDES:
   b.leaf((-.353,-.081,.693),(-.517,-.08,.693+k*.169),.075,'Gold')
   b.oval((.237,-.08+k*.119,.742),(.045,.034,.048),'Wheat')
   b.peb((.244,-.08+k*.146,.742),.021,'Coffee')
   for j in range(3):
    b.peb((-.216+j*.056,-.08+.139*k,.694),(.044,.018,.051),'Wheat'if j%2 else 'Tangerine')
 drip(b,'Supply',(-.391,-.084,1.249),.585,2,phase=.334,r=.026)
 drip(b,'Pour',(.314,-.08,.454),.289,step=lambda t:clamp((u(t)-.385)/.346),r=.045)
 ringwave(b,'Splash',(.32,-.079,h),.253,2,-.404)
def model9(b):
 slab(b,Z,(.737,.692,.093),'Rim')
 b.disc((-.074,0,.139),.252,.122,'Brass',UP)
 b.mount((-.074,0,.728),.196,.21,1.117,'Glazing',UP,26)
 b.mount((-.074,0,1.282),.18,.241,.069,'Gold',UP,24)
 b.lathe((-.074,0,1.274),[(0,.202),(.118,.311),(.146,.344),(.156,.346),(.156,.32),(.029,.154),(0,.151)],'Sea',24,True,False)
 b.block((.273,.098,.734),(.108,.095,1.317),'Teak',.011)
 b.block((.274,.022,.711),(.124,.079,1.076),'Oyster',.011)
 for j in range(16):
  b.block((.254 if j%5 else .272,-.021,.245+.0634*j),(.104 if j%5==0 else .062,.012,.012),'Marine'if j%5 else 'Geranium',.002)
 b.disc((.164,-.152,.722),.014,1.238,'Brass',UP);b.block((.162,-.077,.158),(.047,.229,.052),'Brass')
 b.block((.188,-.051,1.311),(.074,.246,.056),'Teak',.006)
 lev=lambda t:.725*cycle(t)
 with b.moving('Waterline',(-.074,0,.188),size=lambda t:(1,1,1+lev(t)/.134)):
  b.disc((-.074,0,.255),.197,.134,'Shallow',UP,24,0)
 with b.moving('Float',(-.074,0,.322),move=lambda t:(0,0,lev(t))):
  b.disc((-.074,0,.345),.153,.047,'Cork',UP,24)
  b.disc((-.074,0,.378),.079,.036,'Gold',UP)
  b.disc((.164,-.152,.349),.026,.082,'Brass',UP)
  b.plate((.225,-.152,.349),(.144,.043,.042),'Red',.017)
  b.disc((.314,-.151,.35),.036,.03,'Red')
def model10(b):
 h=trough(b,(0,0,0),(1.475,.811,.196),'StoneBlue')
 for y in (-.309,.316):
  b.block((.091,y,.431),(.094,.079,.712),'Fir',.011)
  b.disc((.09,y,.676),.108,.104,'Rim')
  b.rod((.078,y,.507),(-.211,y,.154),.069,.053,'Teak',ref=Y,bevel=.005)
  b.rod((.089,y,.507),(.324,y,.155),.064,.054,'Teak',ref=Y,bevel=.005)
 post(b,-.469,.541,1.525,.564,'Teak')
 b.rod2((-.474,.02,1.471),(-.296,0,1.359),.066,'Oxide')
 b.disc((-.28,0,1.331),.075,.144,'Brass',UP)
 b.rod2((-.281,0,1.278),(-.268,.0,h),.027,'Drop',.017)
 p=(.091,0,.676)
 with b.moving('SpoonWheel',p,lambda t:-720*t,Y):
  b.disc(p,.037,.861,'Gold')
  b.disc(p,.105,.444,'Teak')
  for k in SIDES:
   b.loop((p[0],k*.184,p[2]),.344,.018,'Honey')
   b.disc((p[0],k*.412,p[2]),.061,.064,'Brass')
   b.disc((p[0],k*.45,p[2]),.028,.018,'Teak',Y,6,0)
  for i in range(5):
   with b.local(p,roll=i*72):
    for k in SIDES:b.rod2((0,.172*k,.079),(0,.172*k,.431),.023,'Teak')
    b.block((0,0,.399),(.049,.414,.108),'Patina',.009)
    b.block((.048,0,.435),(.105,.407,.035),'Sea',.01)
    for k in SIDES:b.block((.036,k*.199,.40),(.092,.026,.087),'Fir',.007)
 ringwave(b,'Riffle',(-.284,0,h),.223,4)


def puddle(b,p,w=.55,v=.4,seed=0):
 # A shallow water film with cambered edges. Irregular but simple plan.
 x,y,z=p;n=b.lod(42,24,14)
 rim=[]
 for j in range(n):
  a=TAU*j/n
  r=1+.135*cos(3*a+seed)+.087*sin(5*a-.5*seed)
  rim.append((cos(a)*w*r,sin(a)*v*r))
 loops=[]
 for h,q in [(-.006,.97),(.001,1),(.014,.972),(.017,.838),(.017,.13)]:
  loops.append([(x+u*q,y+d*q,z+h)for u,d in rim])
 vs=[v for loop in loops for v in loop]+[(x,y,z-.006),(x,y,z+.017)]
 f=[]
 for j in range(n):
  k=(j+1)%n
  for p0 in range(len(loops)-1):
   r=n*p0;f.append((r+j,r+k,r+n+k,r+n+j))
  o=(len(loops)-1)*n
  f.extend([(n*len(loops),k,j),(n*len(loops)+1,j+o,k+o)])
 b.raw(vs,f,'Shallow')
 if b.detail:
  for j in range(2):
   b.arc(p[:2]+(z+.016,),X,Y,w*(.684+j*.08),v*(.684+j*.08),.0046,'Mist',64+j*11,121-j*5,9)
 return z+.017
def paver(b,w,v,cols,rows):
 slab(b,Z,(w-.038,v-.036,.052),'RainEdge')
 for r in range(rows):
  for i in range(cols):
   x=(i-(cols-1)/2)*w/cols;y=(r-(rows-1)/2)*v/rows
   slab(b,(x,y,.051),(w/cols-.007,v/rows-.007,.048),pick(['StoneBlue','RainStone','RainStone','StoneBlue','RainEdge'],i+3*r),.019)
 return .099
def model11(b):
 slab(b,Z,(1.173,.971,.12),'RainEdge',.064)
 slab(b,(0,0,.114),(1.023,.782,.036),'Iron')
 slab(b,(0,0,.144),(.886,.653,.023),'Night')
 for j in range(9):b.block(((j-4)*.099,0,.168),(.051,.645,.062),'Rim'if j%2 else 'Iron',.009)
 for k in SIDES:
  b.block((k*.449,0,.171),(.06,.771,.079),'Rim',.009)
  b.block((0,k*.332,.171),(.869,.071,.076),'Iron',.01)
  for y in (-.324,.324):b.disc((k*.455,y,.214),.022,.019,'Brass',UP,8)
 for j in range(3):
  x=(j-1)*.201+.048
  with b.moving('Runoff'+str(j),(x,0,.173),move=lambda t,j=j:(0,.125*beat(t,j+2,j/7),-.008*cycle(t,4))):
   b.oval((x,0,.171),(.018,.141,.017),'Drop',n=12,l=4)
 with b.moving('Button',(.132,-.022,.215),lambda t:6*beat(t,5)*pulse(t),axis=X,move=lambda t:(.039*cycle(t),.131*beat(t),.005*cycle(t,3))):
  b.disc((.132,-.022,.218),.103,.045,'Geranium',UP,20)
  b.loop((.132,-.022,.238),.078,.008,'Wheat',UP)
  for x in SIDES:
   for y in SIDES:b.disc((.132+.027*x,-.022+.027*y,.239),.011,.009,'Coffee',UP,9,.002)
 b.leaf((-.356,.293,.193),(-.224,.053,.198),.053,'Citrus',UP,.018)
 b.rod2((-.361,.298,.196),(-.223,.052,.204),.006,'BarkDark')
def model12(b):
 h=paver(b,1.57,2.163,3,4)
 # Six hand-chalked landing squares, the last stroke partly covered by rain.
 for i,(x,y) in enumerate([(0,-.774),(-.203,-.363),(.2,-.363),(0,.041),(-.202,.446),(.204,.451),(0,.858)]):
  with b.local((x,y,h+.003),yaw=(-1.0,1.25,-1.01,.645,-1.7,1.15,-2.05)[i]):
   path=[(-.176,-.177,.0),(.177,-.174,.001),(.177,.167,.0),(-.176,.173,.001)]
   for k in range(4):b.rod2(path[k],path[(k+1)%4],.0094,'Chalk'if i%3 else 'Wheat')
   codes=('bc','abged','abgcd','fgbc','afgcd','afegcd','abc')
   Pts=dict(a=(-1,1,1,1),b=(1,1,1,0),c=(1,0,1,-1),d=(1,-1,-1,-1),e=(-1,-1,-1,0),f=(-1,0,-1,1),g=(-1,0,1,0))
   for letter in codes[i]:
    u,v,a,e=Pts[letter]
    b.rod2((.051*u,.1*v,.0),(.051*a,.1*e,.002),.011,'Milk')
 z=puddle(b,(.24,-.072,h),.413,.634,3)
 for k,(x,y)in enumerate([(0,-.046),(.361,.183),(.296,-.364)]):
  drip(b,'Shower'+str(k),(x,y,.736),.636,2,k*.31,.02)
  ringwave(b,'Scatter'+str(k),(x,y,z),.164,2,k*.31-.472)
 b.rod2((-.611,.034,h+.022),(-.517,.157,h+.024),.024,'Chalk')
def model13(b):
 h=paver(b,1.79,1.38,4,3)
 z=puddle(b,(.0,0,h),.716,.501,1.234)
 # Folded ends and a two-tone raised centre form a paper boat.
 with b.moving('PaperHull',(0,0,z),rot=lambda t:12*beat(t),axis=UP,move=lambda t:(-.153*beat(t),.078*beat(t,2),.004*cycle(t,4))):
  with b.moving('Rock',(0,0,z),lambda t:6*beat(t,3),X,par='PaperHull'):
   with b.local((0,0,z)):
    b.chamfer((0,0,.026),(.431,.199,.076),'Cream',.034)
    for side in SIDES:
     with b.local((0,.101*side,.038),tip=-side*13):
      with b.at(tilt=pi*.5):
       b.fan([(.0,.084),(-.325,.135),(-.167,-.021),(.169,-.021),(.326,.136)],-.011,.021,'Porcelain'if side==-1 else 'Milk')
      b.rod2((-.297,0,.123),(.001,0,.073),.007,'Flag')
      b.rod2((.299,0,.126),(0,0,.076),.007,'Flag')
    for side in SIDES:
     b.rod((.135*side,0,.025),(.309*side,0,.164),.237,.025,'Oyster',ref=(1,0,.1),bevel=.006)
    with b.at(tilt=pi*.5):
     b.poly([(-.145,.033),(.147,.033),(.006,.367)],-.028,.056,'Wheat')
    b.star((.004,-.038,.193),.069,.016,'Poppy')
 b.leaf((.374,-.277,z),(.481,-.029,z),.068,'Tangerine',UP,.017)
 b.rod2((.361,-.314,z+.01),(.457,-.068,z+.024),.006,'BarkDark')
 ringwave(b,'RainCircle',(-.312,.231,z),.128,3)
def model14(b):
 b.lathe(Z,[(0,.155),(.047,.175),(.304,.215),(.315,.247),(.39,.247),(.394,.202),(.279,.164)],'Clay',22)
 b.disc((0,0,.351),.211,.045,'Cork',UP,20)
 b.loop((0,0,.307),.219,.012,'Cream',UP)
 b.rodcurve([(0,.0,.336),(-.082,.023,.736),(-.094,.006,.821),(.003,0,1.04)],(.025,.019),'Pine')
 for j in range(4):
  a=(j+.41)*1.349
  v=(.32*cos(a),.363*sin(a),.676+.213*abs(sin(a)))
  b.rod2((-.054,.007,.627),scale(v,.863),.015,'Ivy')
  b.leaf(scale(v,.851),plus(v,(v[0]*.554,v[1]*.553,.154)),.106,'Ivy'if j%2 else 'Leaf',UP,.05)
 p=(.002,0,1.039)
 ang=lambda t:-12+26*pulse(t,.118,.435,.51,.643)-8*peak(t,.663,.092)
 with b.moving('CupLeaf',p,ang,Y):
  b.leaf(p,(.557,0,1.048),.172,'Sprout',normal=UP,curve=.008)
  b.rod2((0,0,1.047),(.563,0,1.052),.009,'Leaf')
  for k in SIDES:
   for j in range(3):
    a=.114+j*.092
    b.rod2((a,0,1.053),(a+.087,k*(.122-.014*j),1.067),.006,'Ivy')
  with b.moving('Pearl',(.175,0,1.112),move=lambda t:(.282*pulse(t,.354,.62,.78,.997),0,.067*peak(t,.661,.091)),size=lambda t:.109+.891*pulse(t,.01,.394,.665,.713),par='CupLeaf'):
   b.oval((.175,0,1.112),(.056,.061,.042),'Drop')
 b.rod2((-.041,.007,.87),(-.238,.0,1.057),.014,'Pine')
 blossom(b,(-.243,.0,1.061),.107,'Peony',count=6)
def model15(b):
 post(b,-.157,.47,1.37,.507,'Fir')
 squarecanopy(b,.871,.593,1.369,-.203)
 for k in SIDES:b.rod2((-.16,.47,1.14),(.348*k,.241,1.36),.021,'Gold')
 b.block((.146,-.067,1.46),(.268,.216,.032),'Teak',.011)
 for k in SIDES:b.disc((.147+.091*k,-.066,1.481),.015,.016,'Brass',UP,8)
 b.disc((-.151,-.05,1.25),.057,.175,'Oxide',UP)
 b.lathe(Z,[(0,.202),(.042,.239),(.374,.283),(.405,.288),(.408,.257),(.039,.204)],'Marine',22)
 b.loop((0,0,.385),.287,.018,'Brass',UP)
 b.disc((0,0,.239),.255,.102,'Shallow',UP,24)
 b.disc((0,0,.444),.023,.667,'Brass')
 for k in SIDES:b.disc((0,k*.287,.395),.064,.062,'Teak')
 with b.moving('Spoon',(0,0,.446),lambda t:-9-13*peak((t*2)%1,.82,.09)+18*peak((t*2)%1,.746,.081),Y):
  b.rod2((-.157,0,.454),(.239,.0,.456),.018,'Gold')
  b.peb((-.158,0,.454),(.104,.069,.028),'Brass')
  b.oval((.226,0,.455),(.088,.023,.026),'Teak')
 drip(b,'Leak',(-.151,-.029,1.174),.735,2,r=.032)


def gearwheel(b,p,r,at=Y,count=8,m='Teak',rim='Brass'):
 with b.at(p,axes=side_frame(at)):
  b.disc(Z,r*.292,r*.309,rim,UP)
  b.loop(Z,r,r*.138,m,UP)
  for i in range(count):
   a=TAU*i/count
   b.rod2((cos(a)*r*.194,sin(a)*r*.194,0),(r*cos(a),r*sin(a),0),r*.075,rim)
def tee(b,p,w=.413,h=.532,m='Petal',ink='Geranium'):
 with b.at(p):
  b.plate((0,0,-h*.5),(w,.044,h),m,.052)
  b.block((0,-.022,-h+.056),(w-.035,.017,.032),ink,.006)
  b.block((0,-.023,-h+.124),(w-.032,.021,.026),ink,.005)
  b.disc((0,-.017,-.066),.063,.031,ink)
  for k in SIDES:
   with b.local((k*w*.555,0,-.111),roll=-k*31):
    b.plate(Z,(.14,.063,.176),m,.033)
    b.block((0,0,-.069),(.147,.069,.025),ink,.008)
def peg(b,p):
 with b.local(p):
  b.block(Z,(.031,.077,.134),'Teak',.007)
  b.disc((0,-.044,.005),.016,.024,'Brass')
def model16(b):
 upright=1.278;c=2.012;r=.144
 uprights(b,upright*2,.089,2.198,'Teak',0,.114)
 for k in SIDES:
  x=upright*k
  b.disc((x,.009,c),.036,.31,'Iron')
  with b.moving(('Handle'if k==-1 else 'Return'),(x,0,c),lambda t:253*spread(t),Y):
   gearwheel(b,(x,-.071,c),r,Y,6,'Sea','Brass')
   if k==-1:
    b.block((x,-.14,c-.098),(.046,.054,.221),'Iron',.008)
    b.disc((x,-.224,c-.192),.033,.18,'Gold')
 for z in (c-r,c+r):b.rod2((-upright,-.071,z),(upright,-.071,z),.011,'Sisal')
 with b.moving('HauledLine',Z,move=lambda t:(-.636*spread(t),0,0)):
  for j,x in enumerate([-.27,.287,.785]):
   p=(x,-.071,c-r)
   with b.moving('Breeze'+str(j),p,lambda t,j=j:8*beat(t,3,j*.282)+6*beat(t,2),X,par='HauledLine'):
    if j==1:
     b.plate((x,-.071,c-r-.351),(.398,.048,.729),'Wheat',.028)
     for a in range(3):
      b.block((x,-.096,c-r-.486-.088*a),(.39,.019,.036),'Vermilion',.003)
     for a in range(9):b.rod2((x+(a-4)*.043,-.077,c-r-.696),(x+(a-4)*.043,-.071,c-r-.77),.009,'Cream')
    elif j==0:tee(b,p,.356,.482,'Sea','Cream')
    else:
     for k in SIDES:
      b.plate((x+.09*k,-.071,c-r-.173),(.123,.043,.358),'Shell',.04)
      b.oval((x+.09*k+.039,-.071,c-r-.333),(.101,.032,.06),'Shell')
      b.block((x+.09*k,-.071,c-r-.054),(.142,.049,.062),'Indigo',.009)
    for k in SIDES:peg(b,(x+(.094 if j==2 else .137)*k,-.071,c-r-.011))
def boot(b,p,shade='Coat'):
 with b.local(p):
  b.chamfer((0,-.061,.032),(.196,.365,.064),'Rim',.082,.014)
  b.oval((0,-.077,.081),(.095,.177,.084),shade)
  b.lathe((0,.031,.037),[(0,.084),(.112,.094),(.154,.079),(.369,.095),(.388,.102),(.395,.102),(.395,.071),(.057,.062)],shade)
  b.loop((0,.031,.422),.091,.016,'Ochre',UP)
  b.disc((0,.031,.39),.074,.027,'Coffee',UP)
  b.block((0,.104,.436),(.056,.026,.076),'Teak',.01)
  for k in SIDES:b.disc((.091*k,.027,.314),.029,.013,'Wheat',X,12)
def model17(b):
 slab(b,Z,(1.044,.917,.094),'Marine')
 for j in range(9):b.block((.087*(j-4),0,.103),(.047,.71,.036),'Brass',.005)
 uprights(b,.946,0,.82,'Fir',.078,.067)
 pivot=(0,0,.712)
 for k in SIDES:b.disc((k*.443,0,.712),.027,.211,'Brass',X)
 with b.moving('BootCradle',pivot,lambda t:-145*spread(t),X):
  b.block((0,.134,.58),(.748,.064,.061),'Teak',.009)
  for k in SIDES:
   b.block((k*.364,0,.659),(.068,.079,.214),'Rim',.01)
   b.block((k*.364,.061,.592),(.053,.178,.059),'Teak',.009)
   x=k*.171
   boot(b,(x,-.032,.432))
   b.block((x,-.019,.412),(.239,.166,.053),'Teak',.008)
   b.block((x,.119,.513),(.067,.062,.251),'Brass',.007)
   b.block((x,.114,.509),(.074,.073,.047),'Rim',.006)
   # A wide ankle keeper is bolted to the rear bracket. The soles stay seated when inverted.
   b.disc((x,-.001,.64),.094,.054,'Sea',UP,b.lod(22,12,8),.006)
   b.block((x,.099,.628),(.053,.061,.088),'Brass',.006)
   b.plate((x,-.095,.64),(.076,.021,.05),'Gold',.007,.003)
   b.disc((x,-.106,.64),.014,.014,'Rim',Y,10,.002)
   b.disc((k*.505,0,.712),.068,.096,'Gold',X)
def closedUmbrella(b,p,m='Geranium'):
 with b.local(p):
  b.disc((0,0,-.561),.016,1.091,'Brass',UP)
  b.arc((-.054,0,-.027),X,UP,.054,.067,.017,'Teak',0,203,12)
  b.lathe((0,0,-1.034),[(0,.019),(.643,.097),(.775,.133),(.789,.121),(.783,.045)],m,n=10,soft=False)
  b.disc((0,0,-.512),.094,.061,'Wheat',UP)
  b.disc((0,0,-1.044),.021,.104,'Brass',UP)
def model18(b):
 b.lathe(Z,[(0,.294),(.05,.334),(.086,.31),(.103,.128),(.161,.103),(.186,.069),(1.674,.052),(1.716,.061)],'Teak')
 b.disc((0,0,1.664),.029,1.166,'Rim',X)
 b.oval((0,0,1.743),(.081,.082,.078),'Brass')
 for k in SIDES:
  b.rod((0,.007,1.351),(k*.455,0,1.667),.047,.049,'Teak',bevel=.008)
  b.disc((k*.552,-.061,1.675),.021,.201,'Brass')
  b.peb((k*.552,-.158,1.675),.037,'Gold')
 with b.moving('Raincoat',(-.552,-.089,1.648),lambda t:4.4*beat(t,2),Y):
  b.loop((-.552,-.089,1.648),.046,.012,'Brass')
  b.plate((-.552,-.094,1.097),(.517,.089,.966),'Coat',.102,.015)
  b.oval((-.552,-.112,1.53),(.168,.091,.141),'Coat')
  b.oval((-.552,-.168,1.527),(.137,.056,.099),'Cinnamon')
  b.block((-.545,-.138,1.051),(.037,.025,.873),'Ochre',.009)
  for j in range(4):b.disc((-.564,-.156,1.33-.166*j),.024,.022,'Teak')
  for k in SIDES:
   with b.local((-.552+k*.31,-.102,1.246),roll=-k*21):
    b.plate(Z,(.152,.127,.598),'Coat',.063,.018)
    b.block((0,-.012,-.246),(.156,.123,.052),'Honey',.008)
   b.plate((-.552+.127*k,-.145,.891),(.149,.027,.183),'Citrus',.022)
   b.block((-.552+.127*k,-.167,.958),(.168,.031,.051),'Wax',.009)
 with b.moving('Umbrella',(.552,-.105,1.675),lambda t:11*beat(t,3,.24)-9,Y):
  closedUmbrella(b,(.606,-.105,1.671))
def model19(b):
 b.block((0,.102,.684),(.147,.152,1.323),'Teak',.012)
 slab(b,Z,(.426,.416,.128),'StoneBlue')
 b.block((0,.014,1.217),(.905,.603,.076),'Fir',.012)
 shell(b,(0,0,1.237),(.823,.546,.467),'Geranium',.078)
 b.plate((0,-.274,1.49),(.447,.024,.228),'Cream',.031)
 for k in SIDES:b.rod2((k*.193,-.289,1.573),(0,-.289,1.448),.013,'Geranium')
 with b.local((0,.018,1.465),tip=-12):
  b.block((0,0,-.122),(.689,.36,.037),'Teak',.006)
  b.block((0,.173,-.095),(.659,.023,.066),'Fir',.006)
  b.block(Z,(.565,.327,.209),'Sand',.014)
  b.block((0,0,.003),(.038,.342,.218),'Sisal',.009)
  b.block((0,0,.006),(.572,.043,.217),'Sisal',.006)
  b.plate((.137,-.069,.113),(.148,.032,.053),'Milk',.009)
 b.disc((0,.275,1.712),.048,.869,'Brass',X)
 with b.moving('WeatherLid',(0,.275,1.712),lambda t:-78*spread(t),X):
  b.chamfer((0,0,1.741),(.916,.628,.087),'Rim',.073)
  b.chamfer((0,0,1.782),(.831,.566,.067),'Sea',.072)
  b.block((0,-.313,1.752),(.274,.105,.077),'Teak',.009)
 with b.moving('Flag',(.491,0,1.45),lambda t:-80+78*spread(t),X):
  b.disc((.454,.0,1.45),.055,.159,'Brass',X)
  b.block((.491,.0,1.712),(.033,.052,.519),'Brass',.008)
  b.block((.492,.107,1.926),(.039,.247,.132),'Wheat',.013)
def model20(b):
 h=trough(b,Z,(1.419,.924,.211),'Fir')
 uprights(b,1.234,.012,1.28,'Teak',.059,.093)
 p=(0,0,.907)
 for k in SIDES:
  b.disc((k*.603,0,1.261),.087,.117,'Gold',UP)
  b.rod2((k*.614,.02,.401),(k*.611,-.374,.162),.034,'Iron')
 for k in SIDES:
  z=.911+k*.146
  with b.moving('Roller'+str(k),(0,0,z),lambda t,k=k:278*k*spread(t),X):
   b.disc((0,0,z),.136,1.132,'Shell',X,22)
   b.disc((0,0,z),.033,1.579,'Brass',X)
   for j in range(6):
    a=j*pi/3
    b.disc((0,.13*cos(a),z+.13*sin(a)),.014,1.054,'Wheat',X,10)
   if k==-1:
    b.block((.782,0,z-.108),(.054,.052,.252),'Rim',.014)
    b.disc((.893,0,z-.21),.032,.23,'Teak',X)
   else:gearwheel(b,(-.751,0,z),.145,X,7,'Sea','Brass')
 with b.moving('Bathmat',p,move=lambda t:(0,.64*spread(t),0)):
  b.chamfer((0,-.31,.912),(.846,1.348,.021),'Canvas',.048,.004)
  for j in range(9):
   b.block((0,-.858+.139*j,.916),(.83,.071,.017),'Denim' if j%2 else 'Teal',.005)
  for k in SIDES:
   for j in range(12):b.rod2((-.37+j*.067,-.31+.668*k,.91),(-.366+j*.067,-.31+.754*k,.908),.0077,'Sisal')
 for j in range(3):drip(b,'Wring'+str(j),(-.217+.218*j,-.08,.63),.496,3,.261*j,.019)


def rainstool(b,w,y,h,depth=.572):
 for k in SIDES:
  x=(w/2-.128)*k
  for side in SIDES:
   off=y+side*(depth*.5-.084)
   b.block((x,off,.5*h),(.087,.081,h-.018),'Marine',.013)
   b.block((x,off,.041),(.097,.105,.082),'Brass',.013)
  b.block((x,y,h-.038),(.096,depth-.019,.097),'BrickLake',.012)
 for j in range(4):
  b.block((0,y+(j-1.5)*depth*.25,h+.039),(w,depth*.25-.013,.088),'Teak' if j%2 else 'Fir',.016)
  for k in SIDES:b.disc(((w/2-.128)*k,y+(j-1.5)*depth*.25,h+.081),.016,.008,'Brass',UP,10)
def model21(b):
 ground=paver(b,1.633,1.588,4,4)
 with b.at((0,0,ground)):
  rainstool(b,1.567,.207,.668,.611)
  for k in SIDES:
   x=k*.684
   b.block((x,.493,.905),(.075,.067,.645),'Marine',.01)
   b.bend([(x,.482,.915),(x,.462,1.066),(x,.274,1.075),(x,-.023,1.06),(x,-.038,.73)],.029,'Marine')
  for j in range(2):b.block((0,.442,.919+j*.19),(1.473,.084,.155),'Sea',.017)
  z=puddle(b,(.142,-.437,.002),.419,.267,2)
  # Rest the left paw on the ground while the right foreleg reaches down to the puddle.
  tap=lambda t:pulse(t,.065,.313,.37,.499)+pulse(t,.485,.638,.674,.846)
  f=.687;ax=.007;ay=-.113
  with b.local((ax,ay,0),s=f):
   sit(b,Z,'cat','CatGrey',1,'Watch',True)
   with b.moving('TestPaw',(.079,-.072,.319),lambda t:-34*(1-tap(t)),X):
    b.bend([(.079,-.072,.319),(.139,-.216,.204),(.151,-.412,.086)],[.067,.053,.044],'CatGrey')
    b.oval((.151,-.428,.076),(.059,.079,.052),'Milk')
    if b.detail:
     for j in range(-1,2):b.oval((.151+.024*j,-.504+.008*abs(j),.071),(.009,.011,.011),'Peach')
  for j,on in enumerate([.307,.634]):
   ringwave(b,'Tap'+str(j),(ax+.151*f,ay-.428*f,z),.157-.015*j,step=lambda t,on=on:clamp((t-on+.061)/.384))
 # A single folded newspaper left on the seat, corners held down with a stone.
 with b.local((-.213,.135,.869),yaw=6):
  b.block((0,0,.003),(.423,.286,.047),'Oyster',.008)
  b.block((-.153,0,.027),(.061,.264,.01),'Geranium',.002)
  for j in range(4):b.block((-.091+.058*j,0,.027),(.02,.212-.014*j,.009),'SlateBlue',.002)
  b.oval((.103,.048,.053),(.058,.069,.032),'RainStone')
def rushes(b,p,h=.7):
 with b.at(p):
  for j in range(7):
   with b.local(Z,yaw=128*j):
    b.leaf((0,0,.009),(.108+.063*(j%3),0,h*(.47+.109*(j%4))),.044 if j%2 else .03,'Ivy' if j%3 else 'Moss',Y,.041)
  b.rod2(Z,(.037,0,h-.074),.013,'Ivy')
  b.lathe((.037,0,h-.194),[(0,.012),(.012,.033),(.146,.032),(.165,.011),(.2,.005)],'Chocolate')
def model22(b):
 b.lathe(Z,[(0,.48),(.036,.497),(.112,.482),(.127,.431)],'RainEdge',n=15,soft=False)
 b.oval((-.125,0,.111),(.33,.361,.072),'Moss')
 with b.at((.23,.139,.113)):
  b.lathe(Z,[(0,.144),(.051,.16),(.073,.124),(.092,.045),(.331,.034),(.371,.136),(.391,.153),(.421,.152)],'BrickLake')
  b.lathe((0,0,.406),[(0,.107),(.051,.121),(.264,.116),(.292,.095)],'Glow')
  for j in range(5):
   a=TAU*j/5
   b.rod2((.125*cos(a),.125*sin(a),.414),(.125*cos(a),.125*sin(a),.708),.011,'Rim')
  b.lathe((0,0,.69),[(0,.171),(.036,.172),(.103,.064),(.119,.029)],'Sea',n=10,soft=False)
  b.arc((0,0,.787),X,UP,.061,.086,.014,'Brass',0,180)
  b.disc((0,0,.813),.049,.061,'Teak',UP)
 with b.local((-.151,-.128,.168),yaw=18):
  b.oval((0,.038,.141),(.142,.141,.161),'Leaf')
  b.oval((0,-.019,.138),(.119,.106,.132),'Lime')
  for k in SIDES:
   b.oval((.132*k,.069,.082),(.087,.133,.092),'Ivy')
   b.bend([(.079*k,-.015,.198),(.124*k,-.096,.093),(.09*k,-.169,.021)],[.037,.029,.019],'Leaf')
   for q in [-1,0,1]:
    tip=(.092*k+.047*q,-.218+.016*abs(q),.012)
    b.rod2((.09*k,-.163,.019),tip,.011,'Sprout',.008)
    b.peb(tip,.014,'Lime')
  with b.moving('Follow',(.006,.008,.21),lambda t:12+30*beat(t),UP):
   b.oval((0,-.026,.263),(.17,.144,.102),'Sprout')
   b.oval((0,-.059,.243),(.147,.124,.059),'Lime')
   b.arc((0,-.177,.271),X,UP,.043,.019,.004,'Pine',194,347,9)
   for k in SIDES:
    b.peb((k*.099,-.065,.343),.068,'Leaf')
    b.peb((k*.099,-.098,.347),(.052,.055,.051),'Wax')
    button_eye(b,(k*.099,-.134,.353),1.044)
 p=(.033,-.204,.676)
 with b.moving('LanternGnat',p,lambda t:15*beat(t,3),UP,move=lambda t:(.163*beat(t),.049*beat(t,2),.076*beat(t,3))):
  b.oval(p,(.042,.027,.024),'Coffee')
  b.oval((.003,-.204,.676),(.027,.032,.027),'Firefly')
  for k in SIDES:
   with b.moving('Wing'+str(k),p,lambda t,k=k:k*24*beat(t,9),X,par='LanternGnat'):
    b.leaf(p,(-.009,-.204+k*.08,.726),.026,'Mist',UP,.016)
 for j in [0,1]:rushes(b,(-.258+.156*j,.248,.112),.417+j*.084)
def model23(b):
 b.chamfer((0,0,.06),(1.624,.883,.12),'Shallow',.353,.028)
 for j in range(3):rushes(b,(-.628+j*.123,.1+.11*(j%2),.07),.649-.114*j)
 for j in range(4):
  x=-.641+.116*j;y=-.027-.079*(j%2)
  b.oval((x,y,.121),(.108,.122,.033),'Ivy'if j%2 else 'Sprout')
  if j==1:
   for i in range(6):
    with b.local((x,y,.142),yaw=60*i):b.leaf(Z,(.076,0,.077),.029,'Peony',UP,.014)
   b.peb((x,y,.18),.029,'Wheat')
 p=(.071,-.037,.121)
 with b.moving('Swim',p,lambda t:21*beat(t)-14,UP,move=lambda t:(.405*cycle(t)-.158,-.103*beat(t),.016*beat(t,6))):
  b.oval((.071,-.037,.18),(.223,.159,.122),'Wheat')
  b.oval((.118,-.056,.202),(.151,.133,.126),'Butter')
  with b.moving('DipBeak',(.184,-.037,.208),lambda t:5*beat(t,5)+44*pulse(t,.345,.464,.579,.716),Y,par='Swim'):
   b.oval((.214,-.037,.352),(.127,.122,.121),'Coat',n=b.lod(21,13,9))
   b.oval((.327,-.037,.315),(.091,.067,.026),'Tangerine')
   b.oval((.321,-.037,.301),(.082,.061,.017),'Cinnamon')
   for k in SIDES:
    b.oval((.278,-.037+.092*k,.372),(.025,.023,.031),'Coffee')
    b.peb((.287,-.037+.109*k,.38),.007,'Milk')
   for j in [0,1]:b.leaf((.215,-.03+.03*j,.442),(.143,-.049+.033*j,.521-.026*j),.022,'Amber',Y,.017)
  for k in SIDES:
   with b.moving('Fluff'+str(k),(.116,-.037+.116*k,.241),lambda t,k=k:k*12*beat(t,5),X,par='Swim'):
    b.oval((.065,-.037+k*.129,.226),(.142,.069,.079),'Amber')
    for j in range(2):b.leaf((.067,-.037+.176*k,.233+j*.021),(-.112,-.037+.149*k,.236+j*.061),.042,'Coat',Y,.017)
  b.leaf((-.098,-.037,.18),(-.203,-.037,.291),.053,'Wax',UP,.021)
  for k in SIDES:b.arc((0,-.037,.131),X,Y,.219,.204,.008,'Ripple',35*k,143*k,16)
def model24(b):
 b.chamfer((0,0,.065),(.984,.652,.13),'RainStone',.174,.037)
 b.oval((-.204,.084,.117),(.234,.194,.08),'Moss')
 for j in range(4):
  with b.local((-.283-.026*j,.019+.043*j,.132),yaw=j*26):
   b.bend([Z,(.014,0,.141),(.062,0,.176)],.007,'Sprout')
   b.peb((.062,0,.176),(.011,.014,.021),'Ochre')
 p=(0,-.066,.151)
 with b.moving('Glide',p,move=lambda t:(-.068+.175*cycle(t),0,.002*beat(t,7))):
  b.oval((0,-.066,.163),(.315,.114,.043),'Wheat')
  b.oval((.008,-.066,.19),(.268,.113,.063),'Ochre')
  with b.moving('Neck',(.124,-.066,.178),lambda t:26*beat(t,2),Y,par='Glide'):
   b.bend([(.116,-.066,.187),(.19,-.066,.214),(.237,-.066,.294)],[.081,.071,.064],'Ochre')
   b.oval((.243,-.066,.293),(.078,.083,.069),'Wheat')
   for k in SIDES:
    q=(.251,-.066+.046*k,.337)
    with b.moving('Feeler'+str(k),q,lambda t,k=k:9*beat(t,4,.145*k),X,size=lambda t,k=k:(1,1,.61+.53*cycle(t,2,.139*k)),par='Neck'):
     end=(.302,-.066+.082*k,.451)
     b.rod2(q,end,.016,'Ochre',.013)
     b.peb(end,.025,'Coffee')
     b.peb((.317,-.066+.1*k,.456),.006,'Milk')
  with b.moving('Coil',(-.066,-.066,.253),lambda t:5*beat(t,3),Y,par='Glide'):
   b.oval((-.074,-.066,.363),(.168,.135,.164),'Chestnut',n=b.lod(24,14,9))
   for k in SIDES:
    pts=[]
    for j in range(b.lod(40,23,15)+1):
     a=TAU*1.78*j/b.lod(40,23,15);r=.024+.0102*a
     pts.append((-.074+r*cos(a),-.066+k*.132*math.sqrt(1-(r/.166)**2),.363+r*sin(a)))
    b.bend(pts,.0133,'Citrus')
 for j in (0,1):
  with b.local((.31+.044*j,.157-.076*j,.128),yaw=24*j):
   b.leaf(Z,(.018,.046,.129),.053,'Leaf',Y,.032)
def model25(b):
 slab(b,Z,(1.263,1.102,.09),'Teak')
 for j in range(7):b.block(((j-3)*.172,0,.104),(.164,1.077,.052),'Fir'if j%2 else 'WetWood',.009)
 uprights(b,1.103,.409,1.357,'Sea',.098,.086)
 b.disc((0,.388,1.266),.037,1.293,'Brass',X)
 for j in range(8):
  off=.048*cos(j*1.8)
  b.plate(((j-3.5)*.101,.302+off,.99+.019*sin(j*1.642)),(.149,.103,.687),'RainCloud'if j not in (1,6)else 'WaterTint',.049,.018)
  b.oval(((j-3.5)*.101,.383,1.259),(.079,.101,.072),'RainCloud'if j not in (1,6)else'WaterTint')
 with b.at((0,-.096,.129)):
  b.oval((0,.024,.247),(.19,.186,.279),'Toffee')
  b.oval((0,-.104,.226),(.139,.088,.211),'Butter')
  for k in SIDES:
   b.oval((.121*k,.063,.128),(.121,.168,.128),'Toffee')
   b.oval((.147*k,-.061,.047),(.083,.121,.047),'Cinnamon')
   b.bend([(.082*k,-.104,.346),(.091*k,-.177,.197),(.091*k,-.212,.076)],[.069,.064,.046],'Toffee')
   b.oval((.091*k,-.224,.051),(.069,.099,.052),'Milk')
  b.dowel((0,-.043,.413),.149,.052,'Berry')
  b.peb((0,-.181,.392),.033,'Brass')
  with b.moving('Wag',(-.146,.113,.163),lambda t:29*beat(t,7),UP):
   b.bend([(-.146,.113,.163),(-.249,.138,.204),(-.327,.11,.312),(-.369,.109,.453)],[.062,.057,.046,.037],'Toffee')
   b.peb((-.369,.109,.453),(.042,.045,.057),'Cream')
  wag=lambda t:pulse(t,.101,.23,.68,.878)
  with b.moving('Shake',(0,-.068,.508),lambda t:41*beat(t,5)*wag(t)-11*beat(t,1),UP):
   with b.moving('Roll',(0,-.068,.508),lambda t:20*beat(t,5,.24)*wag(t),Y,par='Shake'):
    b.oval((0,-.073,.591),(.238,.201,.219),'Toffee',n=b.lod(21,13,9))
    b.oval((0,-.212,.541),(.143,.132,.107),'Custard')
    b.oval((0,-.317,.581),(.065,.047,.047),'Coffee')
    for k in SIDES:
     b.arc((k*.097,-.25,.623),X,UP,.036,.023,.008,'Coffee',180,350,9)
     p=(k*.176,-.078,.711)
     with b.moving('Ear'+str(k),p,lambda t,k=k:-k*(11+wag(t)*(43+34*beat(t,5,.42*k))),Y,par='Roll'):
      b.oval((k*.219,-.086,.557),(.079,.084,.18),'Chocolate')
      b.oval((k*.223,-.139,.482),(.06,.054,.092),'Chocolate')
  for j in range(5):
   k=1 if j%2 else -1
   tim=lambda t,j=j:clamp(((t-.164-.089*j)%1)/.261)
   src=(k*(.188+.007*j),-.078+.034*j,.642-.023*j)
   w=lambda t,tim=tim:pulse(tim(t),.003,.18,.807,.98)
   with b.moving('Spray'+str(j),src,move=lambda t,k=k,tim=tim,w=w,j=j:(k*(.121+.215*tim(t))*w(t),-(.044+j*.026+.16*tim(t))*w(t),(.37*tim(t)-.752*tim(t)**2)*w(t)),size=lambda t,w=w:(.126+.874*w(t),)*3):
    b.oval(src,(.023,.022,.036),'Drop',n=8,l=5)

