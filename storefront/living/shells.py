"""Two-sided valves, radial ribs and painted rims. +Y runs to the hinge."""
from shore import *
def valve(b,w,d,h,shade,trim,inside,nr=11,ripple=.018,wave=.015,point=0,tilt=0,var=0):
 n=nr*b.lod(6,4,3)
 def ring(u,v,a=1):
  out=[]
  for i in range(n):
   theta=i*TAU/n;c=cos(theta);s=sin(theta)
   fac=1+a*(ripple*cos(nr*theta)+var*.08*sin(3*theta+.73)+var*.04*sin(theta*5-.51))
   z=h*v+a*wave*cos(nr*theta)*u*(1.-s*.24)
   out.append((w*u*c*fac*(1-a*s*point)+a*tilt*(s*u*.72-.63),d*u*s*fac,z))
  return out
 # A small flat inner cap carries into a curved lining. The return side is the outer shell.
 profiles=[(.047,.756,0),(.24,.728,.27),(.537,.536,.67),(.79,.223,.977),(.931,.014,1),(.967,-.023,1),(1,.014,1),(.985,.123,1),(.91,.309,1),(.761,.618,.924),(.501,.853,.69),(.241,.969,.273),(.052,1.,0)]
 colors=[inside,inside,inside,inside,trim,trim,trim,shade,shade,shade,shade,shade]
 for i in [7,8,9,10]:
  colors[i]=[trim if c%b.lod(6,4,3)==0 else shade for c in range(n)]
 b.loft([ring(*v)for v in profiles],colors,soft=True)
def tube(b,p,r,h,m,ink,key,f):
 with mover(b,key,p,lambda t:7*beat(t,2),Y,size=lambda t:(1,1,.206+f(t)*.794)):
  b.lathe(p,[(0,r*.823),(.78*h,r),(.911*h,r*1.13),(h,r*1.07),(h,r*.72),(.811*h,r*.631)],[m,m,ink,ink,'Velvet'])
def vertical(b,j):
 stone(b,Z,(.261,.173,.083)if j!=9 else(.21,.186,.107),'ShoreSand',seed=j)
 for k in SIDES:
  b.oval((k*.146,-.071,.067),(.08,.041,.029),'Dune')
  small(b,(k*.151,.083,.067),(.031,.056,.019),'Bone')
 if j==2:
  b.oval((0,0,.083),(.153,.121,.082),'ShoreSand')
  with mover(b,'Burrow',(0,0,.01),None,move=lambda t:(0,0,.089*pulse(t))):
   for k in SIDES:
    with b.local((k*.036,0,.211),roll=-6*k):
     b.lathe(Z,[(-.19,.029),(-.155,.042),(.171,.04),(.196,.037),(.203,.033)],['Clam','OakShell','Wheat','Bone'],n=11)
     b.bend([(-.017,-.033,-.157),(.009,-.037,-.013),(-.019,-.033,.185)],[.006,.007,.004],'Belly')
   b.oval((0,0,.405),(.032,.041,.047),'Peach')
   tube(b,(0,0,.411),.027,.11,'Apricot','Poppy','ShortSiphon',lambda t:pulse(t,.31,.455,.599,.73))
  for k in SIDES:
   b.oval((.113*k,.003,.079),(.072,.079,.034),'ShoreSand')
 if j==6:
  b.oval((0,.018,.074),(.182,.087,.072),'OakShell')
  for k in SIDES:
   b.oval((.036*k,0,.142),(.053,.055,.031),'Belly')
   tube(b,(k*.054,-.006,.132),.051 if k<0 else .031,.274 if k<0 else .186,'Peach','Brick','Siphon'+str(k),lambda t,k=k:pulse(t,.147+k*.066,.314+k*.067,.676+k*.073,.853+k*.07))
 if j==9:
  wisp(b,(.13,.054,.076),.272,'Moss')
  b.oval((0,0,.167),(.09,.049,.124),'Goldfish')
  for k in SIDES:
   p=(0,k*.009,.065)
   with mover(b,'Wing'+str(k),p,lambda t,k=k:-k*(4+8*cycle(t)),X):
    with b.local((0,k*.009,.34),tip=-90*k):
     valve(b,.153,.294,.067,'OakShell' if k<0 else 'Teak','Apricot','ShoreSand',10,.014,.004,-.551*k)
def make(b,j):
 if j in (2,6,9):vertical(b,j);return
 w,d,h,m,trim,inside,nr,ripple,wave,v,tilt,var,angle={
 0:(.271,.21,.093,'Crab','Apricot','Belly',13,.025,.008,.358,.0,0,58),
 1:(.229,.268,.114,'DampRock','Plaster','ShellInside',8,.035,.012,.209,.047,1,68),
 3:(.11,.283,.075,'InkBlue','Pacific','Mist',6,.014,.004,.39,.016,.41,36),
 4:(.202,.179,.146,'Blush','Peach','Milk',12,.04,.011,.044,0,0,55),
 5:(.277,.181,.125,'Lavender','Orchid','Peony',6,.06,.038,.046,0.,.132,53),
 7:(.265,.196,.111,'SeaGrape','Turquoise','Lime',8,.021,.007,-.21,.027,.473,49),
 8:(.166,.21,.054,'Wheat','LightBulb','Cream',11,.018,.005,.086,-.034,.767,41)
 }[j]
 a0= .022
 z=h+.035
 stone(b,Z,(w*.827,d*.78,.074),'SeaStone'if j in(1,3,7)else 'ShoreSand',seed=j)
 if j in (0,7):
  for k in SIDES:
   shape(b,(0,d*.774,z),(.161*k,d*1.074,z-.003),.06,.022,trim,UP,.014)
 if j==3:
  for k in SIDES:
   for i in range(4):
    whisk(b,(0,.128,z-.023),(k*.043,.191,.019),(k*(.054+i*.033),.147-i*.038,.013),.009,'Teak',.424)
 with b.local((0,0,z),roll=180):valve(b,w,d,h,m,trim,inside,nr,ripple,wave,v,-tilt,var)
 hinge=(0,d*.88,z+.02)
 b.oval(hinge,(w*.367,d*.127,.036),trim)
 if j not in (0,7):
  b.oval((0,d*.776,z+.004),(w*.316,d*.215,.045),m)
 func={
  0:lambda t:.94*pulse(t,.077,.242,.405,.502)+.59*pulse(t,.518,.619,.702,.827),
  1:lambda t:pulse(t,.04,.326,.614,.917),3:lambda t:cycle(t,2),4:lambda t:cycle(t),
  5:lambda t:.269+.622*cycle(t)+.101*beat(t,4),7:lambda t:pulse(t,.216,.416,.598,.948),8:lambda t:.469+.37*beat(t,2)+.115*beat(t,5)}[j]
 with mover(b,'Lid',hinge,lambda t:-(2+angle*func(t)),X):
  with b.at((0,0,z+.036+wave*.418)):valve(b,w*.99,d*.995,h*.929,m,trim,inside,nr,ripple,wave,v,tilt,var)
 if j==1:
  b.oval((-.021,-.021,.098),(.128,.152,.034),'Orchid')
  b.oval((-.004,-.032,.151),.064,'Mist',n=b.lod(24,16,10))
  small(b,(-.018,-.082,.19),.011,'Milk')
 elif j in (0,5):
  with mover(b,'Skirt',(0,.066,z-.05),None,size=lambda t:(1,.539+.453*func(t),.545+.399*func(t))):
   b.oval((0,-.013,z-.045),(w*.813,d*.876,.056),'Salmon'if j==0 else 'Cobalt')
   b.oval((0,0,z-.048),(w*.536,d*.559,.067),'Apricot'if j==0 else 'Turquoise')
   for i in range(10):
    a=pi*1.03+i*pi*.104
    x=.77*w*cos(a);y=.813*d*sin(a)-.014
    small(b,(x,y,z-.03),.018,'Cream'if j==0 else 'MintFin')
    if j==0:bead(b,(x,y,z-.018),.008,'NavyFin')
 elif j==4:
  with mover(b,'Foot',(0,-.043,z-.066),None,size=lambda t:(1,.564+.69*func(t),.684+.22*func(t))):
   b.oval((0,-.014,z-.079),(.101,.119,.058),'Tentacle')
   b.bend([(0,.009,z-.096),(0,-.117,z-.054),(.032,-.217,z-.01)],[.059,.051,.021],'Salmon')
 elif j==8:
  b.oval((.014,.004,z-.022),(.118,.097,.027),'Amber')
  b.oval((-.014,.021,z+.002),(.054,.044,.017),'Belly')
 else:
  b.oval((0,0,z-.039),(w*.64,d*.78,.049),'Belly')
  for k in SIDES:shape(b,(0,d*.58,z-.052),(k*w*.382,-d*.56,z-.017),.057,.034,'Goldfish',UP,.02)

