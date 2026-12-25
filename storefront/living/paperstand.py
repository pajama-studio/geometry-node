"""Around the news stand. Abstract printed paper, a weather vane and a hanging sign."""
from sailcloth import *
def assemble(b,j):
 globals()['edition lectern bench gull inn'.split()[j]](b)
def typeface(b,title,p,h,m):
 # A few enamel shopfront capitals. One centre-line stroke per curved or straight run.
 strokes={
 'P':[[(0,0),(0,1)],[(0,1),(.47,1),(.618,.961),(.704,.849),(.704,.631),(.62,.526),(.471,.485),(0,.485)]],
 'O':[[(.36+.36*cos(a),.5+.5*sin(a))for a in graded(0,TAU,23 if b.detail else 15)]],
 'S':[[(.675,.91),(.519,.996),(.277,.996),(.088,.923),(.02,.797),(.036,.659),(.14,.569),(.573,.411),(.691,.297),(.699,.167),(.592,.044),(.442,.007),(.221,.004),(.014,.116)]],
 'T':[[(0,1),(.716,1)],[(.357,1),(.357,0)]],
 'I':[[(.037,0),(.668,0)],[(.353,0),(.353,1)],[(.037,1),(.668,1)]],
 'N':[[(0,0),(0,1),(.717,0),(.717,1)]]}
 with b.local(p,s=h):
  for k,c in enumerate(title):
   x=(k-(len(title)-1)*.5)*1.116-.351
   for line_no,line in enumerate(strokes[c]):
    for row,((a,u),(d,v))in enumerate(zip(line,line[1:])):
     if len(line)<5:
      b.rod2((x+a,0,u),(x+d,0,v),.079+.005*((line_no+row)%2),m,n=10 if b.detail else 7)
    if len(line)<5:
     for a,u in line:b.oval((x+a,0,u),.089,m)
    else:
     with b.direct():b.rope([(x+a,0,u)for a,u in (line[:-1]if c=='O' else line)],.082,m,10 if b.detail else 7,c=='O')
def paragraph(u,v,n=17):
 if min(u,v,1-u,1-v)<0:return False
 row=int(n*u);offset=(row*7%5)*.056
 return (u*n-row)<.328 and v+offset<.98 and not(row%4==0 and v<.093)
def masthead(u,v):
 if min(v,1-v)<.069 or u<.082 or u>.938:return 'Ecru'
 if .103<u<.147:return 'TarBlue' if v<.863 else 'Ecru'
 if .16<u<.188 and v<.462:return 'PumpRed'
 if .219<u<.641 and v<.592:
  # A tiny two-ink front page picture of the lighthouse on a spit of rock.
  if u>.552+.04*sin(v*14):return 'Deeps' if v>.39 else 'Creek'
  if abs(v-.274)<.042+.125*(u-.38) and u>.291:return 'PumpRed' if u<.352 or .421<u<.465 else 'Salt'
  if .352<u<.39 and abs(v-.274)<.067:return 'Deeps'
  if ((v-.47)*.76)**2+(u-.301)**2<.048**2:return 'Saffron'
  return 'SeaGlass'
 if .211<u<.636 and paragraph((u-.212)/.425,(v-.626)/.307,8):return 'PostBlue'
 for j in range(3):
  if paragraph((u-.68)/.242,(v-.067-j*.294)/.266,5):return 'IronGrey'
 return 'Ecru'
def edition(b):
 for s in [-1,1]:
  x=.493*s
  b.chamfer((x,0,.056),(.216,.784,.112),'Oiled',.06,.013)
  b.plate((x,.122,1.02),(.104,.107,1.866),'Creek',.043,.012)
  b.rod2((x,-.301,.083),(x,.103,.663),.03,'Linseed')
  b.dowel((x,.122,1.859),.074,.122,'Brass',bevel=.009)
 b.plate((0,.122,1.13),(.954,.068,1.139),'Oiled',.043,.014)
 b.plate((0,.071,1.131),(.872,.043,1.122),'Canvas',.019,.005)
 b.plate((0,.092,1.847),(1.118,.136,.319),'PumpRed',.114,.015)
 typeface(b,'POST',(0,.021,1.76),.174,'Salt')
 for x in [-.471,.471]:b.disc((x,.024,1.861),.02,.022,'Brass')
 # Bundled returns lie with their folded spines facing the path.
 b.chamfer((0,.092,.324),(1.073,.46,.077),'SprucePaint',.036,.011)
 for x in [-.23,.209]:
  for j in range(4):
   b.chamfer((x,.086,.374+.032*j),(.384,.331,.031),'Ecru'if j%2 else 'Oat',.016,.011)
  for y in [-.08,.25]:b.plate((x,y,.426),(.039,.018,.127),'Koi',.008,.003)
  b.chamfer((x,.085,.484),(.042,.349,.016),'Koi',.009,.004)
 def paper(u,v):
  return (.811*(v-.5),.036-.061*u-.018*u*sin(2.81*v+.53*u)-.067*u*u,1.657-1.011*u+.017*u*u*sin(TAU*v))
 for x in [-.326,.326]:
  b.plate((x,.029,1.641),(.144,.092,.093),'Deeps',.027,.008)
  b.plate((x,-.015,1.619),(.103,.022,.066),'Brass',.013,.004)
  b.disc((x,-.025,1.633),.012,.021,'IronGrey')
 def curl(t,u):return (-.52-8.34*gust(t,.224*u)+2.8*wash(t,u,2))if u>0 else 0.
 bones=b.chain('Leaf',lambda u:paper(u,.5),X,curl,9)
 b.textile(paper,masthead,84 if b.detail else 52,58 if b.detail else 34,.007,bones,'Canvas')
def lectern(b):
 # A portable folding stand. Three feet and a separate height screw.
 for k in range(3):
  with b.local(yaw=120*k+25):
   b.dowel((.313,0,.051),.046,.102,'IronGrey',bevel=.013)
   b.rod2((.312,0,.061),(0,0,.463),.021,'Deeps')
   b.rod2((.227,0,.173),(0,0,.195),.013,'Brass')
 b.dowel(vz(.463),.037,.658,'PostBlue',bevel=.007)
 b.dowel(vz(1.067),.023,.674,'Brass',bevel=.006)
 for z in [.191,.429,.774]:
  b.dowel(vz(z),.052,.071,'Deeps',bevel=.011)
 b.disc((0,-.061,.781),.033,.052,'Koi',bev=.009)
 b.disc((0,0,1.347),.06,.239,'Brass',X,bev=.008)
 with b.local((0,-.097,1.335),tip=-17):
  b.plate(Z,(1.013,.085,.741),'Oiled',.087,.012)
  b.chamfer((0,-.106,-.338),(.988,.209,.044),'Linseed',.024,.01)
  for s in [-1,1]:
   b.plate((s*.214,-.056,.009),(.425,.041,.655),'HarbourRed',.017,.004)
   b.plate((s*.21,-.083,.014),(.407,.027,.626),'Canvas',.009,.004)
  b.dowel((0,-.097,.022),.017,.682,'Deeps',bevel=.004)
  b.plate((.017,-.119,.314),(.102,.064,.093),'Brass',.019,.008)
  def print_run(u,v):
   if .094<u<.83 and .836<v<.878:return 'IronGrey'
   if v<.748 and .099<u<.911 and int(v*38)%8 in [2,4,6]:return 'Gale'
   return 'Salt'
  b.textile(lambda u,v:(-.013-.392*u,-.101-.022*sin(pi*u),-.29+.611*v),print_run,8,38,.008)
  def page(u,v):return (.011+.379*u,-.107-.062*u*u-.009*v*u,-.286+.602*v+.016*u)
  # All leaf movement stays above the baton's channel on the shelf.
  ribs=b.chain('Breeze',lambda u:page(u,.5),UP,lambda t,u:-16.*gust(t,.177*u)+2.419*wash(t,u,2.0),8)
  b.textile(page,print_run,24 if b.detail else 13,38,.009,ribs)
  b.rod2((-.364,-.153,-.303),(.421,-.153,-.309),.011,'Oat',.006)
  b.rod2((-.368,-.153,-.301),(-.191,-.153,-.305),.018,'Deeps',.014)


def coast(u,v):
 # A river, three islands, wharves, track and a red destination pin.
 if min(u,1-u,v,1-v)<.04:return 'Oat'
 if .051<v<.088 or .907<v<.943 or .963<u<.976:return 'IronGrey'
 u=(u-.347)*1.516
 x=u*1.46
 if hypot(x-.347,v-.431)<.05:return 'Koi'
 if hypot(x-.347,v-.431)<.081:return 'Salt'
 river=.649+.129*sin(x*6.2-.397)+.075*sin(x*17.1+.2)
 hill=.233+.091*sin(x*6)+.1*cos(x*13.41)
 side=x+.071*cos(11.06*v)
 if .21<x<.271 and .5<v<.788 or .751<x<.791 and .437<v<.686:return 'Rum'
 if .068<x<.64 and abs(v-(.411+.048*sin(17*x)))<.016:return 'BloodOrange'
 if (x-.978)**2+(v-.705)**2<.106**2 or (x-.812)**2+(v-.834)**2<.064**2 or (x-1.18)**2+(v-.724)**2<.044**2:return 'Lilypad'
 if v>river:return 'SeaGlass' if v<river+.061 else 'Twill'
 if v>river-.05:return 'Oat'
 if v<hill:return 'Lilypad'if sin(x*38)>-.84 else 'Moss'
 if int(side*19)%3==1 or int((v-.031*sin(x*10))*25)%4==0:return 'Salt'
 return 'Swede'
def bench(b):
 # An oiled slat seat. A parcel pins the west fold of a guide map to the seat.
 for s in [-1,1]:
  x=.761*s
  for k in [-1,1]:
   b.chamfer((x,k*.251,.041),(.132,.155,.082),'SprucePaint',.032,.013)
   b.rodcurve([(x,k*.248,.051),(x,k*.19,.227),(x,k*.241,.434)],.038,'Creek')
  b.chamfer((x,-.011,.411),(.104,.708,.079),'Creek',.023,.009)
  b.rodcurve([(x,.193,.377),(x,.32,.473),(x,.351,.934)],.038,'Creek',10)
  with b.local((s*.89,0,0)):
   b.rodcurve([(0,-.231,.462),(0,-.276,.756),(0,-.068,.734),(0,.32,.759)],.026,'SprucePaint',11)
   b.rod2((0,.261,.47),(0,.268,.747),.029,'Creek')
  for z,y in [(.659,.281),(.843,.307)]:b.disc((x,y-.044,z),.017,.031,'Brass')
 for j in range(5):
  b.chamfer((0,-.278+.123*j,.477),(1.966,.116,.068),'Rum'if j!=3 else 'Board',.022,.009)
 for z,y in [(.659,.281),(.843,.307)]:
  with b.local((0,y,z),tip=-8):
   b.plate(Z,(1.989,.079,.165),'Linseed',.032,.011)
 b.rod2((-.774,.21,.172),(.774,.21,.172),.029,'SprucePaint')
 def page(u,v):
  q=max(0,(u-.341)/.659)
  return (-.79+1.523*u,-.284+.479*v,.515+.031*q+.09*q*q+.026*q*sin(3*pi*v+6*u))
 def hinge(t,u):return 0 if u==0 else -(.491+13.7*gust(t,.18*u))+2.314*wash(t,u,2)
 bones=b.chain('Map',lambda u:page(.341+.659*u,.5),Y,hinge,8)
 b.textile(page,coast,112 if b.detail else 59,42 if b.detail else 24,.009,bones,'Oat',coords=lambda u,v:(u-.341)/.659)
 with b.local((-.555,-.04,.516),yaw=-7):
  b.chamfer(vz(.114),(.401,.36,.228),'Oat',.038,.012)
  b.chamfer(vz(.116),(.063,.364,.242),'Creek',.018,.009)
  b.chamfer(vz(.117),(.412,.057,.233),'HarbourRed',.018,.009)
  for s in [-1,1]:
   with b.local((s*.038,.022,.247),yaw=s*-12,tip=19):
    b.loop((0,0,0),.046,.008,'Koi',UP,20)
  b.dowel(vz(.244),.039,.018,'Koi',bevel=.005)


def gullwing(b,s):
 # Continuous tapered aerofoil: a smooth leading edge and five separate lobes cut into the tip.
 def center(u):
  return (.047+.092*sin(pi*u)-.287*u*u,s*(.081+.867*u),2.138+.279*u+.061*sin(1.37*pi*u))
 def theta(t,u):
  a=pulse(t,.051,.328,.536,.918)
  if u==0:return s*(2.+22.2*a+4.85*wash(t,u,3))
  return s*(1.38*wash(t,u,3)+(.35+u*4.3)*(a-.68))
 names=b.chain('LeftWing' if s<0 else 'RightWing',center,X,theta,7)
 n=20 if b.detail else 12;N=39 if b.detail else 23
 loops=[];cols=[];weights=[]
 for k in range(N+1):
  u=k/N;mid=center(u)
  wing=.19*(.585+.47*sin(pi*u))*(1-.902*smooth((u-.72)/.28))
  pts=[]
  for x,y in circ(n):
   serration=(.053+.13*u)*wing*(.5-.5*cos(TAU*u*10))*smooth((u-.38)*4)*max(0.,-x)**3
   pts.append(plus(mid,(wing*x+serration,0,(-s*y*.052*(1-.896*u)+.014*(1-x*x)*(1.-.994*u)+.031*x*u))))
  loops.append(pts);weights.extend([u]*n)
  if k:cols.append('Deeps' if u>.849 else 'Salt' if u>.781 else 'BlueTin' if u>.321 else 'Cloud')
 with b.direct():b.loft(loops,cols,True)
 b.fabric(names,weights)
def gull(b):
 b.chamfer(vz(.067),(.783,.688,.134),'IronGrey',.184,.022)
 b.chamfer(vz(.157),(.722,.623,.085),'SprucePaint',.151,.017)
 b.chamfer(vz(.759),(.661,.563,1.179),'Koi',.164,.027)
 b.chamfer(vz(.248),(.689,.591,.125),'PumpRed',.164,.014)
 b.plate((0,-.284,.626),(.462,.052,.477),'PumpRed',.051,.012)
 b.plate((0,-.315,.635),(.348,.027,.278),'Oat',.018,.009)
 for j in range(3):
  b.plate((-.029,-.33,.671-j*.043),(.197+j*.019,.011,.013),'Gale',.005,.002)
 b.disc((0,-.321,.43),.038,.051,'Brass',bev=.008)
 b.plate((0,-.285,1.093),(.481,.066,.122),'Nori',.038,.009)
 b.chamfer((0,-.325,1.16),(.553,.164,.052),'HarbourRed',.021,.01)
 with b.local((.024,-.372,1.04),tip=-52):
  b.plate(Z,(.258,.014,.157),'Ecru',.009,.004)
  for x in [-1,1]:
   b.rod2((.115*x,-.007,.061),(0,-.007,-.031),.0045+.0008*x,'Flax')
  b.disc((0,-.011,-.021),.018,.013,'Koi',bev=.003)
 b.chamfer(vz(1.322),(.713,.623,.083),'Brass',.17,.017)
 b.chamfer(vz(1.406),(.791,.686,.141),'Creek',.209,.03)
 b.bell(vz(1.464),.267,.157,'SprucePaint')
 b.dowel(vz(1.697),.029,.279,'Brass',bevel=.009)
 for z in [1.621,1.758]:b.dowel(vz(z),.049,.035,'CopperLight',bevel=.004)
 with b.sway('Vane',vz(1.793),lambda t:-14.6+23.66*wash(t,.05,1),UP):
  b.dowel(vz(1.813),.027,1.521,'Brass',X,.006)
  b.rod2((.69,0,1.813),(.941,0,1.813),.101,'Brass',.007)
  for s in [-1,1]:b.rod2((-.513,0,1.813),(-.731,0,1.813+s*.114),.024+s*.0011,'Brass')
  # Two feet lock the cast gull to the vane.
  for k in [-1,1]:
   x=.077*k
   b.rod2((x-.03,0,1.819),(x,0,2.027),.018,'Cider')
   b.oval((x,0,1.833),(.074,.035,.025),'Saffron')
  b.oval(vz(2.098),(.358,.168,.16),'Salt')
  b.oval((-.123,.0,2.14),(.282,.162,.131),'Cloud')
  b.oval((.251,0,2.226),(.138,.132,.131),'Salt')
  b.rod2((.343,0,2.221),(.517,0,2.192),.048,'Cider',.016)
  b.oval((.486,0,2.189),(.028,.023,.026),'Koi')
  for k in [-1,1]:
   b.oval((.313,.109*k,2.246),.022,'TarBlue')
   if b.detail:b.oval((.327,k*.124,2.254),.006,'Salt')
   with b.local((-.361,.045*k,2.12),yaw=-k*12,roll=11):
    b.oval(Z,(.193,.083,.033),'Salt')
    b.oval((-.142,0,0),(.062,.067,.024),'Deeps')
   gullwing(b,k)


def inn(b):
 # The Two Fins at the quay. The fish sweeps its little copper tail inside the frame.
 x=-.844
 b.chamfer((-.286,.002,.062),(1.855,.66,.124),'MossBrick',.145,.021)
 b.chamfer((-.286,.002,.14),(1.8,.614,.071),'LimeStone',.13,.014)
 b.chamfer((x,0,1.313),(.183,.191,2.367),'SprucePaint',.028,.012)
 for z,h in [(.237,.21),(.418,.062),(2.174,.083),(2.503,.094)]:
  b.chamfer((x,0,z),(.235,.237,h),'Creek',.034,.01)
 b.oval((x,0,2.616),.109,'Brass')
 b.plate((-.159,0,2.34),(1.711,.142,.161),'Oiled',.071,.011)
 b.disc((x,-.097,2.337),.042,.047,'Brass')
 b.disc((.585,-.067,2.339),.031,.044,'Brass')
 b.rodcurve([(x,0,2.432),(-.53,0,2.729),(-.205,0,2.369),(.526,0,2.398)],.023,'Brass',19 if b.detail else 11)
 x0=-.037
 pivot=(x0,0,2.243)
 for s in [-1,1]:
  xh=x0+.336*s
  b.plate((xh,0,2.292),(.063,.118,.154),'Nori',.023,.007)
  b.dowel((xh,0,2.243),.022,.154,'Brass',X,.007)
 with b.sway('HouseSign',pivot,lambda t:18.37*wash(t,0,2)+3.82*wash(t,.421,3),X):
  for s in [-1,1]:
   xh=x0+.39*s
   b.plate((xh,0,2.122),(.032,.073,.29),'Brass',.013,.006)
   b.dowel((xh,0,2.243),.034,.038,'Brass',X,.006)
   b.disc((xh,-.059,1.978),.022,.033,'CopperLight')
  # Raised two-sided green enamel signboard with a gold lip.
  b.plate((x0,0,1.667),(1.226,.098,.768),'Creek',.218,.014)
  for face in [0,180]:
   with b.local((x0,0,1.667),yaw=face):
    b.plate((0,-.048,0),(1.148,.026,.691),'Cider',.18,.007)
    b.plate((0,-.061,0),(1.089,.019,.631),'Nori',.151,.005)
    typeface(b,'INN',(-.149,-.073,-.102),.199,'Canvas')
    b.oval((.354,-.075,.013),(.112,.025,.088),'Koi')
    for j in [-1,1]:
     with b.local((.251,-.075,.014),roll=-j*42):b.oval((-.021,0,0),(.066,.021,.033),'Cider')
    b.disc((.406,-.099,.034),.014,.009,'Salt',bev=.002)
    for j in [-1,1]:
     b.bend([(u,-.076,j*(.171+.024*sin(40*u)))for u in graded(.223,.447,12)],.009,'Oat',7)
 # Two matching feet support a chalk menu writing surface independently.
 for s in [-1,1]:
  b.chamfer((x0+s*.324,0,.207),(.117,.496,.076),'Oiled',.023,.008)
  for k in [-1,1]:
   b.rod2((x0+s*.324,k*.177,.211),(x0+s*.324,0,1.036),.034,'Oiled')
 b.dowel((x0,0,1.036),.036,.803,'Brass',X,.008)
 with b.local((x0,-.093,.668),tip=-12):
  b.plate(Z,(.779,.074,.724),'Linseed',.057,.011)
  b.plate((0,-.042,0),(.692,.027,.648),'TarBlue',.049,.009)
  b.arc((0,-.058,.178),X,UP,.154,.116,.012,'Ecru',180,360,18)
  b.rod2((-.16,-.058,.181),(.16,-.058,.181),.011,'Ecru')
  b.rod2((-.062,-.06,.052),(.062,-.06,.052),.009,'Oat')
  for xh in [-.069,0,.069]:
   b.rodcurve([(xh,-.058,.213),(xh+.036,-.058,.236),(xh-.034,-.058,.253),(xh,-.058,.282)],.008,'Mist',9)
  for j in range(3):
   b.plate((-.075,-.057,-.052-.079*j),(.358-.062*(j%2),.014,.021),'Oat',.009,.004)
   b.plate((.212,-.057,-.052-.079*j),(.091,.017,.018),'Cider',.009,.003)
  b.chamfer((0,-.06,-.321),(.651,.093,.033),'Oiled',.016,.006)
  b.dowel((.202,-.081,-.296),.013,.136,'Ecru',X,.003)

