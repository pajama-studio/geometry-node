"""A cabinet maker's four gardens. Every perch is a registered surface, measured in metres."""
from platforms import *
from gossamer import *
from enamel import Enamel,zoff
P.update(AppleTree='996044',AppleHeart='DC925E',PondWater='579DA0',PondEyes='96CBC0',Cane='9DA750',Beech='CDF0A3',WoodMoss='789452',MossDeep='4A774C',NewShoot='ACCE60',Sepal='1F6149',GoldDust='EF9B22',FlowerWhite='FFEDD9',Blush='F9A796',BlackBerry='43415A',CraftGold='D5A34E',MothBox='234641',SummerGrass='98B963',PondLilac='CA83A2',CutWood='E8BE8B',EndGrain='D8A36D',FruitRed='DF5543',RoundReed='772F27')
class Garden(Enamel):
 spanform=Beetle.spanform
 def radial(self,r,kind=0):
  # Distant piecework. Round profiles in the big supporting parts, economical small veins.
  r*=max(norm(a)for a in self.ax)
  return min(62,max(7,ceil(5+72*sqrt(r))))
def slab(b,style):
 b.chamfer((0,0,.031),(2.477,1.812,.062),'AppleTree',.144,.013)
 b.chamfer((0,0,.062),(2.452,1.802,.015),'CraftGold',.135,.006)
 b.chamfer((0,0,.082),(2.426,1.779,.043),'MothBox',.126,.009)
 b.chamfer((0,0,.1035),(2.373,1.742,.031),style,.11,.008)
 for k in (-1,1):
  for j in (-1,1):
   b.disc((k*1.132,.778*j,.117),.022,.011,'CraftGold',UP,bev=.002)
def blade(b,p,dx,dz,w,yaw,tone='Sprout',vein='NewShoot',rise=None,curve=0):
 with b.local(p,yaw=yaw):
  lift=(.206*min(.215,max(dx,dz))) if rise is None else rise
  n=16 if not vein else 23
  def pt(t,v=0,z=0):
   f=max(0,4*t*(1-t));r=f**.72
   return (dx*t,curve*f+w*r*v,dz*t+lift*f+r*w*(.13*v*v+.109*z))
  rows=[[pt(t,cos(a),sin(a))for a in graded(0,TAU,12)[:-1]]for t in graded(0,1,n)[1:-1]]
  b.spanform(rows,Z,pt(1),tone)
  if vein:b.bend([pt(t,0,.896)for t in graded(.03,.95,13)],graded(w*.067,w*.017,13),vein)
def clump(b,x,y,height,lean=0):
 for j in range(6):
  a=(115*j+lean)%360
  blade(b,(x+.007*cos(a*DEG),y+.01*sin(a*DEG),.111+j*.00052),height*(.247+.081*j),height*(1-.128*j),height*(.093+.014*(j%3)),a,['Sepal','WoodMoss','SummerGrass','Fern','MossDeep','NewShoot'][j],None,curve=height*.045)
def caps(b,x,y,h,m):
 with b.local((x,y,.11),s=h):
  b.lathe(Z,[(0,.161),(.074,.193),(.31,.147),(.68,.127),(.79,.14)],'FlowerWhite',18)
  b.lathe((0,0,.745),[(-.077,.27),(-.038,.421),(-.013,.476),(.01,.484),(.086,.451),(.176,.365),(.246,.224),(.275,.128),(.284,.054)],['IvorySilk']*2+[m]*6,27)
  for i in range(6):
   a=i*pi/3;r=.303 if i%2 else .361
   b.oval((cos(a)*r,sin(a)*r,.923 if i%2 else .89),(.052,.056,.065),'Butter',8,5)
def berry(b,x,y,h):
 a=(x,y,.114)
 pts=[(x+h*.113*sin(3*t),y-.026*t,.114+h*t)for t in graded(0,1,9)]
 b.bend(pts,graded(.012,.005,9),'MossDeep')
 for j in range(2,10):
  p=pts[j]
  if j<6:blade(b,p,h*.35,h*.17,h*.112,145*j,'Fern','NewShoot');continue
  for k in [1,-1]:
   q=plus(p,(.023*k*cos(j),.024*k*sin(j),.013))
   b.rod2(p,q,.0043,'MossDeep')
   b.oval(q,(.026,.026,.029),['ShellRed','FruitRed','Tuscan'][j%3])
   b.peb(zoff(q,.027),.005,'Evening')
def flower(b,x,y,h,d,pal,key):
 with b.at((x,y,0)):
  b.bend([(-.024*sin(pi*t),.022*(1-t),.106+(h-.13)*t)for t in graded(0,1,13)],graded(.03,.024,13),'MossDeep')
  for k in range(2):
   blade(b,(-.02,.027,h*.53+.017*k),.246,.049,.081,160*k+key,'WoodMoss'if k else 'Sprout')
  b.lathe((0,0,h),[(-.092,.046),(-.067,d*.78),(-.052,d*.94),(-.03,d),(-.006,d*.995),(-.002,d*.979),(0,d*.926)],['Sepal','WoodMoss','GoldDust','Marigold','Anther','Anther'],52)
  for j,(ca,sa)in enumerate(circ(9,key*.013)):
   with b.local((0,0,h),yaw=40*j+key):
    color=pal[j%len(pal)]
    start=(d*.6,0,-.042)
    L=d*(1.118+.137*cos(2.72*j))
    W=d*.552
    def petal(t,u,z):
     r=sqrt(max(0,4*t*(1-t)))
     return plus(start,(t*L,r*u*W*(1.14*t+.58),-t*.014-.038*sin(t*pi)+r*(.014*z+.021*u*u)+.009*u*t*r))
    rows=[[petal(t,cos(a),sin(a)) for a in graded(0,TAU,14)[:-1]]for t in graded(0,1,22)[1:-1]]
    b.spanform(rows,start,petal(1,0,0),[pal[-1] if j1<4 else color for j1 in range(20)])
   for q in range(3):
    a=((j+q/3)*40+key)*DEG
    b.oval((cos(a)*d*.992,sin(a)*d*.992,h-.012),(.008,.008,.009),'GoldDust' if q==0 else 'PollenLight')
def orchard(b):
 slab(b,'WoodMoss')
 for i,(x,y,h,r,pal) in enumerate([(-.728,.362,.392,.192,['FlowerWhite','Blush','Peony']),(-.016,.39,.531,.21,['Porcelain','FlowerWhite','Peony']),(.741,.3,.377,.177,['Peony','Petal','Blush']),(-.731,-.384,.319,.213,['Blush','Peony','Petal']),(.023,-.336,.288,.205,['FlowerWhite','Peony','Blush']),(.736,-.427,.348,.224,['FlowerWhite','Peony','Petal'])]):
  flower(b,x,y,h,r,pal,39+65*i)
 for a in [(-1.078,.53,.244),(-.374,.052,.219),(.438,.396,.223),(1.074,-.118,.134),(-.547,-.719,.136),(.393,-.62,.137),(-1.036,-.172,.16)]:
  clump(b,*a,int(a[0]*278))
 for j in [-1,1]:berry(b,1.076*j,.074,.192)
def pond(b):
 slab(b,'PondWater')
 for i,(x,y,r) in enumerate([(-.75,.394,.279),(-.045,.241,.32),(.705,.325,.301),(.816,-.409,.267)]):
  color=['WoodMoss','Sprout','MossDeep','Fern'][i]
  b.disc((x,y,.134),r,.034,color,UP,bev=.008)
  for j in range(8):
   with b.local((x,y,.128),yaw=45*j+i*66):
    blade(b,(.169,0,0),r-.126,.01,.09,4,'WoodMoss'if j%3==1 else color,None,.001)
  b.arc((x,y,.116),X,Y,r+.044,r+.045,.0042,'PondEyes',-55,28,n=21)
 for j,(x,y)in enumerate([(-.705,-.379),(.02,-.48)]):
  for k in (-1,1):
   b.arc((x,y,.116),X,Y,.288+j*.011,.258+j*.076,.0043,'PondEyes',90-21 if k>0 else -106,90+19 if k>0 else -73,n=13)
 for x,y,h in [(-1.159,.089,.514),(-.366,.779,.286),(.397,.762,.227),(1.134,.037,.316),(-.427,-.751,.134),(1.094,-.711,.183)]:
  clump(b,x,y,h*.684)
  for j in [0,1]:
   q=(x+.06*j,y,.111+h*(1-.297*j));p=(x+.013*j,y,.112)
   b.rod2(p,q,.011,'Cane')
   b.rod2(q,zoff(q,.105),.005,'Sepal')
   b.oval(q,(.029,.029,.098),'CopperShell'if j else 'RoundReed')
 for x,y in [(-1.077,-.682),(.509,-.062)]:
  b.disc((x,y,.124),.127,.02,'MossDeep',UP)
  for j in range(12):
   blade(b,(x,y,.132),.132-.039*(j%2),.054+.047*(j%2),.043,145*j,'Mallow'if j%2 else 'FlowerWhite',None,-.018)
  b.peb((x,y,.139),.052,'Marigold')
def parade(b):
 slab(b,'WoodMoss')
 for i,(y,h,d,w)in enumerate([(-.302,.262,.511,2.275),(.338,.339,.542,2.135)]):
  for z,m,h0,r in [(.113,'AppleTree',h-.045,.149),(h-.061,'AppleHeart',h-.026,.102),(h-.037,'CutWood',h,.09)]:
   b.chamfer((0,y,(z+h0)/2),(w,d,h0-z),m,r,.008)
  for j in range(9):
   x=(j*.229-.912)
   a=y-d/2-.001
   b.bend([(x+.05*sin(4*t+j),a-.003*cos(t*2),.118+(h-.169)*t)for t in graded(0,1,7)],graded(.01,.0041,7),'Spore')
  for j in [-1,1]:
   b.arc((j*.436,y+.173,h-.0021),X,Y,.297,.058,.0028,'EndGrain',52,128,n=15)
 for j,(x,y,h) in enumerate([(-1.059,.696,.242),(-.91,.702,.196),(-.798,.671,.107),(.392,.691,.233),(.59,.71,.28),(1.036,-.708,.144),(.885,-.738,.094)]):
  caps(b,x,y,h,'Tuscan'if j%3 else 'CopperShell')
 for a in [(-.684,-.728,.136),(.453,-.661,.115),(-1.057,-.101,.112),(.985,.676,.232),(-.183,.65,.254)]:clump(b,*a)
 for j in range(4):
  blade(b,(j*.214-.362,-.682,.117),.246,.004,.078,125-24*j,'Fern'if j%2 else 'SummerGrass','NewShoot',.019)
def log(b,x,y,h,i):
 # Bark, bevel and concentric wood grain as one continuous surface. No raised lips at landing height.
 n=62
 levels=[(.094,.328),(.126,.34),(.143,.333),(h-.028,.331),(h-.012,.328),(h-.004,.323),(h,.319)]
 for r in (.279,.273,.237,.231,.188,.184,.148,.14,.103,.098,.059,.052):levels.append((h,r))
 path=[];tones=[]
 for j,(z,r)in enumerate(levels):
  loop=[];col=[]
  for k,(ca,sa)in enumerate(circ(n)):
   a=k/n*TAU
   radial=r*(1+(.011 if j<6 else .006)*sin(9*a+i*2.44)+.004*sin(a*4+j*.2))
   loop.append((x+ca*radial+.022*sin(7*i)*(1-r/.319),y+sa*radial,z))
   if j<5:m=['AppleTree','AppleHeart','AppleTree','Spore','AppleTree','ChestnutWing'][(int(k/3)+i)%6]
   else:m='EndGrain' if j%2 else 'CutWood'
   col.append(m)
  path.append(loop);tones.append(col)
 with b.direct():b.loft(path,tones,[True]*5+[False]*(len(path)-6))
def field(b):
 slab(b,'WoodMoss')
 for i,h in enumerate([.341,.417,.329,.206,.186,.229]):
  log(b,(i%3-1)*.748,.374 if i<3 else -.374,h,i)
 for a in [(-1.101,-.016,.152),(-.372,.042,.22),(.384,-.017,.149),(-.416,-.734,.127),(.361,-.714,.122),(.771,.812,.219),(-.766,.789,.211)]:clump(b,*a)
 for x,y,h in [(-1.131,.668,.213),(.386,.749,.426),(1.083,-.021,.31),(-.376,-.749,.165)]:berry(b,x,y,h)
 for j,(x,y,h)in enumerate([(-1.052,-.768,.112),(-.915,-.74,.089),(.371,.324,.157),(.399,.457,.118),(.912,-.749,.099),(1.06,-.662,.103)]):
  caps(b,x,y,h,'CopperShell'if j%3 else 'ShellRed')
def build():
 for key,fn in [('AppleBlossom',orchard),('Waterline',pond),('March',parade),('FieldGarden',field)]:
  b=Garden(key,0);fn(b);emit(6,key,b)
