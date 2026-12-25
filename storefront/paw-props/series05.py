"""An island at rest. Make space for the cat in every moving shelter."""
from series04 import *
from textiles import *
def scallop(b,base,height,top=True):
 n=36 if b.lite else 72
 def around(r,z,a,outer):
  wave=cos(a*12.+.227)
  w=1.+r*(wave*.042+.028*sin(a))
  t=z+(.011*wave*(1-abs(z/height))+.003)*(1 if top else -1)
  return (.558*r*cos(a)*w,.458*r*sin(a)*w,base+t)
 ss=[(.91,.009),(.98,0),(1.,.066),(.968,.228),(.838,.555),(.619,.821),(.362,.949),(.143,1),(.029,1.007),(.032,.884),(.225,.874),(.484,.753),(.767,.483),(.881,.223),(.914,.089)]
 loops=[[around(r,z*height,i*TAU/n,idx<7)for i in range(n)]for idx,(r,z)in enumerate(ss)]
 colors=[]
 for i in range(len(loops)):
  if i in [0,1,2,14]:colors.append('Flour')
  elif i>=8:colors.append('Cream'if top else 'Oat')
  else:colors.append([('Peach' if top else 'Terra') if (j//(n//12))%2 else ('Apricot' if top else 'ClayRed')for j in range(n)])
 if not top:
  loops=[list(reversed(row))for row in loops]
 b.loft(loops,colors,soft=True,seal=False)
 if top:
  for i in range(12):
   a=i*TAU/12
   b.rope([around(r,h*height,a,True)for r,h in ss[2:8]],.007,'Pillow',5,guide=(-sin(a),cos(a),0))
  oval(b,(0,0,base+height),.049,'Moon')
def shell(l=False):
 b=Kit('ShellPod',l)
 with fix(b,'PearlBed'):
  disk(b,(0,0,.04),.288,.08,'Paint',n=24)
  disk(b,(0,0,.077),.319,.033,'Brass',n=24)
  scallop(b,.269,-.217,False)
  padded(b,(0,-.005,.174),.849,.635,.178,'MistGreen','Cream',.904)
  for s in SIDES:
   box(b,(s*.111,.383,.241),.063,.154,.071,'Teak2',.008)
   disk(b,(s*.115,.45,.289),.047,.075,'Brass',X)
   button(b,(s*.155,.45,.289),scale(X,s),.023)
  disk(b,(0,.45,.289),.022,.311,'Iron',X)
  ship(b,'Nest',(0,0,.247),'Padded centre under the open shell')
 with b.part('Shell', (0,.45,.289),note='Lift the hollow shell on its brass hinge.'):
  scallop(b,.304,.29)
  disk(b,(0,.45,.289),.049,.132,'Rim',X)
  oval(b,(0,-.44,.328),(.064,.06,.059),'Porcelain')
 return b
register('ShellPod',shell)
one('ShellPod','PartShell','Shell','rotation.x',-1.347,'Raise the fluted canopy.',eye=(4.67,-9.37,5.05),t=.396,span=4.)

def tent(l=False):
 b=Kit('SideTent',l)
 with fix(b,'RidgeCamp'):
  footing(b,1.407,1.34,.107,paint='Fawn',wood='Chestnut')
  padded(b,(0,0,.19),1.109,.804,.187,'Pillow','ClayRed',.41)
  for s in SIDES:
   x=.633*s
   convex(b,(x,0,0),[(-.574,.11),(.574,.11),(0,1.048)],.021,'Oat',X)
   for q in SIDES:
    b.rod((x,.618*q,.076),(x,-q*.04,1.177),.052,.044+.002*q,'Teak2',X,.005)
    box(b,(x,.594*q,.138),.049,.075,.104,'Sea',.005)
   disk(b,(x,0,1.094),.069,.078,'Brass',X)
   button(b,(x+s*.045,0,1.094),scale(X,s),.038,'Rim')
  disk(b,(0,0,1.094),.023,1.401,'Chestnut',X)
  disk(b,(0,.599,.117),.032,1.237,'Teak',X)
  def back(u,v,q):
   return((u-.5)*1.215,.606*(1-v)+.016*v-.011*q-.033*sin(pi*v)*sin(pi*u),.117+.97*v-.007*q)
  weave(b,back,8,6,lambda u,v:'Fern'if u<.12 or u>.88 or v<.21 else'Harbour','Fern',flip=True)
  for s in SIDES:
   fish(b,(s*.648,0,.536),.344,'Rim','Flag',scale(X,s))
  ship(b,'Sleeper',(0,0,.27),'Camp sleeping mat')
 with b.part('Fly',(0,0,1.094),note='A pair of friction hubs holds the extended fly.'):
  def front(u,v,q):
   return ((u-.5)*1.189,-.602*(1-v)-.023*v+.012*q+.031*sin(pi*v)*sin(pi*u),.137+.943*v-.007*q)
  weave(b,front,10,6,lambda u,v:'Quilt'if v<.184 or v>.836 else ('Pillow' if int(u*10)%2 else 'Oat'),'Oat')
  disk(b,(0,-.602,.137),.027,1.191,'Teak2',X)
  disk(b,(0,0,1.094),.034,1.186,'Sea',X)
  for s in SIDES:
   x=.573*s
   b.rod((x,-.599,.137),(x,0,1.094),.032,.03,'Sea',X,.003)
   button(b,(x,-.626,.137),SOUTH,.018)
  ship(b,'Hem',(0,-.602,.137),'Paw grip')
 return b
register('SideTent',tent)
one('SideTent','Pitch','Fly','rotation.x',-1.109,'Fold the fly up on twin ridge hinges.',eye=(6.5,-10.63,4.79),t=.434,span=4.5)
def baywindow(l=False):
 b=Kit('WindowSeat',l)
 with fix(b,'WindowFrame'):
  # A bench and free-standing opening. No opaque pane behind the slats.
  for x in [-.555,.555]:
   box(b,(x,0,.23),.094,.803,.46,'Teak',.012)
   box(b,(x,.372,.992),.083,.093,1.209,'Paint',.008)
   for z in (.674,1.46):button(b,(x,.321,z),SOUTH,.021)
  box(b,(0,.141,.171),1.131,.1,.081,'Chestnut',.009)
  squircle(b,(0,0,.461),1.36,.933,.092,'Paint',.064,.007)
  squircle(b,(0,0,.517),1.377,.946,.04,'Teak2',.056,.005)
  padded(b,(0,-.064,.611),1.213,.707,.17,'Terra','Cream')
  box(b,(0,.364,1.575),1.302,.171,.109,'Teak2',.009)
  box(b,(0,.372,1.642),1.389,.192,.042,'Teak',.006)
  box(b,(0,.414,.633),1.049,.061,.187,'Paint',.005)
  for i in range(7):
   z=.788+i*.11
   disk(b,(0,.363,z),.006,1.143,'Brass',X,10)
   button(b,(.599,.363,z),X,.013)
  ship(b,'Lookout',(0,-.06,.674),'Centre of the window seat')
 for i in range(7):
  z=.788+i*.11
  with b.part('Louvre'+str(i+1),(0,.363,z),note='Tip each slat by the same angle.'):
   with b.at((0,.363,z),tilt=1.285):
    box(b,Z,.997,.104,.018,'Porcelain' if i%2 else 'Pillow',.004)
    for q in SIDES:disk(b,(q*.493,0,0),.023,.019,'Brass',X,n=10)
   if i==0:disk(b,(-.379,.335,z-.044),.014,.049,'Gold',Y,n=10)
 with b.part('Pull',(-.379,.316,.744),'Louvre1','Counter-rotation keeps the pull hanging vertically.'):
  cable(b,(-.379,.316,.744),(-.379,.316,.648),.006)
  oval(b,(-.379,.316,.655),(.019,.019,.037),'Red')
 return b
register('WindowSeat',baywindow)
schedule('WindowSeat',dict(Daylight=(0,1,'Turn the seven slats above the bench.')),
 [('Louvre'+str(i+1),'rotation.x','Daylight',-1.382)for i in range(7)]+[('Pull','rotation.x','Daylight',1.382)],lambda t:dict(Daylight=cliptime(t)),(4.9,-10.95,4.36),.265,4.)
def stool(l=False):
 b=Kit('HideOttoman',l)
 with fix(b,'Ottoman'):
  for i in range(4):
   a=i*pi/2+pi/4
   p=(.374*cos(a),.374*sin(a),0)
   stake(b,p,.148,.048,'Teak2')
   disk(b,plus(p,(0,0,.033)),.055,.035,'Brass',n=10)
  disk(b,(0,0,.157),.517,.077,'Chestnut',n=28)
  disk(b,(0,0,.194),.511,.031,'Oat',n=28)
  curved(b,Z,.45,.51,.182,.741,-.918,pi+.918,'Harbour',46)
  for i in range(14):
   a=lerp(-.897,pi+.897,i/13)
   p=(.502*cos(a),.502*sin(a),.452)
   disk(b,p,.018,.506,'DeepCanvas',n=9)
   if i%2:button(b,(.513*cos(a),.513*sin(a),.579),(cos(a),sin(a),0),.017)
  padded(b,(0,0,.288),.873,.851,.19,'Pillow','ClayRed',.958)
  b.mount((0,0,.732),.437,.516,.066,'Teak',n=28)
  b.mount((0,0,.697),.457,.519,.022,'Oat',n=28)
  for s in SIDES:disk(b,(s*.117,.496,.775),.045,.088,'Brass',X)
  disk(b,(0,.496,.775),.022,.338,'Blue',X)
  ship(b,'Hide',(0,0,.363),'Lower tufted bed')
 with b.part('SeatLid',(0,.496,.775),note='Open the upper seat around the rear pin.'):
  disk(b,(0,0,.801),.525,.054,'Teak2',n=28)
  padded(b,(0,0,.888),1.127,1.127,.163,'Harbour','Pillow',1,True)
  disk(b,(0,.496,.775),.038,.121,'Paint',X)
  grab(b,(0,-.52,.807),.169,.062,'Fawn')
  ship(b,'Top',(0,0,.948),'Upper perch when closed')
 return b
register('HideOttoman',stool)
one('HideOttoman','Lift','SeatLid','rotation.x',-1.663,'Raise the upholstered lid.',eye=(5.85,-10.,5.43),t=.363,span=4.)
from rigging import spans
def crescent(b,c,r,d,m):
 # A solid lunette between two intersecting arcs, with blunted tips.
 path=[]
 for v in graded(-.968,.968,12 if b.lite else 22):
  z=r*v
  a=-r*sqrt(1-v*v)
  t=(v+1)*.5
  h=a+r*.586*(1-v*v)
  path.append([(c[0]+x,c[1]+y,c[2]+z)for x,y in [(a,-d/2),(h,-d/2),(h,d/2),(a,d/2)]])
 b.loft(path,m,soft=True)
def cradle(l=False):
 b=Kit('MoonCradle',l);h=1.179;r=1.08
 with fix(b,'RunnerBed'):
  for i in SIDES:
   squircle(b,(0,i*.32,.045),1.471,.124,.09,'Teak',.033)
   box(b,(0,i*.32,.091),1.361,.079,.022,'Brass',.005)
   box(b,(i*.481,0,.036),.105,.633,.071,'Chestnut',.006)
   for j in SIDES:button(b,(j*.679,i*.32,.091),UP,.016)
 with b.part('Cradle',(0,0,h),note='Roll the curved runners along the low wear strips.'):
  for i in SIDES:
   with b.at((0,i*.32,h),axes=side_frame(SOUTH)):
    curved(b,Z,r-.078,r,-.041,.041,-pi/2-.67,-pi/2+.67,'Tide',34)
    curved(b,Z,r-.044,r-.032,-.045,.046,-pi/2-.59,-pi/2+.59,'Cream',32)
   for j in SIDES:
    box(b,(j*.382,i*.32,.286),.063,.063,.146,'Teak',.005)
    button(b,(j*.382,i*.361,.215),scale(Y,i),.022)
  squircle(b,(0,0,.334),1.034,.744,.072,'Teak2',.088,.007)
  padded(b,(0,0,.443),.985,.718,.172,'Felt','Pillow',.594)
  for s in SIDES:
   plate(b,(s*.497,0,.553),.743,.44,.055,'Harbour',.107,axis=scale(X,s))
   disk(b,(s*.497,0,.737),.041,.528,'Teak2',Y,12)
   for i in [-1,0,1]:
    a=.132*i;button(b,(s*.528,a,.603+.065*cos(i*pi/2)),scale(X,s),.022)
  b.rope([(-.495,.212,.708),(-.511,.212,.962),(-.439,.199,1.153),(-.312,.137,1.215),(-.166,0,1.219)],.017,'Brass',8,guide=Y)
  disk(b,(-.166,0,1.219),.027,.057,'Teak2',Y,12)
  ship(b,'Quilt',(0,0,.512),'Centre of berth')
  ship(b,'MobileEye',(-.166,0,1.219),'Pivot on the overhanging arm')
 with b.part('Moon',(-.166,0,1.219),'Cradle','Moon pendant rocks against the cradle.'):
  crescent(b,(-.122,0,.941),.116,.04,'Star')
  oval(b,(-.166,0,1.033),.023,'Brass')
  ship(b,'MoonBead',(-.166,0,1.033),'Tied brass bead')
 with b.part('MobileThread',(-.166,0,1.219),'Moon','Independent line, hide for dynamic strings.'):
  cable(b,(-.166,0,1.219),(-.166,0,1.033),.005,'Twine')
 spans(b,('MobileThread','MobileEye','MoonBead','Moon',.005,'pendulum'))
 return b
register('MoonCradle',cradle)
schedule('MoonCradle',dict(Roll=(-.196,.196,'Runner tilt in radians.'),Swing=(-.492,.492,'Relative angle of the pendant.')),
 [('Cradle','position.x','Roll',-1.08),('Cradle','rotation.z','Roll'),('Moon','rotation.z','Swing')],
 lambda t:dict(Roll=.178*sin(TAU*t*2),Swing=-.313*sin(TAU*t*2)+.085*sin(TAU*t*3)),(4.36,-10.66,4.32),.108,4.5)
def heater(l=False):
 b=Kit('RadiatorShelf',l)
 with fix(b,'Heater'):
  for i in SIDES:
   squircle(b,(i*.462,-.081,.042),.137,.426,.084,'Rim',.035)
   box(b,(i*.462,0,.152),.081,.109,.203,'Paint',.008)
   box(b,(i*.478,-.292,.411),.049,.664,.058,'Paint',.007)
   box(b,(i*.422,-.529,.411),.149,.123,.038,'Teak2',.004)
   box(b,(i*.38,-.529,.426),.047,.099,.014,'Rubber',.003)
   b.rod((i*.478,0,.145),(i*.478,-.474,.414),.055,.036,'Teak2',X,.004)
   box(b,(i*.478,-.057,.714),.042,.056,.826,'Teak',.008)
   b.rope([(i*.478,-.045,1.032),(i*.478,-.043,1.178),(i*.478,.027,1.218),(i*.478,.119,1.168),(i*.478,.119,1.082)],.02,'Brass',8,guide=X)
   box(b,(i*.478,-.285,.46),.078,.067,.112,'Chestnut',.006)
   button(b,(i*.528,-.285,.481),scale(X,i),.032,'Brass')
  for i in range(11):
   x=(i-5)*.108
   plate(b,(x,.029,.684),.174,.918,.093,'MistGreen',.076,axis=X)
  for z in (.265,1.103):disk(b,(0,.033,z),.059,1.232,'Rim',X)
  disk(b,(.643,.03,1.105),.048,.105,'Brass',X)
  disk(b,(.664,.03,1.159),.021,.116,'Iron')
  wheel(b,(.664,.03,1.224),.089,.025,UP,'Flag','Gold',4)
  disk(b,(0,-.285,.481),.018,1.068,'Brass',X)
 with b.part('Shelf',(0,-.285,.481),note='Fold the padded shelf onto the brackets.'):
  plate(b,(0,-.285,.769),.861,.605,.068,'Teak2',.047)
  disk(b,(0,-.285,.481),.033,.854,'Sea',X)
  with b.at((0,-.212,.774),tilt=-pi/2):
   padded(b,Z,.839,.554,.113,'Quilt','Pillow',.48)
  for s in SIDES:
   box(b,(s*.367,-.325,.766),.056,.027,.56,'Rim',.004)
   for z in (.55,.986):button(b,(s*.367,-.341,z),SOUTH,.013)
  ship(b,'Landing',(0,-.168,.78),'Soft pad when folded down')
 return b
register('RadiatorShelf',heater)
one('RadiatorShelf','Unfold','Shelf','rotation.x',pi/2,'Lower the padded perch.',eye=(6.45,-10.8,6.21),t=.442)
def hull(b,p,w,d,h,m='Paint'):
 x,y,z=p;n=16 if b.lite else 32
 def ring1(gr,z1):
  return [(x+w*.5*gr*sgnpow(a,.704),y+d*.5*gr*sgnpow(v,.552)*(1-.26*a),z+h*z1)for a,v in circ(n)]
 profile=[(.695,0),(.871,.319),(.986,.798),(1.,.982),(.994,1),(.923,.993),(.883,.801),(.717,.193),(.633,.151)]
 b.loft([ring1(r,v)for r,v in profile],[m,m,'Pillow','Teak2','Teak2','Teak','Teak2','Teak','Chestnut'],soft=True,seal=False)
 b.loft([ring1(.68,.057),ring1(.731,.209)],'Teak2',soft=False)
def skiff(l=False):
 b=Kit('Houseboat',l)
 with fix(b,'HauledSkiff'):
  for s in SIDES:
   squircle(b,(s*.371,0,.033),.114,.979,.066,'Chestnut')
   box(b,(s*.371,0,.079),.087,.621,.046,'Teak2',.005)
   for k in SIDES:
    b.rod((s*.371,k*.39,.046),(s*.371,k*.302,.185),.062,.076,'Teak',X,.004)
    button(b,(s*.409,k*.348,.11),scale(X,s),.015)
  hull(b,(0,0,.098),1.876,.952,.304)
  padded(b,(-.039,0,.254),1.282,.591,.217,'Pillow','Harbour',.627)
  for s in SIDES:
   y=s*.351
   for x in (-.638,-.25,.236,.516):
    box(b,(x,y,.372),.043,.124,.09,'Teak',.004)
   disk(b,(-.069,y,.425),.021,1.253,'Brass',X)
  disk(b,(.726,0,.447),.028,.19,'Teak2',n=10)
  box(b,(.726,0,.532),.045,.191,.036,'Brass',.006)
  box(b,(.726,0,.372),.066,.497,.036,'Teak2',.007)
  ship(b,'Cabin',(-.098,0,.34),'Fixed bunk')
 with b.part('Hood',(-.361,0,.425),note='Slide the arched hood over the berth.'):
  for s in SIDES:box(b,(-.361,.351*s,.454),.544,.07,.06,'Sea',.006)
  def crown(u,v,q):
   a=pi*(.03+.94*v)
   r=.369-.018*q-.019*sin(pi*u*3)**2
   return(-.628+.538*u,-r*cos(a),.423+.192*sin(a)+r*sin(a))
  weave(b,crown,9,10 if l else 19,lambda u,v:'Pillow'if int(u*9)%3==1 else 'Quilt','Oat')
  for u in [0,1/3,2/3,1]:b.rope([crown(u,v,.31)for v in graded(0,1,10 if l else 19)],.017,'Teak2',7,guide=X)
  ship(b,'BowRail',(-.09,0,.98),'Front of cover')
 return b
register('Houseboat',skiff)
one('Houseboat','Slide','Hood','position.x',.619,'Run the canvas cabin along the gunwales.',eye=(7.37,-10.45,5.576),t=.132,span=4.)
def den(l=False):
 b=Kit('RoofDen',l)
 with fix(b,'Loft'):
  footing(b,1.318,1.067,.135,paint='Chestnut')
  padded(b,(0,-.029,.229),1.061,.779,.213,'Fern','Pillow')
  # Front is actually open through the middle. The planks return around all four corners.
  for s in SIDES:
   x=.549*s
   for i in range(6):
    y=(i-2.5)*.15
    box(b,(x,y,.493),.068,.148,.721,'Paint'if i%3 else 'Sea',.005)
   box(b,(x,0,.867),.083,.942,.083,'Teak',.006)
   for k in SIDES:box(b,(x,.418*k,.496),.09,.058,.735,'Teak2',.005)
   box(b,(s*.43,-.448,.476),.229,.065,.694,'Sea',.009)
   box(b,(s*.307,-.46,.462),.047,.068,.66,'Teak2',.005)
   disk(b,(s*.559,0,.942),.019,1.056,'Brass',Y)
   for j in SIDES:
    disk(b,(s*.559,j*.466,.942),.049,.061,'Brass',Y)
    button(b,(s*.559,j*.501,.942),scale(Y,j),.025)
  planks(b,(0,.435,.481),1.099,.055,.707,7,True,palette=['Sea','Paint','Sea','Sea','Paint'])
  box(b,(0,-.456,.774),1.106,.091,.147,'Sea',.009)
  for i in SIDES:convex(b,(0,i*.435,.82),[(-.536,0),(.536,0),(0,.398)],.041,'Rim' if i<0 else 'Sea')
  b.mark((0,-.457,.949),SOUTH,.073)
  ship(b,'LoftMat',(0,-.046,.299),'Inside the gabled shelter')
 for s,name in zip(SIDES,('WestEave','EastEave')):
  with b.part(name,(s*.559,0,.942),note='Separate the roof at the ridge and tip the slope upwards.'):
   p=(s*.573,0,.934);q=(s*.014,0,1.255)
   disk(b,(s*.559,0,.942),.04,.876,'Tide',Y)
   b.rod(p,q,.044,1.003,'Chestnut',Y,.004)
   for i in range(4):
    start=(s*(.568-.138*i),.001, .969+.079*i)
    stop=(start[0]-s*.142,.001,start[2]+.072)
    b.rod(start,stop,.029,1.043-.006*i,'ClayRed'if i%2 else 'Flag',Y,.003)
   if s>0:disk(b,(.009,0,1.293),.042,1.065,'Teak2',Y)
   for t in SIDES:
    b.rod((p[0],t*.517,p[2]-.004),(q[0],t*.517,q[2]+.003),.052,.034,'Pillow',Y,.005)
 return b
register('RoofDen',den)
schedule('RoofDen',dict(Access=(0,1,'Release the ridge cap and open the loft.')),
 [('WestEave','rotation.z','Access',1.483,[.135,1]),('EastEave','rotation.z','Access',-1.483,[0,.865])],
 lambda t:dict(Access=cliptime(t)),(5.52,-10.41,6.71),.343,4.25)
def volume(b,p,w,d,h,cover,detail=False):
 x,y,z=p
 plate(b,(x,y-d/2,z+h/2),w-.004,h-.008,.038,cover,.012)
 box(b,(x,y+.012,z+h/2),w*.86,d-.012,h-.027,'Oat',.006)
 for s in SIDES:box(b,(x+s*(w*.5-.006),y+.004,z+h/2),.012,d,h,cover,.002)
 for v in (.137,.814):box(b,(x,y-d/2-.019,z+h*v),w-.014,.008,.014,'Brass',.003)
 if detail:button(b,(x,y-d/2-.023,z+h*.61),SOUTH,min(.025,w*.241),'Gold','Teak2')
def library(l=False):
 b=Kit('ReadingNest',l)
 colors=['Tide','Quilt','Teak','Fern','Cobalt','Fawn','Paint','Plum','Teak2']
 with fix(b,'Case'):
  footing(b,1.715,.904,.094,paint='Rim',wood='Teak2')
  for x in [-.784,.31,.784]:
   box(b,(x,0,.633),.064,.793,1.112,'Teak',.009)
  planks(b,(0,.363,.609),1.569,.043,1.068,8,True)
  for z in (.841,1.213):
   squircle(b,(0,0,z),1.673,.84,.065,'Chestnut',.028)
   box(b,(0,-.42,z),1.68,.035,.049,'Paint',.005)
  box(b,(.551,0,.448),.432,.759,.043,'Teak2',.004)
  padded(b,(-.234,.043,.183),.963,.569,.192,'Pillow','Quilt')
  for i in range(14):volume(b,((i-6.5)*.103,-.217,.87),.097,.237,.225+.068*abs(cos(i*1.419)),colors[(i*5+3)%9],i%4==0)
  pot(b,.537,-.112,.466,.132,.167,'ReefBlue')
  sprout(b,(.537,-.112,.61),.13,.187,6)
  for i in range(3):box(b,(.55-.006*i,-.142+.013*i,.139+i*.091),.346-.004*i,.378-.012*i,.092,colors[i+4],.012)
  disk(b,(-.741,-.428,.457),.018,.811,'Brass',n=10)
  for z in (.105,.803):box(b,(-.738,-.374,z),.084,.157,.067,'Brass',.005)
  ship(b,'Secret',(-.235,.058,.243),'Reading nook behind the hinged row')
 with b.part('Books',(-.741,-.428,.457),note='Rotate the false row out around its left edge.'):
  plate(b,(-.239,-.408,.452),1.02,.632,.035,'Chestnut')
  for i in range(8):
   volume(b,(-.678+i*.125,-.477,.14),.12,.113,.601+.028*sin(i*1.872),colors[i],i%2==0)
  for z in (.225,.679):disk(b,(-.741,-.428,z),.028,.117,'Gold',n=12)
  grab(b,(.197,-.558,.435),.071,.049,'Brass',.012)
  ship(b,'Spine',(.197,-.605,.43),'Pull on the last book')
 return b
register('ReadingNest',library)
one('ReadingNest','Read','Books','rotation.y',-1.622,'Reveal the hidden compartment.',eye=(5.58,-10.18,4.78),t=.332,span=4.)
