"""Day flyers. Separate fore- and hindwing hinges with sculpted marginal markings."""
from gossamer import *
def assemble(b,j):
 H=[.078,.074,.069,.083,.093,.081,.102,.099,.084,.067][j]
 lift='drift'if j in (4,6)else 'dip'if j==8 else 'still'
 travel=flight(lift,2+j%3)
 ink=['Anise','BlackSatin','NightBlue','Evening','IronBlue','Nutmeg','Anise','Basalt','Anise','Spore'][j]
 tone=['PollenLight','Puff','BlueMor','ShellRed','IvorySilk','BlueMor','Glazing','TigerWhite','Salmon','Amber'][j]
 size=[1.04,1.,.933,.94,.856,1.,.749,.946,.872,.781][j]
 with b.bone('Thorax',(0,0,H),move=travel):
  legs(b,H,travel,'drift'if lift=='drift' else 'probe' if j in (4,8,9) else 'idle',span=.091*size,rise=-.008 if lift=='drift'else .009,hip=.013*size,between=.021*size,gauge=.00355*size,coat=ink,knee='CopperEye',long=1.2)
  with b.local((0,0,H),s=size):
   b.oval((0,0,.004),(.029,.052,.032),ink)
   with b.bone('Abdomen',(0,.025,.003),lambda t:3+4*beat(t,2),X):
    hull(b,(0,.079,.0),.018,.067,.019,ink,point=.324)
    if j in (0,2,4,7):
     for k in SIDES:
      b.rodcurve([(.014*k,.039,.005),(.022*k,.062,.005),(.016*k,.108,.008),(.008*k,.127,.007)],(.00294,.00139),tone)
    if j in (1,3,6,8):
     for k in SIDES:
      for a in range(5):b.button((k*(.0177-.00049*a),.053+.011*a,.0047),.00217,'IvorySilk')
   if j in (3,4,8,9):ruff(b,(0,-.024,.006),.019,.021,.022,14,ink,'CopperEye'if j!=4 else 'Wool')
   face(b,(0,-.059,.004),(.023,.023,.022),ink,'EnamelEye','pilot',.092 if j!=9 else .056,.419,9,False,spec=(lambda b,w,d,h:proboscis(b,d,h,.098,'Whisker',-4,1.33))if j==8 else None,antennacolor=(ink,'PollenLight' if j in (0,2,9) else ink))
   for k in SIDES:
    for fore in (False,True):
     p=(k*(.015 if fore else .012),-.019 if fore else .017,.024 if fore else .012)
     def flap(t,k=k,f=fore):
      w=t-(.029 if f else .008)
      if j==0:return -k*(59-53*pulse(w,.056,.341,.601,.936)+4*beat(w,5))
      if j==1:return -k*(6+72*cycle(w,2)+1.8*beat(w,6))
      if j==2:return -k*(4+61*cycle(w,1)+9*cycle(w,4))
      if j==3:return -k*(21+24*cycle(w,2)+13*cycle(w,4,k*.156))
      if j==4:return -k*(34+28*beat(w,6))
      if j==5:return -k*(78-72*pulse(w,.16,.398,.654,.931))
      if j==6:return -k*(32+29*beat(w,5)+14*cycle(w,1))
      if j==7:return -k*(17+55*cycle(w,2,k*.067))
      if j==8:return -k*(21+24*cycle(w,1)+13*beat(w,8)*pulse(w,.174,.247,.711,.853))
      return -k*((54+22*cycle(w,3))if f else (8+23*cycle(w,2)))
     with b.bone(('Forewing' if fore else 'Hindwing')+label(k),p,flap,Y):
      if j==0:swallow(b,k,p,fore)
      elif j==1:orange(b,k,p,fore)
      elif j==2:morpho(b,k,p,fore)
      elif j==3:peacock(b,k,p,fore)
      elif j==4:tip(b,k,p,fore)
      elif j==5:leaf(b,k,p,fore)
      elif j==6:glasswing(b,k,p,fore)
      elif j==7:zebra(b,k,p,fore)
      elif j==8:paint(b,k,p,fore)
      elif j==9:skipper(b,k,p,fore)
def swallow(b,k,p,f):
 s=Sail(b,k,p,.233 if f else .157,.075 if f else .078,-.107 if f else .086,'PollenLight','Anise',.283,.39 if f else .16,-.017 if f else .018,.006,.012 if f else -.003,.035 if f else .098)
 s.ribcage('Anise',5,.00199,True)
 if f:
  s.vein((.509,-.875),(.861,-.24),'Anise',.0054,.0033,10)
  for j in range(5):s.spot(.394+j*.11,-.93,.0045,'Parsnip',.713)
 else:
  s.eye(.517,.705,.0125,('Anise','ShellRed','Poppy','Parsnip'))
  s.beads(5,lambda t:.383+.483*t,lambda t:.415-.133*t,.0075,'BlueMor')
  leaf_tail(s,.768,.857,'Streamer','Anise',.102,0)
def orange(b,k,p,f):
 s=Sail(b,k,p,.241 if f else .173, .088 if f else .086,-.112 if f else .086,'Puff','BlackSatin',.292,.803 if f else .207,-.017 if f else .022,.008,.012,.025 if f else .045)
 s.ribcage('BlackSatin',6 if f else 5,.0024)
 s.beads(7,lambda t:.258+.643*t,lambda t:.905-.025*t,.00399,'Oyster')
 if f:
  for j in range(5):
   s.spot(.732+.05*j,-.733+.103*j,.00682-.00044*j,'Wool',.675)
   if j<4:s.spot(.723+.056*j,-.337+.187*j,.0051,'TigerWhite',.692)
  s.vein((.699,-.863),(.865,.72),'BlackSatin',.00256,.00378)
def morpho(b,k,p,f):
 s=Sail(b,k,p,.223 if f else .201,.096 if f else .085,-.097 if f else .102,lambda u,v,t:'BlueMor' if u>.453 else 'SkyMor','InkWing',.331,.431 if f else .193,-.033 if f else .016,.009,.019,.029 if f else .067,flip=.032,topcoat='ChestnutWing')
 s.ribcage('NightBlue',6,.00138,True)
 for i in range(4):s.spot(.889+.054*sin(i*1.11),-.625+i*.357,.00562,'Frost',.618)
 if not f:s.beads(5,lambda t:.186+.638*t,lambda t:.616+.05*sin(t*6),.00629,'Robin')
def peacock(b,k,p,f):
 s=Sail(b,k,p,.193 if f else .166,.073 if f else .081,-.11 if f else .077,lambda u,v,t:'ShellRed' if u>.39 else 'ChestnutWing','Evening',.233,.649 if f else .234,-.025 if f else .015,.01,.003,.046 if f else .079)
 s.ribcage('Tuber',4,.0016)
 s.eye(.746 if f else .671,-.304 if f else .213,.0358 if f else .0328,('Evening','PollenLight'if f else 'Mist','InkWing','Wedge' if f else 'SkyMor'))
 if f:
  for j in range(3):s.spot(.302+.113*j,-.78,.0091,'Pollen',1.42)
 else:s.beads(4,lambda t:.412+.392*t,lambda t:.771-.01*t,.0049,'DewGrey')
def tip(b,k,p,f):
 s=Sail(b,k,p,.208 if f else .137,.061 if f else .06,-.092 if f else .067,lambda u,v,t:'Puff'if f and u>.678 else 'Frost','Hoop',.149 if f else .085,.715 if f else .318,-.011 if f else .026,.005,.004,.027,flip=-.057)
 s.ribcage('SeaMist',4,.00139)
 if f:s.spot(.573,-.215,.012,'IronBlue')
 else:
  for i in range(6):s.spot(.231+.117*i,.3*cos(i*1.87),.0047 if i%2 else .0068,'Meadow',1.36)
def leaf(b,k,p,f):
 s=Sail(b,k,p,.227 if f else .157,.076 if f else .062,-.124 if f else .1,lambda u,v,t:'Pollen'if f and abs(u-.634)<.119 else 'BlueMor','Evening',.092,.094 if f else -.115,-.023 if f else .013,.009,.007,.036,topcoat='Nutmeg',flip=.16)
 s.ribcage('Anise',3,.00173)
 s.vein((.068,.009),(.958,-.03),'CopperEye',.00238,.00152,12,both=True)
 if f:s.spot(.851,-.021,.00652,'IvorySilk')
 else:leaf_tail(s,.92,.312,'Stem','Nutmeg',.064,.04,True)
def glasswing(b,k,p,f):
 s=Sail(b,k,p,.213 if f else .126,.054 if f else .057,-.103 if f else .08,'Glazing','Tuber',.244,.63 if f else .165,0 if f else .027,.004,.009,.02,line='Anise')
 s.ribcage('Whisker',5,.00155,True)
 if f:
  s.vein((.71,-.888),(.894,.695),'Whisker',.00263,.00567)
  for j in range(3):s.spot(.79+.052*j,-.56+.25*j,.00866,'Frost')
def zebra(b,k,p,f):
 def zebra_band(u,v,t):return 'TigerWhite' if f and (.32<u<.421 or .68<u<.761) or not f and abs(v)<.206 else 'Basalt'
 s=Sail(b,k,p,.253 if f else .183,.052 if f else .048,-.082 if f else .051,zebra_band,'Anise',.121,.047 if f else -.139,-.009 if f else .024,.009,.018,.033,flip=.095 if f else 0)
 s.vein((.058,-.356),(.767,-.38),'Parsnip',.00291,.00254)
 s.vein((.147,.41),(.884,.512),'Parsnip',.00233,.00381)
 if f:s.beads(5,lambda t:.864+.038*t,lambda t:-.45+.89*t,.00337,'Wool')
 else:s.beads(5,lambda t:.351+.468*t,lambda t:.78,.00337,'Pollen')
def paint(b,k,p,f):
 s=Sail(b,k,p,.206 if f else .155,.082 if f else .073,-.104 if f else .092,lambda u,v,t:'Anise' if f and u>.65 else 'Salmon','Anise',.213,.496 if f else .06,-.021 if f else .017,.013,.004,.029 if f else .077,flip=.155 if f else 0)
 s.ribcage('Evening',4,.0016)
 if f:
  for u,v,r in [(.637,-.56,.0099),(.788,-.436,.0118),(.838,-.109,.00856),(.858,.174,.00545),(.469,.006,.0118),(.339,-.442,.00988)]:
   s.spot(u,v,r,'Frost' if u>.55 else 'Evening',.897)
 else:
  for a in range(4):s.eye(.422+.14*a,.563-.087*a,.011,('Tuber','Pollen','Evening','DewGrey'))
def skipper(b,k,p,f):
 s=Sail(b,k,p,.155 if f else .114,.049 if f else .057,-.091 if f else .086,lambda u,v,t:'Spore'if u<.354 or (int(u*9)+int(v*4+6))%3 else 'PollenLight','Amber',.18,.646 if f else .178,-.018 if f else .02,.009,.008,.041)
 s.ribcage('Whisker',4,.00145)
 if f:s.beads(5,lambda t:.637+.19*t,lambda t:-.52+1.26*t,.00372,'Oyster')

