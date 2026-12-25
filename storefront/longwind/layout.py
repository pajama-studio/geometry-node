"""The complete route in five working displays. Data are in native metres."""
from parts import *
from field import patch,floret,blade
import glen
from verge import verge
from functools import lru_cache
P.update(Lawn='889C57',StonePath='E7C999',Fescue='B2BB71',PostHill='749761',OatField='C2B461',ClayBank='B87D56',GrassAtDawn='9AAB59',SaltFlat='E5C899',Quarry='A87E66',Kelp='327B72',Surf='75BBAA',Drizzle='8ABAB0',Trout='5A9B92',Gravel='AE926D',Sleep='887760',BlueSlate='486561',Wash='AEBC74',Nordic='517B52',Loess='C79E6F')
@lru_cache(None)
def item(n,l):return piece(n,l)
def file_name(j):return f'0{j+1}-'+ROUTE[j].replace(' ','-')
def path_name(j):return 'GLB/Displays/'+file_name(j)+'.glb'
BOARDS=[(14,10.6,-.61),(14.1,10.32,-.609),(15.4,11.46,-.714),(15.822,11.829,-.601),(16.49,12.384,-1.67)]
class Display:
 def __init__(self,j,lod=0):
  self.j=j;self.lod=lod;self.name=file_name(j);self.w,self.d,self.base=BOARDS[j];self.rows=[]
  self.staged=Counter()
  self.b=Mini(1,lod,'Ground '+ROUTE[j]);self.b.info=dict(region=ROUTE[j],surface=0,lower=self.base)
  self.b.rng=random.Random(stable(('region',j)))
  self.b.layer='Ground'
  self.scene_ground()
  self.rows.append(dict(b=self.b,at=Z,ang=0.,tag=self.b.name))
  [firwood,saltlake,gorge,county,branch][j](self)
  assert set(self.staged)==set(range(j*20+1,j*20+21)),self.staged
  verge(self)
 def add(self,n,x,y,r=0,z=0,**o):
  self.staged[n]+=1
  row=dict(b=item(n,self.lod),at=(x,y,z),ang=radians(r),tag=slug(n)+' %02d'%self.staged[n],**o)
  self.rows.append(row)
  return row
 def scene_ground(self):
  b=self.b;w,d,z=self.w,self.d,self.base
  inside=[-.148,-.154,-.221,-.207,-.316][self.j]
  col=['Bole','Terrace','Wet','Earth','Rock'][self.j]
  taper(b,Z,[(z,w-.288,d-.288,0,0),(z+.096,w-.083,d-.083,0,0),(inside-.073,w,d,0,0),(inside,w-.074,d-.073,0,0)],col,.463)
  # On the branch a real void runs under the bridge. The base remains visible behind it.
  if self.j==4:
   # replace the thin block with a deep recessed base before raising the two cut banks
   b.layers={};b.scopes=[];b.labels={}
   taper(b,Z,[(z,w-.247,d-.247,0,0),(z+.102,w,d,0,0),(-1.466,w-.033,d-.033,0,0)],'Wet',.377)
   self.water(-2.984,-4.138,3.185,3.931,-1.486,-1.404,'Trout',.081)
 def earth(self,x,y,w,d,col='Lawn',z=.004,bottom=None,e=.215):
  a=bottom if bottom is not None else [-.205,-.222,-.291,-.291,-1.483][self.j]
  b=self.b
  with b.at((x,y,0),layer='Ground'):
   h=min(.139,(z-a)*.6)
   if self.j==4 and a< -1.:
    b.loft([[(x,y,t)for x,y in cutrect(w+q,d+q,e)]for t,q in[(a,-.064),(-1.286,-.046),(-1.175,-.035),(-.889,-.051),(-.799,-.044),(-.404,-.037),(-.336,-.022),(z-h+.042,-.024)]],['Wet','Terrace','Sandbar','Stonebed','Loess','Sandstone','Stonebed'])
   else:taper(b,Z,[(a,w-.064,d-.064,0,0),(z-h+.044,w-.024,d-.024,0,0)],['Loess','Stonebed','Terrace','Earth','Loess'][self.j],e)
   taper(b,Z,[(z-h,w-.039,d-.039,0,0),(z-h*.698,w,d,0,0),(z-.033,w-.007,d-.008,0,0),(z,w-.067,d-.067,0,0)],col,e)
 def water(self,x,y,w,d,a,z,col,lip=.102):
  with self.b.at(layer='Water'):
   self.b.box((x,y,(z+a)/2),(w,d,z-a),col,lip,True)
 def stripe(self,pts,width=1,mat='StonePath',z=.008,worn=True):
  b=self.b
  with b.at(layer='Paths'):
   p=[(x,y,z)for x,y in pts];dv=unitpath(p);loops=[]
   for i,q in enumerate(p):
    direction=dv[0]if not i else dv[-1]if i==len(p)-1 else unit(plus(dv[i-1],dv[i]))
    v=cross(C,direction);sc=width*.5
    loops.append([plus(q,plus(scale(v,s*sc),scale(C,t)))for s,t in[(-1,-.037),(1,-.037),(1,0),(-1,0)]])
   b.loft(loops,mat)
   if worn and b.med:
    accepted=[]
    for i,u in enumerate(dv):
     L=norm(sub(p[i],p[i+1]));g=b.rng
     for j in range(round(L*1.291)):
      pos=moved(mix(p[i],p[i+1],g.uniform(.151,.831)),cross(C,u),width*g.choice(SIDES)*g.uniform(.362,.512))
      if any(norm(sub(p0,pos))<.148 for p0 in accepted):continue
      accepted.append(pos)
      b.cyl(pos,g.uniform(.037,.071),.013,'Path' if j%2 else'Stonebed',7,b=.004)
 def ripple(self,x,y,L,z,colour='Foam'):
  b=self.b
  with b.at((x,y,z),layer='Water'):
   b.box(Z,(L,.046,.02),colour,.01)
   b.box((L*.203,.102,-.002),(L*.415,.022,.014),'Breaker',.006)
 def bed(self,x,y,r=.293,z=0,mat='Moss',blooms=0):
  b=self.b
  with b.at((x,y,z),rot=b.rng.uniform(-1.42,1.42),layer='Verge'):
   b.turned([(-.026,.903*r),(.047,r),(.065,.823*r)],mat,9)
   snap=(.148*r,.102*r,.061)
   patch(b,snap,.209+.197*r,7,colour=('Fern','LeafLight','Grass','Stem'))
   for j in range(blooms):
    a=TAU*j/blooms;u=ray(a);p=moved((0,0,.059),u,r*.436)
    high=plus(p,plus(scale(C,.193+.052*sin(4.81*j)),scale(u,.046)))
    b.bar(p,high,.009,'Stem',5)
    floret(b,high,plus(C,scale(u,.446)),.074,'Milk'if j%2 else'Daisy')
 def edge(self,spots,m='Turf'):
  for i,(x,y)in enumerate(spots):self.bed(x,y,.22+.111*abs(sin(i*4.85)),mat=m,blooms=i%4)
 def ledger(self):
  return dict(scene=self.name,size=[self.w,self.d],bottom=self.base,placements=[dict(id=r['b'].n,key=r['b'].name,tag=r['tag'],xyz=r['at'],azimuth=round(math.degrees(r['ang']),5))for r in self.rows[1:]])
def firwood(sc):
 # The trail crosses the burn to the south door.
 w,d=sc.w,sc.d;o=sc.add
 sc.water(0,-3.717,w-.105,1.364,-.174,-.076,'Trout')
 sc.earth(0,.993,w-.052,8.552,'PostHill')
 sc.earth(0,-4.797,w-.169,.841,'Lawn',e=.167)
 sc.stripe([(.021,-3.199),(.024,-2.467),(-.121,-1.243),(-.019,.094)],1.336)
 sc.stripe([(.022,-5.118),(.018,-4.459)],1.37,z=.011)
 sc.stripe([(.536,-1.862),(1.853,-2.056),(3.865,-1.387),(4.202,-.758)],.849,'Paving',.013)
 for i in(-6.021,-3.326,-1.797,1.532,2.985,5.017):sc.ripple(i,-3.805+.258*sin(i*4.518),.417+.19*cos(i*2.415),-.076,'Shallow')
 o(1,-.965,1.82)
 o(2,4.182,.425,-9)
 o(3,-5.613,2.844,-26)
 o(2,5.701,3.882,82)
 o(3,2.284,4.541,64)
 o(4,4.981,-1.44)
 o(5,-4.537,1.075,13)
 o(6,2.594,-1.182,-6)
 o(7,5.894,-.341,-18)
 o(8,2.135,-.471,8)
 o(9,3.309,-.984)
 o(10,-1.628,-.886,12)
 o(11,.847,-.838,-25)
 for x,y in[(-6.143,-.147),(3.602,1.344),(-3.463,3.853),(-1.967,-2.48)]:o(12,x,y)
 o(13,-5.996,-2.946,9)
 o(14,-1.272,-2.751,-9)
 o(15,-4.226,-1.242,-11)
 o(16,.068,-3.704,90)
 o(17,-3.031,-2.924)
 o(18,4.811,-2.138,-22)
 o(19,2.341,1.871,-19)
 o(20,-2.447,-1.127,-16)
 sc.edge([(-6.372,1.612),(-4.397,4.38),(-2.669,-2.646),(2.893,-2.681),(5.567,-2.54),(6.231,1.717),(6.284,4.107),(-5.174,-4.824),(-1.753,-4.798),(1.945,-4.812),(5.726,-4.782)],'Lawn')
def saltlake(sc):
 w,d=sc.w,sc.d;o=sc.add
 sc.water(0,-3.599,w-.131,2.935,-.191,-.071,'Surf',.213)
 sc.earth(0,1.446,w-.112,7.207,'SaltFlat')
 sc.stripe([(-1.659,-2.073),(-1.753,-.441),(-1.625,.777)],1.055,'Drift')
 sc.stripe([(.953,1.158),(2.564,1.169),(4.381,1.183)],.571,'Paving',.011)
 for j in range(8):
  x=-6.334+j*1.722
  if -3.83<x<-1.71 or -1.231<x<1.923:continue
  sc.ripple(x,-4.153+.567*cos(j*3.481),.593+.174*sin(j),-.072)
 o(21,4.207,2.364,0,.065)
 o(22,4.881,-2.717,0,-.153)
 o(23,1.207,-.58)
 o(24,4.207,-.58)
 o(25,6.094,-.35,90)
 o(26,-5.657,2.147)
 o(27,-4.247,.833,-11)
 o(28,-1.318,2.587)
 o(29,-1.324,1.016,0,1.0545)
 o(30,-4.326,-.888,12)
 o(30,-4.902,-.656,-11)
 o(31,-5.538,-1.296)
 o(32,-2.235,-3.371,90,-.112)
 o(33,.789,-3.649,7,-.142)
 o(34,.823,-3.462,7,.251)
 o(35,-1.218,-3.322,90,-.136)
 for x,y in [(-6.332,-1.997),(6.389,-1.721),(2.194,3.937),(2.604,3.56)]:o(36,x,y)
 o(37,2.181,2.488)
 o(38,-.918,-1.136,90)
 o(39,-4.932,-.646)
 o(40,-5.421,-.408,29)
 for s in SIDES:
  for t in SIDES:footed(sc.b,4.207+.904*s,2.364+.899*t,.001,.413,.405,.079,'Stone',.009)
 # tapered dark legs extend under the jetty and survey staff into the lake
 b=sc.b
 for y in(-2.198,-3.369,-4.548):
  for x in(-2.701,-1.769):
   b.box((x,y,-.149),(.115,.13,.164),'Bole',.009)
def gorge(sc):
 w,d=sc.w,sc.d;o=sc.add
 sc.water(-.075,0,2.742,d-.081,-.273,-.098,'Trout')
 sc.earth(-4.461,0,6.379,d-.112,'Lawn')
 sc.earth(4.383,0,6.379,d-.113,'Lawn')
 sc.stripe([(-3.941,-1.812),(-3.949,-2.672),(-3.142,-3.282),(-1.385,-3.282)],1.078,'Sandstone')
 sc.stripe([(1.284,-3.27),(2.523,-3.264),(2.889,-1.73),(3.13,.153)],.866,'Path')
 b=sc.b
 for i,y in enumerate([-4.976,-4.584,-1.891,1.167,3.317]):sc.ripple(.034+.449*sin(i*5.6),y,.446,-.098)
 for x in(-.425,.425):
  for y in(2.412,4.666):
   glen.slab(b,(x,y,-.258),.528,.512,.263,'Wet')
 for y in(-.94,.01):glen.slab(b,(.521,y,-.261),.566,.436,.266,'Wet')
 o(41,-2.803,-.211)
 o(42,0,3.559,90)
 b.box((0,2.056,2.328),(.623,.098,.093),'Teak',.007)
 b.box((0,2.054,2.379),(.459,.101,.092),'Shallow',.009)
 o(43,5.322,4.356,0,1.389)
 glen.slab(b,(5.31,4.327,-.016),2.108,1.342,1.414,'Stonebed')
 b.box((4.239,4.356,2.053),(.434,.246,.056),'Water',.012)
 b.box((4.239,4.351,2.018),(.448,.309,.038),'Teak',.009)
 b.box((4.039,4.356,1.972),(.069,.247,.207),'Shallow',.011)
 o(44,-4.787,3.668,8)
 o(45,3.126,.396,-7)
 o(46,6.287,1.761,19)
 o(47,-6.806,1.007,90)
 o(48,0,-3.288)
 o(49,1.862,-1.926,3)
 o(50,3.483,4.362)
 o(51,3.478,2.876)
 o(52,5.939,-4.965,11)
 o(53,5.371,-2.771,-5)
 o(54,6.512,-.281)
 o(55,-5.186,-3.346)
 o(55,1.656,-4.682)
 o(56,-4.384,-4.483,7)
 o(57,-5.916,-3.785,-13)
 o(58,-2.237,-4.465,-27)
 o(59,3.596,-4.497,0,.467)
 footed(b,3.109,-4.51,0,.139,.14,1.944,'Teak')
 b.box((3.396,-4.51,1.834),(.91,.146,.129),'Bark',.009)
 b.rope([(3.59,-4.509,1.786),(3.59,-4.528,1.692),(3.593,-4.456,1.683),(3.596,-4.412,1.728)],.015,'Iron',7)
 o(60,2.494,-4.643,9)
 sc.edge([(-6.807,-2.627),(-6.492,-4.72),(-2.478,2.792),(1.636,1.016),(6.634,-4.74),(6.658,3.253),(4.703,-4.369)],'Moss')
def county(sc):
 w,d=sc.w,sc.d;o=sc.add
 sc.earth(0,0,w-.059,d-.051,'OatField',e=.414)
 sc.stripe([(-1.745,-5.644),(-1.625,-3.638),(-1.777,-1.917),(-1.793,.106)],1.416,'StonePath')
 sc.stripe([(-1.372,-2.389),(.354,-2.147),(2.475,-1.733),(4.416,-.4)],.991,'Path',.013)
 o(61,-1.799,2.614)
 o(62,4.226,2.801,0)
 for x,y,r in[(-4.991,-.142,10),(-5.713,.487,18),(-4.779,-.784,-19),(1.77,2.111,11)]:o(63,x,y,r)
 o(64,1.853,.882,17)
 o(65,-6.168,3.011,10)
 o(66,4.667,-4.681,-2)
 o(67,4.798,-3.211,-2)
 o(68,5.359,-1.677,-2)
 o(69,2.211,-3.983,-6)
 o(70,-1.711,-4.568,180)
 o(71,-4.694,-4.569)
 o(71,1.274,-4.549)
 o(72,-3.888,-2.064,3)
 o(73,-3.075,-.257)
 o(73,-3.829,-.242,-14)
 o(74,.512,-.837,6)
 o(75,.143,-2.978,-15,.638)
 o(76,2.894,-2.396,14)
 o(77,1.959,4.007,14)
 o(78,2.083,-.416)
 o(79,-6.595,-.893,-18)
 o(80,-6.032,-3.792,-7)
 sc.edge([(-6.839,1.023),(-4.071,-3.672),(-6.185,-5.111),(.947,-5.063),(3.143,1.363),(6.818,.279),(6.963,4.381),(6.822,-4.006),(-1.479,5.021)],'Fescue')
def branch(sc):
 w,d=sc.w,sc.d;o=sc.add
 # A narrow tidal cut under one three metre span.
 sc.earth(-6.32,0,3.73,d-.086,'Lawn')
 sc.earth(3.33,0,9.64,d-.092,'Turf')
 sc.earth(-2.973,1.929,3.305,8.265,'Lawn',.0075,bottom=-1.472)
 sc.earth(-3.643,1.601,7.978,5.694,'Lawn',.355,bottom=-.1)
 sc.stripe([(.172,-5.936),(.301,-4.632),(.487,-4.205)],1.39,'Gravel')
 sc.stripe([(.568,-2.485),(.676,-.822),(1.269,.947),(1.782,2.53)],.941,'Gravel',.013)
 b=sc.b
 for y in(-3.869,-3.042):
  sc.ripple(-2.328,y,.634,-1.402)
 for a in(-7.5,-1.5):
  b.box((a+1.5,-3.412,.014),(2.982,1.514,.034),'Gravel',.015)
 o(81,-3.591,1.111,0,.351)
 o(82,-7.5,-3.412)
 o(83,-4.5,-3.412)
 o(82,-1.5,-3.412)
 o(84,1.5,-3.412)
 o(85,-4.861,-3.412,0,.15)
 o(86,1.19,-2.177,1)
 o(87,-6.739,-3.412,180,.15)
 o(88,-5.039,-1.967)
 o(88,-2.039,-1.967)
 o(89,-7.32,-.795,14,.351)
 o(90,-2.454,-3.412,0,.15)
 o(91,-6.974,-1.857,14)
 o(92,-1.024,-1.967,0,.501)
 o(93,-2.134,-2.124,11,.501)
 o(94,-.094,2.257,90,.351)
 o(95,2.38,-4.763,180)
 o(96,4.234,1.345,-8)
 o(96,4.052,2.419,7)
 o(96,2.559,2.691,7)
 o(97,-.416,-4.536,8)
 o(98,7.5,2.588,90)
 o(99,-3.946,-1.912,-5,.501)
 o(100,3.251,-1.138,15)
 sc.edge([(4.217,2.686),(6.003,-.706),(6.18,3.19),(3.782,4.778),(-7.471,-4.875),(-5.401,-4.791),(2.621,-5.173)],'Wash')
