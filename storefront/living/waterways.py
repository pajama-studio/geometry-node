"""Painted Bellwater canal furniture. Z up, +X runs along the water."""
from enamel import *
P.update(DeepCanal='266575',Shallows='3E9C9C',RipplePaint='8FC9BC',BrightWater='AFDCD0',Cill='60483B',BlueStone='787C79',StoneFace='A9A38A',Coping='E7D4B6',FaceBrick='C08057',RailRed='AF4532',LeadBlack='233D44',Jetty='7B5442',QuayGold='E9A542',Birch='FFD697',Nautical='284857',SummerBlue='477E9A',HouseBlue='4D8B97',Hearth='D97549',Marsh='417B62',Bunting='CB4938',RiverMilk='F9EDCC',BoatCream='FFE7B8',CreamBrick='F4DDB7',DutchGreen='206458',EngineBlue='18435C',EngineRed='B84438',WornRed='DB583D',SageGreen='86A982',Wicker='B27438',PaleMine='EEDAB3',Waste='9C7047',CordRed='922D28',CopperHull='B15B33',WineRoof='8A4739',Shingle='B96043',RoofLight='D97149',Cornflower='639FBA',Pavement='D3BA9A',Flagstone='CAB293',WetStone='A08D77',Gasket='232E30',AshWhite='FFFADE',BrightWick='FDD486',LemonPaint='FEBC4F',Thistle='825669',DuskWall='718786',GreenShut='266457',OldMetal='3F5655',ShadedGrey='7C8C8B',Hazel='6F4836',Bridle='78442F',ChimneyIron='3B4549',ClayPot='C45F3B',Overcoat='243C52',Biscuit='DEA463',CaféRed='C04431',Horn='BE8847',CraneRed='C95833',GullFeather='E8E3CC',WingTip='576787',Caramel='B47939',SkyTile='406A72')
METAL.update('LeadBlack OldMetal ChimneyIron CopperHull Horn'.split())
WATER=.72;TOW=1.36;STEP=.42;HALF=1.8;LENGTH=6.;BEAM=9.;PLACE=3.19
class Canal(Enamel):
 def radial(self,r,kind=0):
  r*=max(norm(a)for a in self.ax)
  if self.detail:
   if r<.022:return 9
   if r<.04:return 12
   if r<.081:return 16
   if r<.123:return 20
   if r<.213:return 24
   if r<.331:return 31
   if r<.479:return 39
   if r<.736:return 47
   if r<1.2:return 58
   return 72
  return min(26,max(6,ceil(4.2+sqrt(r)*19)))
 def rivet(self,p,r=.023,m='Brass',axis=Y):
  if self.detail:self.disc(p,r,.831*r,m,axis,bev=.26*r)
 def link(self,layer,p,rot=None,axis=Y,**kw):
  return self.moving(layer,p,rot,axis,par=self.layer,**kw)
 def stationary(self,name):
  return self.group(name,Z,self.layer)
def arc(t):return pulse(t,.036,.396,.607,.947)
def mark(k):return 'A' if k<0 else 'B'
def bollard(b,x,y,z=0,s=.93,m='LeadBlack'):
 with b.local((x,y,z),s=s):
  b.chamfer((0,0,.023),(.293,.241,.083),m,.048,.012)
  b.lathe(Z,[(.042,.116),(.098,.116),(.139,.077),(.295,.084),(.302,.127),(.349,.13),(.359,.116)],[m,'OldMetal',m,m,'Brass',m])
  if b.detail:
   for i in SIDES:
    for j in SIDES:b.rivet((.11*i,.081*j,.064),.017,'Gold',UP)
def rope_ring(b,p,r,m='Bunting',n=4):
 b.loop(p,r,.207*r,'RiverMilk',Y)
 for j in range(n):
  a=j*360/n
  b.arc(p,X,UP,r,r,.213*r,m,a-19,a+19,n=b.lod(8,4,3))
def pennant(b,p,h=.606,shade='Bunting'):
 x,y,z=p
 b.disc((x,y,z+.48*h),.021*h,1.034*h,'Brass',UP)
 b.peb((x,y,z+h),h*.044,'Gold')
 with b.local((x,y,z+h*.708),tip=-90,s=h):
  b.fan([(.002,-.16),(.531,-.027),(.002,.156)],-.009,.018,shade)
def portlight(b,p,r=.131,glass='DeepCanal',rim='Brass'):
 x,y,z=p
 b.disc(p,r,.062,rim,Y,bev=.008)
 b.disc((x,y-.032,z),r*.78,.018,glass,Y,bev=.003)
 if b.detail:b.rod2((x-.458*r,y-.042,z+.052*r),(x-.115*r,y-.042,z+.37*r),r*.059,'Mist')
def signal(b,p,paint='EngineRed',s=1.):
 with b.local(p,s=s):
  b.lathe(Z,[(0,.118),(.051,.121),(.069,.094),(.237,.094),(.247,.111),(.28,.103),(.288,.073),(.332,.027)],['LeadBlack','Brass',paint,'Brass','LeadBlack','Brass','LeadBlack'])
  for x,y,z in around(4,.092,pi*.25):b.rod2((x,y,.06),(x,y,.259),.011,'Brass')
def street_light(b,x,y,z,h=1.936):
 with b.local((x,y,z),s=h/1.936):
  b.lathe(Z,[(-.009,.124),(.088,.139),(.104,.126),(.126,.089),(.337,.073),(.349,.047),(1.451,.034),(1.47,.081),(1.5,.081),(1.523,.105)],['DutchGreen','Brass','LeadBlack','DutchGreen','Gold','DutchGreen','Brass','LeadBlack','DutchGreen'])
  b.lathe(Z,[(1.51,.107),(1.773,.163),(1.826,.166)],'BrightWick',8)
  for x,y,z in around(4,.161,pi/4):b.rod2((x*.61,y*.61,1.512),(x,y,1.827),.016,'LeadBlack')
  b.lathe(Z,[(1.807,.188),(1.827,.189),(1.879,.097),(1.915,.029)],['LeadBlack','DutchGreen','DutchGreen'])
  b.peb((0,0,1.919),.042,'Gold')
def flatpart(b,x0,x1,y0,y1,z0,z1,m,edge=0):
 # Stone and opaque water use a top lip. Adjacent pieces touch only at the top edge.
 loops=[]
 for z,pad in [(z0,edge),(z1,0)]:
  loops.append([(x0+pad,y0,z),(x1-pad,y0,z),(x1-pad,y1,z),(x0+pad,y1,z)])
 b.loft(loops,m)
def tread(b,x0,x1,z,y,variant=0):
 a=x0+.0019;c=x1-.0019
 w=c-a;x=(a+c)/2
 k=1 if y>0 else -1
 b.block((x,y,z-.147),(w,2.658,.155),'StoneFace',.016)
 c0=round((x1-x0)/.752);d=(x1-x0)/max(1,c0)
 for i in range(max(c0,1)):
  xr=x0+(i+.5)*d
  m=['Coping','Footing','Pavement'][(i+variant)%3]
  b.block((xr,k*2.002,z-.067),(d-.008,.429,.134),m,.013)
  b.block((xr,k*4.414,z-.065),(d-.009,.17,.13),'Pavement',.009)
 # Two aligned courses. A staggered joint behind the edge stones.
 for j in range(3):
  c0=max(1,round((x1-x0)/1.24));d=(x1-x0)/c0
  for i in range(c0+j%2 if c0>1 else 1):
   a=x0+max(0,(i-(j%2)*.5)*d);c=x1 if c0==1 else min(x1,a+d) if i>0 or j!=1 else x0+d*.5
   b.block(((a+c)*.5,k*(2.57+j*.704),z-.0565),(c-a-.009,.698,.113),['Pavement','Flagstone','Pavement','Footing','Flagstone'][(variant+i*3+j*7)%5],.009)
def pier(b,variant=0,rise=False):
 b.chamfer((0,0,.081),(5.998,9,.162),'LeadBlack',.034,.015)
 b.chamfer((0,0,.151),(5.997,8.974,.054),'Cill',.034,.011)
 # Distinct colour courses keep the joints legible. Both pavements rise with the lock.
 pieces=[(-3,3,TOW)]
 if rise:pieces=[(-3,-.546,TOW),(-.546,-.182,TOW+.14),(-.182,.182,TOW+.28),(.182,.546,TOW+.42),(.546,3,TOW+.42)]
 for k in SIDES:
  y=k*3.15
  for j,(x0,x1,z)in enumerate(pieces):
   w=x1-x0;x=(x1+x0)/2
   b.block((x,y,.5*(z-.118)),(w-.0064,2.638,z-.258),'WetStone',.014)
   b.block((x,k*4.448,.246),(w-.01,.084,.08),'Jetty',.007)
   count=max(1,round(w/.961));d=w/count
   for i in range(count):
    xi=x0+d*(i+.5)
    colour=['StoneFace','Limestone','WetStone','Limestone','StoneFace','BlueStone'][(i+variant+j+k)%6]
    b.block((xi,k*1.848,(z+.099)*.5),(d-.009,.096,z-.362),colour,.016)
    if b.detail:b.block((xi,k*4.447,z-.401),(d-.009,.097,.381),['Pavement','Limestone','WetStone','Foundation'][(i+variant)%4],.009)
   tread(b,x0,x1,z,y,variant+(k+1)//2)
def slab(b,n,fake=False):
 pier(b,n)
 flatpart(b,-3,3,-1.812,1.812,.149,WATER,'Shallows',.001)
 if fake:return
 # Shoreline highlights stay away from the moving lane.
 if b.detail:
  for k in SIDES:
   for j in range(6):
    x=j-.5*5+.266*cos(j+n);y=(1.692+.073*cos(j*1.18+n))*k
    b.bend([(x+u,y+.007*sin(u*19),WATER-.002)for u in graded(-.18,.183,7)],.0061,'RipplePaint')
def elevation(b):
 b.chamfer((0,0,.21),(5.998,8.998,.4198),'BlueStone',.052,.013)
 b.chamfer((0,0,.072),(5.999,9,.027),'LeadBlack',.066,.006)
 b.chamfer((0,0,.341),(5.999,9,.044),'StoneFace',.052,.008)
def shell_path(length,width,n,full=.39,stern=.773):
 # A broad stern and a rounded bow. The tangent at each end runs across the hull.
 u=length*.5;w=width*.5
 points=[]
 for a in graded(-pi*.5,pi*.5,n):
  points.append((u*(full+(1-full)*cos(a)),w*sin(a)))
 for a in graded(pi*.5,1.5*pi,n):
  points.append((u*(-stern+(1-stern)*cos(a)),w*sin(a)))
 return points
def runabout(b,L=4.81,W=1.76,m='EngineBlue',trim='Bunting',depth=.584,belly=.814,deck='Teak',bow=.29,stern=.722,planks=True):
 # Origin at the bottom centre. Waterline is z=.223, independently of the trim.
 n=b.lod(26,11,8);r=shell_path(L,W,n,bow,stern)
 profiles=[(.0,.913,belly),(.013,.932,belly+.027),(.054,.947,belly+.046),(.199,.988,.938),(.243,.99,.96),(.36,.994,.978),(.719,.997,1.),(.754,1.004,1.018),(.822,1.004,1.018),(.846,.997,1.),(.912,1.,1.),(.931,1.009,1.032),(.986,1.009,1.032),(1,.998,1.),(1,.967,.94)]
 loops=[[(x*s,y*w,z*depth)for x,y in r]for z,s,w in profiles]
 colors=['LeadBlack','LeadBlack','CopperHull','CopperHull',m,m,'BoatCream','BoatCream',m,m,trim,trim,trim,deck]
 with b.direct():b.loft(loops,colors,[True]*13+[False])
 if planks and b.detail:
  for j in range(1,9):
   y=.464*W*(j/4.5-1)
   ratio=sqrt(1-(y/(.469*W))**2)
   a=L*.5*(-stern-(1-stern)*ratio);c=L*.5*(bow+(1-bow)*ratio)
   b.block(((a+c)*.5,y,depth),(.963*(c-a),.006,.008),'Chestnut',.001)
 return depth
def tire(b,p,r=.149,m='Gasket'):
 b.loop(p,r,.315*r,m,Y)
 x,y,z=p
 for k in SIDES:b.rod2((x+.714*r*k,y,z+.713*r),(x+k*r*.571,y+.098,z+r*1.934),.016,'Hemp')
def vent(b,x,y,z,h=.429,tone='EngineRed'):
 with b.local((x,y,z)):
  b.lathe(Z,[(-.014,.102),(.038,.107),(.052,.074),(h-.106,.074),(h-.086,.101),(h-.069,.101),(h-.043,.066),(h-.031,.123),(h+.006,.128)],['Brass','Brass','ChimneyIron',tone,tone,'ChimneyIron','Brass','LeadBlack'])
def bulk(b,L=1.6,W=.94,x=0,y=0,z=0,h=.723,tone='RiverMilk',roof='DutchGreen'):
 b.chamfer((x,y,z+.431*h),(L,W,.881*h),tone,.074,.013)
 b.chamfer((x,y,z+h*.912),(L+.143,W+.144,h*.179),roof,.093,.017)
 b.chamfer((x,y,z+.811*h),(L+.097,W+.102,h*.082),'Brass',.073,.009)
 for k in SIDES:
  with b.local((x,y,z),yaw=180 if k==1 else 0):
   for i in range(max(1,round(L/.55))):
    x0=((i+.5)/max(1,round(L/.55))-.5)*L
    portlight(b,(x0,-W*.5,.456*h),min(.17,.267*h))
 return z+h
def railing(b,x0,x1,y,z,h=.411,m='RiverMilk'):
 count=max(1,ceil((x1-x0)/.79))
 for i in range(count+1):
  x=lerp(x0,x1,i/count)
  b.disc((x,y,z+.486*h),.021,h,'Brass',UP)
 for d in [1.,.5]:b.rod2((x0-.036,y,z+h*d),(x1+.036,y,z+h*d),.025 if d==1 else .014,m)
def pennypot(b,x,y,z,s=.115):
 with b.local((x,y,z),s=s):
  b.lathe(Z,[(0,.68),(.106,.701),(1.109,.944),(1.116,1.),(1.322,1.),(1.364,.93),(1.364,.826)],['CopperHull','ClayPot','ClayPot','CopperHull','ClayPot','Mortise'])
  for j in range(7):
   with b.local((0,0,1.32),yaw=137*j):
    b.leaf(Z,(.496+.127*j,0,1.605-.15*j),.292,['Leaf','Marsh','Sprout'][j%3],Y,.137)
    if j%2==0:b.oval((.51+.127*j,0,1.49-.15*j),(.24,.226,.276),'Bunting'if j<4 else 'LemonPaint')
def porthole_wall(b,mid,w,h,r,m='RiverMilk',t=.046):
 # Full depth wall with an actual cut-out. The glass is sandwiched between the bronze and the cabin trim.
 with b.local(mid,tip=90):
  rows=[];n=b.lod(8,4,3)
  perimeter=[(w*(.5-i/n),h*.5)for i in range(n)]+[(-w*.5,h*(.5-i/n))for i in range(n)]+[(w*(i/n-.5),-h*.5)for i in range(n)]+[(w*.5,h*(i/n-.5))for i in range(n)]
  circle=circ(4*n,pi*.25)
  for z in [-t*.5,t*.5]:rows.append([(x,y,z)for x,y in perimeter])
  for z in [t*.5,-t*.5]:rows.append([(x*r,y*r,z)for x,y in circle])
  b.loft(rows,[m,m,'Jetty',m],[False,False,True,False],seal=False)
  b.sleeve((0,0,.012),r*.808,r*1.188,t+.041,'Brass',UP,bead=.008)
  b.disc((0,0,.001),r*.93,.014,'Glazing',UP,bev=.002)
  if b.detail:
   for a,c in circ(4,pi/4):b.rivet((r*a,r*c,.031+t*.5),.009,'OldMetal',UP)
def wheel(b,p,r,axis=X,m='Jetty'):
 with b.at(p,axes=side_frame(axis)):
  b.loop(Z,r,r*.093,m,UP)
  b.disc(Z,.222*r,.411*r,'Brass',UP)
  for x,y,z in around(6,r):
   b.rod2((x*.132,y*.132,0),(x*1.19,y*1.19,0),r*.061,'Brass')
   b.peb((x*1.187,y*1.187,0),r*.087,m)
def passenger_cabin(b,L,W,x,y,z,h,tone,roof):
 with b.local((x,y,z)):
  # Keep a light, readable interior behind both ranks of portholes.
  wh=.712*h
  b.chamfer((0,0,.071*h),(L,W,.161*h),'Teak',.039,.012)
  b.chamfer((0,0,h*.912),(L+.143,W+.144,h*.179),roof,.091,.017)
  b.chamfer((0,0,h*.811),(L+.097,W+.102,h*.082),'Brass',.073,.009)
  for a in [0,180]:
   with b.local(Z,yaw=a):
    n=max(2,round(L/.55));d=(L-.018)/n
    for i in range(n):porthole_wall(b,((i+.5-n/2)*d,-W*.5,.449*h),d-.002,wh,min(.143,.303*wh,.34*d),tone)
    for k in SIDES:b.block((k*(L*.5-.022),-W*.5,.44*h),(.071,.081,.752*h),'DutchGreen',.017)
  with b.local((L*.5,0,.444*h),yaw=90):
   b.block((0,0,.008),(W-.034,.064,.676*h),'Glazing',.013)
   for k in SIDES:b.block((0,0,k*h*.336),(W+.047,.072,.093),tone,.01)
   b.block((0,0,0),(.042,.083,h*.659),tone,.007)
  with b.local((-L*.5,0,h*.449),yaw=-90):porthole_wall(b,Z,W-.02,wh-.019,min(.131,.249*wh),'Marsh')
  b.block((-L*.26,0,.222*h),(.266,W*.781,.186*h),'WornRed',.047)
  b.block((-L*.31,0,.378*h),(.091,W*.784,.276*h),'RailRed',.017)
  b.block((.314*L,0,.268*h),(.147,W*.68,.274*h),'Teak2',.013)
  b.rod2((.314*L,0,.35*h),(.174*L,0,.496*h),.022,'Brass')
  wheel(b,(.174*L,0,.496*h),.188*h,unit((-.14*L,0,.146*h)))
 return z+h
def ripples(b,x,y,z,r,angle=0,n=2):
 with b.local((x,y,z),yaw=angle):
  for i in range(n):
   a=r+.086*i
   b.bend([(a*cos(t),a*.343*sin(t),-.003)for t in graded(.46+.32*i,2.65-.21*i,b.lod(19,8,7))],.008,'BrightWater'if not i else 'RipplePaint')

