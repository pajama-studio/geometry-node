"""Steam, frying and pouring. Hinges and slewing rings are separate moving nodes."""
from crockery import *
def basket(b,j):[tower,fryer,hotpot,rice,kettle][j](b)
def bun(b,p,s=1,k=0):
 with b.local(p,s=s):
  n=b.lod(54,22,14)
  def crease(h,r,f,tw):
   row=[]
   for x in range(n):
    a=x*TAU/n
    radius=r*(1-f*(.5+.5*cos(a*9))**2)
    row.append((radius*cos(a+tw),radius*sin(a+tw),h))
   return row
  profile=[(0,.027,0,0),(.003,.037,0,0),(.012,.045,.034,.014),(.023,.047,.072,.052),(.037,.042,.092,.134),(.048,.033,.133,.201),(.054,.022,.197,.263),(.056,.01,.134,.302),(.046,.004,.053,.307)]
  b.loft([crease(*v) for v in profile],['Dough']+['Pearl'if k else 'Mochi']*7,True)
  b.peb((0,0,.052),.006,'GingerPickle'if k else 'Bamboo')
  if b.detail:
   for j in range(3):
    with b.local(Z,yaw=42+j*49):b.oval((.02,0,.053),(.005,.0024,.002),'BambooTip')
def tower(b):
 b.lathe(Z,[(0,.151),(.013,.174),(.024,.18),(.057,.18),(.065,.174),(.077,.171),(.083,.18)],['CoalPan','CobaltBowl','BlueTile','Pearl','CobaltBowl','CobaltBowl'])
 for i in range(2):
  z=.079+.092*i
  b.sleeve((0,0,z+.046),.161,.174,.091,'Bamboo',bead=.003)
  if i==0:b.sleeve((0,0,z+.092),.158,.175,.009,'BambooTip',bead=.0006)
  for h in [.014,.078]:
   b.sleeve((0,0,z+h),.173,.177,.014,'BambooEdge',bead=.0008)
  b.disc((0,0,z+.018),.165,.016,'BambooTip',UP)
  for a in range(6):
   with b.local((0,0,z),yaw=a*60+34*i):
    b.block((0,-.174,.044),(.014,.009,.069),'BambooTip',.002)
    b.nail((0,-.178,.024),.0034)
    b.nail((0,-.178,.059),.0034)
  for k in SIDES:
   b.rod2((.166*k,-.025,z+.052),(.194*k,-.025,z+.052),.006,'Brass')
   b.rod2((.166*k,.025,z+.052),(.194*k,.025,z+.052),.006,'Brass')
   b.disc((.194*k,0,z+.052),.011,.067,'Chestnut',Y)
 for j in [-2,-1,0,1,2]:
  y=j*.053;w=sqrt(.162**2-y**2)
  b.chamfer((0,y,.199),(w*2,.048,.009),'BambooTip'if j%2 else 'Wheat',.009,.002)
 for n,p in enumerate(around(6,.102,.17)+[Z]):bun(b,zoff(p,.202),1.034 if n<6 else 1.212,n%2)
 p=(0,.169,.287)
 b.plate((0,.171,.237),(.102,.026,.114),'Chestnut',.013,.004)
 hinge(b,p,.143,.014)
 with mover(b,'BasketLid',p,lambda t:-106*glide(t),X):
  b.sleeve((0,0,.288),.159,.177,.051,'Bamboo',bead=.003)
  b.sleeve((0,0,.296),.174,.179,.009,'BambooEdge')
  b.disc((0,0,.309),.164,.011,'BambooTip',UP)
  count=5 if b.detail else 3
  for j in range(-count,count+1):
   w=.31/(2*count+1);y=j*w
   length=sqrt(.163**2-y**2)
   b.chamfer((0,y,.316),(length*2,.952*w,.009),'Bamboo'if j%2 else 'Cane',.004,.002)
   b.chamfer((y,0,.302),(.948*w,length*2,.009),'Cane' if j%2 else 'Bamboo',.004,.002)
  grab(b,(0,-.012,.319),.061)
  b.rod2((-.058,0,.293),(-.058,.173,.293),.006,'Chestnut')
  b.rod2((.058,0,.293),(.058,.173,.293),.006,'Chestnut')
def shrimp(b,p,yaw=0):
 with b.local(p,yaw=yaw):
  pts=[(-.091,.032,.058),(-.077,.033,.031),(-.041,.021,.016),(.0,0,.022),(.047,-.005,.034),(.071,-.004,.047)]
  b.bend(pts,[.008,.019,.025,.027,.024,.009],'Curry',b.lod(18,9,5))
  for k in SIDES:
   with b.local(pts[0],yaw=k*22,roll=31):
    b.oval((-.023,0,0),(.029,.014,.007),'Prawn')
  for j in range(14 if b.detail else 6):
   i=1+j%4;q=pts[i]
   v=plus(q,((j%3-1)*.008,.019*cos(j*2.344),.018*sin(j*2.344)))
   b.peb(v,.009,'Dough'if j%3==1 else 'Wheat')
def fryer(b):
 pressed(b,.477,.443,.122,'VermilionPan',dial=True)
 # The basket enters a recessed well. Only the opaque oil touches the bars.
 for k in SIDES:
  x=k*.207
  b.chamfer((x,0,.152),(.052,.416,.094),'VermilionPan',.021,.005)
  b.chamfer((x,0,.201),(.055,.424,.022),'Nickel',.017,.004)
  y=-.026+.172*k
  b.chamfer((0,y,.153),(.368,.069,.087),'VermilionPan',.019,.006)
  b.chamfer((0,y,.202),(.372,.073,.0205),'Nickel',.02,.004)
 b.chamfer((0,-.029,.19),(.367,.282,.021),'Stock',.027,.003)
 b.plate((0,.167,.329),(.389,.079,.296),'JadePan',.032,.011)
 b.plate((0,.127,.412),(.315,.018,.092),'CoalPan',.019,.004)
 for k in SIDES:
  b.disc((k*.116,.112,.416),.023,.024,'Nickel',Y)
  b.disc((k*.116,.096,.416),.016,.01,'Gold',Y)
  b.rod2((k*.141,.094,.193),(k*.141,.094,.401),.009,'Brass')
  b.rod2((k*.141,.087,.39),(k*.141,.144,.39),.009,'Brass')
 for i in [-1,0,1]:b.disc((i*.045,.113,.433),.009,.018,'Firefly'if i<0 else 'Sea',Y,bev=.002)
 with mover(b,'FryBasket',(0,-.02,.146),move=lambda t:(0,0,.119*glide(t))):
  z=.164
  b.disc((0,.091,z+.072),.014,.316,'Brass',X)
  for k in SIDES:
   b.disc((k*.141,.094,z+.076),.016,.05,'Steel',UP)
   b.rod2((k*.141,.097,z+.071),(k*.146,.061,z+.069),.009,'Steel')
  for j in range(2):
   u=z+.074*j
   for k in SIDES:
    b.rod2((k*.148,-.155,u),(k*.148,.075,u),.004,'Nickel')
    b.rod2((-.153,-.041+k*.111,u),(.153,-.041+k*.111,u),.0037,'Nickel')
  for j in range(11):
   x=(j-5)*.0296
   if j not in (0,10):b.rod2((x,-.151,z),(x,.071,z),.0029,'Nickel')
   for k in SIDES:b.rod2((x,-.041+.111*k,z),(x,-.041+.111*k,z+.074),.0029,'Nickel')
  for k in SIDES:
   for j in range(1,6):
    y=-.152+.037*j;b.rod2((k*.148,y,z),(k*.148,y,z+.074),.0029,'Nickel')
  for k in SIDES:
   shrimp(b,(0,-.048+.047*k,z+.009),8+k*4)
   b.rod2((.048*k,-.151,z+.071),(.03*k,-.228,z+.089),.005,'Steel')
  b.disc((0,-.224,z+.09),.012,.082,'Chestnut',X)
def cap(b,p,s=1):
 with b.local(p,s=s):
  b.disc((0,0,.009),.019,.059,'Dough',UP)
  b.bell((0,0,.032),.041,.034,'Chocolate')
  for yaw in [0,90]:
   with b.local((0,0,.063),yaw=yaw):b.oval(Z,(.026,.004,.005),'Rice')
def hotpot(b):
 hot(b,Z,.172,.122,'PlumPot')
 b.disc((0,0,.124),.128,.013,'IronPan',UP)
 with mover(b,'LazySusan',(0,0,.128),lambda t:360*t,UP):
  cylinders(b,(0,0,.128),.198,.116,'Brass','Nickel','Gold')
  b.disc((0,0,.213),.19,.019,'Miso',UP)
  for s in SIDES:
   with b.local((.189*s,0,.181),roll=s*90):grab(b,Z,.046,Y,'Pitch')
  b.block((0,0,.211),(.011,.384,.065),'Nickel',.004)
  for i in range(3):
   cap(b,(.082+.021*sin(i*2),-.092+i*.081,.212),1-.097*i)
  for j in range(2):
   roll(b,(-.068,-.087+j*.046,.229+.012*j),.049,17+j*3)
  for i in range(2):
   with b.local((-.079-.032*i,.051+.047*i,.229+.007*i),tip=13,yaw=18):
    b.disc(Z,.042,.014,'Dough',UP,bev=.002)
    for q in around(6,.026):b.disc(zoff(q,.006),.007,.004,'Stock',UP,bev=.001)
  sprout(b,(-.036,.103,.218),.046)
  for j in range(5):onion(b,(.037+.013*sin(2*j),-.113+.052*j,.222),.011,17*cos(j))
 # The ladle is clipped to a high rest beyond the path swept by the handles.
 p=(.246,.121,.352)
 b.rod2((.111,.086,.034),(.269,.151,.034),.018,'Brass')
 b.rod2((.26,.146,.034),(.26,.146,.356),.014,'Chestnut')
 b.rod2((.26,.146,.348),(.225,.109,.348),.012,'Gold')
 b.rod2(p,(.114,.048,.319),.006,'Steel');b.rod2(p,(.299,.156,.368),.012,'Chestnut')
 pot(b,(.097,.026,.296),.037,.038,'Steel','Nickel','IronPan')
def rice(b):
 pressed(b,.431,.354,.056,'MintPot',dial=True)
 cylinders(b,(0,0,.05),.173,.213,'Pearl','IronPan','Brass')
 b.disc((0,0,.209),.166,.06,'Rice',UP)
 # A dome with separate grains. The lid has a recessed inner lip.
 b.oval((0,0,.229),(.154,.153,.023),'Pearl')
 for j in range(58 if b.detail else 19):
  t=2.39996*j;f=(j/(58 if b.detail else 19))**.5;r=.142*f
  with b.local((r*cos(t),r*sin(t),.229+.021*sqrt(1-f*f*.83)),yaw=131*j):
   b.oval(Z,(.013,.006,.005),'Rice' if j%4 else 'Dough',n=8,l=5)
 p=(0,.17,.268)
 b.plate((0,.172,.218),(.145,.032,.105),'JadePan')
 hinge(b,p,.139,.017)
 with mover(b,'KeepWarm',p,lambda t:-94*pulse(t,.193,.462,.628,.846),X):
  b.lathe((0,0,.264),[(0,.153),(.004,.175),(.026,.176),(.046,.168),(.063,.145),(.075,.108),(.08,.068)],['CoalPan','MintPot','MintPot','MintPot','MintPot','JadePan'])
  b.disc((0,0,.266),.145,.011,'Nickel',UP)
  grab(b,(0,0,.343),.088,X,'JadePan')
 p=(0,-.176,.212)
 hinge(b,p,.076,.012)
 with mover(b,'Release',p,lambda t:68*pulse(t,.066,.161,.894,.976),X):
  b.plate((0,-.186,.253),(.054,.021,.092),'JadePan',.014,.003)
  b.plate((0,-.197,.289),(.044,.011,.021),'Brass',.007,.002)
def kettle(b):
 pressed(b,.61,.324,.049,'Teak','Brass')
 center=(-.125,0,.34)
 for k in SIDES:
  b.plate((-.125,k*.137,.196),(.051,.034,.316),'JadePan',.023,.005)
  b.disc((-.125,k*.137,.34),.03,.04,'Brass',Y)
 angle=lambda t:43*pulse(t,.06,.421,.627,.884)
 with mover(b,'ServeTea',center,angle,Y):
  b.lathe((-.125,0,.221),[(0,.064),(.007,.08),(.041,.108),(.079,.125),(.124,.127),(.166,.114),(.193,.083),(.207,.064),(.209,.064)],['IronPan','CoalPan','CoalPan','IronPan','CoalPan','CoalPan','IronPan','Brass'])
  b.disc(center,.016,.329,'Gold',Y)
  b.bend([(-.038,0,.29),(.011,0,.331),(.041,0,.372),(.096,0,.409)],[.043,.031,.021,.015],'IronPan')
  b.arc((-.125,0,.394),X,UP,.104,.162,.009,'Brass',0,180)
  b.arc((-.125,0,.394),X,UP,.105,.162,.015,'Chestnut',61,118)
  b.bell((-.125,0,.427),.075,.024,'CoalPan')
  finial(b,(-.125,0,.447),.021,'Gold')
  if b.detail:
   for j in range(22):
    a=j*TAU/22
    b.peb((-.125+.126*cos(a),.126*sin(a),.314),.006,'IronPan')
 # Follow the actual rotating spout. The stream tapers back inside a lip on reset.
 lip=lambda t:swing((.096,0,.409),center,Y,angle(t))
 def end(t):
  p=lip(t);f=pulse(t,.297,.415,.617,.718)
  return (lerp(p[0],.119,f),0,lerp(p[2]-.008,.131,f))
 with reach(b,'Tea',lip,end)as d:b.rod2((0,0,-.002),(0,0,d),.004,'TeaLeaf')
 pot(b,(.121,0,.047),.094,.105,'MintPot','Brass','JadePan','TeaLeaf')
 b.rod2((.188,0,.088),(.276,0,.096),.009,'Gold')
 b.disc((.25,0,.094),.015,.081,'Chestnut',X)

