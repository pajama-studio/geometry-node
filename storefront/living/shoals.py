"""A small shoal. Unequal flank stations and individually hinged fins."""
from reeffish import *
def stripes(b):
 z=.281
 outline=[(-.312,.029,.034,z),(-.27,.069,.077,z+.008),(-.188,.111,.132,z+.027),(-.175,.112,.134,z+.027),(-.125,.116,.147,z+.029),(-.114,.118,.148,z+.026),(-.007,.112,.146,z+.021),(.007,.109,.146,z+.018),(.078,.097,.124,z+.009),(.091,.091,.118,z+.01),(.184,.049,.064,z),(.194,.044,.056,z),(.234,.037,.048,z),(.246,.032,.039,z),(.284,.025,.034,z)]
 a='Goldfish';k='Pepper';w='Milk'
 skin=flank(b,outline,[a,a,k,w,k,a,k,w,k,a,k,w,k,a],warp=.121)
 eye_pair(b,skin,-.216,z+.038,.039,'Milk',.167,style='Tangerine')
 lip(b,(-.303,0,z),.043,z,'Peach')
 b.oval((.032,0,z+.135),(.147,.021,.061),'Pepper')
 b.oval((.024,0,z+.129),(.141,.025,.056),'Goldfish')
 b.oval((.099,0,z-.083),(.091,.021,.064),'Pepper')
 b.oval((.095,0,z-.078),(.084,.023,.062),'Goldfish')
 for s in SIDES:
  pec(b,(-.09,.093*s,z),.057,.014,s,'Goldfish',(.11,.117*s,-.055),lambda t,s=s:s*28*beat(t,3,s*.041))
 fan(b,(.25,0,z),.115,.082,'Pepper','Goldfish',amp=31)
def butterfly(b):
 z=.3
 shade=['Lemon','Pepper','Lemon','Butter','Milk','Wheat','Lemon','Amber']
 skin=flank(b,[(-.354,.021,.026,z-.047),(-.247,.052,.077,z-.002),(-.189,.066,.139,z+.025),(-.097,.091,.196,z+.029),(.048,.095,.213,z+.031),(.143,.076,.181,z+.029),(.213,.052,.117,z+.016),(.234,.038,.064,z+.011),(.263,.023,.042,z)],shade,warp=.337)
 eye_pair(b,skin,-.204,z+.021,.034,'Amber',.37)
 freckles(b,skin,.118,z+.118,1.23,.069,'InkBlue',.015)
 for k in SIDES:
  v=skin((.118,0,.418),(0,k,0))
  small(b,plus(v,(.007,.012*k,0)),(.032,.011,.041),'BlueFin')
  pec(b,(-.087,.072*k,z-.021),.046,.018,k,'Lemon',(.126,.099*k,-.024),lambda t,k=k:k*31*beat(t,3))
 b.oval((-.337,0,.257),(.029,.029,.013),'Spice')
 with mover(b,'Pennant',(.056,0,.493),lambda t:27*beat(t,2),X):
  whisk(b,(.036,0,.462),(.132,0,.651),(.303,0,.626),.031,'Lemon')
 fan(b,(.239,0,z),.121,.077,'Lemon','BlueFin')
def box(b):
 z=.296
 skin=flank(b,[(-.261,.089,.077,z-.017),(-.236,.131,.132,z),(-.161,.149,.141,z+.007),(.053,.143,.134,z+.008),(.153,.103,.098,z),(.235,.031,.026,z)],'Lemon','Butter',power=.488)
 eye_pair(b,skin,-.221,z+.076,.043,'MintFin',.436,style='Amber')
 for k in SIDES:
  b.rod2((-.198,.104*k,z+.111),(-.267,.172*k,z+.228),.04,'Goldfish',.008)
  b.rod2((.071,.099*k,z-.081),(.249,.127*k,z-.144),.028,'Amber',.004)
  pec(b,(-.098,.131*k,z-.024),.041,.018,k,'Peach',(.098,.091*k,.012),lambda t,k=k:k*26*beat(t,5))
 for i in range(5):
  x=-.147+i*.073
  for j in (0,1,2):freckles(b,skin,x+.018*sin(j*4),z-.047+.067*j,.92,.019-.006*((j+i)%2),'Pepper',.007)
  stipple(b,skin,x,.041*cos(i*2),'InkBlue',.013)
 b.oval((-.267,0,z-.051),(.029,.048,.031),'Peach')
 b.oval((-.293,0,z-.051),(.009,.024,.012),'Wine')
 fan(b,(.216,0,z),.146,.072,'Apricot','Amber')
def puff(b):
 z=.364
 with mover(b,'Balloon',(0,0,z),None,size=lambda t:tuple(1+x*pulse(t,.193,.397,.61,.93)for x in(.073,.312,.416))):
  b.oval((0,0,z),(.258,.174,.184),'Ginger',n=b.lod(28,16,9))
  skin=trace_skin(b)
  b.oval((-.037,0,z-.049),(.221,.158,.152),'Butter')
  belly=trace_skin(b)
  eye_pair(b,skin,-.154,z+.031,.058,'Milk',.224,style='Goldfish')
  for k in SIDES:
   pec(b,(.046,.147*k,z-.013),.04,.013,k,'Amber',(.043,.099*k,.014),lambda t,k=k:36*k*beat(t,5))
  for i in range(33 if b.detail else 21):
   a=(i+.5)*2.39996323;t=(i+.5)/(33 if b.detail else 21);u=1.523*t-.609
   v=(u,math.sqrt(1-u*u)*cos(a),math.sqrt(1-u*u)*sin(a))
   if v[2]<-.13:continue
   base=skin((0,0,z),v)
   b.rod2(plus(base,scale(v,-.006)),plus(base,scale(v,.044)),.021,'Peach'if i%2 else 'Pale',.003,n=7)
  for k in SIDES:
   for j in range(4):stipple(b,skin,-.118+j*.079,.071*k,'Chocolate',.021)
  b.oval((-.256,0,z-.016),(.024,.051,.032),'Peach')
  b.oval((-.274,0,z-.016),(.012,.018,.021),'Wine')
  fan(b,(.219,0,z),.122,.088,'Apricot','Rust')
def threadfin(b):
 z=.331
 skin=flank(b,[(-.256,.027,.039,z-.063),(-.159,.056,.104,z-.019),(-.139,.061,.123,z-.014),(-.057,.078,.165,z),(.042,.071,.171,z),(.116,.06,.126,z+.006),(.212,.028,.046,z)],['Milk','Indigo','Cream','Pepper','Goldfish','Milk'],warp=.453)
 eye_pair(b,skin,-.151,z,.033,'Butter',.301)
 with mover(b,'Stream',(-.013,0,z+.132),lambda t:18*beat(t,2),X):
  p=(.176,0,.676)
  b.bend([(-.028,0,.462),(.014,0,.546),(.053,0,.611),p],[.041,.031,.022,.014],'Milk')
  with mover(b,'Thread',p,lambda t:17*beat(t,3,.236),UP):
   b.rodcurve([p,(.313,0,.76),(.416,0,.609),(.486,0,.617)],(.015,.002),'Cream',9)
 for k in SIDES:
  b.rod2((-.004,.018*k,.223),(.116,.042*k,.035),.027,'Indigo',.002)
  pec(b,(-.071,.064*k,z-.01),.034,.013,k,'Chalk',(.111,.112*k,-.041),lambda t,k=k:k*19*beat(t,2))
 fan(b,(.167,0,z),.147,.119,'Lemon','Pepper',fork=1)
def longfish(b,j):
 shark=j==7;fly=j==9
 z=.32 if not fly else .406
 m,c,a=[('Pacific','SeaGrape','Mist'),('SlateBlue','Harbour','Cloud'),('BlueFin','NavyFin','Foam')][[5,7,9].index(j)]
 skin=flank(b,[(-.462,.027,.016,z+.003),(-.401,.058,.049,z+.021),(-.314,.089,.077,z+.014),(-.207,.097,.092,z+.011),(-.023,.09,.091,z+.006),(.146,.062,.057,z),(.252,.04,.04,z)],m,a)
 eye_pair(b,skin,-.329,z+.037,.023 if shark else .032,'Milk',.37)
 if shark:
  b.oval((-.351,0,z-.036),(.081,.067,.009),'Wine')
  for k in SIDES:
   for i in range(3):
    p=skin((-.263+.025*i,0,z+.005),(0,k,0))
    b.oval(p,(.007,.008,.034),'Indigo')
  shape(b,(-.046,0,z+.074),(.032,0,z+.237),.053,.021,m,normal=Y,form=[(0,1),(.361,.821),(.69,.408),(1,.049)])
  for i in range(5):freckles(b,skin,-.119+i*.079,z+.031,.701,.019,'Milk',.009)
 elif fly:
  comb(b,(.004,0,z+.066),(.178,0,z+.028),.066,c,m,lambda t:21*beat(t,2))
 else:
  for i in range(8):
   x=-.218+.051*i
   for k in SIDES:
    path=[skin((x+.016*cos(j*1.57),0,z),(0,k*sin(j*.39),cos(j*.39)))for j in range(5)]
    b.bend(path,[.009,.014,.012,.009,.003],c,6)
  for j in range(5):b.rod2((-.084+j*.057,0,z+.067-j*.005),(-.051+j*.057,0,z+.111-j*.011),.021,m,.002)
  b.oval((-.397,0,z-.016),(.065,.048,.009),c)
 for k in SIDES:
  p=(-.194,k*.077,z-.024)
  if fly:
   with mover(b,'Glide'+str(k),p,lambda t,k=k:k*(23-61*cycle(t,1)),UP):
    q=(.136,k*.482,z+.041)
    shape(b,p,q,.113,.012,'Pacific',UP,bow=.026,form=[(0,.421),(.28,.974),(.62,.823),(.91,.519),(1,.047)])
    surface=trace_skin(b)
    for i in range(-2,3):
     pts=[]
     for t in [.07,.306,.57,.774,.913]:
      v=surface(plus(lerpv(p,q,t),(.047*i*sin(pi*t),0,0)))
      if v:pts.append(v)
     if len(pts)>1:b.bend(pts,.006 if i in[-2,2]else .004,'Foam'if i%2 else 'Indigo',6)
  else:pec(b,p,.053,.018,k,m,(.136,(.182 if shark else .089)*k,-.073),lambda t,k=k:k*14*beat(t,2),axis=X)
 p=(.21,0,z)
 with mover(b,'Bend',p,lambda t:22*beat(t,3 if not shark else 2,.389),UP):
  flank(b,[(.207,.047,.047,z),(.303,.038,.034,z),(.398,.024,.021,z)],m,a)
  fan(b,(.364,0,z),.204 if shark else .141,.187 if shark else .119,m,c,'Swish',fork=2 if shark else 1,amp=22)
def ray(b):
 z=.337
 skin=flank(b,[(-.368,.045,.021,z),(-.292,.143,.049,z),(-.111,.193,.068,z+.003),(.091,.124,.059,z),(.231,.046,.032,z)],'NavyFin','Foam')
 for k in SIDES:
  glance(b,skin((-.22,.083*k,z)),.028,'Butter',(-.84,.331*k,.635))
  p=(-.061,.103*k,z)
  with mover(b,'Wing'+str(k),p,lambda t,k=k:28*k*beat(t,2),X):
   with b.local(p,yaw=k*90):
    skin2=flank(b,[(-.041,.223,.046,0),(.126,.207,.041,.006),(.244,.146,.031,.016),(.412,.014,.008,.029)],'Pacific','Foam')
    for x,y in [(.047,.097),(.093,-.041),(.189,.089),(.222,.0),(.274,-.067)]:
     stipple(b,skin2,x,y,'MintFin',.018)
    with mover(b,'WingTip'+str(k),(.305,0,.021),lambda t:-16*beat(t,2,-.224),Y):
     shape(b,(.294,0,.018),(.517,-.021*k,.077),.063,.017,'BlueFin')
 for i in range(5):stipple(b,skin,-.115+i*.048,.053*sin(i*2.39),'Mist',.014)
 v=(.37,0,z+.006)
 with mover(b,'Whip',(.181,0,z),lambda t:23*beat(t,2,.24),UP):
  b.rod2((.172,0,z),v,.034,'Harbour',.016)
  with mover(b,'Point',v,lambda t:24*beat(t,2),UP):
   b.bend([v,(.502,0,z-.033),(.651,.04,z-.046),(.762,.078,z+.017)],[.017,.014,.01,.003],'Harbour')
def make(b,j):
 with b.local(yaw=21 if j!=6 else 42):
  with mover(b,'Drift',(0,0,.32),lambda t:(7 if j in(2,8)else 3.2)*beat(t,1,.0),Y,move=lambda t:(-.076*beat(t),.052*beat(t,2),.058*cycle(t,1 if j==6 else 2))):
   if j==0:stripes(b)
   if j==1:butterfly(b)
   if j==2:box(b)
   if j==3:puff(b)
   if j==4:threadfin(b)
   if j in(5,7,9):longfish(b,j)
   if j==6:ray(b)
   if j==8:
    z=.308
    skin=flank(b,[(-.394,.049,.049,z-.011),(-.354,.078,.091,z+.009),(-.287,.102,.118,z+.022),(-.213,.118,.136,z+.018),(-.018,.111,.121,z+.012),(.154,.073,.078,z),(.264,.039,.042,z)],['Turquoise','Bottle','Turquoise','Bottle','Ivy','Leaf'],'MintFin')
    eye_pair(b,skin,-.279,z+.049,.041,'Apricot',.273)
    lip(b,(-.385,0,z-.005),.061,z-.005,'Salmon')
    for i in range(8):
     freckles(b,skin,-.18+i*.053,z+.029*sin(i*1.358),.597,.024,'Salmon' if i%2 else 'MintFin',.012)
    comb(b,(-.219,0,.436),(.191,0,.357),.08,'Bottle','Apricot',lambda t:7*beat(t,2))
    for k in SIDES:pec(b,(-.18,.091*k,z-.021),.067,.021,k,'BlueFin',(.152,.149*k,-.021),lambda t,k=k:k*31*beat(t,3))
    fan(b,(.233,0,z),.158,.129,'Bottle','Apricot')

