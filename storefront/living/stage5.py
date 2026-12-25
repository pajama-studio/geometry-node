"""Boardwalk deck system. The front is always open, with piles standing at height zero."""
from platforms import *
from marquee import *
P.update(SeaTimber='BD8457',SaltTimber='D59B69',TideTimber='C48D5F',DeckTimber='CF9462',PaintedTimber='997359',KelpIron='28464F',TealSkirt='257172',OchreTrim='DF9745',Wharf='4B5B5E',SeaFoam='B1DAD0')
DECKS=[
 ('SunsetJetty',14.85,8.941,'TealSkirt','HoneyGold'),
 ('Arcade',8.447,6.132,'VioletInk','PierRed'),
 ('Trestles',15.24,9.49,'SeaBlue','Pond'),
 ('FairPier',13.84,9.41,'PierRed','SeaBlue')]
def bollard(b,p,ink):
 with b.local(p):
  b.lathe(Z,[(-.037,.118),(.061,.127),(.084,.073),(.253,.071),(.264,.099),(.319,.104),(.339,.091)],['Wharf','Brass','Wharf',ink,ink,'Brass'])
def fender(b,p):
 with b.local(p):
  b.rod2((0,.019,.147),(0,.285,.193),.019,'Hemp')
  b.loop(Z,.166,.053,'RubberBlack',Y,n=22)
  b.rod2((.031,0,.144),(.065,.092,.235),.022,'Hemp')
def lamp(b,p,tint):
 with b.local(p):
  b.rod2((0,0,.042),(0,0,-.083),.021,'KelpIron')
  b.disc((0,0,-.067),.051,.079,'Brass',UP)
  b.lathe((0,0,-.076),[(-.193,.033),(-.17,.067),(-.13,.096),(-.084,.099),(-.05,.084),(-.024,.063),(.008,.039)],tint)
def cable(b,x0,x1,y,z,dark,style):
 # Lamps are mounted at actual vertices in one catenary rather than hung at guessed points.
 span=x1-x0
 n=max(6,round(span/.382))
 path=[]
 for i in range(2*n+1):
  f=i/(n*2)
  sag=4*f*(1-f)*min(.42,.105*span)
  p=(x0+span*f,y,z-sag)
  path.append(p)
  if i%2:
   tint=['SunCream',style,'SunCream',dark][(i//2)%4]
   lamp(b,p,tint)
 b.bend(path,.014,'KelpIron')
def wharf(b,w,d,style,accent,j):
 W=w/2; D=d/2
 # Terrace and structure. Piles and steel brackets support a dark continuous waterproof subfloor.
 xcount=math.ceil(w/2.79)
 for k in SIDES:
  for z,m,length,h in [(.38,style,w-.13,.212),(.444,'Brass',w-.16,.044),(.232,'KelpIron',w-.23,.092)]:
   b.block((0,k*(D-.126),z),(length,.241 if m=='Brass'else .201,h),m,.016)
 for i in range(xcount+1):
  x=(w-.619)*(i/xcount-.5)
  b.block((x,0,.339),(.178,d-.126,.248),'SeatHide',.023)
  for k in SIDES:
   y=(D-.356)*k
   b.disc((x,y,.248),.185,.496,'Chestnut',UP,bev=.019)
   b.disc((x,y,.121),.191,.071,'KelpIron',UP)
   b.disc((x,y,.355),.201,.049,'Brass',UP)
   b.disc((x,k*(D-.017),.331),.054,.069,'Gold',Y)
   if i%2!=j%2 and 0<i<xcount and k<0:fender(b,(x,-D-.094,.306))
 b.chamfer((0,0,.492),(w-.033,d-.025,.141),'KelpIron',.094,.015)
 b.chamfer((0,0,.569),(w-.018,d-.032,.054),style,.086,.012)
 # Broad planks with a laid, staggered butt joint.
 lines=round(d/.367);step=d/lines
 for i in range(lines):
  y=(i+.5)*step-D
  spans=[-W]+[x for x in [w*(-.257 if i%2 else -.097),w*(.072 if i%2 else .283)] if x<W-.572]+[W]
  for t,(x0,x1)in enumerate(zip(spans,spans[1:])):
   m=['SaltTimber','DeckTimber','SeaTimber','DeckTimber','TideTimber','SaltTimber','TideTimber'][(i*t+2*t+3*i+j)%7]
   b.block(((x0+x1)*.5,y,.621),(x1-x0-.011,step-.009,.078),m,.012)
 # Return rail at the rear. Low side handrails and two open entries at the front.
 x0=W-.128;y0=D-.135
 n=max(4,2*round(w/3.56))
 for x1,y1,x2,y2,count in [(-x0,y0,x0,y0,n),(-x0,-y0,-x0,y0,round(d/1.51)),(x0,-y0,x0,y0,round(d/1.51))]:
  for i in range(count+(0 if x1==x2 else 1)):
   x=lerp(x1,x2,i/count);y=lerp(y1,y2,i/count)
   tall=x1!=x2 and i%(n//2)==0
   end=3.19 if tall else 1.395
   r=.069 if tall else .046
   b.disc((x,y,.5*(.594+end)),r,end-.594,style,UP,bev=.011)
   b.disc((x,y,.726),r+.037,.185,'Brass',UP,bev=.01)
   b.peb((x,y,end),r+.029,'HoneyGold')
   if tall:
    b.disc((x,y,3.006),.088,.11,'Brass',UP)
    b.disc((x,y,2.88),.09,.064,accent,UP)
  # Recess both return rods into the rear uprights without crossing the back rail.
  if x1==x2:y2-=.048
  b.rod2((x1,y1,1.319),(x2,y2,1.319),.039,style)
  b.rod2((x1,y1,1.012),(x2,y2,1.012),.021,'Brass')
 for a,c in [(-x0,0),(0,x0)]:cable(b,a,c,y0,3.012,accent,style)
 for k in SIDES:
  for u in (.261,.881):bollard(b,(k*u*x0,-y0,.661),accent)
  p=(x0*k,-D-.036,.461)
  with b.local(p):
   b.loop(Z,.224,.064,'SunCream',Y)
   for l in range(4):
    with b.local(Z,roll=90*l+25):
     b.arc(Z,X,UP,.224,.224,.068,'PierRed',-13,13,n=5)
   for x in SIDES:b.rod2((.153*x,.141,.077),(.157*x,.008,.141),.026,'Brass')
def build():
 for j,(key,w,d,m,a)in enumerate(DECKS):
  b=Ride(key,0);wharf(b,w,d,m,a,j);emit(5,key,b)

