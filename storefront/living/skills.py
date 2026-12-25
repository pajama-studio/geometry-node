"""Mechanical seaside games on a smaller scale than the main attractions."""
from marquee import *
from arcade import gearcase,stud
def assemble(b,j):[range_gulls,seal,dance,race,pusher][j](b)
def range_gulls(b):
 gearcase(b,2.516,.829,.891,'PierRed')
 b.plate((0,.281,1.406),(2.312,.099,1.027),'SeaBlue',.121,.021)
 b.plate((0,.223,1.449),(2.209,.037,.842),'Pond',.106,.011)
 b.disc((-.632,.178,1.661),.166,.068,'SunCream')
 for i in range(4):
  with b.local((.32+.211*i,.176,1.661+.045*cos(i*4))):
   b.oval(Z,(.143,.04,.052),'SunCream')
   b.oval((.037,0,.022),(.062,.037,.059),'SunCream')
 for k in SIDES:
  b.chamfer((1.126*k,.046,1.427),(.102,.623,1.117),'Honey',.033,.008)
  b.disc((1.123*k,-.121,1.064),.07,.185,'Brass',X)
 b.disc((0,-.121,1.061),.031,2.312,'Brass',X)
 for i in range(5):
  x=(i-2)*.411;m=['Berry','HoneyGold','Pond','VioletInk','PierRed'][i]
  b.plate((x,-.371,.752),(.332,.056,.143),'SeaBlue',.033,.006)
  for j in range(i+1):stud(b,(x-.031*i+.062*j,-.405,.752),.024,'SunCream')
  p=(x,-.121,1.061)
  f=lambda t,i=i:78*pulse(t,.026+.112*i,.091+.112*i,.682+.017*i,.82+.031*i)
  with active(b,'Gull'+str(i+1),p,f,X):
   with b.local(p):
    b.disc(Z,.052,.256,m,X)
    b.rod2((0,0,.014),(0,0,.186),.021,'Gold')
    b.oval((0,0,.238),(.164,.066,.122),'SunCream')
    b.oval((.077,.011,.366),(.086,.065,.088),'Gull')
    b.oval((.151,0,.337),(.043,.031,.026),'HoneyGold')
    b.peb((.104,-.049,.381),.017,'Night')
    b.oval((-.041,-.051,.242),(.107,.048,.066),m)
    b.peb((-.033,-.095,.243),.024,'SunCream')
 b.chamfer((0,.072,1.974),(2.542,.847,.131),'Midnight',.102,.027)
 for j in range(11):
  b.plate((.217*(j-5),-.345,1.926),(.205,.082,.217),'PierRed'if j%2 else 'SunCream',.077,.014)
def seal(b):
 band(b,0,.576,.192,'PierRed','Gold')
 b.lathe((0,0,.176),[(0,.466),(.257,.331),(.314,.417),(.348,.409)],['Pond','Gold','Midnight'])
 for j in range(7):
  with b.local((0,0,.302),yaw=j*360/7):
   b.star((0,-.394,0),.081,.039,'SunCream')
 b.disc((0,0,.565),.123,.294,'Gold',Y)
 with active(b,'Balancer',(0,0,.573),lambda t:9*beat(t,2),Y):
  rings=[]
  for x,y,z,w,d in [(0,.11,.512,.143,.123),(.028,.092,.599,.224,.269),(.032,.055,.726,.256,.254),(.012,.037,.846,.219,.227),(-.023,.056,1.001,.156,.169),(-.026,.079,1.142,.166,.163),(0,.036,1.219,.171,.208),(0,.012,1.338,.146,.179),(0,.012,1.391,.066,.091)]:
   rings.append([(x+w*u,y+d*v,z)for u,v in circ(b.lod(24,14,8))])
  b.loft(rings,'SeaBlue',True)
  for k in SIDES:
   with b.local((.19*k,.001,.851),roll=53*k):
    b.oval((0,0,.137),(.081,.105,.243),'SeaBlue')
   with b.local((.134*k,.296,.61),yaw=36*k):b.oval(Z,(.086,.215,.041),'SeaBlue')
   b.peb((.112*k,-.115,1.267),.035,'Midnight')
   b.peb((.108*k,-.141,1.277),.012,'SunCream')
   b.oval((.071*k,-.06,1.357),(.093,.094,.088),'Oyster')
   for j in range(3):
    b.rod2((.115*k,-.137+.002*j,1.336+.016*j),(.204*k,-.138,1.302+.041*j),.005,'Midnight')
  b.oval((0,-.07,1.445),(.063,.056,.046),'Carbon')
  b.loop((-.017,.068,1.044),.161,.031,'PierRed',UP)
  pt=(0,-.073,1.737);R=.252
  with active(b,'BalanceBall',pt,lambda t:720*t,Y):
   n=b.lod(32,16,10)
   with b.local(pt,tip=90):
    ps=[(R*sin(t),R*cos(t))for t in graded(-1.467,1.467,b.lod(18,10,6))]
    stripes=[pick(['PierRed','SunCream','Pond','HoneyGold'],int(i*8/n))for i in range(n)]
    with b.direct():b.loft([[(w*x,w*y,z)for x,y in circ(n)]for z,w in ps],[stripes]*(len(ps)-1),True)
    for k in SIDES:b.disc((0,0,k*.249),.046,.025,'HoneyGold',UP)
def musicbird(b,m,style):
 b.lathe(Z,[(0,.115),(.076,.135),(.198,.106),(.263,.164),(.365,.187),(.463,.129),(.499,.079)],['Brass',m,'Gold',m,m,'SunCream'])
 b.oval((0,0,.598),(.177,.148,.147),'SunCream')
 twoeyes(b,(0,-.128,.619),.073,.022)
 b.oval((0,-.16,.57),(.053,.066,.04),'HoneyGold')
 for k in SIDES:
  with b.local((.131*k,0,.367),roll=k*44):
   b.oval((0,0,.074),(.065,.077,.14),m)
 if style:
  b.disc((0,0,.719),.183,.026,'Midnight',UP)
  b.disc((0,0,.792),.109,.133,'Midnight',UP)
  b.disc((0,0,.754),.117,.035,'HoneyGold',UP)
 else:
  for k in SIDES:b.oval((k*.067,0,.735),(.078,.041,.063),'CherryPaint')
  b.peb((0,-.024,.733),.048,'PierRed')
 b.disc((0,-.203,.368),.023,.107,'Brass',Y)
 b.star((0,-.233,.369),.066,.021,'SunCream')
def dance(b):
 platform(b,1.71,1.195,.192,'VioletInk','Gold','Honey')
 b.plate((0,.333,.839),(1.517,.169,1.393),'CherryPaint',.176,.019)
 b.plate((0,.234,.871),(1.342,.064,1.181),'Midnight',.151,.014)
 for k in SIDES:
  b.disc((.731*k,.074,.842),.063,1.402,'Brass',UP)
  for i in range(3):b.oval((k*(.646+i*.062),.163+i*.046,.816),(.091,.129,.675),'PierRed' if i%2 else 'CherryPaint')
  b.disc((.703*k,.181,.771),.146,.084,'HoneyGold',UP)
  x=k*.339
  b.disc((x,-.246,.264),.081,.181,'Brass',UP)
  with active(b,'Performer'+str(k),(x,-.246,.312),lambda t,k=k:k*360*t+23*beat(t,3),UP,move=lambda t,k=k:(0,0,.089*cycle(t,4,k*.25))):
   b.disc((x,-.246,.312),.28,.161,'Pond',UP,bev=.017)
   b.disc((x,-.246,.362),.287,.024,'Brass',UP)
   with b.local((x,-.246,.384)):musicbird(b,'PierRed' if k<0 else 'SeaBlue',k<0)
 for j in range(9):b.star((.125*(j-4),.195,1.243+.123*cos(j*2.17)),.054,.023,'HoneyGold')
 b.chamfer((0,.019,1.548),(1.766,.824,.151),'VioletInk',.143,.023)
 token(b,(0,-.405,1.547),.161)
 for i in range(4):
  for k in SIDES:stud(b,((.257+.141*i)*k,-.397,1.547),.035,'SunCream')
def sail(b,m,h=1):
 with b.local(Z,s=h):
  rings=[[(xx*x,yy*y,z+.026*x*x)for x,y in circ(b.lod(23,12,9))]for xx,yy,z in [(.11,.052,0),(.22,.089,.068),(.239,.092,.106),(.199,.061,.109)]]
  b.loft(rings,[m,'SunCream','Teak'],True)
  b.rod2((0,0,.074),(0,0,.589),.012,'Brass')
  with b.local((0,0,.143),tip=90):
   b.fan([(-.175,0),(-.009,0),(-.009,.372)],-.006,.012,m)
   b.fan([(.007,0),(.171,0),(.007,.276)],-.005,.012,'SunCream')
  b.peb((0,0,.592),.022,'Gold')
def race(b):
 gearcase(b,2.66,1.201,.493,'SeaBlue')
 for j in range(3):
  y=(j-1)*.331
  b.chamfer((0,y,.544),(2.486,.292,.044),['Pond','WaterGlint','ConeBlue'][j],.089,.007)
  b.disc((0,y,.568),.022,2.376,'Brass',X)
  m=['PierRed','HoneyGold','VioletInk'][j]
  def progress(t,j=j):
   # The third contender accelerates late, while the first pauses just short of the line.
   return [-.934+seqkey(t,(0,0),(.188,.57),(.354,1.051),(.517,1.429),(.683,1.77),(.799,1.77),(1,0)),
    -.934+seqkey(t,(0,0),(.188,.429),(.354,1.193),(.517,1.33),(.683,1.662),(.799,1.662),(1,0)),
    -.934+seqkey(t,(0,0),(.188,.302),(.354,.874),(.517,1.56),(.683,1.883),(.799,1.883),(1,0))][j]
  with active(b,'Lane'+str(j+1),(0,y,.596),move=lambda t,p=progress:(p(t),0,0)):
   b.chamfer((0,y,.591),(.227,.156,.051),m,.04,.008)
   with b.local((0,y,.614)):sail(b,m)
 for k in SIDES:
  b.disc((1.123,.504*k,.955),.027,.878,'Brass',UP)
  b.peb((1.123,.504*k,1.396),.052,'PierRed')
  b.plate((0,-.546,.327),(.316,.065,.176),'Brass',.031,.005)if k<0 else None
 b.block((1.123,0,1.331),(.039,1.035,.122),'Midnight',.007)
 for i in range(5):b.block((1.123,-.409+i*.203,1.331),(.042,.098,.128),'SunCream',.005)
 token(b,(0,-.591,.329),.099)
def pusher(b):
 gearcase(b,1.181,1.284,.773,'Pond')
 for k in SIDES:
  b.plate((k*.489,0,1.039),(.113,1.123,.536),'SeaBlue',.05,.013)
 b.plate((0,.561,1.064),(1.05,.137,.669),'Midnight',.091,.021)
 b.plate((0,.491,1.158),(.909,.074,.361),'CherryPaint',.114,.023)
 for i in [-1,0,1]:stud(b,(i*.213,.437,1.148),.071,'HoneyGold')
 # Planed brass shelf, a moving bed and a single travelling token.
 b.chamfer((0,.072,.848),(.926,.789,.081),'Honey',.081,.014)
 b.chamfer((0,-.482,.814),(.859,.236,.103),'Midnight',.035,.009)
 with b.local((0,-.362,.866),tip=6.42):b.chamfer(Z,(.231,.198,.019),'Gold',.017,.003)
 for k in SIDES:b.rod2((.402*k,-.365,.846),(.402*k,-.556,.853),.029,'Gold')
 f=lambda t:.193*pulse(t,.07,.388,.625,.955)
 with active(b,'Shove',(0,.11,.946),move=lambda t:(0,-f(t),0)):
  for k in SIDES:b.rod2((k*.229,.382,.942),(k*.229,.117,.854),.021,'Nickel')
  b.chamfer((0,.243,.951),(.831,.372,.108),'Steel',.036,.011)
  for k in SIDES:b.disc((k*.306,.234,.953),.045,.385,'Brass',Y)
  for j in range(5):quarter(b,(-.322+.158*j,.163+.029*sin(j*2),1.011),.077,'HoneyGold')
 with active(b,'PennyRow',(0,-.041,.896),move=lambda t:(0,-f(t),0)):
  for j in range(5):quarter(b,(-.334+.164*j,-.043,.896),.074,'Brass')
 lag=lambda t:.092*pulse(t,.306,.505,.55,.802)
 ramp=lambda t:smooth((f(t)+lag(t)-.088)/.172)
 with active(b,'LuckyCoin',(0,-.201,.896),lambda t:6.42*sin(pi*ramp(t)),X,move=lambda t:(0,-f(t)-lag(t),-.0228*ramp(t))):
  quarter(b,(0,-.201,.896),.086,'HoneyGold')
 for k in SIDES:
  for j in (1,2):quarter(b,(.157*j*k,-.487,.871),.061,'Brass')
 b.plate((0,-.583,.507),(.678,.087,.297),'CherryPaint',.061,.013)
 token(b,(0,-.628,.487),.124)

