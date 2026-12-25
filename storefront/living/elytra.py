"""Articulated hard covers, horns, mandibles and faces for the beetle cabinet."""
from hexapod import *
def shell(b,k,mid,w,d,h,col,lining='Tuber',taper=0.,stripe=False):
 # The upper shell turns over a small lip. A flatter lower arc closes the volume.
 n=b.lod(16,8,6);l=b.lod(24,12,9)
 def place(a,y,depth=0.):
  f=sqrt(max(.00003,1-y*y))*(1-taper*y)
  return plus(mid,(k*(.00094+sin(a)*w*f),y*d,(cos(a)*h+depth)*f))
 rows=[]
 for v in graded(-1.479,1.467,l):
  y=sin(v);loop=[place(a,y)for a in graded(.019,pi*.499,n)]
  loop+= [place(pi*.499,y,-h*.073),place(.724,y,-h*.858),place(.026,y,-1.137*h)]
  if k<0:loop.reverse()
  rows.append(loop)
 data=[]
 for j in range(l):
  line=[(stripe if stripe and a in (n-3,n-2)else col)for a in range(n)]+[lining]*4
  if k<0:line=line[-2::-1]+line[-1:]
  data.append(line)
 b.spanform(rows,plus(mid,(k*.00094,-d,0)),plus(mid,(k*.00094,d,0)),data)
 def badge(u,v,r,m,fx=1):
  a=u*DEG;p=place(a,v)
  L=sqrt(max(.01,1-v*v))*(1-taper*v)
  direction=unit((k*sin(a)/w,(v*(1-taper*v)/sqrt(1-v*v)+taper*sqrt(1-v*v))/d/L*L,cos(a)/h))
  with b.at(p,axes=side_frame(direction,Y)): 
   b.oval((0,0,-r*.097),(r*fx,r*.986,.238*r),m)
 return badge
def wingcase(b,w,d,h,base,col,sweep=0,fan=0,taper=0,marks=None,rim=None,lining='Tuber',progress=None):
 active=progress or (lambda t:pulse(t,.157,.349,.636,.882))
 for k in SIDES:
  point=(k*.002,base[1]-1.001*d,base[2])
  def open_case(t,k=k):
   u=DEG*sweep*active(t)
   return qmul(qrot(X,1.14*u),qmul(qrot(Y,k*.021*u),qrot(UP,-k*.516*u)))
  with b.bone('Cover'+label(k),point,quat=open_case if sweep else None):
   f=shell(b,k,base,w,d,h,col,lining,taper,rim)
   if marks:marks(b,k,f)
  if fan:
   point=(k*.036,base[1]-.18*d,base[2]+.008)
   b.oval(plus(point,(0,-.004,-.007)),(.011,.017,.012),'Anise')
   def extend_wing(t):
    u=pulse(t,.304,.451,.609,.72)
    return (.50+.50*u,.58+.42*u,1)
   def open_wing(t,k=k):
    u=pulse(t,.315,.462,.599,.727)
    return qmul(qrot(UP,-k*DEG*fan*u),qrot(X,DEG*u*(15+5*beat(t,6))))
   with b.bone('FlightWing'+label(k),point,quat=open_wing,scale=extend_wing):
    with b.local(point,yaw=-k*5):
     hull(b,(0,d*.98,0),w*.348,d*1.045,.00384,'WingGlass',point=-.167)
     b.capsule(Z,(0,1.96*d,.0021),.00241,'Pollen',.0011)
     if b.detail:
      for j in range(4):
       for a in SIDES:b.rod2((0,d*(.185+j*.326),.00351),(a*(.218+.067*sin(.87*j))*w,d*(.58+j*.337),.00257),.00103,'PondWing',.00058)
def ladybird(b):
 H=.073
 travel=flight('still',2)
 with b.bone('Thorax',(0,0,H),move=travel):
  legs(b,H,travel,span=.145,rise=.014,hip=.036,between=.036,gauge=.00685,knee='Char')
  hull(b,(0,.027,H-.006),.078,.092,.031,'Char')
  b.oval((0,-.043,H+.019),(.076,.055,.053),'Anise')
  for k in SIDES:
   with b.local((.052*k,-.067,H+.033),roll=k*32):
    b.oval(Z,(.016,.026,.026),'IvorySilk')
  face(b,(0,-.093,H+.011),(.047,.037,.038),c='Char',tone='EnamelEye',feel='beetle',length=.057,eyes=.402,look=7,antennacolor=('Char','Whisker'))
  def dots(b,k,badge):
   for u,v,r in [(59,-.265,.0146),(21,.131,.0178),(48,.563,.0144)]:badge(u,v,r,'Basalt')
   badge(5.02,-.532,.0151,'Basalt',.538)
  wingcase(b,.098,.103,.085,(0,.035,.089),'ShellRed',46,74,.03,dots,'Tuscan','Tuber')



def stag(b):
 H=.082;travel=flight('dip')
 with b.bone('Thorax',(0,0,H),move=travel):
  legs(b,H,travel,'probe',form='spine',gauge=.0069,span=.145,hip=.027,rise=.021,long=1.33,between=.038,knee='ChestnutWing')
  hull(b,(0,.038,H),.07,.118,.039,'Anise')
  hull(b,(0,-.048,H+.011),.069,.048,.05,'Basalt')
  wingcase(b,.073,.088,.042,(0,.073,H+.009),'ChestnutWing',taper=.135,rim='Tuber',lining='Whisker')
  def horns(b,w,d,h):
   for k in SIDES:
    hinge=(.033*k,-.648*d,-.003)
    def scissor(t,k=k):
     v=seqkey(t,(0,1),(.178,13),(.275,4),(.43,19),(.633,17),(.688,-4),(.77,-4),(.934,1))
     return k*v
    with b.bone('Antler'+label(k),hinge,scissor):
     b.rodcurve([hinge,(k*.074,-.073,-.003),(k*.066,-.127,.037),(.017*k,-.162,.018)],(.0142,.0043),'Whisker',b.lod(15,8,7))
     for a,y,z,t in [(.056,-.084,.009,.031),(.047,-.126,.021,.021)]:
      b.capsule((k*a,y,z),(k*(a-t),y-.016,z+.008),.0086,'Whisker',.0019)
     b.capsule((.035*k,-.145,.022),(.031*k,-.169,.041),.0063,'Anise',.002)
  face(b,(0,-.105,H+.009),(.069,.046,.041),'Char','EnamelEye','arch',.078,.228,4,spec=horns)
def giraffe(b):
 H=.083;travel=flight('sway',1)
 with b.bone('Thorax',(0,0,H),move=travel):
  legs(b,H,travel,'idle',span=.125,rise=.025,between=.033,gauge=.00475,hip=.019,long=1.26)
  hull(b,(0,.029,H),.052,.086,.033,'Anise')
  wingcase(b,.055,.067,.05,(0,.042,H+.004),'ShellRed',taper=-.173,rim='Puff',lining='Tuscan')
  b.oval((0,-.037,H),(.033,.036,.031),'Anise')
  a=(0,-.049,H+.013);c=(0,-.104,.199)
  with b.bone('FirstNeck',a,lambda t:11*beat(t,1,.15),X):
   b.capsule(a,c,.016,'Char',.011,.006);b.oval(c,.0172,'Anise')
   with b.bone('Fold',c,lambda t:51*beat(t,1),UP):
    q=(0,-.166,.181)
    b.capsule(c,q,.0125,'Char',.015)
    face(b,(0,-.174,.178),(.026,.028,.02),'Basalt','Whisker','arch',.042,.44,13,True)
def rhino(b):
 H=.074;travel=flight('dip',1)
 with b.bone('Thorax',(0,0,H),move=travel):
  legs(b,H,travel,'idle','shovel',span=.151,rise=.024,between=.037,gauge=.0093,hip=.032,long=1.295,knee='Whisker')
  hull(b,(0,.017,H),.092,.123,.044,'Whisker')
  wingcase(b,.092,.105,.075,(0,.055,H+.011),'Tuber',taper=.072,rim='ChestnutWing',lining='Whisker')
  hull(b,(0,-.063,H+.016),.089,.076,.07,'Whisker',point=-.081)
  b.rodcurve([(0,-.055,.152),(0,-.088,.213),(0,-.156,.186),(0,-.176,.156)],(.026,.008),'Whisker',b.lod(14,7,5))
  def horn(b,w,d,h):
   b.rodcurve([(0,-.021,.003),(0,-.103,-.021),(0,-.149,.025),(0,-.164,.098)],(.023,.0097),'Anise',b.lod(17,9,5))
   for k in SIDES:
    b.capsule((0,-.162,.092),(.024*k,-.184,.112),.011,'Anise',.0047)
    b.capsule((.022*k,-.182,.11),(.017*k,-.184,.123),.0052,'Anise',.002)
  face(b,(0,-.129,H),(.052,.043,.043),'Anise','Basalt','beetle',.051,.326,pose=(X,lambda t:8+12*beat(t,1)),spec=horn)
def pincers(b,suffix='Jaw',width=.021,length=.056,shade='Wool',amount=17,angle=0.):
 for k in SIDES:
  a=(k*width,-.015,0)
  def eat(t,k=k):return k*(angle+amount*cycle(t,2))
  with b.bone(suffix+label(k),a,eat):
   b.rodcurve([a,(width*k*1.45,-length*.734,0),(k*.762*width,-length,.011),(k*.226*width,-length,.006)],(.24*width,.071*width),shade,b.lod(10,6,5))
   b.capsule((width*k*1.045,-length*.64,.004),(k*.649*width,-length*.723,.005),.146*width,shade,.048*width)
def tiger(b):
 H=.108
 def run(t):return seqkey(t,(0,0),(.197,1),(.294,1),(.509,2),(.615,2),(.861,3),(.947,3))
 def travel(t):return (.004*beat(run(t)),.004*beat(run(t),2),.0036*beat(run(t),2))
 with b.bone('Thorax',(0,0,H),move=travel):
  legs(b,H,travel,'rush',span=.142,rise=.016,between=.029,gauge=.0046,hip=.016,long=1.474,coat='PineWing',knee='CopperShell',strideRate=run)
  hull(b,(0,.061,H),.048,.116,.032,'PineWing')
  hull(b,(0,-.049,H+.003),.031,.047,.029,'FirWing')
  def markings(b,k,f):
   for j,(u,v)in enumerate([(49,-.68),(42,-.415),(24,.017),(36,.145),(47,.162),(41,.617)]):f(u,v,.0084 if j!=5 else .0107,'Parsnip',.96)
  wingcase(b,.051,.103,.041,(0,.072,H+.004),'FirWing',taper=.257,marks=markings,rim='PondWing')
  face(b,(0,-.095,.111),(.046,.041,.036),'PineWing','EnamelEye','straight',.088,.48,13,spec=lambda b,*_:pincers(b,width=.024,length=.081))
def turtle(b):
 H=.055;travel=flight('dip')
 with b.bone('Thorax',(0,0,H),move=travel):
  legs(b,H,travel,'probe',span=.121,rise=.009,between=.028,gauge=.006,hip=.023,long=.987,coat='CopperShell',knee='Amber')
  hull(b,(0,.008,H),.081,.094,.03,'Pollen')
  face(b,(0,-.107,H-.004),(.034,.032,.024),'Pollen','Whisker','club',.067,.32,4)
  with b.bone('Shield',(0,-.058,H+.005),lambda t:16*cycle(t,1),X):
   b.oval((0,.005,H+.005),(.117,.127,.0124),'PollenLight')
   hull(b,(0,.014,H+.028),.092,.094,.047,'Marigold',point=.182)
   for k in SIDES:
    with b.local((k*.044,.015,.115),roll=k*28):b.oval(Z,(.017,.035,.009),'PollenLight')
    for j in range(7):
     u=-1.33+j*.443
     b.oval((k*.105*cos(u),.005+.115*sin(u),H+.009),(.0043,.0043,.0034),'Porcelain')
   b.bend([(0,.014+.089*sin(a),.079+.047*cos(a)) for a in graded(-1.32,1.32,b.lod(25,12,8))],.00243,'AmberEye')
def longhorn(b):
 H=.091;travel=flight('still')
 with b.bone('Thorax',(0,0,H),move=travel):
  legs(b,H,travel,'probe',span=.126,gauge=.00526,hip=.021,between=.029,long=1.42,coat='InkWing',knee='Mist')
  hull(b,(0,.048,H),.054,.117,.033,'Basalt')
  b.oval((0,-.052,H),(.055,.052,.044),'InkWing')
  for k in SIDES:b.capsule((k*.04,-.051,H+.004),(k*.078,-.06,H+.022),.013,'InkWing',.0024)
  def marble(b,k,f):
   for j in range(11 if b.detail else 6):f(16+(j*47)%63,-.753+(j*31%72)*.021,.005+j%3*.0013,'IvorySilk')
  wingcase(b,.058,.107,.044,(0,.06,H+.005),'InkWing',taper=.244,marks=marble)
  def antenna(b,w,d,h):
   for k in SIDES:
    p=(.021*k,-.015,.025)
    with b.bone('Feeler'+label(k),p,lambda t,k=k:k*(11*beat(t,2,.127*k)-6),UP):
     q=(.103*k,-.077,.097)
     b.capsule(p,q,.0068,'Char',.0044)
     with b.bone('Whip'+label(k),q,lambda t,k=k:11*beat(t,1,k*.169),X):
      pts=bezier([q,(.16*k,-.105,.192),(.198*k,.166,.146),(.144*k,.259,.049)],14)
      capsuleline(b,pts,graded(.00454,.00172,14),['Parsnip'if j%2 else 'InkWing'for j in range(14)])
  face(b,(0,-.106,H),(.039,.043,.041),'Char','EnamelEye','none',eyes=.345,look=4,spec=antenna)
def nut(b):
 H=.109;travel=flight('dip')
 with b.bone('Thorax',(0,0,H),move=travel):
  legs(b,H,travel,'idle',span=.134,gauge=.006,hip=.028,between=.03,long=1.31,coat='Whisker',knee='CopperShell')
  hull(b,(0,.023,H),.07,.115,.042,'Whisker')
  def dashes(b,k,f):
   for j in range(3):
    for v in range(6 if b.detail else 3):f(14+j*24,-.68+v*(.251 if b.detail else .523),.0055,'AmberEye',.656)
  wingcase(b,.073,.108,.064,(0,.054,H+.013),'CopperShell',taper=.253,marks=dashes,rim='Ginger')
  b.oval((0,-.058,H+.006),(.057,.057,.049),'ChestnutWing')
  def snout(b,w,d,h):
   pts=[(0,-.021,-.009),(0,-.069,-.021),(0,-.125,-.051),(0,-.144,-.099)]
   b.rodcurve(pts,(.0113,.0064),'Whisker',b.lod(16,9,5))
   b.oval(pts[-1],(.0081,.0072,.007),'Anise')
   for k in SIDES:
    p=(.003*k,-.103,-.052)
    with b.bone('Feeler'+label(k),p,lambda t,k=k:k*(17*beat(t,1,.097*k)+4)):
     m=(k*.039,-.061,.016);q=(k*.077,-.09,.023)
     b.capsule(p,m,.0039,'Anise',.0027);b.capsule(m,q,.0027,'Anise',.0032)
     b.oval(q,(.007,.0042,.0042),'Ochre')
  face(b,(0,-.11,H+.016),(.039,.038,.04),'ChestnutWing','Anise','none',eyes=.463,pose=(X,lambda t:-11.7+16.89*cycle(t,2)),spec=snout)
def jewel(b):
 H=.074;travel=flight('still')
 with b.bone('Thorax',(0,0,H),move=travel):
  legs(b,H,travel,'probe',span=.11,gauge=.0049,hip=.021,between=.028,long=1.33,coat='PineWing',knee='PondWing')
  hull(b,(0,.041,H-.004),.055,.127,.035,'Char',point=.244)
  b.oval((0,-.05,H+.004),(.065,.046,.04),'JadeWing')
  def stripes(b,k,f):
   for j in range(4):
    f(27+(j%2)*22,-.562+.336*j,.0094,'Lagoon')
    f(28+(j%2)*22,-.526+.336*j,.0046,'PollenLight')
  wingcase(b,.062,.129,.052,(0,.073,H+.008),'PondWing',29,0,.418,stripes,'JadeWing','FirWing')
  face(b,(0,-.09,H+.005),(.04,.027,.03),'PineWing','Char','club',.056,.381,5)
def gyrinus(b):
 H=.062;travel=flight('sway',2)
 with b.bone('Thorax',(0,0,H),move=travel):
  legs(b,H,travel,'swim','paddle',span=.135,gauge=.0072,hip=.029,between=.027,long=.87,rise=.018,fore=.862,coat='InkWing',knee='Rain')
  hull(b,(0,.024,H),.07,.112,.036,'Char')
  wingcase(b,.077,.096,.046,(0,.032,H+.006),'Indigo',taper=.09,rim='Rain',lining='Char')
  b.oval((0,-.057,H+.006),(.066,.045,.036),'Harbour')
  def counter(b,w,d,h):
   for k in SIDES:b.oval((.035*k,-.009,-.014),(.013,.013,.011),'Basalt')
  face(b,(0,-.089,H),(.045,.037,.031),'InkWing','Char','beetle',.025,.339,9,spec=counter)
def assemble(b,j):[ladybird,stag,giraffe,rhino,tiger,turtle,longhorn,nut,jewel,gyrinus][j](b)
