"""Petal forelegs, bark crests, branch joints, and a lantern with twin sliding shutters."""
from pollen import *
from elytra import wingcase
def strike(b,k,j,stem,tip):
 wrist=(k*.065,-.203,.097);shoulder=(k*.021,-.076,.083);elbow=(k*.054,-.104,.01);tooth=(k*.063,-.155,.035)
 sharp=j in(0,9)
 def time(t,k=k):
  s=t-k*(.003 if sharp else .021)
  return pulse(s,.237,.383,.553,.738) if j==3 else pulse(s,.328,.449,.471,.819)
 with b.bone('CoxaFore'+label(k),shoulder,lambda t:-63*time(t),X):
  b.capsule(shoulder,elbow,.009,stem,.0075,.34)
  if j in(0,9):
   b.rodcurve([shoulder,plus(shoulder,(k*.042,-.046,-.013)),elbow],(.004,.003),tip,b.lod(9,5,4))
  with b.bone('FemurFore'+label(k),elbow,lambda t:76*time(t),X):
   b.capsule(elbow,wrist,.0093,stem,.0079,.706)
   if j in (0,3,9):
    a=lerpv(elbow,wrist,.47)
    with b.local(plus(a,(k*.007,0,.001)),tip=48):
     b.oval(Z,(.007,.062,.026),tip)
     b.oval((.0046*k,.002,.002),(.0033,.043,.019),stem)
   for n in range(6 if b.detail else 3):
    p=lerpv(elbow,wrist,.336+.091*n)
    b.capsule(p,plus(p,(0,-.017,-.017)),.00369,tip,.00072)
   with b.bone('TibiaFore'+label(k),wrist,lambda t:-75*pulse(t,.226,.374,.448,.543)-5,X):
    b.capsule(wrist,tooth,.0076,stem,.00491,.084)
    for g in range(5 if b.detail else 3):
     p=lerpv(wrist,tooth,.311+.124*g)
     b.capsule(p,plus(p,(0,.009,.0037)),.00241,tip,.00073)
    with b.bone('TarsusFore'+label(k),tooth,lambda t:-13*beat(t,2),X):
     b.rodcurve([tooth,plus(tooth,(0,.013,-.021)),plus(tooth,(-.008*k,-.017,-.026)),plus(tooth,(-.018*k,-.024,-.013))],(.00369,.00102),tip,b.lod(12,7,6))
def mantis(b,j):
 H=[.098,.098,.118,.102][[0,3,8,9].index(j)]
 stem={0:'Wool',3:'AmberEye',8:'Caterpillar',9:'Fern'}[j];tip={0:'RosyMaple',3:'Spore',8:'Moss',9:'LimeBud'}[j]
 travel=flight('sway',1)
 with b.bone('Thorax',(0,0,H),move=travel):
  legs(b,H,travel,'idle','leaf'if j in(0,3,9)else 'spine',span=.148,hip=.014,rise=.025,long=1.21,between=.028,gauge=.00643,coat=stem,knee=tip,omit=[0],hind=1.03)
  with b.local((0,0,H)):
   hull(b,(0,.021,.003),.029,.067,.027,stem)
   with b.bone('Abdomen',(0,.027,.004),lambda t:11+9*beat(t,1),X):
    hull(b,(0,.104,.008),.04 if j in(0,9)else .024,.091,.029,tip,point=.228,curve=.014)
    if j==9:
     for k in SIDES:
      p=(k*.016,.049,.019)
      with b.bone('Fan'+label(k),p,lambda t,k=k:k*(51-38*pulse(t,.06,.285,.683,.933)),UP):
       s=Sail(b,k,p,.144,.054,.039,'Meadow','Frost',.192,.056,.023,.008,.046,.087)
       s.eye(.543,-.019,.023,('Evening','Wool','Tuber','PollenLight'))
    if j==0:
     for k in SIDES:
      with b.local((k*.015,.101,.042),yaw=-12*k,tip=4):
       b.oval(Z,(.022,.076,.009),'Porcelain')
   with b.bone('Prothorax',(0,-.016,.017),lambda t:8*beat(t,1),UP):
    a=(0,-.012,.003);h=(0,-.096,.113)
    b.capsule(a,h,.0146,stem,.0158,.086)
    b.oval((0,-.078,.089),(.03,.028,.024),stem)
    if j in(0,3,9):
     for k in SIDES:
      with b.local((.016*k,-.049,.051),tip=34,roll=17*k):b.oval(Z,(.016,.016,.039),tip)
    for k in SIDES:strike(b,k,j,stem,tip)
    def crest(b,w,d,h):
     if j==8:b.capsule((0,.001,.016),(0,-.013,.091),.016,'Meadow',.0032)
     if j==3:
      b.rodcurve([(0,.004,.015),(.013,.004,.05),(-.013,.002,.071),(.004,0,.11)],(.0137,.0028),tip,12)
      for k in SIDES:
       b.capsule((0,0,.059),(.022*k,.0,.081+.018*k),.008,'Nutmeg',.00247)
     b.oval((0,-.014,-.011),(.016,.015,.012),stem)
    face(b,(0,-.102,.129),(.042,.024,.028),stem,'Whisker'if j!=8 else'Petrol','plume' if j==8 else'arch',.068,.408,pose=(UP,lambda t:23*beat(t,1)+12*beat(t,2)),spec=crest,antennacolor=(tip,stem))
def stem_insect(b,j):
 H=.113 if j==1 else .098
 c={1:'Nutmeg',2:'Caterpillar',4:'Moss'}[j];edge={1:'Whisker',2:'Fern',4:'PineWing'}[j]
 travel=flight('sway',2)
 with b.bone('Thorax',(0,0,H),move=travel):
  legs(b,H,travel,'probe'if j==1 else'walk'if j==2 else'idle','leaf'if j==2 else'spine'if j==4 else'plain',span=.177 if j!=2 else .138,gauge=.00668 if j==2 else .0047 if j==1 else .00731,hip=.008 if j==1 else .015,rise=.036,between=.046,coat=c,knee=edge,long=1.612 if j==1 else 1.381)
  with b.local((0,0,H)):
   b.capsule((0,-.112,0),(0,.072,0),.013 if j==1 else .022,c,.017 if j==1 else .032)
   if j==1:
    for v in [-.051,.014,.052]:b.oval((0,v,0),(.0174,.006,.0174),edge)
    with b.bone('Twig',(0,.05,0),lambda t:6*beat(t,2),UP):
     b.capsule((0,.051,0),(0,.259,-.006),.016,'Nutmeg',.008)
     for k in SIDES:b.capsule((0,.247,-.006),(.013*k,.273,-.004),.004,'Whisker',.0013)
   elif j==2:
    with b.bone('LeafBlade',(0,.012,0),lambda t:11*beat(t,2),Y):
     hull(b,(0,.091,.012),.082,.123,.021,'Caterpillar',point=.224)
     b.rodcurve([(0,-.016,.017),(0,.045,.039),(0,.153,.036),(0,.209,.019)],(.00272,.00182),'Fern',16)
     for k in SIDES:
      for i in range(6):
       t=.04+i*.021
       p=(0,t,.012+.0209*sqrt(1-((t-.091)/.123)**2))
       q=(.073*k*sqrt(1-((t+.04-.091)/.123)**2),t+.04,.021)
       b.rodcurve([p,(q[0]*.663,t+.024,p[2]),q],(.0018,.00079),edge,6)
   else:
    for i in range(4):
     p=(0,.044+.047*i,0)
     with b.bone('Curl'+str(i+1),p,lambda t:5+18*cycle(t,1),X,parent='Thorax'if not i else 'Curl'+str(i)):
      b.capsule(p,plus(p,(0,.052,0)),.025-i*.00221,c,.02-i*.00189)
      for k in SIDES:
       b.capsule(plus(p,(.014*k,.021,0)),plus(p,(.038*k,.035,.015)),.00614,edge,.00109)
   face(b,(0,-.129,.002),(.023,.029,.021),c,'Anise','straight',.109 if j!=2 else .053,.319,9)
def low(b,j):
 H={5:.069,6:.072,7:.064}[j];travel=flight('walk' if j==5 else 'still',2)
 with b.bone('Thorax',(0,0,H),move=travel):
  legs(b,H,travel,'walk'if j==5 else 'probe','spine'if j==7 else'plain',span=.126,gauge=.00625,hip=.021,rise=.019,between=.038,long=1.34,coat='Anise',knee='ChestnutWing')
  with b.local((0,0,H)):
   hull(b,(0,-.018,0),.071 if j==7 else .035,.083,.038,'Whisker')
   face(b,(0,-.105,.002),(.029,.026,.026),'Char','Anise','straight' if j!=7 else'arch',.137 if j==7 else .088,.342)
   if j==7:
    b.oval((0,-.076,.019),(.067,.055,.037),'Anise')
    with b.bone('BackPlate',(0,-.009,.0),lambda t:3*beat(t,2),X,scale=lambda t:(1,1+.053*cycle(t,2),1)):
     for i in range(7):
      w=.081-.00149*(i-2)**2
      b.oval((0,-.027+.0236*i,.0),(w,.025,w*.574),'ChestnutWing' if i in (2,4,5)else'Whisker')
   elif j==5:
    wingcase(b,.038,.047,.026,(0,-.017,.018),'ChestnutWing',taper=.0,rim='AmberEye')
    banded(b,(0,.086,-.002),(.026,.079,.022),['Whisker','ChestnutWing']*5)
    for k in SIDES:
     a=(k*.013,.146,-.002)
     with b.bone('Forceps'+label(k),a,lambda t,k=k:-k*28*cycle(t,2)):
      b.rodcurve([a,(k*.049,.174,.004),(k*.038,.221,.018),(k*.004,.246,.009)],(.0096,.00124),'Nutmeg',17)
   else:
    banded(b,(0,.057,-.004),(.041,.087,.033),['Char','Anise','Basalt','Anise','Whisker'])
    wingcase(b,.039,.077,.029,(0,.023,.014),'Basalt',10,0,.267,None,'CopperEye','InkWing')
    b.oval((0,-.071,.018),(.044,.034,.03),'Poppy')
    b.oval((0,.129,-.005),(.03,.036,.024),'Firefly')
    for k in SIDES:
     pos=(k*.016,.111,.002)
     with b.bone('Shutter'+label(k),pos,lambda t,k=k:-k*28*cycle(t,2)):
      b.oval((k*.017,.132,.013),(.01695,.034,.019),'Whisker')
def assemble(b,j):
 if j in(0,3,8,9):mantis(b,j)
 elif j in(1,2,4):stem_insect(b,j)
 else:low(b,j)
