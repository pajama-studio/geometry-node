"""A line of washing, a sailor's scarf, curtains and a checked picnic table."""
from sailcloth import *
def basket(b,p,sc=1.,blankets=True):
 with b.local(p,s=sc):
  m=32 if b.detail else 18
  def ring_at(r,z):return [(r*x,r*.732*y,z)for x,y in circ(m)]
  with b.direct():
   b.loft([ring_at(r,z)for r,z in [(.224,0),(.242,.023),(.321,.271),(.296,.275),(.226,.031)]],'Rum',True)
  for j in range(7):
   r=.241+.0127*j;z=.034+.038*j
   pts=[(r*x,r*.732*y,z)for x,y in circ(m)]
   with b.direct():b.rope(pts,.014 if j<6 else .021,'Flax' if j%3!=1 else 'Linseed',7 if b.detail else 5,True)
  for x,y in circ(18 if b.detail else 12):
   b.rod2((x*.238,y*.173,.019),(x*.321,y*.236,.278),.007,'Cider')
  for s in [-1,1]:
   b.rodcurve([(s*.271,-.118,.251),(s*.327,-.07,.389),(s*.331,.088,.388),(s*.267,.12,.251)],.017,'Linseed',10)
  if blankets:
   for j,col in enumerate(['Twill','Oat','HarbourRed']):
    with b.local((0,0,.154+j*.068),yaw=7-j*5):
     b.chamfer(Z,(.424,.297,.079),col,.07,.028)
     if j==2:
      for x in [-.142,.139]:b.chamfer((x,0,.037),(.021,.249,.007),'Salt',.008,.002)
def sundress(b,x,h):
 with b.local((x,0,h)):
  for k in [-1,1]:
   b.plate((k*.152,0,-.107),(.057,.024,.208),'Cider',.018,.005)
  def axis(u):return (0.,.007*sin(u*TAU),-.145-u*.912)
  def spread(u):return .187-.03*sin(pi*u*1.22)+.162*u*u
  def swing(t,u):return (.41+1.94*u)*wash(t,u,3)+(-6.65*gust(t)if u==0 else -.79*gust(t,.11*u))
  names=b.chain('Dress',axis,unit((.691,.721,0)),swing,8)
  loops=[];tags=[];values=[]
  n=48 if b.detail else 26
  N=24 if b.detail else 14
  for inner in [False,True]:
   for j in range(N+1):
    u=j/N if inner else 1.-j/N
    verts=[]
    for c,k in enumerate(graded(0,TAU,n)[:-1]):
     w=(.005+.015*u)*sin(8*k+u*.85)
     r=spread(u)+w-(.012 if inner else 0)
     d=.049+.083*u+w-(.009 if inner else 0)
     verts.append(plus(axis(u),(r*cos(k),d*sin(k),u**3*.026*sin(5*k)+.015*cos(k)**2)))
    loops.append(verts);values.extend([u]*n)
    v=u+(.5/N if inner else -.5/N)
    tags.append('Salt'if min(v,1-v)<.047 or .78<v<.859 else 'Koi'if .29<v<.392 else 'Saffron')
  with b.direct():b.loft(loops,tags,True,False)
  b.fabric(names,values)
  with b.stitched(names,lambda p:(h-p[2]-.145)/.912):
   for v in [.091,.153,.215]:
    b.disc((0,-.058-v*.08,-.147-.912*v),.016,.022,'Salt',bev=.003)
   for s in [-1,1]:
    b.oval((s*.124,-.085,-.66),(.071,.025,.074),'HarbourRed')
def sock(b,x,h,j):
 with b.local((x,0,h)):
  R=.094;ankle=.277;tip=ankle+pi*.5*R;end=tip+.116
  def tilt(d):return max(0.,min(pi*.5,(d-ankle)/R))
  def centre(u):
   d=end*u;a=tilt(d)
   return (R*(1-cos(a))+max(0.,d-tip),0.,-min(ankle,d)-R*sin(a))
  def turn(t,u):return (8.3 if not u else 1.82)*wash(t,u,2,.077*j)-(5.81 if not u else 1.08)*gust(t,.071*j)
  names=b.chain('Sock'+str(j),centre,unit((.76,.65,0)),turn,7)
  profile=[(0,.072),(.012,.075),(.043,.075),(.05,.069),(.072,.068),(.093,.067),(.118,.066),(.136,.065),(.194,.062),(.241,.061)]
  for a in graded(0,pi/2,10 if b.detail else 6):profile.append((ankle+R*a,.06+.004*sin(2*a)))
  profile.extend([(tip+.042,.062),(tip+.061,.06),(tip+.081,.056),(tip+.101,.045),(tip+.113,.026),(end,.012)])
  loops=[];cols=[];weights=[]
  for i,(d,r) in enumerate(profile):
   q=centre(d/end);a=tilt(d)
   ring=[plus(q,(r*x*cos(a),-r*.44*y,r*x*sin(a)))for x,y in circ(20 if b.detail else 10)]
   loops.append(ring);weights.extend([d/end]*len(ring))
   if i:
    p=.5*(d+profile[i-1][0])
    cols.append('Koi'if p<.043 or .072<p<.093 or .118<p<.136 or p>tip+.042 else 'Salt')
  with b.direct():b.loft(loops,cols,True)
  b.fabric(names,weights)
def laundry(b):
 w=1.49;h=1.92
 def line(x):return h+.055-.152*(1-(x/w)**2)
 for k in [-1,1]:
  with b.local((k*w,0,.055)):
   b.chamfer(vz(.055),(.364,.536,.11),'Creek',.042,.012)
   b.dowel(vz(1.024),.051,1.964,'Oiled',bevel=.012)
   b.dowel(vz(.224),.086,.259,'Creek',bevel=.016)
   b.dowel(vz(h),.066,.125,'Brass',bevel=.013)
   b.oval(vz(2.03),.078,'Koi')
   for sign in [-1,1]:
    b.rod2((0,.211*sign,.086),(0,0,.509),.026,'Linseed')
 b.bend([(x,0,line(x))for x in graded(-w,w,38)],.012,'RopeWhite')
 sundress(b,-.358,line(-.358))
 for j,x in enumerate([.306,.636]):sock(b,x,line(x),j)
 for i,x in enumerate([-.51,-.206,.306,.636,-.942]):
  with b.local((x,0,line(x)),roll=7*(i%3-1)):
   for k in [-1,1]:
    with b.local((0,k*.02,0),tip=6*k):
     b.plate((0,0,.011),(.029+k*.001,.021,.143),'Flax',.009,.003)
   b.disc(Z,.022,.076,'IronGrey',Y,bev=.003)
 # Basket on the lawn, joined only through the foundation.
 b.chamfer((.02,.016,.033),(3.607,1.019,.066),'Lilypad',.162,.017)
 basket(b,(.732,-.061,.065),1.105)
def coat(b):
 # The empty peg is visible below the sleeves. A loose scarf is folded around the collar.
 b.lathe(Z,[(0,.311),(.033,.311),(.051,.292),(.071,.158),(.115,.113),(.182,.068),(.209,.055)],'Oiled')
 b.dowel(vz(1.018),.032,1.736,'Brass',bevel=.006)
 b.oval(vz(1.892),.066,'Oiled')
 for s in [-1,1]:b.rod2((0,0,1.82),(.351*s,0,1.614),.022,'Linseed')
 with b.local(s=(1.,.54,1.)):
  b.lathe(Z,[(.689,.288),(.711,.296),(.831,.28),(1.131,.231),(1.452,.277),(1.541,.323),(1.601,.313),(1.68,.142),(1.694,.107)],'Deeps')
 for s in [-1,1]:
  with b.local((s*.287,0,1.473),roll=-s*13):
   b.lathe(Z,[(-.505,.062),(-.492,.085),(-.411,.077),(.014,.102),(.109,.09),(.144,.059),(.156,.019)],'PostBlue')
   b.dowel(vz(-.443),.086,.049,'Creek',bevel=.009)
  for z in [.874,1.078,1.273,1.45]:
   b.disc((s*.076,-.131,z),.022,.061,'Brass',bev=.006)
 b.plate((0,-.139,1.188),(.014,.038,.753),'PostBlue',.007,.002)
 # Turned cap with a broad curved bill.
 b.dowel(vz(1.873),.185,.094,'Creek',bevel=.021)
 b.lathe(Z,[(1.897,.171),(1.959,.224),(1.996,.227),(2.034,.177),(2.051,.047)],'PostBlue')
 b.oval((0,-.141,1.833),(.17,.128,.023),'Deeps')
 b.disc((0,-.182,1.878),.037,.025,'Brass',bev=.006)
 for j in range(3):
  b.loop(vz(1.632+j*.038),.169-.016*j,.042,'Koi' if j!=1 else 'HarbourRed',UP)
 b.oval((.162,-.097,1.641),(.092,.073,.084),'Cider')
 for j in range(2):
  a=(.174,-.157+j*.05,1.628);w=.941-j*.266
  def path(t,a=a,j=j,w=w):return plus(a,(w*t,-.221*t-.049*sin(pi*t),-.161*sin(pi*t)-(.13+.341*j)*t))
  def turn(t,u,j=j):return 3.86*wash(t,u,2+j,.081*j)+2.08*(.54-gust(t,.121*u))
  names=b.chain('Scarf'+str(j),path,unit((0,.58,.77)),turn,8)
  def pt(u,v):return plus(path(u),(0,.022*(v-.5),(.128+j*.014)*(v-.5)))
  b.textile(pt,lambda u,v:'Canvas' if .68<u<.75 or .829<u<.891 else 'Koi' if j==0 else 'HarbourRed',30 if b.detail else 17,5,.016,names)
  with b.stitched(names,lambda p:1.):
   for k in range(5):
    p=pt(1.,(k+.5)/5)
    b.rodcurve([p,plus(p,(.049,-.012,-.01)),plus(p,(.064,.008,-.027-.006*k))],.006,'Oat',3)
def assemble(b,j):
 globals()['laundry coat curtains picnic apron'.split()[j]](b)


def curtains(b):
 # Open on the room side. A continuous return on the frame supports a separate brass pole.
 b.chamfer((0,-.064,.065),(2.474,.544,.13),'SprucePaint',.061,.016)
 b.chamfer((0,-.074,.15),(2.526,.57,.066),'Canvas',.051,.013)
 for k in [-1,1]:
  b.plate((k*1.083,.031,1.263),(.17,.285,2.176),'Creek',.023,.015)
  b.plate((k*1.066,-.116,1.268),(.081,.047,2.194),'JadePaint',.02,.011)
  b.plate((k*.99,.009,1.216),(.103,.199,2.077),'Oat',.021,.009)
 for z in [.228,1.179,2.154]:
  b.plate((0,.016,z),(1.942,.211,.096),'Canvas',.017,.005)
 b.plate((0,.014,1.184),(.071,.151,1.893),'Ecru',.016,.004)
 for k in [-1,1]:
  for z,h in [(.697,.908),(1.66,.927)]:
   b.plate((k*.483,.045,z),(.941,.028,h),'Glazing',.018,.005)
 b.plate((0,.029,2.277),(2.139,.275,.163),'Creek',.016,.01)
 b.chamfer((0,.012,2.389),(2.442,.382,.095),'SprucePaint',.042,.014)
 b.chamfer((0,.003,2.455),(2.482,.403,.055),'Canvas',.035,.009)
 b.plate((0,-.095,1.178),(.189,.032,.065),'Oiled',.03,.007)
 b.disc((0,-.134,1.176),.023,.082,'Brass')
 b.oval((.05,-.174,1.179),(.091,.027,.027),'Brass')
 h=2.279;y=-.249
 b.dowel((0,y,h),.022,2.444,'Linseed',X,.007)
 for s in [-1,1]:
  b.disc((s*1.06,-.176,h),.027,.191,'Brass',bev=.004)
  b.disc((s*1.06,-.118,h),.058,.047,'Brass',bev=.006)
  b.oval((s*1.217,y,h),.064,'Cider')
  def pt(u,v):
   # Deeper folds at the lower edge. The brass rings follow the evenly spaced peaks.
   return (s*(.071+.921*v+.094*u*(v-.43)),y+(.045+.017*u)*sin(TAU*5*v+.57*u)+.015*sin(pi*u),h-.047-u*1.927+.018*u*sin(TAU*4*v))
  for j in range(6):b.loop((s*(.071+.921*j/5),y,h-.019),.046,.011,'Brass',X)
  def turn(t,u,s=s):
   if u==0:return 0.
   return -(1.16+6.1*gust(t,s*.052) if u==.125 else .37+1.84*gust(t,.253*u+.03*s))+1.07*wash(t,u,2,.08*s)
  ribs=b.chain('Starboard' if s>0 else 'Port',lambda u:pt(u,.5),unit((.84,.69*s,0)),turn,8)
  b.textile(pt,lambda u,v:'Oat' if .097<u<.14 or .854<u<.883 or v<.056 else 'HarbourRed' if u<.063 or u>.94 else 'Koi',30 if b.detail else 18,50 if b.detail else 25,.012,ribs)


def berry(b,p,s,r,col):
 with b.local(p,roll=s,yaw=r):
  profile=[(-.092,.014),(-.089,.024),(-.071,.037),(-.033,.057),(.012,.074),(.037,.075),(.061,.063),(.075,.034),(.069,.015)]
  b.lathe(Z,profile,col)
  for k in range(5):
   with b.local(yaw=k*72):
    b.leaf((0,0,.076),(.077,0,.054),.021,'Ivy'if k%2 else 'Leaf',UP,.009)
  b.rod2((0,0,.065),(-.017,.003,.104),.009,'Ivy',.006)
  if b.detail:
   for j,(z,sz,n) in enumerate([(-.049,.048,6),(-.011,.065,8),(.025,.074,9)]):
    for x,y in circ(n,j*.34):
     with b.local((sz*x,sz*y,z),yaw=atan2(y,x)/DEG,roll=21 if j!=2 else 2):
      with b.direct():b.oval(Z,(.0036,.004,.007),'Cider',7,5)
def mug(b,p,c):
 with b.local(p):
  b.lathe(Z,[(0,.079),(.014,.096),(.091,.106),(.193,.11),(.202,.112),(.208,.108),(.207,.097),(.189,.094),(.045,.091),(.028,.074)], [c,c,c,'Ecru','Ecru','Ecru','Ecru','Salt','Salt'])
  b.arc((.107,0,.118),X,UP,.069,.061,.015,c,-106,107,17 if b.detail else 11)
  b.dowel(vz(.177),.097,.018,'Clove',bevel=.004)
def picnic(b):
 # Crossed timber trestles. The brass centre bolts take the two laths in separate planes.
 for s in [-1,1]:
  x0=s*.597
  for j in [-1,1]:
   x=x0+.044*j
   b.chamfer((x,j*.326,.029),(.083,.156,.058),'Creek',.017,.01)
   b.rod2((x,j*.326,.037),(x,-j*.326,.746),.04,'Linseed')
  b.dowel((x0,0,.391),.022,.241,'Brass',X,.006)
  b.dowel((x0+s*.116,0,.391),.046,.033,'Creek',X,.009)
  b.chamfer((x0,0,.722),(.196,.924,.095),'Linseed',.029,.007)
 b.dowel((0,0,.391),.052,1.061,'SprucePaint',X,.007)
 b.chamfer(vz(.801),(1.786,.928,.098),'Oiled',.074,.017)
 # A canvas under the plate with the fold sampled around the rolled front edge.
 def centre(u):
  if u<.56:return (0,.411-1.49*u,.856)
  a=min(pi*.5,(u-.56)/.08*pi*.5);w=max(0.,(u-.64)/.36)
  return (0,-.4234-.083*sin(a)-.073*w*w,.773+.083*cos(a)-.424*w)
 def drape(u,v):
  w=max(0.,(u-.64)/.36)
  return plus(centre(u),((v-.5)*(1.396+.054*w),.031*w*sin(TAU*4*v+u*2),.019*w*w*cos(TAU*5*v)))
 def plaid(u,v):
  if v<.025 or v>.975 or u>.978 or u<.026:return 'Creek'
  a=int(u*16)%2;b=int(v*16)%2
  return ['Salt','SeaGlass','Verdigris'][a+b]
 ribs=b.chain('Check',lambda u:centre(.64+.36*u),X,lambda t,u:0 if u==0 else -6.96*gust(t,.142*u)+2.39*wash(t,u,2),7)
 b.textile(drape,plaid,64 if b.detail else 32,64 if b.detail else 32,.016,ribs,coords=lambda u,v:max(0.,(u-.64)/.36))
 b.lathe((-.173,-.101,.862),[(0,.191),(.027,.239),(.057,.296),(.063,.304),(.071,.305),(.079,.297),(.081,.278),(.063,.252),(.033,.182),(.031,.064)],['Twill','Salt','PumpRed','Koi','PumpRed','Salt','Salt','Salt','Salt'])
 for j,(x,y,z,r,a)in enumerate([(-.221,-.25,.958,67,17),(-.063,-.181,.964,82,-63),(-.316,-.119,.97,46,164),(-.133,.006,.961,57,48),(-.176,-.119,1.043,30,130)]):
  berry(b,(x,y,z),r,a,'Koi' if j==2 else 'PumpRed')
 mug(b,(.319,.143,.862),'HarbourRed')


def apron(b):
 # The dressmaker's dummy, on a tripod and with its waist tape still in place.
 for k in range(3):
  with b.local(yaw=k*120-24):
   b.dowel((.312,0,.032),.052,.064,'Linseed',bevel=.013)
   b.rodcurve([(.312,0,.051),(.296,0,.214),(.087,0,.086),(.022,0,.239)],.026,'IronGrey',10)
 b.lathe(Z,[(.112,.062),(.129,.088),(.204,.068),(.232,.079),(.251,.05),(.283,.036),(.759,.038),(.821,.086),(.933,.067)],'Oiled')
 for z in [.237,.785]:b.dowel(vz(z),.074,.031,'Brass',bevel=.007)
 with b.local(s=(1.,.717,1.)):
  b.lathe(Z,[(.85,.208),(.871,.26),(.904,.269),(.967,.254),(1.028,.215),(1.113,.186),(1.217,.202),(1.324,.253),(1.407,.263),(1.456,.246),(1.506,.253),(1.558,.289),(1.579,.282),(1.627,.162),(1.689,.109),(1.737,.108)],'Flax')
  b.dowel(vz(.877),.268,.034,'Linseed',bevel=.006)
 b.lathe(Z,[(1.698,.107),(1.738,.121),(1.763,.121),(1.78,.091),(1.801,.048),(1.848,.041)],'Oiled')
 b.oval(vz(1.855),.066,'Brass')
 # The neck cord wraps round to the two corners of the bib.
 b.bend([(-.143,-.156,1.432),(-.167,-.12,1.547),(-.161,.01,1.651),(-.121,.071,1.698),(0,.106,1.7),(.121,.071,1.698),(.161,.01,1.651),(.167,-.12,1.547),(.143,-.156,1.432)],.016,'Oat',8)
 def bib(u,v):
  r=.145+.036*u
  return ((2*v-1)*r,-.158-.032*sin(pi*(u+.17))+.038*(2*v-1)**2,1.477-.36*u)
 b.textile(bib,lambda u,v:'Oat' if u<.069 else 'Creek',13 if b.detail else 8,15 if b.detail else 9,.019)
 for s in [-1,1]:b.disc((s*.131,-.158,1.451),.024,.038,'Brass')
 with b.local(s=(1.,.852,1.)):b.dowel(vz(1.124),.221,.082,'PumpRed',bevel=.016)
 def skirt(u,v):
  a=1.134*(v*2-1)
  r=.219+.166*sin(1.456*u)+.051*sin(pi*u)
  dr=(.003+.021*u)*cos(TAU*4*v+.92*u)
  return ((r+dr)*sin(a),-(r*.822+dr)*cos(a)-.073*u,1.122-.594*u+.01*u*cos(TAU*3*v))
 ribs=b.chain('Apron',lambda u:skirt(u,.5),X,lambda t,u:0. if u==0 else -3.71*gust(t,.16*u)+1.512*wash(t,u,2),7)
 b.textile(skirt,lambda u,v:'SeaGlass' if (.806<u<.893 or u>.95)else 'Creek',26 if b.detail else 14,40 if b.detail else 21,.014,ribs)
 def pocket(u,v):
  q=skirt(.24+.263*u,.321+.358*v)
  return plus(q,(0,-.009-.027*sin(pi*v)*(1-u*u),.03*u*(2*v-1)**2))
 b.textile(pocket,lambda u,v:'Saffron' if u<.164 else 'SprucePaint',12 if b.detail else 7,16 if b.detail else 8,.011,ribs,coords=lambda u,v:.24+.263*u)
 b.oval((.212,-.024,1.138),(.078,.061,.062),'HarbourRed')
 with b.local((.244,-.019,1.157),roll=56):b.oval(vz(.073),(.064,.034,.105),'Koi')
 for j in range(2):
  def sash(u,j=j):return (.239+(.584-.155*j)*u,-.026+.128*u*(1-2*j),1.122-.111*sin(u*pi)-(.183+.267*j)*u)
  ties=b.chain('Bow'+str(j),sash,unit((0.,.821,.569)),lambda t,u,j=j:4.56*wash(t,u,3,j*.076)-1.5*gust(t,u*.131),6)
  b.textile(lambda u,v:plus(sash(u),(.021*abs(v-.5),.017*(v-.5),.076*(v-.5))),lambda u,v:'Swede' if .838<u<.911 else 'Koi'if not j else 'HarbourRed',22 if b.detail else 12,5,.012,ties)

