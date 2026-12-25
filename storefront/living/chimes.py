"""A row of garden chimes. The hanger is stationary and every weight has its own pickup."""
from sailcloth import *
def assemble(b,j):
 globals()['tubes glass regatta shells ferry'.split()[j]](b)
def tubes(b):
 # The tripod of the copper chime is suspended from a curved iron swan neck.
 b.chamfer((-.09,.002,.038),(1.089,.709,.076),'Oiled',.139,.018)
 b.chamfer((-.089,.004,.085),(1.059,.684,.028),'JadePaint',.134,.008)
 x=-.494
 b.lathe((x,0,.092),[(0,.109),(.028,.104),(.049,.071),(.115,.057),(.166,.041)],'Brass')
 b.dowel((x,0,1.175),.034,2.066,'Nori',bevel=.008)
 b.rodcurve([(x,0,2.177),(x,0,2.599),(.012,0,2.618),(0,0,2.339)],.034,'Nori',17 if b.detail else 11)
 for z in [.274,1.893,2.172]:b.dowel((x,0,z),.046,.057,'Brass',bevel=.009)
 b.oval(vz(2.326),.059,'Brass')
 b.dowel(vz(2.263),.012,.096,'Brass',bevel=.003)
 b.oval(vz(2.222),.036,'Koi')
 for j in range(3):
  with b.local(yaw=j*120):
   b.rod2((0,0,2.218),(.307,0,2.015),.008,'RopeWhite')
 b.dowel(vz(1.994),.346,.071,'Linseed',bevel=.013)
 b.dowel(vz(2.026),.361,.023,'Nori',bevel=.008)
 b.dowel(vz(1.955),.334,.028,'Brass',bevel=.006)
 # Six pitch lengths. Drilled side pins span real hollow tubes.
 top=1.954
 def wave(t):return sin(TAU*(t*2-.103))*(.83+.19*gust(t))
 def pipe(t,j):
  free=-.91*wave(t-.008*j)+.36*wash(t,.137*j,5)
  if j not in (0,3):return free
  # Stop the striker at the tube wall. A hard gust displaces the pipe as well.
  side=1 if j==0 else -1
  return -side*max(-side*free,side*9.45*wave(t)-8.047)
 for j,(u,v) in enumerate(circ(6)):
  x=.279*u;y=.279*v
  h=[.876,1.043,1.143,1.01,.821,.745][j]
  a=1.802;low=a-h
  b.dowel((x,y,1.944),.027,.039,'IronGrey',bevel=.008)
  with b.sway('Chime'+str(j+1),(x,y,top),lambda t,j=j:pipe(t,j),Y):
   b.rod2((x,y,top),(x,y,a-.046),.007,'RopeWhite')
   b.disc((x,y,a-.04),.009,.105,'Brass',bev=.002)
   b.sleeve((x,y,(a+low)*.5),.032,.043,h,'CopperLight',bead=.004)
   for z in [a-.073,low+.035]:
    b.sleeve((x,y,z),.038,.047,.019,'Brass',bead=.003)
   b.sleeve((x,y,a-.12),.038,.046,.058,'Verdigris',bead=.004)
 with b.sway('Striker',vz(top),lambda t:-9.45*wave(t),Y):
  b.rod2(vz(top),vz(.552),.009,'RopeWhite')
  b.dowel(vz(1.208),.131,.054,'Oiled',bevel=.022)
  for z in [1.245,1.173,.577]:b.oval(vz(z),.034,'Brass')
  with b.sway('CedarSail',vz(.581),lambda t:6.28*wash(t,0,3),unit((.81,.57,.31))):
   with b.local(vz(.413),roll=45):
    b.plate(Z,(.239,.037,.239),'HarbourRed',.028,.009)
    b.plate((0,-.017,0),(.176,.015,.176),'Koi',.024,.005)
   b.disc(vz(.415),.035,.062,'Brass',bev=.008)
def glass(b):
 # A painted glass furin, with a translucent shell and an off-centre swallow beneath the rim.
 b.dowel((0,.056,.025),.416,.05,'Deeps',bevel=.012)
 b.dowel((0,.056,.063),.402,.035,'Linseed',bevel=.012)
 b.dowel((0,.344,.147),.094,.146,'Deeps',bevel=.019)
 b.dowel((0,.344,.904),.032,1.52,'Brass',bevel=.006)
 b.rodcurve([(0,.344,1.641),(0,.344,1.964),(0,-.106,1.934),(0,-.106,1.705)],.032,'Brass',18)
 for z in [.247,1.609]:b.dowel((0,.344,z),.044,.062,'SprucePaint',bevel=.008)
 y=-.106
 b.oval((0,y,1.707),.051,'Deeps')
 b.loop((0,y,1.659),.053,.011,'CopperLight',Y)
 b.dowel((0,y,1.586),.016,.094,'Koi',bevel=.006)
 with b.sway('Bell',(0,y,1.667),lambda t:-5.67*wash(t,.3,2),Y):
  b.oval((0,y,1.531),.047,'Koi')
  b.dowel((0,y,1.482),.036,.081,'Brass',bevel=.007)
  # Turned outer and inner walls, open at the rim.
  profile=[(1.039,.264),(1.063,.26),(1.124,.293),(1.204,.319),(1.268,.322),(1.343,.302),(1.391,.267),(1.44,.208),(1.467,.15),(1.481,.087),(1.485,.027),(1.46,.027),(1.45,.109),(1.424,.181),(1.379,.245),(1.313,.287),(1.241,.307),(1.18,.297),(1.12,.28),(1.061,.243),(1.04,.244)]
  tags=['Creek']+['Glazing']*6+['Creek','Saffron','Koi','Oiled','Koi','Creek']+['Glazing']*7+['Creek']
  b.lathe((0,y,0),profile,tags,seal=False)
  b.loop((0,y,1.045),.257,.017,'SeaGlass',UP)
  b.loop((0,y,1.093),.278,.009,'Koi',UP)
  # A painted flower lies on each of four quarters of the bell.
  for j in range(4):
   with b.local((0,y,1.248),yaw=j*90+14):
    for k in range(5):
     with b.local((0,-.313,0),roll=k*72):
      b.oval((0,0,.048),(.032,.011,.051),'Koi' if j%2 else 'Buttercup')
    b.oval((0,-.323,0),(.031,.012,.031),'Baked')
  with b.sway('Bead',(0,y,1.461),lambda t:-16.27*wash(t,0,3,.041),Y):
   b.rod2((0,y,1.481),(0,y,.856),.009,'Oiled')
   b.oval((0,y,1.113),.084,'Creek')
   b.oval((0,y,.892),.037,'BloodOrange')
   def label(u,v):
    return (.227*(v-.5)+.103*u,.019*sin(pi*v)+y-.023*sin(TAU*u),.869-u*.607)
   def ink(u,v):
    if min(u,1-u)<.067:return 'Koi'
    if .142<v<.209 or .788<v<.856:return 'SeaGlass'
    if .337<v<.636 and .219<u<.716 and int((u-.18)*21)%3==0:return 'Twill'
    return 'Oat'
   ribs=b.chain('Poem',lambda u:label(u,.5),unit((.641,.781,0)),lambda t,u:6.44*wash(t,u,3,.146)-1.17,7)
   b.textile(label,ink,42 if b.detail else 21,16 if b.detail else 9,.009,ribs)


def toy_boat(b,c,accent,style):
 # Wake stripe runs continuously around the shaped hull.
 ring=circ(34 if b.detail else 18)
 def loop(r,h):
  return [(r*.366*x,r*.113*y*(.89-.258*x),h+.055*r*x*x)for x,y in ring]
 hull=[loop(r,h)for r,h in [(.376,-.104),(.57,-.099),(.75,-.068),(.91,-.011),(.96,.023),(1.,.061),(.873,.064),(.809,.033)]]
 with b.direct():b.loft(hull,[c,c,c,'Oat',c,'Linseed','Canvas'],True)
 b.dowel(vz(.327),.015,.614,'Oiled',bevel=.004)
 b.rod2((-.271,0,.13),(.199,0,.13),.011,'Rum')
 def sail(u,v):
  return (-.007+(.026+.222*(1-u))*(v-1),-.039*sin(v*pi)*(1-.916*u)-.007,.126+.408*u+.031*(1-v)*(1-u))
 b.textile(sail,lambda u,v:accent if .635<u<.782 or (style==0 and u<.189) else 'SailWhite',14 if b.detail else 7,9 if b.detail else 5,.012)
 b.textile(lambda u,v:(.009+(.024+.19*(1-u))*v,.032*sin(pi*v)*(1-.91*u)+.004,.132+.337*u),accent,10 if b.detail else 5,7 if b.detail else 4,.013)
 b.oval(vz(.622),.031,'Brass')
 b.textile(lambda u,v:(-.006-.189*u+.046*u*u*abs(2*v-1),.019*sin(pi*u),.57+.058*(v-.5)),c,8 if b.detail else 4,4,.011)
 for j in [-1,1]:
  b.disc((.132,.084*j,-.002),.024,.028,'Brass')
def regatta(b):
 b.chamfer((0,.208,.051),(1.781,1.511,.102),'Deeps',.24,.033)
 b.chamfer((0,.217,.109),(1.74,1.466,.042),'SeaGlass',.224,.014)
 # The reflection on the plinth is cut from three flush bands of pale enamel.
 for x,y,r in [(-.322,-.157,.28),(.273,-.086,.227),(.125,.314,.196)]:
  with b.local((x,y,.13),s=(1.,.524,1.)):
   for k in [1.,.706]:b.loop(Z,r*k,.007,'SailWhite',UP,39 if b.detail else 25)
 b.lathe((0,.792,.12),[(0,.126),(.041,.118),(.072,.08),(.249,.062),(.295,.054)],'Oiled')
 b.dowel((0,.792,1.388),.042,2.176,'Oiled',bevel=.009)
 b.rodcurve([(0,.792,2.435),(0,.792,2.999),(0,0,2.967),(0,0,2.588)],.042,'Oiled',21 if b.detail else 12)
 for z in [.412,2.083,2.421]:b.dowel((0,.792,z),.059,.057,'Brass',bevel=.009)
 b.oval(vz(2.57),.066,'Brass')
 def endboat(k,x,h,L,s,col,trim):
  with b.sway('Mooring'+str(k),(x,0,h),lambda t,k=k:4.11*wash(t,.131*k,2,.13*k),unit((.481,.97,0))):
   b.rod2((x,0,h),(x,0,h-L),.008,'RopeWhite')
   with b.sway('Hull'+str(k),(x,0,h-L),lambda t,k=k:14.32*wash(t,.125*k,1,k*.18)+[3,-11,19][k],UP):
    with b.local((x,0,h-L-s*.62),s=s):toy_boat(b,col,trim,k)
 with b.sway('Swivel',vz(2.568),lambda t:19.71*wash(t,.29,1),UP):
  b.rod2(vz(2.565),vz(2.354),.013,'Brass')
  b.oval(vz(2.368),.043,'PumpRed')
  with b.sway('UpperBalance',vz(2.364),lambda t:4.53*wash(t,.232,2),Y):
   b.dowel((-.112,0,2.364),.022,1.222,'Linseed',X,.008)
   for x in [-.692,.465]:b.oval((x,0,2.364),.037,'Brass')
   endboat(0,-.692,2.364,.365,1.198,'PumpRed','Buttercup')
   b.rod2((.465,0,2.364),(.465,0,1.776),.011,'RopeWhite')
   with b.sway('LowerBalance',(.465,0,1.776),lambda t:-27.*wash(t,.124,1,.204),UP):
    b.dowel((.465,0,1.776),.019,.832,'Linseed',X,.006)
    for x in [.081,.465,.849]:b.oval((x,0,1.776),.032,'Creek')
    endboat(1,.081,1.776,.327,.826,'Creek','Koi')
    endboat(2,.849,1.776,.608,.818,'PostBlue','SeaGlass')


def shell(b,h,c,m):
 # Fluted scallops. Smooth across the mantle. Eight ribs and a slightly lobed, cream lip.
 def fluted(u,v):
  ang=(v-.5)*1.794
  f=.5-.5*cos(TAU*8*v)
  r=.044+u*(.149+.015*f)
  return (r*sin(ang),-.011-.032*sin(.843*pi*u)*sin(pi*v)-.008*f*u,h-r*cos(ang))
 b.textile(fluted,lambda u,v:'Ecru' if u>.905 or u<.114 else m if .684<u<.769 else c,12 if b.detail else 8,48 if b.detail else 24,.007)
 b.plate((0,-.008,h-.039),(.091,.024,.034),m,.014,.005)
 b.oval((0,-.021,h-.026),.013,'Brass')
def shells(b):
 b.chamfer(vz(.048),(1.954,.526,.096),'Rum',.092,.021)
 b.chamfer(vz(.099),(1.891,.504,.041),'Creek',.07,.012)
 for s in [-1,1]:
  with b.local((s*.781,0,0)):
   b.dowel(vz(1.015),.046,1.842,'Flax',bevel=.016)
   b.dowel(vz(.215),.076,.204,'Oiled',bevel=.021)
   b.oval(vz(1.942),.061,'Creek')
   for z in [.284,1.679]:
    b.dowel(vz(z),.059,.037,'Brass',bevel=.007)
 # A hand-bent piece of driftwood sits proud of the uprights.
 b.bend([(-.931,-.063,1.814),(-.709,-.063,1.819),(-.484,-.063,1.79),(-.317,-.063,1.82),(0,-.063,1.87),(.261,-.063,1.821),(.499,-.063,1.8),(.864,-.063,1.807)],.045,'Linseed')
 for j,(x,h,n) in enumerate([(-.453,1.788,3),(0,1.868,4),(.453,1.799,3)]):
  y=-.063
  for k in [-1,0,1]:b.loop((x+k*.021,y,h-.003),.052,.011,'Oat',X)
  with b.sway('Strand'+str(j),(x,y,h),lambda t,j=j:4.23*wash(t,0,2,.055*j),unit((.82,.567,0))):
   with b.sway('Twist'+str(j),(x,y,h),lambda t,j=j:18.44*wash(t,.13*j,1)+[9,-2,-14][j],UP):
    with b.local((x,y,h)):
     L=.086+.344*n
     b.rod2(vz(-.022),vz(-L),.007,'RopeWhite')
     for k in range(n):
      z=-.136-.344*k
      b.oval(vz(z+.023),.036,['Koi','Creek','Saffron'][(k+j)%3])
      b.dowel(vz(z-.027),.019,.066,'Brass',bevel=.004)
      with b.local(vz(z-.034),yaw=14*cos(j+k*3)):
       shell(b,0,['Petal','Almond','SeaGlass','BloodOrange','Swede'][(k+2*j)%5],['PumpRed','Cider','Creek','Salt','Koi'][(k+2*j)%5])
     b.oval(vz(-L),(.039,.041,.059),'Glazing'if j!=1 else 'Cider')
     b.oval(vz(.041-L),.028,'Verdigris')
     b.oval(vz(-L-.05),.022,'Brass')
def ferry(b):
 # Pitched roof with a raised copper seam. Two braces leave the mouth of the bell clear.
 for s in [-1,1]:
  x=s*.749
  b.chamfer((x,0,.075),(.422,.813,.15),'MossBrick',.084,.03)
  b.chamfer((x,0,.171),(.356,.739,.072),'LimeStone',.057,.019)
  b.plate((x,0,.999),(.185,.217,1.674),'Oiled',.032,.014)
  for j in [-1,1]:
   b.rod2((x,j*.265,.176),(x,j*.091,.618),.036,'Linseed')
   b.disc((x,j*.101,.561),.027,.042,'Brass')
  for z in [.274,.718,1.655]:
   b.chamfer((x,0,z),(.204,.244,.096),'Creek',.027,.009)
 b.plate(vz(1.808),(1.952,.257,.203),'Rum',.051,.015)
 # Shaped gable purlins transfer the roof into the two posts and the lintel.
 for x in [-.754,0,.754]:
  with b.direct():
   b.loft([[(q,y,z)for y,z in [(-.487,1.819),(.487,1.819),(.487,1.895),(.045,2.079),(-.045,2.079),(-.487,1.895)]]for q in [x-.052,x+.052]],'Oiled')
 b.dowel(vz(2.063),.041,1.779,'Linseed',X,.008)
 for s in [-1,1]:
  b.disc((s*.746,-.127,1.807),.047,.057,'Brass')
  with b.local((0,s*.284,1.999),tip=-s*22):
   b.chamfer(Z,(2.086,.628,.072),'Creek',.041,.01)
   for j in range(-3,4):
    b.chamfer((.294*j,0,.038),(.027,.612,.031),'Verdigris',.013,.005)
   b.chamfer((0,s*.313,-.018),(2.118,.052,.116),'SprucePaint',.022,.011)
 b.dowel(vz(2.122),.049,2.167,'CopperLight',X,.011)
 # Fork and a rotating wooden headstock. The clapper is free under it.
 for s in [-1,1]:
  b.plate((0,s*.13,1.636),(.132,.044,.286),'IronGrey',.061,.009)
  b.disc((0,s*.158,1.566),.045,.05,'Brass',bev=.006)
 b.disc(vz(1.566),.023,.319,'IronGrey')
 with b.sway('Trunnion',vz(1.566),lambda t:14.5*wash(t,0,2)+3.49*wash(t,.2,1),Y):
  b.plate(vz(1.551),(.48,.185,.116),'Linseed',.042,.013)
  b.dowel(vz(1.478),.076,.091,'IronGrey',bevel=.011)
  profile=[(.842,.371),(.853,.379),(.878,.379),(.891,.347),(.935,.309),(.997,.282),(1.095,.249),(1.252,.229),(1.326,.205),(1.373,.154),(1.403,.091),(1.422,.074),(1.445,.068),(1.455,.055),(1.453,.022),(1.381,.022),(1.363,.103),(1.327,.157),(1.262,.189),(1.125,.207),(.991,.244),(.892,.289),(.851,.325),(.843,.333)]
  b.lathe(Z,profile,['Brass'if k not in (1,4,8,18,21)else 'CopperLight' for k in range(len(profile))],seal=False)
  for z,r in [(.984,.291),(1.249,.232),(1.297,.219)]:b.loop(vz(z),r,.011,'Brass',UP)
  b.dowel(vz(1.391),.042,.159,'Oiled',bevel=.006)
  with b.sway('Tongue',vz(1.364),lambda t:-24.67*wash(t,0,2,-.076),Y):
   b.rod2(vz(1.367),vz(.752),.018,'Oiled')
   b.oval(vz(.909),.093,'IronGrey')
   b.oval(vz(.762),.034,'Brass')
   with b.sway('Bellpull',vz(.754),lambda t:12.58*wash(t,.41,2)-3.18*wash(t,.1,4),unit((.25,.95,0))):
    b.rodcurve([vz(.762),(-.01,.019,.538),(.019,.019,.474),(.052,0,.296)],.018,'RopeWhite',12)
    b.oval((.051,0,.292),(.058,.058,.081),'HarbourRed')
    for k in [-1,0,1]:b.loop((.051,0,.292+k*.034),.051,.012,'Koi',UP)
    b.lathe((.052,0,.227),[(-.142,.061),(-.131,.066),(-.089,.053),(-.032,.033),(.016,.029)],'Flax')

