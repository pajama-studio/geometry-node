"""Solitary and social bees. Pollen, leaf cuts, excavating legs and folded feeding tubes."""
from pollen import *
def assemble(b,j):
 H=[.085,.092,.098,.074,.091,.091,.079,.094,.069,.081][j]
 mode=['idle','launch','idle','idle','drift','drift','probe','rub','dig','probe'][j]
 move=['sway','launch','dip','still','drift','drift','dip','still','dip','still'][j]
 color=['AmberEye','Anise','Char','Anise','Petrol','Char','CopperShell','InkWing','Nutmeg','NightBlue'][j]
 highlight=['Marigold','Pollen','Indigo','Robin','JadeWing','Wool','ChestnutWing','Pollen','AmberEye','Frost'][j]
 wing=['Glazing','WingGlass','VioletShell','DewGrey','Glazing','WingGlass','Glazing','Glazing','SeaMist','Glazing'][j]
 kf=[.965,1.132,1.107,.911,.956,.893,.933,.963,.847,1.02][j]
 fore=['pollen','brush','plain','brush','flag','brush','brush','brush','shovel','spine'][j]
 travel=flight(move,1 if j==0 else 2)
 r=[.036,.05,.048,.036,.03,.032,.033,.032,.034,.028][j]
 span=[.156,.137,.17,.182,.159,.17,.157,.143,.141,.172][j]
 with b.bone('Thorax',(0,0,H),move=travel):
  bee_waist(b,H,mode,travel,kf=kf,gauge=.0063 if j==0 else .005,form=fore,leg='Petrol'if j==4 else 'Anise',joint=highlight if j in (2,3,4,6,7,8)else color)
  with b.local((0,-.008,H),s=kf):
   hull(b,(0,-.003,.003),r,.057,r*.972,color)
   if j in (0,1,3,5,6,8):
    ruff(b,(0,-.024,.001),r*.739,.034,r*.746,21 if j==1 else 14,highlight,color)
   if j==7:trimstripe(b,(0,-.002,.002),r,.031,r,highlight,3)
   if j==9:
    for k in SIDES:
     b.oval((k*.018,-.018,.023),(.01,.016,.006),'Robin')
     b.oval((k*.024,.014,.009),(.006,.012,.006),'DewGrey')
   def tail(t):
    if j==1:return -9+12*beat(t,3)
    if j==2:return -18+9*beat(t,2)
    if j==3:return 12*beat(t,8)*pulse(t,.08,.181,.732,.867)
    if j==9:return -13-9*cycle(t,2)
    return -4+6*beat(t,2)
   with b.bone('Abdomen',(0,.026,.0),tail,X):
    palettes=[['Whisker','AmberEye','Anise','Pollen','Anise','Pollen','Anise','Pollen','Anise','Whisker'],
     ['Anise','Anise','Pollen','Pollen','Basalt','Basalt','IvorySilk','Wool'],
     ['Basalt','Basalt','Char','Char','InkWing'],
     ['Anise','Robin','Anise','Robin','Anise','Robin','Anise','Robin','Anise'],
     ['FirWing','PondWing','Petrol','JadeWing','Petrol','JadeWing','FirWing','Petrol'],
     ['InkWing','Dune','Char','Wool','Basalt','Wool','Basalt','Dune'],
     ['Anise','CopperEye','CopperShell','Spore','AmberEye','CopperShell','Tuber'],
     ['Pollen','Anise','Pollen','Anise','Pollen','Anise','DawnGold','Anise'],
     ['Spore','AmberEye','Anise','Whisker','Anise','Nutmeg','Anise'],
     ['NightBlue','Robin','InkWing','DewGrey','NightBlue','SkyMor','NightBlue','Robin','NightBlue']][j]
    w=[.037,.053,.045,.038,.03,.033,.036,.034,.032,.031][j]
    L=[.071,.072,.073,.066,.067,.061,.059,.069,.073,.084][j]
    banded(b,(0,.844*L+.025,-.004),(w,L,w*.914),palettes,.34 if j in (0,9)else .103)
    if j==7:
     for a in range(4):b.oval((0,.044+.021*a,.022),(.0082,.014,.007),'Char')
    if j==1:
     for a in range(8 if b.detail else 5):
      t=a/(7 if b.detail else 4)
      b.capsule((.068*(t-.5),.139,-.002),(.067*(t-.5),.157,.015*sin(t*TAU)),.0099,'Wool',.00312)
   def flap(t,f,k):
    d=.012 if not f else 0
    a=beat(t,8 if j!=4 else 7,-d)
    if j==1:return 27+24*a*pulse(t,.042,.136,.86,.933)
    if j==3:return 27+15*a*pulse(t,.079,.137,.757,.863)
    if j in (4,5):return 35+27*a
    return (27 if j==0 else 21)+10*cycle(t,2)+3*beat(t,5)
   def sweep(t,f,k):
    if j in (4,5):return 18+5*beat(t,4)
    if j==1:return 39-31*pulse(t,.023,.19,.81,.979)
    if j==7:return 38-22*cycle(t,2)
    return 34+6*beat(t,1)
   flight_pair(b,'bee',(.016,-.01,r*.788),span,wing,'Hoop' if j in (3,4,9) else 'Whisker',flap,sweep,.247,second=.739)
   def trims(b,w,d,h):
    if j in (0,1,4):proboscis(b,d,h,.081 if j==4 else .052,'Whisker',-14,.5)
    if j==6:
     for k in SIDES:b.capsule((.013*k,-.015,.004),(.015*k,-.038,.012),.0059,'Whisker',.0016)
    if j==5:
     jaws(b,w,d,h,'Anise',1,1)
     leaf_load(b,(0,-1.411*d,-.607*h),.128,.049,'Sprout','Ivy',-41)
    if j==7:b.oval((0,-.022,-.006),(.016,.0062,.014),'Pollen')
    if j in(8,9):jaws(b,w,d,h,'Whisker',8)
   face(b,(0,-.059,.001),(.032,.027,.032)if j!=1 else(.037,.035,.037),color if j in(4,6,8)else'Anise','Basalt','guard' if j==5 else 'elbow',.05 if j!=9 else .074,.438 if j in (0,1,2,4)else .381,
    pose=(UP,lambda t:44*beat(t,1)+3*beat(t,3))if j==0 else (X,lambda t:11*cycle(t,2))if j in(6,8)else None,spec=trims,antennacolor=(color,'Char'))
