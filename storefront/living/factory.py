"""Clockwork: the common ironwork, drive shafts and roller units."""
from enamel import *
P.update(EnamelRed='AC3624',PoppyPaint='D95134',Linseed='AF6946',CopperTrim='C1713B',Gunmetal='385156',IronDark='263F43',Inlet='1D3434',ShellPaint='FFF2CF',PearlPaint='F8D49E',PorcelainBlue='548797',Bottle='185953',MintPaint='408976',Pressure='CC8626',Nut='825131',Bronze='B38044',HoneyGold='F3B648',WoolWhite='FFF0D4',WallGreen='749E83',Cobalt='244765',CanvasInk='1D393F',Brush='BB773D',CanvasTape='F8CD82',Felt='7F3C2D',Wine='8B3623',Quench='638D94',DarkWood='58382A',AshBoard='CD965A',FineWood='AA6138',Bread='F2D697',Fibre='873C2A',WoodCopper='DE8746',BlueTin='326B8D',SpringRed='CC4930',GlowGold='FFCC6A')
METAL.update('CopperTrim Gunmetal IronDark Nut Bronze'.split())
R= .6/TAU
TOP=.86
AXIS=TOP-R
PITCH=2.4
HALF=1.2
RAM=TOP+.164
class Engine(Enamel):
 def radial(self,r,kind=0):
  r*=max(norm(x)for x in self.ax)
  if self.detail:
   if r<.015:return 9
   if r<.029:return 12
   if r<.048:return 16
   if r<.071:return 20
   if r<.114:return 24
   if r<.168:return 32
   return min(72,4*math.ceil(13.8*math.sqrt(r)))
  return 2*min(14,max(4,round(2.45+sqrt(r)*12)))
 def fasten(self,p,r=.025,m='Gold',ax=Y):
  if self.detail:self.disc(p,r,.629*r,m,ax,bev=.187*r)
 def link(self,name,p,rot=None,ax=Y,**args):return self.moving(name,p,rot,ax,par=self.layer,**args)
 def node(self,name,p=Z):return self.group(name,p,parent=self.layer)
def pos(a):return 'L'if a<0 else 'R'
def arc(t,a=.315,b=.449,c=.551,d=.685):return pulse(t,a,b,c,d)
def linepos(t):
 t=clamp(t)
 if t<=.3125:return 1.2*(sin(pi*.5*t/.3125)-1)
 if t<.6875:return 0.
 return 1.2*(1-cos(pi*.5*(t-.6875)/.3125))
def drive(t):return (linepos(t)+1.2)*600
def pad(z):return (0,0,z)
def tint(b):return ['Bottle','EnamelRed','PorcelainBlue','WallGreen','Cobalt'][(b.id-1)%5]
def nail(b,p,r=.022):
 if b.detail:b.dowel(p,r,.019,'Gold',Y,.003)
def stand(b,tone=None,long=False):
 c=tone or tint(b)
 # Cast stand and corner feet. The shaft ends stop 0.1 mm inside the 2.4 m pitch.
 d=.963 if long else .762
 with b.node('Bench'):
  for k in SIDES:
   x=.849*k
   b.chamfer((x,0,.06),(.354,d*2,.12),'IronDark',.079,.013)
   b.chamfer((x,0,.123),(.292,d*2-.081,.083),c,.04,.008)
   for q in SIDES:
    y=q*(d-.208)
    b.block((x,y,.394),(.189,.182,.52),c,.017)
    b.block((x,y,.178),(.219,.242,.121),'Gunmetal',.012)
    b.block((x,y,.589),(.248,.237,.135),c,.014)
    b.dowel((x,(d-.07)*q,.162),.039,.035,'Brass',UP,.005)
  b.chamfer((0,0,.613-(.023 if b.id==6 else 0)),(2.392,d*2-.063,.107),c,.071,.013)
  b.chamfer((0,0,.577),(2.363,d*2-.052,.058),'CopperTrim',.044,.008)
  b.chamfer((0,0,.533),(2.317,d*2-.118,.056),'Gunmetal',.042,.006)
  b.block((0,0,.218),(1.771,.254,.136),'Gunmetal',.016)
  for k in SIDES:
   b.block((.849*k,-.654,.395),(.168,.32,.273),c,.016)
   b.disc((.849*k,-.71,.363),.126,.216,'Bronze',X,bev=.012)
  b.plate((0,-d+.037,.591),(.516,.05,.11),'Brass',.04)
  for k in SIDES:b.fasten((.202*k,-d+.01,.591),.016,'IronDark')
 with b.link('LineShaft',(0,-.71,.363),lambda t:t*360,X):
  b.disc((0,-.71,.363),.053,2.3998,'Steel',X,bev=.002)
  for k in SIDES:
   b.disc((k*1.137,-.71,.363),.109,.122,'IronDark',X,bev=.009)
   b.disc((k*1.163,-.71,.363),.111,.037,'Brass',X,bev=.005)
   b.block((k*1.134,-.808,.363),(.108,.039,.031),'ShellPaint',.003)
   b.disc((k*.471,-.71,.363),.072,.134,c,X,bev=.007)
  b.disc((-.165,-.71,.363),.067,.135,'CopperTrim',X,bev=.006)
  b.block((-.164,-.762,.369),(.08,.038,.025),'ShellPaint',.004)
def roller(b,x,index,m=None):
 c=m or ('Bronze'if index%3==0 else 'Gunmetal')
 z=AXIS
 with b.link('Roller'+str(index+1).zfill(2),(x,0,z),drive,Y):
  b.disc((x,0,z),R,.898,c,Y,n=b.lod(32,16,12),bev=.008)
  b.disc((x,0,z),.0283,1.117,'Steel',Y,bev=.004)
  for k in SIDES:
   b.disc((x,.558*k,z),.043,.03,'Brass',Y,bev=.006)
   if b.detail:b.block((x,.5727*k,z),(.051,.011,.012),'Inlet',.002)
def rack(b,gap=0,c=None,hand=True):
 # One front and back bearing strip per uninterrupted stretch.
 tone=c or tint(b)
 k0=round(gap/.2)
 for i in range(12):
  if i<6-k0 or i>=6+k0:roller(b,(i-5.5)*.2,i)
 for a,z in ([(-1.198,1.198)]if not k0 else [(-1.198,-k0*.2),(.2*k0,1.198)]):
  for k in SIDES:
   b.plate(((a+z)*.5,.499*k,.748),(z-a,.106,.177),tone,.042,.007)
   b.plate(((a+z)*.5,.548*k,.701),(z-a-.051,.028,.032),'Brass',.012,.004)
   if hand:
    for x in [a+.048,z-.048]:
     b.disc((x,.476*k,.824),.026,.129,'Bronze',UP,bev=.005)
    b.rod2((a+.035,.476*k,.881),(z-.035,.476*k,.881),.019,'Brass')
def plain(b,gap=0,c=None,long=False,hand=True):
 stand(b,c,long);rack(b,gap,c,hand)
def post(b,x,y,z1,h=.662,c=None,w=.123):
 col=c or tint(b)
 b.chamfer((x,y,(h+z1)*.5),(w,w,z1-h+.003),col,w*.222,.007)
 for z in [h+.061,z1-.063]:
  b.chamfer((x,y,z),(w*1.436,w*1.427,.128),col,w*.245,.007)
  b.chamfer((x,y,z+.044),(w*1.49,w*1.49,.025),'Gold',w*.172,.004)
def gantry(b,z=1.983,x=0,c=None,w=.148,spread=.656):
 c=c or tint(b)
 for k in SIDES:post(b,x,k*spread,z,.661,c,w)
 b.chamfer((x,0,z),(w*1.51,2*spread+w*1.566,.152),c,w*.281,.012)
 b.chamfer((x,0,z+.069),(w*1.45,2*spread+w*1.49,.053),'Brass',w*.261,.009)
def bearing(b,p,r=.077,d=.178,m='IronDark',ax=Y):
 b.dowel(p,r,d,m,ax,.007)
 b.dowel(p,.779*r,d+.019,'Brass',ax,.004)
def jewel(b,p,r=.092,m='Brass'):
 b.disc(p,r,.064,'IronDark',Y,bev=.008)
 x,y,z=p;b.disc((x,y-.025,z),r*.815,.052,m,Y,bev=.009)
 b.plate((x,y-.051,z),(r*.963,.012,.028),'Inlet',.011,.003)
def needle(b,x,y,z,r,col='EnamelRed'):
 b.rod2((x,y,z-.21*r),(x,y,z+r),r*.125,col,r*.03)
 b.disc((x,y-.009,z),.177*r,.054,'Brass',Y,bev=.006)
def dial(b,p,r,m='Brass',numbers=13):
 x,y,z=p
 b.disc(p,r,r*.3,m,Y,bev=.06*r)
 b.disc((x,y-r*.152,z),r*.868,.024,'ShellPaint',Y,bev=.01)
 for i in range(numbers):
  a=(-129+i*258/(numbers-1))*DEG
  b.rod2((x+r*.66*sin(a),y-.152*r-.0117,z+r*.66*cos(a)),(x+r*.787*sin(a),y-.152*r-.0117,z+r*.787*cos(a)),r*(.035 if i%3==0 else .016),'IronDark'if i<numbers-2 else 'EnamelRed')

