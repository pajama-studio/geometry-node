"""Six working buildings on an open sill. Slotted facades, glazed light wells and
lift-off gables. No opaque panel behind the windows. The relay wheel turns on X."""
from fittings import *
# width, depth, wall eaves, gable rise, boards, corner paint, roof, accent
HOUSE={
 1:(4.26,3.18,2.68,1.31,'Pinewood','Juniper','Fir','Chili'),
 28:(4.96,2.96,2.53,.83,'Salt','Turquoise','Seablue','Ribbon'),
 41:(4.51,3.52,2.69,1.17,'Limewash','Bark','Tile','Green'),
 53:(2.78,2.43,2.46,1.07,'Green','Cream','Juniper','Ochre'),
 61:(5.48,4.12,3.51,1.82,'Red','Milk','SlateBlue','Brass'),
 81:(5.68,2.97,2.71,1.18,'Cream','Station','Patina','Juniper')}
SILL=.149
def brace3(b,c,size=.36,mat='Beam',sgn=1):
 with b.at(c):
  b.timber((0,.026,0),(0,-size,size),.058,.069,mat,(1,0,0))
def lockbar(b,x,c,h,post,front):
 b.box((x,-.088,c),(.091,.036,h),post,.008)
 for z in (c-h*.38,c+h*.38):pin(b,(x,-.110,z),.016,front,.022)
def opening(b,width,low,high,kind,frame,wall,trim):
 q=width/2;cz=(low+high)/2;ht=high-low
 # jambs overlap the exposed wall ends. No hidden shell through this opening
 for s in SIDES:
  b.box((s*q,.045,cz),(.106,.219,ht+.091),frame,.009)
  if b.med:b.box((s*(q+.054),-.027,cz),(.045,.048,ht+.112),wall if b.n==61 else 'Milk',.007)
 b.box((0,.037,high),(width+.246,.234,.136),frame,.013)
 if kind in ['entry','shut']:
  b.box((0,-.038,low+.003),(width+.223,.345,.041),'Stone',.006)
  if kind=='shut':
   b.stave((0,.073,cz),(width-.082,.064,ht-.071),boards=6,mat=[trim,frame,trim],b=.004)
   for z in (low+.32,high-.25):b.box((0,.025,z),(width-.118,.044,.133),frame,.006)
   pin(b,(q*.715,-.006,low+.958),.065,'Brass',.111)
  elif b.n!=61 and b.med:
   for z in (.414,1.945):b.box((q-.031,-.077,z),(.063,.044,.108),'Brass',.008)
  return
 if kind=='counter':
  b.box((0,-.018,low),(width+.235,.692,.089),'Cut',.011)
  b.box((0,-.344,low-.043),(width+.176,.067,.078),frame,.009)
  for t in SIDES:brace3(b,(q*.742*t,-.004,low-.354),.292,frame)
  if b.n==53:
   for x in(-.355,.355):lockbar(b,x,.917,.139,'Iron','Brass')
   letter(b,(0,-.007,.615),.446,.263,'Paper','Chili')
   parcel(b,(-.39,-.137,low+.042),.295,.202,.129,'Milk','Chili',-.06)
  else:
   if b.close:letter(b,(0,-.021 if b.n==1 else -.008,low*.62),.438,.286,'Milk',trim)
   if b.n==1:
    lamp(b,(-q*.66,-.113,low+.042),1.29,'Juniper')
    parcel(b,(q*.406,-.115,low+.041),.492,.27,.171,tilt=-.103)
   elif b.n==28:
    bucket(b,(q*.538,-.077,low+.041),.14,.226,'Ocean','Quartz',False)
   elif b.n==41:parcel(b,(-q*.489,-.07,low+.042),.367,.218,.247,'Paper','Green',.097)
   elif b.n==81:
    for x in (-.26,0,.26):b.box((x,.044,cz),(.017,.025,ht-.053),'Brass')
    letter(b,(.31,.024,cz+.242),.226,.159,'Milk','Juniper')
  return
 b.box((0,.015,low),(width+.232,.283,.108),frame,.014)
 b.box((0,.062,cz),(width-.076,.012,ht-.076),'Clear',.002)
 for x in ((-.326,.326)if width>1.36 else(0.,)):
  b.box((x,.026,cz),(.042,.082,ht-.056),'Milk',.003)
 b.box((0,.015,low+ht*.622),(width-.075,.094,.054),'Milk',.004)
 if b.med and b.n in [1,41,53]:
  for s in SIDES:
   b.box((s*(q+.166),-.032,cz),(.176,.082,ht-.079),trim,.007)
   for z in (low+.184,high-.18):
    b.box((s*(q+.164),-.076,z),(.169,.026,.044),frame,.004)
def facade(b,span,z,shapes,wall,post,trim,side):
 start=-span/2+.168
 def panel(a,e,lo,hi,index):
  if e-a<.025 or hi-lo<.024:return
  key='boards' if b.n in (1,53,61) else 'plaster'
  b.box(((a+e)/2,.063,(lo+hi)/2),(e-a,.126,hi-lo),wall,.009)
  if key=='boards'and b.med:
   count=max(1,round((e-a)/(.272 if b.n==61 else .225)))
   for i in range(count):
    x=a+(e-a)*(i+.5)/count
    mat=wall
    if (index+i+side)%6==2:mat={1:'Plank',53:'Fir',61:'WoodRed'}[b.n]
    b.box((x,-.007,(lo+hi)*.5),((e-a)/count-.009,.029,hi-lo-.016),mat,.004)
    if b.close:
     worn(b,(x+.018,-.021,lo+.125),min(.06,e-a-.006),.021,wall if mat!=wall else 'Wheat')
  if lo<.17:
   b.box(((a+e)/2,-.022,.235),(e-a-.014,.089,.156),post,.009)
   if b.med:b.box(((a+e)/2,-.037,.354),(e-a-.021,.083,.056),'Pale'if b.n!=61 else'Mahogany',.005)
  if side in [0,1]and key=='plaster'and e-a>.316 and hi-lo>.652 and b.close:
   for j in range(2):
    u=a+.174+(j*.12 if e-a>.542 else 0)
    b.box((u,-.012,lo+.336+.128*j),(.256 if j else .186,.046,.084),'Drift' if j else 'Stone',.011)
 for j,(x,width,kind)in enumerate(shapes):
  low,high={'entry':(SILL,2.303 if b.n!=61 else 2.833),'shut':(SILL,2.251),'window':(.931,2.064),'high':(1.25,2.146),'counter':(1.012,2.14)}[kind]
  edge=x-width/2;end=x+width/2
  assert edge>start,(b.n,edge,start,side)
  panel(start,edge-.004,SILL-.012,z+.017,j)
  if low>SILL:panel(edge+.002,end-.002,SILL-.012,low-.009,j+1)
  panel(edge+.002,end-.002,high+.009,z+.017,j+2)
  with b.at((x,0,0)):opening(b,width,low,high,kind,post,wall,trim)
  start=end+.004
 panel(start,span/2-.168,SILL-.012,z+.017,3)
 b.box((0,.023,z-.027),(span-.337,.185,.156),post,.013)
 for t in SIDES:
  if side<2:
   for y in [.053,span-.053][:1]:
    if b.close:b.stud((t*(span*.5-.075),-.056,.499),.021)
def front_layout(n):
 return {
 1:[(-.786,1.738,'counter'),(1.028,1.007,'entry')],
 28:[(-1.682,.882,'window'),(0,1.756,'counter'),(1.682,.882,'window')],
 41:[(-1.243,1.092,'entry'),(.645,1.72,'counter')],
 53:[(0,1.612,'counter')],
 61:[(0,2.245,'entry')],
 81:[(-1.758,1.085,'entry'),(-.196,1.13,'counter'),(1.58,1.13,'window')]
 }[n]
def side_layout(n,j,span):
 if j==0:return front_layout(n)
 if j==2:
  if n in [28,53]:return [(0,1.017,'entry')]
  if n==61:return [(-1.6,.98,'high'),(.61,1.109,'shut')]
  if n==81:return [(-1.442,1.227,'window'),(.942,1.026,'shut')]
  return [(-1.005,1.014,'window'),(.924,.963,'shut')]
 if n==41 and j==1:return []
 if n==61:return [(-.924,.87,'high'),(.924,.87,'high')]
 if n==28 and j==3:return [(0,.968,'shut')]
 if n==53 and j==1:return [(0,.725,'high')]
 return [(-.109 if j==1 else .176,1.142 if span>2.72 else .762,'window')]
def lettercase(b,c,w,d,h,m):
 with b.at(c):
  b.box((0,d*.5-.026,h*.515),(w,.069,h*.942),m,.007)
  for s in SIDES:footed(b,s*(w/2-.038),0,0,.079,d,h,m,.007)
  for i in range(4):
   y=.012;z=.064+i*(h-.137)/3
   b.box((0,0,z),(w-.069,d+.015,.065),'Plank' if i%2 else 'Cut',.006)
   if i==3:break
   for x in (-.18*w,.18*w):
    b.box((x,0,z+(h-.137)/6),(.048,d-.044,(h-.14)/3-.019),m,.004)
   for j in range(3):
    if (i,j)in[(0,1),(1,2)]:continue
    parcel(b,((j-1)*.311*w,-.039,z+.03),.226*w,d*.804,.11+(i+j)%3*.045,'Paper',('Chili','Ocean','Ochre')[i])
def gable(b,w,d,z,rise,wall,post,roof,trim):
 # All gable components above the wall are removed together.
 over=.317 if b.n!=61 else .418
 angle=atan2(rise,w/2);sn=sin(angle);cs=cos(angle);length=(w/2+over)/cs
 eave=z-over*tan(angle);ridge=z+rise;front=d/2+(.492 if b.n in [1,53,81] else .306);rear=d/2+.266
 y=(rear-front)/2;depth=front+rear
 for s in SIDES:
  with b.at((0,s*d*.5,z),rot=0 if s==-1 else pi):
   flat_front(b,(0,.052,-.021),[(-w/2,0),(w/2,0),(0,rise)],.106,wall)
   b.box((0,-.019,.083),(w+.088,.141,.122),post,.008)
   if s<0 and b.n not in[61,81]:
    if b.n==1 or b.n==53:
     b.box((0,-.061,rise*.446),(1.04,.14,.472),post,.031)
     letter(b,(0,-.134,rise*.446),.619,.329,'Milk',trim)
    elif b.n==41:
     plate4(b,(0,-.017,rise*.463),.295,trim,'Milk')
    else:
     letter(b,(0,-.009,rise*.47),.59,.314,'Ceramic','Ocean')
   else:
    b.box((0,-.044,rise*.47),(.668,.093,.485),post,.023)
    for k in range(-2,3):b.box((0,-.103,rise*.471+k*.078),(.517,.074,.049),('Slate'if b.n==61 else'Bark'),.004)
   if b.med:
    for t in SIDES:b.timber((t*w*.358,-.014,.068),(t*w*.196,-.014,.531*rise),.089,.102,post)
  with b.at((s*(w*.5+over),y,eave),axes=xz(-s*angle)):
   b.box((-s*length*.5,0,.052),(length-.022,depth,.131),roof,.016)
   rows=max(3,int(length/.353));delta=length/rows
   if b.med:
    for k in range(rows):
     b.box((-s*(k+.25)*delta,0,.129),(delta*.36,depth+.036,.055),roof if k%3 else {'Tile':'Sunred','Fir':'Juniper','Juniper':'Fir','SlateBlue':'Blueiron','Seablue':'Ocean','Patina':'Ocean'}[roof],.012)
    cols=round(depth/.611)
    for j in range(cols):
     b.box((-s*length*.494,(j-(cols-1)/2)*depth/cols,.142),(length-.124,.039,.067),roof,.007)
   for t in SIDES:
    b.box((-s*(length*.5-.053),t*(depth*.5+.028),.031),(length-.078,.104,.174),post,.011)
    b.box((-s*(length*.5-.041),t*(depth*.5+.037),.121),(length-.049,.127,.048),'Milk'if b.n!=61 else 'Tin',.008)
   if b.close:
    for j in range(int(depth/.65)):
     b.box((-s*.127,-depth*.5+.265+j*.65,-.043),(.384,.118,.106),post,.01)
  b.box((s*(w*.5+over),y,eave+.048),(.119,depth+.071,.191),post,.015)
 b.bar((0,-front-.102,ridge+.122),(0,rear+.102,ridge+.122),.143,roof,12)
 for t in SIDES:face(b,(0,(-front-.107 if t<0 else rear+.107),ridge+.122),.152,.056,post,12,b=.007)
 if b.n in [1,41,81]:
  x=w*.289;cy=d*.245;cz=z+rise*.239
  footed(b,x,cy,cz,.402,.444,1.104,'Brick',.012)
  b.box((x,cy,cz+1.045),(.512,.546,.112),'Cream',.019)
  b.box((x,cy,cz+1.128),(.475,.524,.079),'Roof',.008)
  b.box((x,cy,cz+1.174),(.312,.363,.024),'Coal',.006)
  if b.close:
   for j in [0,1,2]:worn(b,(x-.076+.077*j,cy-.222,cz+.64+j*.126),.153,.03,'Apricot')
def relaywheel(b,w):
 c=(w/2+.548,-.249,1.172);r=1.04
 b.bar((w/2-.066,c[1],c[2]),(w/2+1.132,c[1],c[2]),.097,'Iron',16)
 x=w/2+1.076
 for t in SIDES:
  footed(b,x,c[1]+t*.476,0,.183,.177,1.152,'Beam')
  b.timber((x,c[1]+t*.09,1.063),(x,c[1]+t*.64,.21),.109,.139,'Wood',(1,0,0))
 b.box((x,c[1],1.072),(.196,1.344,.151),'Bark',.016)
 b.box((x,c[1],1.169),(.243,.32,.223),'Steel',.025)
 with b.part('Waterwheel',c,'X',pi/2,pi/2,motion={'kind':'cycle','degrees':-360,'seconds':8}):
  for s in SIDES:
   z=s*.281
   b.tube((0,0,z),.862,1.03,.091,'WoodRed',36)
   if b.med:b.tube((0,0,z+s*.046),.941,1.009,.028,'Brass',36)
   for i in range(8):
    with b.at(rot=TAU*i/8):
     b.box((.537,0,z),(.772,.104,.074),'Bark',.009)
     if b.close:b.cyl((.957,0,z+s*.065),.023,.028,'Pewter',7,b=.002)
  for i in range(16):
   with b.at(rot=TAU*(i+.25)/16):
    b.box((.981,0,0),(.228,.081,.512),pinegrain(i),.009)
  b.cyl(Z,.183,.74,'Rawhide',16,b=.015)
  for s in SIDES:b.cyl((0,0,.364*s),.151,.039,'Brass',16,b=.008)
 # short chute above the buckets, braced to the wall
 with b.at((c[0],1.385,2.324)):
  b.box((0,0,0),(.525,1.708,.075),'Wood',.007)
  for t in SIDES:b.box((.268*t,0,.058),(.069,1.764,.198),'Beam',.009)
  b.box((0,0,.066),(.481,1.679,.078),'Water',.007)
  for y in(-.552,.245):
   b.box((-.119,y,-.087),(.914,.119,.126),'Bark',.009)
   b.timber((-.54,y,-.687),(.076,y,-.127),.109,.103,'Bark')
def build(b):
 w,d,z,rise,wall,post,roof,trim=HOUSE[b.n]
 b.info.update(roof='Roof',sill=SILL,opening='-Y' if b.n not in [28,53]else'+Y')
 b.box((0,0,.065),(w+.084,d+.084,.13),'Ashlar',.021)
 b.stave((0,0,.127),(w-.085,d-.085,.044),axis=1,boards=round(d/.241),mat=['Wood','Cedar','Teak','Plank'],b=.003)
 for s in SIDES:
  for t in SIDES:
   footed(b,s*(w/2-.079),t*(d/2-.079),.106,.264,.265,z-.057,post,.017)
   footed(b,s*(w/2-.079),t*(d/2-.079),.088,.296,.294,.231,'Stone',.016)
 for i in range(4):
  with b.at(((0,-d/2,0),(w/2,0,0),(0,d/2,0),(-w/2,0,0))[i],rot=i*pi/2):
   facade(b,(w,d)[i%2],z,side_layout(b.n,i,(w,d)[i%2]),wall,post,trim,i)
 passage=next(a for a in front_layout(b.n)if a[2]=='entry')if b.n not in[28,53]else(0,1.017,'entry')
 with b.at((passage[0],-d/2,0))if b.n not in[28,53]else b.at((0,d/2,0),rot=pi):
  footed(b,0,-.267,0,passage[1]+.331,.409,.086,'Stone',.021)
 with b.part('Roof',(0,0,z)):
  # Use absolute local building coordinates while retaining an eaves pivot.
  with b.at((0,0,-z)):
   if b.n==53:booth(b,w,d,z,roof,post)
   else:gable(b,w,d,z,rise,wall,post,roof,trim)
   hardware(b,w,d,z,rise)
 with b.part('Fittings'):
  if b.n in[1,41,28,81]:
   sx={1:.289,28:1.471,41:.289,81:.39}[b.n]
   lettercase(b,(sx,d*.5-.379,SILL-.002),1.103,.438,.993 if b.n in [1,41] else 1.382,post)
  if b.n==61:
   for s in SIDES:
    with b.at((s*1.876,-d/2-.132,.221)):
     b.stave((0,0,1.269),(1.28,.074,2.538),0,6,['Red','Brick','WoodRed'],b=.006)
     for t in (.088,2.455):b.box((0,-.046,t),(1.29,.062,.131),'Milk',.009)
     b.timber((-.574*s,-.054,.116),(.574*s,-.054,2.419),.089,.063,'Milk')
     pin(b,(-s*.459,-.057,1.059),.068,'Iron',.056)
     for t in SIDES:b.box((t*.432,-.023,2.585),(.095,.067,.235),'Iron',.006)
   b.box((0,-d/2-.155,2.899),(5.2,.119,.099),'Iron',.008)
   for s in SIDES:b.box((s*1.844,-d/2-.066,2.892),(.242,.227,.129),'Pewter',.009)
   b.stave((0,d*.222,2.686),(w-.221,d*.514,.102),0,16,b=.006)
   for t in SIDES:
    b.box((0,d*.222+t*d*.19,2.579),(w-.138,.157,.173),'Bark',.009)
   for x in(-2.222,2.222):footed(b,x,.201,.145,.142,.163,2.501,'Bark')
   for t in SIDES:b.timber((1.625+.335*t,-.51,.139),(1.625+.335*t,-.028,2.897),.067,.079,'Wood')
   for j in range(8):b.box((1.625,-.48+j*.058,.323+j*.321),(.738,.075,.061),'Cut',.008)
  if b.n==81:
   y=-d*.5
   with b.at((1.49,y-.478,0)):table(b,Z,1.708,.41,.481,'Teak','Station')
   b.box((1.495,y-.322,.768),(1.72,.087,.287),'Station',.018)
   for t in SIDES:footed(b,1.495+t*.737,y-.325,.035,.076,.069,.854,'Beam',.007)
   b.box((-.987,y-.061,1.304),(.381,.131,.716),'Station',.019)
   b.box((-.987,y-.127,1.308),(.315,.029,.636),'Paper',.008)
   for j in range(6):tick(b,-1.003+(j%2)*.021,y-.142,1.538-.082*j,.219-.022*(j%3),.022,('Station'if j==0 else'Ink'))
   worn(b,(1.647,y-.366,.788),.265,.045,'Wheat')
  if b.n in [1,28,41,53,81]:
   side=1 if b.n in[1,81]else-1
   x=side*(w/2-.574)
   if b.n in[1,81]:x=-1.68 if b.n==1 else 2.184
   if b.n==53:x=.88
   table(b,(x,.196,.146),.614,.747,.792,'Teak',post)
   if b.n!=1:lamp(b,(x,.174,.936),.995,trim)
   else:bucket(b,(x,.174,.936),.139,.222,'Tin','Gum',False)
 if b.n==41:relaywheel(b,w)

def booth(b,w,d,z,roof,post):
 # a bell cap with a finial and a four-sided projecting drip bead
 a=w/2+.263;c=d/2+.284
 for j,(h,u,v,k)in enumerate([(-.024,a,c,'Fir'),(.053,a+.048,c+.048,post),(.159,a+.031,c+.031,roof)]):
  b.box((0,0,z+h),(u*2,v*2,.122 if j<2 else .14),k,.021)
 fields=[(.157,a+.013,c+.013),(.261,a-.038,c-.038),(.572,.769,.708),(1.013,.196,.185),(1.057,.163,.152)]
 b.loft([[(x,y,h+z)for x,y in cutrect(2*u,2*v,.062)]for h,u,v in fields],roof)
 for s in SIDES:
  for t in SIDES:
   b.rope([(s*(u-.011),t*(v-.011),z+h+.016)for h,u,v in fields],.049,'Patina',7)
   if b.med:
    b.timber((s*(w*.5-.034),t*(d*.5-.034),z-.326),(s*(w*.5+.119),t*(d*.5+.117),z-.019),.071,.074,post)
 b.box((0,0,z+1.064),(.396,.383,.095),'Brass',.014)
 profile(b,(0,0,z+1.097),[(0,.053),(.1,.069),(.148,.113),(.207,.134),(.281,.074),(.431,.007)],'Brass',14,smooth=True)
 plate4(b,(0,-c-.067,z-.056),.212,'Marigold','Milk')
def hardware(b,w,d,z,rise):
 f=-d/2
 if b.n==61:
  with b.at((0,.168,z+rise+.071)):
   b.box((0,0,.229),(.862,.845,.769),'Station',.022)
   b.box((0,0,.225),(.917,.914,.109),'Milk',.012)
   for i in range(4):
    with b.at(rot=pi*.5*i):
     b.box((0,-.424,.455),(.584,.031,.337),'Beam',.008)
     if b.med:
      for j in range(4):b.box((0,-.455,.324+j*.084),(.558,.071,.048),'Cream',.006)
   b.box((0,0,.657),(1.046,1.027,.092),'SlateBlue',.012)
   b.loft([[(x,y,h)for x,y in cutrect(2*a,2*a,.031)]for h,a in [(.686,.51),(.817,.324),(1.134,.051)]],'Patina')
   b.cyl((0,0,1.299),.024,.438,'Brass',10)
   b.bar((-.426,0,1.443),(.42,0,1.443),.023,'Brass',7)
   flat_front(b,(.411,0,1.443),[(-.063,-.098),(.136,0),(-.063,.098)],.029,'Gold')
   for s in SIDES:along(b,(-.334+s*.076,0,1.442),.085,.031,.204,-.29,'Gold')
 if b.n==81:
  # clock and station eyebrow
  with b.at((0,f-.062,z+.514)):
   face(b,Z,.352,.14,'Juniper',24,b=.012)
   face(b,(0,-.073,0),.302,.024,'Milk',24,b=.008)
   if b.med:
    for i in range(12):
     a=i*pi/6
     tick(b,cos(a)*.245,-.086,sin(a)*.245,.054 if i%3==0 else .029,.014,'Bark',a)
   b.timber((0,-.094,0),(-.155,-.094,.103),.024,.014,'Ink')
   b.timber((0,-.104,0),(.152,-.104,.163),.019,.011,'Ink')
   pin(b,(0,-.096,0),.038,'Gold',.041)
  with b.at((0,f-.555,2.465),tilt=.153):
   b.box(Z,(w+.062,1.212,.109),'Patina',.014)
   b.box((0,-.604,-.03),(w+.088,.092,.185),'Station',.017)
   b.box((0,-.631,.044),(w+.124,.076,.062),'Cream',.009)
   if b.med:
    for i in range(11):b.box(((i-5)*.526,0,.064),(.048,1.211,.042),'Ocean',.003)
  for x in(-2.556,-.965,.73,2.478):
   b.box((x,f-.49,2.342),(.088,1.02,.105),'Station',.007)
   brace3(b,(x,f-.043,1.78),.525,'Station')
 if b.n==28:
  with b.at((0,f-.433,2.173),tilt=.236):
   for j in range(-4,5):
    col='Turquoise' if j%2==0 else'Cream'
    x=j*.254
    b.box((x,0,0),(.251,.987,.051),col,.009)
    b.box((x,-.474,-.082),(.25,.068,.18),col,.023)
   for s in SIDES:
    b.bar((s*1.097,-.438,-.038),(s*1.097,.478,-.048),.024,'Brass')
    b.bar((s*1.097,-.439,-.052),(s*1.097,.423,-.536),.019,'Brass')
