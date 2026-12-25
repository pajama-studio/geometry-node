"""Hoppers, plant-feeders and a pond skater. Each miniature uses the same limb naming convention."""
from pollen import *
from elytra import wingcase
from brook import etch
def hood(b,j,body,edge):
 if j==0:
  with b.bone('Scutellum',(0,-.059,.018),lambda t:8*cycle(t,2),X):
   hull(b,(0,-.013,.026),.082,.094,.026,'Sprout',point=.581)
   for k in SIDES:
    a=(.066*k,-.063,.043);c=(.004*k,.052,.043)
    b.rodcurve([a,(k*.051,-.051,.052),(k*.028,.014,.054),c],(.00311,.00142),'PollenLight',14)
    b.capsule((.049*k,-.058,.025),(.093*k,-.063,.049),.018,'Fern',.00461)
    for i in range(5):
     v=.023+i*.158;z=.026+.026*sqrt((1-v*v)*(1-.581*v)**2-(.023/.082)**2)
     p=(.023*k,-.013+.094*v,z)
     b.oval(p,(.0034,.0054,.00391),'PineWing')
 if j in(4,8):
  with b.bone('Helmet',(0,-.038,.016),lambda t:-6+7*beat(t,1),X):
   if j==4:
    b.rodcurve([(0,-.046,.011),(0,-.043,.101),(0,.0,.131),(0,.092,.188)],(.041,.00311),'Fern',b.lod(18,10,6))
    b.rodcurve([(0,-.064,.017),(0,-.072,.106),(0,.013,.141),(0,.081,.181)],(.00536,.00102),'DawnGold',b.lod(18,10,6))
   else:
    b.oval((0,-.046,.013),(.059,.045,.038),'CopperShell')
    for k in SIDES:b.oval((k*.036,-.044,.041),(.011,.009,.00541),'InkWing')
 if j==9:
  with b.bone('LatticeHood',(0,-.028,.011),lambda t:5+10*beat(t,2),X):
   base=(0,-.049,.016)
   b.oval(base,(.044,.037,.041),'Glazing')
   for i in range(5):
    t=(i-2)*.41;r=sqrt(1.-t*t)
    b.arc(plus(base,(.044*t,0,0)),Y,UP,.037*r,.041*r,.00167,'Wool',-10,185,14)
    b.arc(plus(base,(0,.037*t,0)),X,UP,.044*r,.041*r,.00174,'Whisker',-12,187,14)
   b.oval((0,-.056,.008),(.036,.033,.014),'Dune')
def fold(b,j,body,edge):
 for k in SIDES:
  root=(k*.019,-.045,.025)
  def hinge(t,k=k):
   if j==1:v=43-25*cycle(t,2);a=14+27*cycle(t,2)
   if j==2:v=54-31*pulse(t,.155,.342,.642,.851);a=16+37*pulse(t,.155,.342,.642,.851)
   if j==9:v=41+6*beat(t,2);a=17+12*beat(t,2)
   return qmul(qrot(UP,DEG*k*v),qrot(Y,-DEG*k*a))
  with b.bone('Forewing'+label(k),root,quat=hinge):
   if j in(1,9):
    s=Sail(b,k,root,.227 if j==1 else .174,.054 if j==1 else .056,.006,'Glazing','Whisker' if j==1 else'Wool',.071,.36,.003,.009,.003,.048,th=.00191)
    etch(s,8 if j==1 else 12,'Nutmeg'if j==1 else 'Parsnip',.00116)
    if j==9:
     for al in (.031,.523,-.377):s.vein((.05,al),(.947,al+.06),'CopperEye',.00129)
     s.beads(6,lambda t:.194+.661*t,lambda t:.71-.082*t,.00512,'Nutmeg')
   else:
    s=Sail(b,k,root,.187,.052,.014,lambda u,v,top:'DewGrey'if u<.652 else'InkWing','Hoop',.123,.639,.0,.005,.004,.013,flip=-.051)
    for a in range(10):
     s.spot(.151+.0471*a,-.569+.536*((a*7)%3),.00598 if a%2 else .007,'Basalt')
    for a in range(5):
     s.vein((.651,-.811+a*.359),(.934,-.559+a*.281),'Frost',.00163,.00107)
  if j==2:
   m=(k*.023,.014,.021)
   with b.bone('Hindwing'+label(k),m,lambda t,k=k:k*(42-21*pulse(t,.258,.424,.531,.76)),UP):
    with b.local(m,roll=-k*11):
     s=Sail(b,k,Z,.132,.045,.004,lambda u,v,top:'ShellRed'if u<.637 else 'IvorySilk','InkWing',.289,.346,.004,.006,.009,.064)
     for a in range(5):s.spot(.238+.074*a,.42*sin(2.21*a),.0063,'Anise')
def skater(b):
 H=.042
 def travel(t):return (.009*beat(t,2),.021*beat(t,3),.00148*beat(t,3))
 with b.bone('Thorax',(0,0,H),move=travel):
  for i in range(3):
   for k in SIDES:
    A=(k*.007,[-.044,.0,.026][i],H)
    B=(k*[.059,.107,.139][i],[-.071,-.052,.078][i],.069 if i else .06)
    C=(k*[.075,.208,.162][i],[-.115,.004,.214][i],.0)
    leg(b,i,k,A,B,C,.00394,'Whisker','Wheat',travel,'swim'if i!=2 else 'walk',3,.04)
  hull(b,(0,.046,H),.0165,.131,.015,'InkWing',point=.027)
  for k in SIDES:b.rodcurve([(.006*k,-.061,H+.007),(.014*k,-.019,H+.013),(.011*k,.126,H+.009),(.005*k,.156,H+.004)],(.00297,.00108),'Dune',14)
  face(b,(0,-.084,H+.005),(.02,.022,.018),'Whisker','Char','pin',.068,.396,7)
def assemble(b,j):
 if j==5:return skater(b)
 H=[.071,.099,.089,.07,.095,.038,.089,.079,.093,.083][j]
 color=['PineWing','PineWing','Char','Caterpillar','JadeWing','Anise','Tuber','ShellRed','Anise','Spore'][j]
 trim=['Sprout','CopperShell','DewGrey','Fern','Meadow','Dune','Char','Anise','Amber','Parsnip'][j]
 travel=flight('hop'if j==8 else'skip'if j==4 else 'dip'if j in (0,3,6)else 'still',2)
 H2=.046 if j==3 else .033
 with b.bone('Thorax',(0,0,H),move=travel):
  legs(b,H,travel,'hop'if j in (4,8)else'probe'if j in(0,1,3,6)else'idle',form='spring'if j in(4,8)else 'spine'if j==6 else'plain',span=.14 if j==6 else .111,rise=.022 if j in(4,8)else .008,gauge=.00521 if j!=6 else .0063,hip=.022,between=.028,coat=color,knee=trim,long=1.42 if j in(1,2,6)else 1.19)
  with b.local((0,0,H)):
   hull(b,(0,-.016,.001),.056 if j!=6 else .037,.071,H2,color,point=-.037)
   if j in(0,1,2,4,8,9):
    banded(b,(0,.048,0),(.059 if j==0 else .037,.092,.03),[color,trim]*4,.308)
    hood(b,j,color,trim)
    if j in(1,2,9):fold(b,j,color,trim)
    if j in(4,8):
     def markings(b,k,f):
      if j==8:
       for a in range(3):f(21+a*14,.075+a*.17,.0094,'Basalt')
     wingcase(b,.046 if j==4 else .058,.085 if j==4 else .077,.039,(0,.032,.011),trim if j==4 else 'ChestnutWing',0,0,.327,markings,rim=color)
   if j==3:
    with b.bone('Pear',(0,-.019,.019),lambda t:6+11*beat(t,1),X):
     hull(b,(0,.046,.011),.063,.094,.056,'Meadow',point=-.291)
     for k in SIDES:
      p=(.032*k,.096,.034)
      b.capsule(p,(.051*k,.13,.089),.00967,'Fern',.00418)
      b.oval((.051*k,.13,.089),(.0052,.0059,.0057),'PineWing')
      for g in range(4):
       a=.026+g*.021;v=(a-.046)/.094;z=.011+.056*sqrt((1-v*v)*(1+.29*v)**2-(.025/.063)**2)
       b.oval((.025*k,a,z),(.0056,.0056,.0026),'MothGreen')
   if j in (6,7):
    hull(b,(0,.056,.002),.048,.081,.029,'Anise')
    def spots(b,k,f):
     if j==7:
      f(39,.268,.01618,'Anise')
      f(26,-.384,.009,'Basalt')
     else:
      for a in range(4):f(65,-.392+.245*a,.0068,'ShellRed')
    wingcase(b,.049,.089,.033,(0,.047,.017),'InkWing'if j==6 else'ShellRed',17 if j==7 else 0,0,.189,spots,'Puff')
    if j==6:b.capsule((0,-.042,0),(0,-.105,.017),.021,'Tuber',.016)
   def beak(b,w,d,h):
    a=(0,-.017,-.011)
    with b.bone('Beak',a,lambda t:7+21*cycle(t,2),X):
     b.rodcurve([a,(0,-.031,-.024),(0,-.028,-.049),(0,.014,-.066)],(.00617,.00126),'Anise',b.lod(14,7,5))
   face(b,(0,-.079 if j!=6 else -.116,.002 if j!=6 else .017),(.034,.034,.031)if j!=1 else(.052,.034,.034),color if j!=7 else'Basalt','EnamelEye' if j!=1 else'Tuber','arch'if j in (0,3)else'pin',.085 if j not in(4,8)else .038,.413 if j in (1,2,8) else .342,9,spec=beak if j==6 else None,antennacolor=(trim,'Whisker'))
