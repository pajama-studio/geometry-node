"""Harbour signals. All hems deform with the canvas."""
from sailcloth import *
def pole(b,x,y,h,body='Salt',trim='SprucePaint',r=.045):
 with b.local((x,y,0)):
  b.lathe(Z,[(0,.209),(.027,.209),(.047,.204),(.069,.19),(.074,.162),(.103,.151),(.123,.111),(.214,.093),(.237,.09),(.257,.073),(.264,r*.94)],trim)
  b.dowel(vz(.137),.118,.023,'Brass',bevel=.005)
  b.rod2(vz(.219),vz(h),r*1.13,body,r*.81,n=b.lod(26,14,9))
  for z in [.31,h-.094]:
   b.dowel(vz(z),r*1.26,.052,trim,bevel=.009)
   b.dowel(vz(z+.034),r*1.21,.022,'Brass',bevel=.004)
  b.oval(vz(h+.031),(.074,.074,.079),'Brass')
  b.disc((0,-r-.014,.74),.055,.073,trim)
  b.rod2((0,-r-.049,.618),(0,-r-.049,.86),.017,'Brass')
  for j in range(3):
   b.loop((0,-r-.049,.682+j*.014),.021,.0075,'RopeWhite',UP)
def ensign(b):
 x=-.753;h=2.75
 pole(b,x,0,h)
 a=x+.072;z=2.109;w=1.67
 b.rod2((x,-.075,.676),(x,-.06,h-.189),.009,'RopeWhite')
 for zz in (z-.451,z+.451):
  b.dowel((x,0,zz),.057,.043,'Brass',bevel=.006)
  b.rod2((x,0,zz),(a+.021,0,zz),.014,'Oiled')
  b.dowel((a+.021,0,zz),.028,.034,'Brass',Y,.004)
 def sheet(u,v):
  u=u*(1-.224*(1-abs(2*v-1))*u*u)
  return (a+w*u,.068*sin(TAU*(u*1.176+.16*v))*u,z+.986*(v-.5)*(1-.136*u)-.133*sin(pi*u*.75))
 def tone(u,v):
  if u<.055:return 'Oat'
  if .063<u<.098 or .91<u<.952:return 'Buttercup'
  if min(v,1-v)<.085:return 'Deeps'
  if min(v,1-v)<.126:return 'Salt'
  if .219<v<.312:return 'SailWhite'
  return 'Creek' if v<.305 else 'HarbourRed'
 def theta(t,u):
  return (6.17+10.2*u)*wash(t,u,3,.013)+(5.*(gust(t)-.4)if u==0 else 0)
 names=b.chain('Pennant',lambda u:sheet(u,.5),UP,theta,8)
 b.textile(sheet,tone,60 if b.detail else 30,32 if b.detail else 16,.012,names,'Oat',lambda u,v:(sheet(u,v)[0]-a)/w)
 # A stitched sunset on each side of the sail. The embroidery and panel use identical rib weights.
 for k in [-1,1]:
  def badge(u,v):
   l=.114*sqrt(max(.0004,1-(2*u-1)**2))
   return plus(sheet(.322+.136*u,.608+(v*2-1)*l),(0,k*.012,0))
  b.textile(badge,'Buttercup',32 if b.detail else 16,4,.018,names,coords=lambda u,v:.322+.136*u)
def assemble(b,j):
 [ensign,sock,carp,yard,kite][j](b)
def tube(b,names,loc,rad,ink,rows=24,count=32,gauge=.012,shape=None):
 # Open both ends and turn over the wall. The same blend goes through the two plies.
 loops=[];tags=[];values=[]
 for side in range(2):
  for j in range(rows+1):
   u=j/rows if not side else 1-j/rows
   u1=u+(.5/rows if not side else -.5/rows)
   def pt(a):
    q=shape(u,a) if shape else u
    x,y,z=loc(q);r=rad(q,a)-side*gauge
    values.append(q)
    return x,y+r*cos(a),z+r*sin(a)
   loops.append([pt(TAU*k/count)for k in range(count)])
   tags.append([ink(min(1,max(0,u1)),(k+.5)/count)for k in range(count)])

 with b.direct():b.loft(loops,tags,True,False)
 b.fabric(names,values)
def sock(b):
 x=-.876;pole(b,x,0.,2.413,r=.049)
 z=2.117;a=x+.211
 with b.sway('Swivel',(x,0,z),lambda t:8*wash(t,0,1),UP):
  b.dowel((x,0,z),.072,.187,'Deeps',bevel=.015)
  for k in [-1,1]:
   b.rod2((x,0,z+k*.059),(a,0,z+.271*k),.018,'Brass')
  b.loop((a,0,z),.265,.019,'Brass',X)
  length=1.694
  def loc(u):return(a+length*u,.008*sin(6*u)*u,z-.251*u*u-.073*sin(pi*u))
  def rad(u,q):
   return .268-.137*u+(.005*sin(9*q+.13)+.006*sin(9*q-2.52*u))*u
  def tone(u,v):return 'Salt' if int(u*5)%2 else 'BloodOrange'
  def turn(t,u):return (.6+4.*u)*wash(t,u,3,.117)+(1.8+1.3*u)*(.54-gust(t,.064*u))
  names=b.chain('Windsock',loc,lambda u:unit((0,.8,.14+u*.41)),turn,8)
  tube(b,names,loc,rad,tone,30 if b.detail else 15,42 if b.detail else 20)
  with b.stitched(names,lambda p:1.):
   b.loop(loc(1),.125,.012,'Ecru',X)

def carp(b):
 x=-.783;pole(b,x,0,2.881,'Gale','Deeps')
 b.dowel((x,0,2.987),.022,.185,'Brass',bevel=.006)
 for s in range(8):
  a=s*pi*.25
  with b.local((x,0,3.108),roll=s*45):
   b.rod2((0,0,.04),(0,0,.143),.009,'Brass')
   b.oval((0,0,.133),(.023,.022,.041),'Cider')
 b.oval((x,0,3.108),.073,'Brass')
 for name,k,z,ink,scale1 in [('Harbour',1,2.398,'Deeps',1.),('Sunrise',-1,1.423,'Koi',.739)]:
  with b.sway(name+'Clip',(x,0,z),lambda t,k=k:k*7*wash(t,.125,2,k*.076),UP):
   b.dowel((x,0,z),.064,.14,'Brass',bevel=.01)
   a=x+.289
   for s in [-1,1]:b.rod2((x+.037,0,z+.021*s),(a+.01,0,z+s*.173*scale1),.008,'RopeWhite')
   with b.local((a,0,z),s=scale1):
    mid='Creek'if k==1 else 'BloodOrange'
    def loc(u):return (1.272*u,0,-.157*u-.066*sin(u*pi))
    def rad(u,theta=0):return .173+.132*sin(pi*(u**.9))-.076*u
    def tone(u,v):
     if u<.051:return 'Ecru'
     if u<.26:return ink
     if u<.313:return 'Saffron'
     if u>.92:return 'Salt'
     # Rows of scales are face colours on the fabric.
     band=int((u-.302)*6.66+1.e-6);q=(u-.302)*6.66-band
     if q>.846:return 'Canvas'
     return mid if band%2==0 else ink
    def scallop(u,a):
     envelope=smooth((u-.312)/.103)*smooth((.935-u)/.105)
     return u+envelope*.044*(abs(sin(3*a))-.5)
    b.loop(Z,.174,.016,'Oat',X)
    def turn(t,u,k=k):
     return (3.+10.81*u)*wash(t,u,2 if k==1 else 3,k*.127)+(3.-3.*u)*(.573-gust(t,k*.14))
    names=b.chain(name,loc,lambda u:unit((0,.52,.94)),turn,8)
    tube(b,names,loc,rad,tone,40 if b.detail else 20,48 if b.detail else 24,.01,scallop)
    def measure(p,sc=scale1):return min(1.,max(0.,(p[0]-a)/(1.272*sc)))
    with b.stitched(names,measure):
     c=loc(.17);h=rad(.17)
     for side in [-1,1]:
      for r,y,color in [(.095,h-.011,'Salt'),(.066,h+.005,'Buttercup'),(.05,h+.016,'Deeps')]:
       b.oval(plus(c,(0,side*y,.009)),(r,.023,r),color)
      b.oval(plus(c,(-.012,side*(h+.035),.029)),.013,'Salt')
      def fluke(u,v):
       angle=side*(.52+.43*u-.357*v)
       return (1.228+u*(.208+.117*v),side*.055*(1-u)+.031*sin(5*u),-.157+side*(.054+.133*v-.062*(1-u)+.045*(u**2)))
      b.textile(fluke,lambda u,v:mid if u<.704 else 'Saffron' if u<.798 else ink,12 if b.detail else 6,6,.014)
      def fin(u,v):
       return (.396+u*.334+v*.044,side*(.269+u*.127),-.091-u*.196+.126*v-.02*sin(pi*u))
      b.textile(fin,lambda u,v:'Ecru'if u>.8 else 'Cider' if v>.48 else mid,10 if b.detail else 5,5,.012)
    b.loop(Z,.159,.009,'Brass',X)
def mooring(b,x,z=1.6):
 with b.local((x,0,0)):
  b.chamfer(vz(.039),(.289,.286,.078),'Oiled',.049,.011)
  b.lathe(Z,[(.05,.117),(.222,.117),(.253,.095),(.268,.075),(z-.19,.059),(z-.153,.078),(z-.072,.078),(z-.05,.059)],'Creek')
  for h,r,c in [(.152,.124,'Brass'),(z-.171,.086,'Ecru'),(z-.013,.087,'Deeps')]:
   b.dowel(vz(h),r,.092 if h>z-.08 else .043,c,bevel=.01)
  b.oval(vz(z+.045),(.059,.059,.039),'Brass')
def yard(b):
 h=1.725;w=1.622
 for x in (-w,w):mooring(b,x,h)
 def cord(x):return h-.015-.206*(1-(x/w)**2)
 b.bend([(x,0,cord(x))for x in graded(-w,w,34)],.016,'RopeWhite')
 for j in range(7):
  x=(j-3)*.439
  body=['HarbourRed','Salt','Buttercup','Cobalt','Salt','Creek','HarbourRed'][j]
  trim=['Salt','Creek','Deeps','Salt','Koi','Cider','Salt'][j]
  def v(u):return (x,.051*u,cord(x)-.558*u)
  def flap(t,u,j=j):
   return (17.9*gust(t,.033*j)+12.*wash(t,u,2,.033*j))if u==0 else 4.7*wash(t,u,3,.033*j)+3.*gust(t,.033*j)
  names=b.chain('Flag'+str(j+1),v,unit((1.,-.094,.042)),flap,5)
  def flag(u,s):
   dx=(s-.5)*(.383-.356*u)
   return (x+dx,.051*u+.025*sin(pi*u)*sin(6*s),cord(x+dx)-.556*u)
  def paint(u,v):
   if u<.071:return 'RopeWhite'
   return trim if [u>.62,.402<u<.602 or .36<v<.64,abs(v-u)<.136,.171<u<.272 or .43<u<.549][j%4] else body
  b.textile(flag,paint,18 if b.detail else 10,12 if b.detail else 6,.009,names)
  for dx in (-.164,.164):
   b.disc((x+dx,-.014,cord(x+dx)-.012),.024,.041,'Brass',Y,bev=.004)
def kite(b):
 x=-.742
 with b.local((x,0,0)):
  b.chamfer(vz(.074),(.578,.539,.148),'Creek',.068,.014)
  for side in [-1,1]:
   b.plate((0,side*.183,.246),(.153,.066,.36),'HarbourRed',.055,.009)
   b.disc((0,side*.134,.347),.172,.028,'Oiled')
   b.disc((0,side*.228,.347),.038,.064,'Brass')
  b.disc(vz(.347),.129,.248,'RopeWhite')
  b.disc(vz(.347),.026,.415,'IronGrey',bev=.002)
  b.plate((.079,-.258,.347),(.227,.024,.045),'Brass',.019,.003)
  b.disc((.166,-.309,.347),.034,.135,'Creek')
 start=(x+.119,0,.371)
 with b.sway('Tether',start,lambda t:(gust(t)-.52)*6.7,Y):
  anchor=(.426,-.186,2.712)
  b.bend([plus(lerpv(start,anchor,t),(0,.031*sin(pi*t),-.123*sin(pi*t)))for t in graded(0,1,22)],.0085,'RopeWhite')
  with b.sway('Bank',anchor,lambda t:9.4*wash(t,.18,2),Y):
   with b.local(plus(anchor,(0,.188*cos(-9*DEG),.188*sin(-9*DEG))),roll=13,tip=-9):
    blade=.597
    for s in [-1,1]:
     b.rod2((0,-.188,0),(s*.347,-.055,0),.008,'Oat')
    b.oval((0,-.188,0),.021,'HarbourRed')
    # Two spars follow the slight bow in the leading edge.
    def panel(u,v):
     h=(.413 if v>.5 else .808)*(2*v-1)
     return (blade*(2*u-1)*(1-.981*abs(2*v-1)),-.082*(2*u-1)**2*(1-abs(2*v-1)),h)
    def cloth(u,v):
     if min(u,1-u)<.054:return 'Buttercup'
     return ('BloodOrange' if v>.5 else 'Salt') if u<.5 else ('Salt' if v>.5 else 'Creek')
    b.textile(panel,cloth,24 if b.detail else 12,24 if b.detail else 12,.012,edge='Flax')
    b.bend([plus(panel(u,.5),(0,-.009,0))for u in graded(0,1,16)],.016,'Board')
    b.rod2((0,-.019,-.816),(0,-.019,.43),.017,'Board')
    for z in [-.798,.408,.0]:b.oval((0,-.012,z),.038,'Brass')
    for s in [-1,1]:
     def path(u,s=s):return ((.281+s*.185)*u+.146*sin(TAU*u)*u,.14*u*s,-.798-1.261*u)
     def ripple(t,u,s=s):return (2.7+5.*u)*wash(t,u,3,s*.107)+1.93*(.47-gust(t))
     names=b.chain('Ribbon'+('A'if s<0 else'B'),path,unit((.54,1.,0)),ripple,10)
     b.textile(lambda u,v:plus(path(u),((v-.5)*.061,.017*cos(12*u)*(v-.5),0)),lambda u,v:'Buttercup'if int(u*11)%4==3 else ('Koi' if s==1 else 'Cobalt'),32 if b.detail else 17,4,.009,names)

