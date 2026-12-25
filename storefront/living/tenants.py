"""Hermits keep their shells, snails carry them and limpets hold tight."""
from shore import *
def whirl(b,p,size,m,band='Cream',nucleus='OakShell',tilt=0,ax=None):
 # Expanding volute with a coloured ridge. The last arc is wide enough to frame an aperture.
 with b.local(p,s=size,tip=tilt):
  b.oval(Z,(.97,.674,.956),m,n=b.lod(22,14,9))
  for s in (SIDES if b.detail else (1,)):
   n=b.lod(53,31,17)
   pts=[];rad=[]
   for j in range(n+1):
    f=j/n;a=2*pi*1.91*f-.983;r=.082+.794*f
    pts.append((r*cos(a),s*.66*math.sqrt(1-(r*.99)**2),r*sin(a)))
    rad.append(.039+.048*f)
   b.bend(pts,rad,band,b.lod(9,6,5))
   b.peb(pts[0],.074,nucleus)
   if b.detail:
    for i in range(13):
     a=TAU*i/13;r=.804
     with b.local((cos(a)*.791,.374*s,sin(a)*.791),roll=-a*180/pi):
      small(b,Z,(.059,.166,.038),nucleus)
  for i in range(12):
   a=TAU*i/12
   with b.local((.953*cos(a),0,.947*sin(a)),roll=-a*180/pi):
    b.oval(Z,(.043,.246,.047),nucleus,n=b.lod(9,7,5),l=4)
def tower(b,p,h,r,m1,m2,spirals=5,thorns=False):
 with b.at(p):
  for j in range(spirals):
   u=j/spirals;rad=r*(1.-u*.947)
   z=h*(1-(1-u)**1.38);step=h*((1-u)**1.38-(1-(j+1)/spirals)**1.38)
   with b.at((rad*.068*sin(3.7*j),0,z)):
    b.lathe(Z,[(0,rad*.592),(step*.139,rad*.828),(step*.377,rad),(step*.563,rad*.994),(step*.708,rad*.939),(step*.932,rad*.75),(step*1.082,rad*.56)],[m2,m1,m1,'Belly',m2,m1],n=b.lod(21,12,8))
    if thorns and j<3:
     for k in range(7):
      with b.local(Z,yaw=k*360/7+j*24):
       b.rod2((rad*.911,0,step*.533),(rad*1.31,0,step*.858),rad*.102,m2,rad*.021)
  b.oval((0,0,h-.013),(r*.145,r*.141,.036),m1)
def hermit(b,j):
 body,leg,tip=[('Crab','Spice','Peach'),('Pacific','NavyFin','BlueFin'),('Tentacle','Lobster','Peony'),('Wine','Crab','Cream'),('Goldfish','Spice','Cream')][j]
 p=(0,.031,.21)
 retreat=lambda t:pulse(t,.136,.338,.644,.783)
 # Left and right supports extend from under the aperture.
 for k in SIDES:
  for i in range(3):
   x=.086*k;y=-.038+.081*i
   knee=(k*(.209+.032*(1-abs(i-1))),y+.06*(i-1),.187-.022*i)
   ankle=(k*(.276+.046*(i==1)),knee[1]-.096,.107-.012*i)
   foot=(ankle[0]+k*.029,ankle[1]-.051,.009)
   b.bend([(x,y,.136),knee,ankle,foot],[.031,.028,.017,.008],leg)
   b.oval(knee,(.028,.036,.03),body)
   b.peb(ankle,.021,tip);small(b,foot,.009,tip)
   if b.detail:
    v=lerpv(ankle,knee,.506)
    b.peb(v,(.021,.024,.02),tip)
 b.oval((0,.022,.146),(.169,.174,.088),leg)
 b.oval((0,.053,.219),(.174,.146,.151),'OakShell')
 with mover(b,'Lodging',p,lambda t: (7*beat(t,4)*retreat(t)if j==2 else [4,7,3,4,8][j]*beat(t,1 if j!=4 else 2)),Y):
  if j==0:
   with b.local((0,.107,.351),yaw=56):
    whirl(b,Z,.23,'Goldfish','Butter','Cinnamon')
  if j==1:
   with b.local((0,.091,.19),roll=-12,tip=-11):
    tower(b,Z,.583,.198,'Indigo','BlueFin')
  if j==2:
   with b.local((0,-.037,.26),tip=-67):
    # Broken cup, tilted so the mouth points down and towards the front.
    n=b.lod(30,19,10)
    def face(r,h,cut):
     return [(r*sin(a),-r*cos(a),h+cut*.071*max(0,cos(a-1.527))**44)for a in [j*TAU/n for j in range(n)]]
    b.loft([face(*t)for t in [(.219,.0,1),(.232,.01,1),(.22,.041,.9),(.219,.102,0),(.202,.22,0),(.159,.338,0),(.122,.357,0),(.112,.319,0),(.176,.212,0),(.202,.043,.85),(.204,.007,1)]],['Cobalt','Cobalt','Milk','Oyster','Milk','Cobalt','Cream','ShoreSand','OakShell','ShoreSand','Oyster'],soft=True,seal=False)
    b.disc((0,0,.313),.136,.061,'Milk',UP)
    b.disc((0,0,.351),.124,.038,'Cobalt',UP)
    b.loop((.234,0,.163),.104,.028,'Milk',Y)
    for i in range(7):
     with b.local(Z,yaw=51.428*i):
      small(b,(0,-.208,.148),(.044,.018,.039),'Cobalt')
      tint(b,(0,-.199,.238),.014,'Cobalt')
  if j==3:
   b.oval((0,.095,.329),(.202,.204,.201),'Lavender',n=b.lod(24,13,9))
   for i in range(10):
    with b.local((0,.095,.331),yaw=36*i):
     b.oval((.157,0,.069),(.057,.055,.105),'Grape' if i%2 else 'Orchid')
   with mover(b,'Garden',(0,.061,.441),lambda t:15*beat(t,2),X,size=lambda t:(1,.815+.23*cycle(t),.728+.44*cycle(t))):
    for i in range(4):
     a=i*pi/2
     fronds(b,(.086*cos(a),.086*sin(a)+.091,.473),.154,.067,'SeaLily','ShellInside',7,22*i)
  if j==4:
   with b.local((0,.01,.244),tip=-57,roll=17):
    tower(b,Z,.493,.221,'Bone','Ochre',4,True)
  b.oval((0,-.037,.198),(.178,.041,.132),'OakShell')
  if j!=2:
   with b.local((0,-.056,.219),tip=72):rim(b,Z,.174,.143,.022,'Shell')
 shift=lambda t:(0,.076*retreat(t),.016*retreat(t)) if j==0 else (0,.017*beat(t,2),.014*cycle(t,2))
 with mover(b,'LookOut',(0,-.053,.15),lambda t: (8*beat(t,1)if j!=3 else -22*pulse(t)),X,move=shift):
  b.oval((0,-.142,.193),(.147,.116,.127),body,n=25 if j==2 and b.detail else None,l=14 if j==2 and b.detail else None)
  b.oval((0,-.196,.146),(.094,.069,.053),tip)
  lower=trace_skin(b)
  smile=[lower((.024*cos(a),-.212,.144+.0107*sin(a)),(0,-1,0))for a in graded(191*DEG,348*DEG,b.lod(15,9,5))]
  b.bend(smile,.0026,'Wine')
  for k in SIDES:
   p=(k*.059,-.177,.224);q=(k*.081,-.228,.307)
   with mover(b,'Eye'+str(k),p,lambda t,k=k:k*(7+9*beat(t,2,k*.124)),Y):
    b.rod2(p,q,.022,body,.024)
    if j==2 and b.detail:
     b.oval(q,.044,'Milk',n=20,l=12)
     pupil=plus(q,(k*.002,-.025,.002))
     b.oval(pupil,.027,'Pepper',n=18,l=10)
     b.oval(plus(pupil,(-.006,-.024,.011)),.0058,'Milk',n=10,l=6)
    else:glance(b,q,.044,'Milk',(.04*k,-1,.2))
   p=(k*.076,-.211,.186)
   with mover(b,'Antenna'+str(k),p,lambda t,k=k:k*19*beat(t,3,k*.093),UP):
    whisk(b,p,(k*(.154 if j==2 else .126),-.251,.277),(k*(.182 if j==2 else .178),-.364,.318),.0074,leg)
   q=(k*.132,-.28,.116)
   b.bend([(k*.098,-.116,.157),(k*.154,-.195,.109),q],[.026,.023,.018],body)
   claw(b,q,k,.182 if k>0 else .142,lambda t,k=k:-k*(13+(59 if j==1 else 28)*cycle(t,2,.233*k)),lambda t,k=k:-k*22*cycle(t,3,k*.17),body,leg,tip,1.052,'Clip'+str(k))
def gastropod(b,j):
 soil,body,lip=[('Belly','Goldfish','Pale'),('Ivy','Leaf','Lime'),('Apricot','Crab','Custard'),('Peach','Grape','Belly'),('SeaGrape','Moss','Sprout')][j-5]
 b.oval((.004,0,.052),(.32 if j!=8 else .243,.156,.052),soil,n=b.lod(22,12,8))
 pivot=(-.107,0,.066)
 if j!=8:
  with mover(b,'Probe',pivot,lambda t:5*beat(t,2),UP,size=lambda t:(.902+.234*cycle(t),1,.929+.167*cycle(t,2))):
   b.oval((-.206,0,.105),(.131,.137,.083),body)
   for k in SIDES:
    with mover(b,'Eyes'+str(k),(-.272,k*.061,.127),lambda t,k=k:k*15*beat(t,3,.078*k),UP):
     q=(-.356,k*.151,.221 if j!=9 else .146)
     b.rod2((-.256,k*.066,.123),q,.023 if j==5 else .015,body,.011)
     bead(b,q,.022,'Pepper',(-.9,k,.3))
     if j in(5,6):whisk(b,(-.291,k*.071,.092),(-.336,k*.15,.109),(-.419,k*.116,.079),.009,lip)
 if j==5:
  with mover(b,'Whorl',(.066,0,.093),lambda t:6*beat(t,2),Y):whirl(b,(.07,0,.244),.213,'ShellInside','OakShell','Pale')
 if j==6:
  with mover(b,'Cap',(.041,0,.061),lambda t:6*beat(t),X):
   tower(b,(.048,0,.077),.354,.233,'Sea','Cream',4)
 if j==7:
  b.oval((.054,0,.179),(.249,.174,.148),'Bone',n=b.lod(26,14,9))
  for k in SIDES:
   with mover(b,'Mantle'+str(k),(.058,.129*k,.112),lambda t,k=k:-k*(12+39*cycle(t)),X):
    b.oval((.058,.133*k,.205),(.187,.067,.099),'Tentacle')
   for j0 in range(4):
    u=(j0-1.5)*.086
    small(b,(.054+u,k*.089,.294-.021*(j0 in(0,3))),(.024,.024,.019),'Coffee')
 if j==8:
  b.oval((0,0,.076),(.219,.132,.062),body)
  with mover(b,'Limpet',(.195,0,.072),lambda t:14*pulse(t),Y):
   b.lathe((0,0,.067),[(0,.206),(.014,.233),(.027,.235),(.059,.203),(.149,.083),(.168,.035),(.169,.012)],['Belly','Clam','Bone','Clam','Cream','ShellInside'])
   for i in range(b.lod(18,12,8)):
    with b.local((0,0,.074),yaw=i*360/b.lod(18,12,8)):
     b.bend([(.229,0,.009),(.162,0,.089),(.046,0,.158)],[.012,.009,.004],'OakShell')
 if j==9:
  for i in range(8):
   p=(-.17+i*.061,0,.064)
   with mover(b,'Saddle'+str(i),p,lambda t,i=i:9*beat(t,2,i*.105),Y,move=lambda t,i=i:(.0,.0,.019*cycle(t,2,i*.104))):
    b.oval((p[0],0,.091),(.073,.124,.072),'Ivy'if i%2 else 'SeaGrape')
    b.arc((p[0],0,.082),Y,UP,.127,.075,.011,'Moss',11,169,9)
    tint(b,(p[0],0,.16),.013,'Shell')
def make(b,j):
 if j<5:hermit(b,j)
 else:
  with b.local(Z,yaw=38):gastropod(b,j)

