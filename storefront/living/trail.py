"""Workers, foundresses, day visitors. Petiole joints link the thorax to a hanging or carried load."""
from pollen import *
def trap(b,w,d,h):
 for k in SIDES:
  p=(k*w*.548,-.708*d,-.247*h)
  def angle(t,k=k):return k*seqkey(t,(0,33),(.216,45),(.366,47),(.417,-3.1),(.611,-3.1),(.773,11),(.951,33))
  with b.bone('SpringJaw'+label(k),p,angle,UP):
   q=plus(p,(-.005*k,-.069,.006))
   b.capsule(p,q,.0064,'Whisker',.0038,.013)
   b.capsule(q,plus(q,(-.008*k,-.012,.007)),.00434,'Tuber',.00131)
   for j in range(6 if b.detail else 3):
    a=lerpv(p,q,.496+j*.083)
    b.capsule(a,plus(a,(-.00716*k,-.0047,.00123)),.00186,'ChestnutWing',.00044)
def assemble(b,j):
 h=[.073,.094,.082,.078,.071,.117,.108,.069,.138,.086][j]
 tone=['ChestnutWing','Nutmeg','Anise','Spore','Char','Basalt','Anise','Basalt','Whisker','Petrol'][j]
 c=['Whisker','AmberEye','Tuber','ChestnutWing','Anise','Whisker','Amber','Poppy','InkWing','JadeWing'][j]
 life=['walk','still','walk','still','still','sway','drift','walk','dip','still'][j]
 travel=flight(life,3 if life=='walk' else 1)
 mode=['walk','idle','walk','probe','idle','idle','drift','walk','probe','probe'][j]
 length=[.114,.112,.123,.126,.117,.131,.138,.109,.16,.131][j]
 def pause(t):return seqkey(t,(0,0),(.398,2),(.716,2),(.951,3))
 with b.bone('Thorax',(0,0,h),move=travel):
  legs(b,h,travel,mode,span=length,gauge=.00361 if j==8 else .00521,coat=tone,knee=c,hip=.013,between=.024,rise=.015 if j not in (6,8)else .009,long=1.267 if j<5 else 1.401,fore=1.085 if j==3 else 1.,hind=.956 if j in(5,8) else 1.,strideRate=pause if j==7 else 3)
  with b.local((0,0,h)):
   w=[.029,.031,.03,.024,.037,.034,.038,.032,.024,.039][j]
   hull(b,(0,-.006,0),w,.054,w*1.084,c if j in(0,2,7,9)else tone,point=.14)
   if j in(0,2,3):
    b.oval((0,-.033,.003),(w*1.09,.031,w*1.042),tone if j!=2 else'ChestnutWing')
   if j==0:
    for k in SIDES:
     for i in range(3):
      p=(k*.012,-.031+.027*i,.02-.003*i)
      b.capsule(p,plus(p,(k*.015,.014,.023)),.00563,'ChestnutWing',.00113)
   if j==7:ruff(b,(0,-.016,.001),.025,.041,.027,18,'ShellRed','Puff')
   if j in (5,6,8):trimstripe(b,(0,-.005,.001),w,.03,w*1.086,'Marigold' if j!=8 else 'CopperShell')
   L=[.026,.022,.038,.034,.019,.093,.043,.016,.042,.012][j]
   root=(0,.032,.001);tip=(0,.032+L,.013 if j in(1,2,8)else -.003)
   def angle(t):
    if j==5:return 18*beat(t,1)
    if j==8:return 1+3*beat(t,2)
    if j==9:return -14*cycle(t,2)
    return 2.88*beat(t,3)
   with b.bone('Petiole',root,angle,UP if j==5 else X):
    b.capsule(root,tip,.008 if j!=7 else .016,tone,.009 if j!=7 else .017)
    if j<5:b.oval(lerpv(root,tip,.674),(.011,.012,.016),tone)
    if j==5:
     b.oval(lerpv(root,tip,.804),(.0112,.012,.0112),'Marigold')
    def rock(t):
     if j==6:return -18+9*beat(t,2)
     if j==8:return 5.7*beat(t,2)
     if j==9:return -2-19*cycle(t,2)
     if j==1:return 3.3*beat(t,2)-5
     return 8*beat(t,1)
    with b.bone('Gaster',tip,rock,X,scale=(lambda t:(.858+.142*cycle(t,2),.941+.059*cycle(t,2),.858+.142*cycle(t,2)))if j==1 else None):
     w,d=[(.039,.054),(.077,.081),(.048,.068),(.034,.052),(.042,.066),(.042,.065),(.031,.087),(.04,.057),(.017,.102),(.038,.059)][j]
     p=plus(tip,(0,d*.90,.0))
     palette=[
      ['Anise','Tuber','Spore','Tuber','Anise'],
      ['Tuber','AmberEye','Amber','AmberEye','Marigold','Pollen','AmberEye','DawnGold','Nutmeg'],
      ['Char','Anise','Whisker','Anise','Basalt'],
      ['ChestnutWing','Spore','Whisker','Anise'],
      ['Char','Anise','InkWing','Anise','Char'],
      ['Anise','Basalt','PollenLight','Basalt','Anise','Pollen','Basalt'],
      ['Whisker','Amber','Anise','Pollen','Anise','Amber','Anise','DawnGold','Anise','Pollen','Basalt'],
      ['Basalt','ShellRed','Poppy','Anise','ShellRed','Anise'],
      ['InkWing','CopperShell','Anise','Char','CopperShell','Anise','InkWing'],
      ['Petrol','FirWing','PondWing','Tuber','ShellRed','Tuber']][j]
     banded(b,p,(w,d,w*.932),palette,.402 if j==6 else -.226 if j==5 else .156 if j in (4,9) else .01)
     if j==1:
      with b.local(plus(p,(-.034,-.018,.06)),roll=-23,tip=9):b.oval(Z,(.012,.027,.0054),'Wheat')
     if j==8:
      anchor=plus(p,(0,.098,.0))
      with b.bone('TrailingProbe',anchor,lambda t:-8-20*cycle(t,2),X):
       b.rodcurve([anchor,plus(anchor,(0,.051,.011)),plus(anchor,(0,.117,.018)),plus(anchor,(0,.161,-.027))],(.0038,.00127),'Whisker',b.lod(18,9,6))
     if j==7:
      for k in SIDES:
       for n in range(4):
        a=plus(p,(.027*k,-.022+.014*n,.021))
        b.capsule(a,plus(a,(k*.009,.015,.007)),.00485,'ShellRed' if n!=2 else 'Basalt',.00181)
   if j in (4,5,6,8,9):
    def flap(t,f,k):
     if j==6:return 36+24*beat(t,7,.034 if f else .01)
     if j==4:return 39-24*pulse(t,.153,.303,.56,.817)
     return 26+8*beat(t,2,.034 if f else .012)
    def sweep(t,f,k):
     if j==4:return 47-31*pulse(t,.134,.345,.563,.886)
     if j==6:return 13+8*beat(t,3)
     if j==5:return 34+7*beat(t,2)
     if j==9:return 31+16*cycle(t,2)
     return 38+5*beat(t,1)
    flight_pair(b,'Wing',(.014,-.012,w*.734),.209 if j in(4,5,8)else .156,'Glazing'if j in (4,6,9)else 'Dune',tone,flap,sweep,.179 if j in(5,6,8) else .212,second=.597 if j!=9 else .734,thin=j==8)
   def mouth(b,w,d,h):
    if j==3:trap(b,w,d,h)
    elif j==0:
     jaws(b,w,d,h,'Anise',2.3,1)
     leaf_load(b,(0,-1.372*d,-.634*h),.197,.071,'Caterpillar','Ivy',-33)
    elif j in(1,2,4,7):jaws(b,w,d,h,'Whisker',12.77)
    elif j==6:b.oval((0,-.026,-.007),(.0144,.0058,.013),'DawnGold')
   def gaze(t):
    if j==7:return 11*beat(t,1)+19*beat(t,6)*pulse(t,.368,.453,.625,.708)
    if j==2:return 19*beat(t,2)
    return 8*beat(t,1)+2*beat(t,3)
   face(b,(0,-.071,.001),(.037,.038,.032)if j in (0,2,3)else (.028,.029,.027),tone,'EnamelEye','guard'if j==0 else 'elbow'if j in (1,2,3,4,7)else'arch'if j==6 else 'straight',.089 if j<5 else .111 if j==8 else .068,.309 if j<5 else .433,pose=(UP,gaze),spec=mouth,antennacolor=(tone,c))
