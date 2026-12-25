from form import *
DECK=14.04884248
MAIN=20.15525593
HEIGHT=13.52413166
NORTH=(1.14820,9.22885,18.10324)
WEST=(-5.52758,-4.21109,18.11623)
EAST=(3.92661,-5.44626,17.22010)
def cornice(b,z,r,n,wide=.57,m='Bottle'):
 b.turned([(z,r*.92),(z+.18,r*.94),(z+.51,r+wide-.1),(z+.56,r+wide),(z+.76,r+wide),(z+.83,r+wide-.073)],['Tarnish',m,'LightBrass',m,'Brass'],n)
def optic(b,z,r,h,n=12,outer='Flame',inner='Lamp'):
 b.cyl((0,0,z+h*.062),r*.61,h*.124,'Brass',n)
 b.cyl((0,0,z+h*.167),r*.33,h*.12,'Iron',n)
 prof=[(.22,.67),(.28,.83),(.36,.98),(.54,1),(.7,.91),(.79,.72),(.86,.62)]
 b.turned([(z+dz*h,r*w) for dz,w in prof],[inner,outer,outer,outer,inner,'Prism'],n)
 for i in range(1,6):
  f=i/6
  b.cyl((0,0,z+h*(.26+f*.56)),r*(1.04-.8*(f-.45)**2),h*.025,'Prism',n)
 b.cyl((0,0,z+h*.89),r*.68,h*.072,'Brass',n,r2=r*.42)
 b.cyl((0,0,z+h*.96),r*.29,h*.08,'Dark',n)
def cage(b,z,r,h,n,m='Bottle',diag=False):
 b.turned([(z,r*1.048),(z+h*.04,r*1.061),(z+h*.14,r),(z+h*.18,r*1.04),(z+h*.2,r*1.04)],['Tarnish',m,m,'Brass'],n)
 b.tube((0,0,z+h*.56),r*.968,r*.982,h*.752,'Clear',n)
 rad=r/cos(pi/n)
 for a,x,y in circle(rad,n,pi/n):
  b.cyl((x,y,z+h*.564),r*.036,h*.767,m,6)
  if diag:
   b.bar((x,y,z+h*.186),xy(rad,a+TAU/n,z+h*.943),r*.018,'Brass',5)
 b.tube((0,0,z+h*.622),r*.954,r*1.023,h*.017,'Tarnish',n)
 b.cyl((0,0,z+h*.967),r*1.077,h*.066,m,n)
def cap(b,z,r,h,n,m,ogee):
 pr=[(0,.94),(.05,1),(.12,1),(.22,.78),(.42,.69),(.60,.54),(.72,.30),(.80,.158),(.87,.15),(.89,.17),(.93,.17)] if ogee else [(0,.96),(.05,1),(.13,1),(.76,.18),(.82,.174),(.87,.20)]
 cs=['Tarnish','Brass']+[m]*(len(pr)-5)+['Dark','Brass']
 b.turned([(z+h*w,r*s) for w,s in pr],cs,n)
 for i in range(0,n,2 if n>10 else 1):
  a=(i+.5)*TAU/n
  pts=[xy(r*s/cos(pi/n),a,z+h*w) for w,s in pr[2:-2]]
  curve(b,pts,r*.016,'Verdigris' if m in ['Sea','Bottle','Peacock'] else 'Copper',5)
 b.cyl((0,0,z+h*.93),r*.087,h*.14,'Dark',n)
def door(b,z,r,width=1.9,h=3.09,m='Sea'):
 arch(b,(0,-r+.08,z),width+.39,h+.22,.66,'Limewash')
 arch(b,(0,-r-.242,z),width,h,.105,'Tarnish')
 arch(b,(0,-r-.301,z),width-.135,h-.09,.066,m)
 b.box((0,-r-.36,z+.12),(width+.42,.76,.24),'Ashlar')
 b.box((0,-r-.35,z+1.1),(.042,.054,1.72),'Bottle')
 for p in [-1,1]:
  bolt(b,(p*.135,-r-.42,z+1.25),.082)
  for k in (.45,1.78):b.box((p*width*.33,-r-.367,z+k),(width*.25,.067,.077),'Iron')
 roundwin(b,(0,-r-.34,z+h-.64),min(width*.19,.35),'LightBrass',True)
def beacons():
 out={}
 b=part(1,'Great light','Build the central tower. Add 002 to 006 above its top flange.')
 # 5 daymark bands, with a wide ivory plinth. Fixed, blind observatory.
 b.turned([(0,4.55),(.18,4.73),(.42,4.73),(.54,4.51),(.82,4.48),(3.73,4.16),(3.84,4.15),(6.18,3.91),(6.30,3.89),(8.77,3.64),(8.87,3.63),(11.10,3.4),(11.21,3.38),(13.16,3.19),(13.31,3.29),(HEIGHT,3.29)],['Ashlar','Stone','Limewash','Tarnish','Milk','Rust','Poppy','Tile','Milk','Clayred','Poppy','Tile','Milk','Stone','Bottle'],32)
 for level,r in [(.89,4.46),(3.74,4.17),(11.15,3.41),(13.11,3.2)]:
  b.tube((0,0,level),r-.072,r+.065,.12,'Brass' if level>1 else 'Ashlar',32)
 with b.at(layer='Entry'):
  door(b,0,4.45,1.91,3.26)
  for a in [-.35,.36,1.22,1.44,2.55,2.74,-1.23,-1.53,-2.5]:
   with b.at(rot=a):b.box((0,-4.439,1.18+((a+3)*5%4)*.38),(.68,.291,.235),'Limewash')
 with b.at(layer='Portholes'):
  for level,r,h,w,count,phi in [(2.28,4.32,1.52,1.04,8,0),(5.1,4.02,0,0,5,.08),(7.52,3.77,1.56,.965,8,.0),(10,3.51,0,0,5,.5),(12.23,3.31,1.11,.74,8,.0)]:
   for i in range(count):
    if level<3 and i==0:continue
    with b.at(rot=TAU*i/count+phi):
     if h:panel(b,0,-r-.038,level,w,h,'Sea',i%3==1)
     else:roundwin(b,(0,-r-.05,level),.43,'Brass',i%3==1)
 with b.at(layer='Service'):
  for a in [2.757,-2.745]:
   b.bar(xy(4.65,a,.32),xy(3.37,a,13.55),.085,'Copper',9)
   for i in range(7):
    z=1+i*1.9
    with b.at(rot=a):b.box((0,-(4.56-.098*z),z),(.325,.45,.12),'Brass')
 out[1]=b
 b=part(2,'Gallery walk','Set the gallery at the tower crown. Includes its radial brackets and guardrail.','Flange centre')
 cornice(b,0,3.64,32,.9)
 for a,x,y in circle(3.22,16):
  with b.at(rot=a):b.timber((0,-3.19,-.63),(0,-4.34,.55),.19,.18,'Sea',A)
 rail(b,4.294,.83,32,1.14,'Dark','LightBrass',.057,3)
 out[2]=b
 b=part(3,'Watch lantern','Set the shell on 002. The moving optic fits on its raised floor.')
 cage(b,0,2.82,5.1,16)
 for a,x,y in circle(2.86,16):
  with b.at(rot=a):
   b.box((0,-2.869,.471),(.68,.156,.345),'Sea')
   bolt(b,(0,-2.976,.471),.08)
 out[3]=b
 b=part(4,'Revolving Fresnel','Aim the offset brass reflector around local Z.','Shaft base')
 optic(b,0,1.09,3.7,20)
 for i in [-1,1]:
  b.bar((0,0,.31),(i*1.35,0,.94),.095,'Brass',8)
  b.cyl((i*1.35,0,2.01),.075,2.25,'Tarnish',8)
  b.bar((i*1.35,0,3.096),(0,0,3.439),.093,'Brass',8)
 for t in [1.14,2.945]:
  b.bar((0,1.54,t),(0,.4,t),.1,'Brass')
 face(b,(0,1.523,2.04),1.211,.188,'Brass',20)
 face(b,(0,1.399,2.04),1.103,.083,'Prism',20)
 out[4]=b
 b=part(5,'Copper ogee','Lift the roof to expose the lamp.','Cornice centre')
 cap(b,0,3.35,3.37,16,'Sea',True)
 out[5]=b
 b=part(6,'Flying fish vane','Fit on a spire or weather pole. Rotate about the spindle.','Spindle base')
 b.cyl((0,0,.96),.078,1.92,'Tarnish',9)
 orb(b,(0,0,.409),.283,'Brass',10)
 orb(b,(0,0,1.94),.145,'Brass')
 with b.at((0,0,1.41),tilt=pi/2):
  b.poly([(-1.53,0),(-.45,-.317),(.53,-.22),(.99,0),(.53,.19),(-.18,.35)],-.055,.11,'LightBrass')
  b.poly([(.68,0),(1.42,-.46),(1.42,.46)],-.043,.086,'Brass')
  b.poly([(-.41,.23),(.34,.073),(.3,.56)],-.037,.074,'Brass')
 bolt(b,(-.84,-.082,1.467),.074,'Ink')
 out[6]=b
 for i,name,r,h,m,rad,lh,rh in [(7,'West stripe light',1.14891,7.58783,'Tile',.853,2.08,1.32),(8,'North watch house',3,5.85202,'Sea',2.14,4.28,2.12),(9,'Harbour pilot light',.91416,3.60944,'Ochre',.722,1.765,1.23)]:
  b=part(i,name,'Use as a complete stand-alone exterior beacon with a glazed light.')
  n=12 if i!=8 else 24
  b.turned([(0,r*1.06),(.27,r*1.06),(.39,r),(h*.33,r*.94),(h*.53,r*.89),(h*.72,r*.867),(h*.92,r*.812),(h,r*.88)],['Stone','Tarnish','Milk',m,'Milk',m if i==7 else 'Milk','Bottle'],n)
  if i==8:
   door(b,0,r,1.537,2.79,'Clayred')
   for j in range(6):
    with b.at(rot=j*pi/3):
     if j:panel(b,0,-2.877,1.54,.91,1.41,'Sea',True)
     roundwin(b,(0,-2.629,4.17),.443,'Brass',j%2==0)
  else:
   arch(b,(0,-r,.09),.89,2.12,.28,'Bottle')
   roundwin(b,(0,-r-.112,1.597),.22,'Brass')
   for j in range(4):
    with b.at(rot=j*pi/2):roundwin(b,(0,-r*.894,h*.638+(.32 if i==9 else 0)),.25,'Brass',j%2==0)
  with b.at(layer='Lantern'):
   b.turned([(h,r*.85),(h+.24,r+.54),(h+.39,r+.54)],['Brass','Dark'],n)
   rail(b,r+.438,h+.39,n if i==8 else 10,.996 if i==8 else .8,th=.042)
   cage(b,h+.39,rad,lh,12 if i==8 else 8,'Bottle' if i!=7 else 'Poppy',i==8)
   optic(b,h+.39+lh*.19,rad*.427,lh*.74,10)
   cap(b,h+.39+lh,rad*1.23,rh,12 if i==8 else 8,'Tile' if i==8 else 'Sea',i==9)
   b.cyl((0,0,h+.39+lh+rh+.42),.052,.92,'Tarnish',8);orb(b,(0,0,h+.39+lh+rh+.89),.121,'LightBrass')
  out[i]=b
 b=part(10,'Fog bell','Post the brass bell at the end of a pier.')
 for x in [-.72,.72]:
  b.box((x,0,1.31),(.2,.21,2.62),'Sea')
  b.box((x,0,.21),(.31,.4,.42),'Iron')
 b.box((0,0,2.6),(2,.25,.24),'Chestnut')
 b.cyl((0,0,2.24),.11,.7,'Tarnish')
 b.turned([(1.089,.602),(1.202,.602),(1.33,.44),(1.94,.332),(2.05,.221)],['LightBrass','Brass','Brass','Tarnish'],16)
 b.cyl((0,0,.89),.043,.48,'Brass');orb(b,(0,0,.84),.13,'Iron')
 out[10]=b
 return out
