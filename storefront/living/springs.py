"""Stridulating wing covers and four-stage jumps."""
from pollen import *
def lateral(b,k,p,length,w,c,tone,arc,ang,bias=0.,shape=0.43,spots=False,veins=True):
 # A vaulted leathery cover, vertex span directed from shoulder to tail.
 with b.bone('OuterCover'+label(k),p,quat=arc):
  with b.local(p,yaw=k*ang,tip=bias):
   s=Sail(b,k,Z,length,w,.004,c,tone,.157,shape,.004,.005,-.007,.022,th=.0031)
   if veins:s.ribcage(tone,6,.00127)
   if spots:
    for a in range(5):s.spot(.334+.127*a,.374*cos(pi*a),.0065,'Basalt',1.267)
def legshell(b,H,travel,j,palette,trim,stance):
 if j!=3:
  legs(b,H,travel,stance,'spring',.129 if j!=8 else .152,gauge=.00782 if j!=8 else .01084,coat=palette,knee=trim,rise=.012 if j==6 else .042 if j not in(5,8)else .058,hip=.019,between=.023,long=1.21 if j!=5 else 1.44,strideRate=2)
 else:legs(b,H,travel,'dig','shovel',span=.134,gauge=.00964,rise=.011,hip=.021,coat=palette,knee=trim,between=.03,long=1.21)
def assemble(b,j):
 H=[.088,.087,.079,.075,.103,.113,.09,.078,.101,.093][j]
 ink=['Sprout','JadeWing','Anise','Whisker','Fern','ChestnutWing','Marigold','Moss','Tuber','Leaf'][j]
 trim=['Caterpillar','Sprout','CopperEye','Nutmeg','Meadow','CopperEye','Basalt','AmberEye','Anise','Dune'][j]
 base=['hop','still','sway','dip','dip','hop','still','skip','sway','dip'][j]
 travel=flight(base,2 if j in (1,2,3,8,9)else 1)
 mode='hop'if j in(0,5,7)else'kick'if j==8 else'probe'if j in(1,2,4,9) else 'idle'
 with b.bone('Thorax',(0,0,H),move=travel):
  legshell(b,H,travel,j,ink,trim,mode)
  with b.local((0,0,H)):
   w=.048 if j in (3,8) else .036
   hull(b,(0,-.018,.002),w,.064,w,ink,curve=.026 if j==5 else 0)
   if j==5:
    b.oval((0,-.017,.004),(.039,.054,.037),ink)
    b.oval((0,-.057,.009),(.039,.041,.036),trim)
   with b.bone('HindBody',(0,.021,.002),lambda t:-7+6*beat(t,2) if mode!='hop'else -4+14*pulse(t,.183,.331,.47,.629)-6*peak(t,.642,.089),X):
    pal=([ink,trim]*5) if j in(2,3,5,6,8)else [ink,ink,trim,ink,ink,ink]
    d=.07 if j==7 else .087
    banded(b,(0,.024+d*.844,.0),(w*.96,d,w*.9),pal,.309,-.007 if j==8 else .012 if j==5 else 0)
    if j in(2,3,5,9):
     for k in SIDES:
      a=(k*.009,.15,0)
      with b.bone('Cercus'+label(k),a,lambda t,k=k:k*6*beat(t,2,k*.124)):
       b.rodcurve([a,(.021*k,.182,.0),(.031*k,.211,.009),(.043*k,.223,.018)],(.0036,.00126),trim,b.lod(9,5,4))
    if j==9:
     with b.bone('Blade',(0,.149,0),lambda t:6*beat(t,2),X):
      b.rodcurve([(0,.146,0),(0,.208,.004),(0,.235,.04),(0,.253,.074)],(.009,.00188),'PineWing',b.lod(18,9,6))
   if j in(0,1,2,3,4,6,9):
    for k in SIDES:
     p=(k*.02,-.019,.028 if j==6 else .021)
     def strum(t,k=k):
      amp=0
      if j==1:amp=9*beat(t,7,k*.075)*pulse(t,.058,.247,.634,.793)
      if j==2:amp=8*beat(t,6,k*.093)*(pulse(t,.063,.115,.347,.418)+pulse(t,.52,.583,.826,.929))
      if j==6:amp=47*pulse(t,.09,.36,.596,.91)
      return qmul(qrot(UP,-k*amp*DEG),qrot(X,((29+amp*.37)if j==6 else (4+amp*.41+3*beat(t,1)))*DEG))
     angle=81 if j not in(3,1,6) else 75 if j!=6 else 79
     if j==6:
      q=(.021*k,.007,.021)
      def fan(t,k=k):
       a=pulse(t,.22,.391,.614,.827)
       return qmul(qrot(UP,k*DEG*(46-34*a)),qrot(Y,-k*DEG*(21+9*a)))
      with b.bone('FlightWing'+label(k),q,quat=fan):
       s=Sail(b,k,q,.187,.044,.023,lambda u,v,top:'DawnGold'if abs(u-.64)<.095 else'Puff','InkWing',.186,.274,.005,.006)
       s.ribcage('Anise',5,.00111,True)
     if j==1:
      lateral(b,k,p,.216,.054,'Meadow','Fern',strum,angle,62,.015)
     elif j==2:
      lateral(b,k,p,.159,.0256,trim,'Whisker',strum,74,42,.225)
     else:
      lateral(b,k,p,.174 if j!=3 else .111,.032,ink,trim,strum,angle,22 if j==6 else 43 if j!=3 else 27,.387,j==6)
   elif j==7:
    with b.bone('Saddle',(0,-.052,.022),lambda t:9*beat(t,1),X):
     hull(b,(0,.052,.025),.039,.129,.022,'Moss',point=.746)
     b.capsule((0,-.061,.045),(0,.176,.031),.0044,'Dune',.00121)
   elif j==8:
    for k in SIDES:
     for a in range(5):
      p=(.038*k,-.048+.0167*a,.012)
      b.capsule(p,plus(p,(.017*k,.013,.015)),.0056,'Anise',.00154)
   def headmark(b,w,d,h):
    if j==4:
     b.capsule((0,-.002,.017),(0,-.041,.08),.025,'Sprout',.00287)
     b.capsule((0,-.022,.012),(0,-.045,.073),.0046,'MothGreen',.00172)
    if j in(2,3,5,8):jaws(b,w,d,h,'Anise',13)
    if j in(0,1,6,7,9):
     b.oval((0,-.018,-.019),(.013,.012,.013),trim)
   face(b,(0,-.076,.004),(.042,.035,.04) if j==8 else(.034,.034,.037),ink,'Basalt','straight'if j in (0,3,6,7,8)else'pin',.078 if j in(0,3,6,7)else .146 if j==8 else .181,.374,pose=(X,lambda t:17*cycle(t,2))if j==4 else None,spec=headmark,antennacolor=(trim,'Anise'))
