"""Ten two-winged miniatures. Separate halteres and a working head."""
from pollen import *
def flyface(b,j,c,r,iris):
 x,y,z=c;w,d,h=r
 def turn(t):
  if j==4:return 21*beat(t,2)
  if j==3:return 17*beat(t,1)+16*peak(t,.281,.127)
  return 8*beat(t,1)
 with b.bone('Head',(x,y+d*.56,z-.002),turn):
  with b.local(c):
   b.oval(Z,r,'Nutmeg'if j in (5,9)else 'Char')
   for k in SIDES:
    anchor=(.516*k*w,-.344*d,.24*h)
    if j==4:
     cap=(.116*k,-.009,.021)
     b.capsule(anchor,cap,.0071,'Spore',.0051)
     with b.bone('EyeStalk'+label(k),cap,lambda t,k=k:k*13*beat(t,2,.117*k),Y):
      b.capsule(plus(cap,(-k*.003,0,0)),plus(cap,(k*.015,0,.006)),.009,'CopperEye',.012)
      eye(b,plus(cap,(.013*k,-.004,.006)),(.015,.015,.019),iris)
      b.capsule(plus(cap,(.016*k,.001,.019)),plus(cap,(.018*k,.014,.039)),.0022,'InkWing',.00106)
    else:
     a=(w*.563,d*.736,h*.823)
     eye(b,anchor,a,iris,(.137*k,-1,.652),shine=.192)
     dirn=unit((.137*k,-1,.652))
     if b.detail and j not in (1,6):
      for q in (0,1,2):
       u=(.437+.127*q)*k;v=-sqrt(1-u*u-.326**2)
       b.button(plus(anchor,(a[0]*u,a[1]*v,a[2]*.326)),.00167 if q else .00219,'CopperEye'if j in(2,5)else 'Hoop')
    p=(k*w*.193,-.934*d,.271*h)
    with b.bone('Feeler'+label(k),p,lambda t,k=k:k*9*beat(t,3,.142*k)):
     q=plus(p,(k*.008,-.013,.008));b.capsule(p,q,.00334,'Whisker',.00234)
     a=plus(q,(k*.009,-.022,.014));b.capsule(q,a,.00162,'Whisker',.00076)
   if j==3:
    for k in range(-4,5):
     a=(k*.0041,-.018,-.011)
     b.capsule(a,plus(a,(k*.0009,-.021,.002*sin(k)-.014)),.00432,'Wool'if k%2 else'Wheat',.00185)
   if j in (7,6,3):
    m=(0,-d*.764,-h*.282)
    with b.bone('Proboscis',m,lambda t:5*beat(t,2),X):
     q=plus(m,(0,-(.163 if j in (6,7)else .044),-.06 if j==6 else -.012))
     b.capsule(m,q,.00343 if j!=3 else .0068,'Anise',.00151 if j!=3 else .00363)
   else:
    m=(0,-.589*d,-.308*h)
    with b.bone('Mouth',m,lambda t:16*beat(t,2),X):
     q=plus(m,(0,-.018,-.019));b.capsule(m,q,.00473,'Whisker',.00382)
     b.oval(q,(.007,.006,.0049),'Whisker')
def assemble(b,j):
 H=[.097,.172,.076,.098,.082,.073,.142,.086,.144,.082][j]
 mode=['drift','drift','wash','probe','walk','probe','idle','drift','probe','idle'][j]
 motion=['drift','drift','still','sway','walk','dip','dip','drift','sway','still'][j]
 color=['Pollen','Whisker','Indigo','Spore','CopperEye','AmberEye','Spore','DawnGold','Petrol','Puff'][j]
 iris=['Tuber','Char','Tuber','EnamelEye','Tuber','ShellRed','BlackSatin','Whisker','Indigo','CopperShell'][j]
 W=[.041,.024,.043,.032,.028,.038,.025,.049,.029,.031][j]
 travel=flight(motion,1 if j==0 else 2)
 if j==0:
  def travel(t):
   w=seqkey(t,(0,-.049),(.146,-.049),(.311,.068),(.513,.068),(.673,-.02),(.719,-.02),(.887,.025),(1,-.049))
   return w,.013*beat(t,2),.086+.025*beat(t,3)
 with b.bone('Thorax',(0,0,H),move=travel):
  L=[.112,.221,.098,.142,.119,.101,.167,.094,.188,.108][j]
  legs(b,H,travel,mode,'flag'if j==8 else'spine' if j==3 else 'plain',span=L,gauge=.00306 if j in(1,6,8)else .00522,hip=.013 if j in(1,6)else .016,between=.021,coat='Anise' if j!=8 else'FirWing',knee='Wool'if j==8 else color,long=1.337 if j!=4 else 1.17,rise=-.002 if j==1 else .012 if j!=6 else .024)
  with b.local((0,0,H)):
   b.oval((0,-.003,0),(W,.052,W),color)
   if j in (0,2,5,9):
    for k in SIDES:
     with b.local((k*W*.49,-.005,W*.782),roll=k*29):
      b.oval(Z,(W*.141,.025,.0046),'Char'if j!=2 else 'Rain')
   if j in (3,7):ruff(b,(0,-.011,.0),W*.747,.048,W*.753,19,'Nutmeg' if j==3 else'Pollen','Wool')
   A=(0,.023,-.002)
   def tilt(t):
    if j==6:return 24+17*cycle(t,2)
    if j==2:return 16*cycle(t,2)
    if j==0:return -4+9*beat(t,3)
    return 6*beat(t,2)
   with b.bone('Abdomen',A,tilt,X):
    w,d=[(.034,.062),(.013,.115),(.043,.065),(.022,.103),(.025,.069),(.036,.052),(.012,.094),(.048,.054),(.017,.077),(.034,.047)][j]
    colors=[['Anise','Pollen','Anise','Amber','Anise','Pollen','Anise'],
     ['Nutmeg','Spore','Whisker','CopperEye','Whisker','Spore','Anise'],
     ['InkWing','Indigo','BlueMor','Rain','BlueMor','Indigo'],
     ['Whisker','CopperEye','Whisker','AmberEye','Spore','Anise','Whisker'],
     ['Nutmeg','Spore','InkWing'],['AmberEye','Whisker','Amber','Nutmeg','Amber','Tuber','Spore'],
     ['Anise','Dune','Spore','Whisker','Dune','Whisker','CopperEye','Anise'],
     ['Pollen','DawnGold','Anise','Whisker','Wool'],
     ['Ivy','JadeWing','FirWing','Petrol','Ivy','Char'],
     ['Puff','Puff','AmberEye','Salmon','Puff','CopperEye']][j]
    banded(b,(0,.021+.827*d,0),(w,d,.84*w),colors,.317 if j in(1,3,6,8)else .071)
   for k in SIDES:
    p=(.68*W*k,.019,.002)
    with b.bone('Halter'+label(k),p,lambda t,k=k:11*beat(t,7,k*.1),X):
     m=plus(p,(k*.03,.023,.0));b.capsule(p,m,.0021,'Whisker',.00161);b.button(m,.00482,'PollenLight')
   def flap(t,f,k):
    if j in(0,1,7):return (39 if j==1 else 32)+27*beat(t,8 if j!=1 else 6)
    if j==5:return 21+17*cycle(t,5)
    if j==9:return 34+21*beat(t,3,k*.178)
    return 26+10*cycle(t,2)
   def fold(t,f,k):
    if j in(0,1,7):return 19+7*beat(t,4)
    if j==5:return 46-37*pulse(t,.143,.178,.45,.713)
    if j==6:return 14+11*beat(t,1)
    if j==9:return 28+15*beat(t,3,k*.106)
    return 33+11*beat(t,1)
   wide=[.168,.217,.151,.181,.142,.124,.16,.153,.17,.126][j]
   flight_pair(b,'fly',(.014,-.011,W*.711),wide,'Glazing'if j!=8 else 'DewGrey','Nutmeg' if j in(1,5,9)else 'Hoop',flap,fold,.176 if j in(1,3,6) else .292,ring=j==9,dots=j==9,thin=j in (1,6))
   w=[.046,.021,.042,.029,.023,.038,.023,.04,.029,.033][j]
   flyface(b,j,(0,-.055,0),(w,w*.79,w*.891),iris)
