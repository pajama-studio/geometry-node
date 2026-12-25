"""Timing belts, centring arms, turntable, scissor lift and brush carriage."""
from factory import *
def assemble(b,j):[belt,guide,spin,raise_table,polish][j](b)
def belt(b):
 b.steps=192
 stand(b)
 z=TOP-.006-R
 for k in SIDES:
  x=.6*k
  for side in SIDES:
   b.plate((x,side*.494,.732),(1.183,.136,.193),'Bottle',.059,.011)
   for a in SIDES:
    tx=x+a*.45
    b.disc((tx,side*.593,z),.078,.093,'IronDark',Y,bev=.012)
    b.fasten((tx,side*.628,z),.047,'Gold')
   b.plate((x,side*.566,.725),(.633,.024,.036),'PearlPaint',.013)
  # A continuous backing under individually linked shoes. No pattern jump at the return drums.
  outline=[]
  for k0 in SIDES:
   for a in graded(pi*.5,pi*1.5,b.lod(22,12,9)):
    outline.append((x+.45*k0-k0*.0919*cos(a),z-k0*.0919*sin(a)))
  b.loft([[(u,d,v)for u,v in outline]for d in [.435,-.435]],'Inlet')
  # Two axles and driving ends over a hollow centre.
  for q in SIDES:
   c=(x+.45*q,0,z)
   with b.link('Drum'+pos(k)+pos(q),c,drive,Y):
    b.disc(c,.035,1.31,'Steel',Y)
    b.plate((c[0],-.657,z),(.091,.023,.019),'Brass',.007)
  def path(t,j,x=x):
   d=(linepos(t)+1.2+.08*j)%2.4
   if d<.9:return ((x-.45+d,0,z+R),0)
   if d<1.2:
    a=(d-.9)/R
    return ((x+.45+R*sin(a),0,z+R*cos(a)),a/DEG)
   if d<2.1:return ((x+.45-(d-1.2),0,z-R),180)
   a=(d-2.1)/R
   return ((x-.45-R*sin(a),0,z-R*cos(a)),180+a/DEG)
  for j in range(30):
   with b.link('Tread'+pos(k)+str(j+1).zfill(2),Z,lambda t,j=j,path=path:path(t,j)[1],Y,move=lambda t,j=j,path=path:path(t,j)[0]):
    b.block(Z,(.066,.827,.012),'CopperTrim'if j%5==0 else 'FineWood' if j%2==0 else 'AshBoard',.0035)
    if b.detail:
     for a in SIDES:b.disc((0,.356*a,.005),.013,.005,'Gunmetal',UP,bev=.001)
def guide(b):
 plain(b,hand=False)
 for k in SIDES:
  n=pos(k)
  for j in SIDES:
   x=j*.419
   h=.962
   b.plate((x,.654*k,.821),(.152,.137,.349),'Bottle',.032)
   b.dowel((x,.651*k,h),.075,.169,'Brass',Y,.009)
  with b.link('Straightener'+n,Z,move=lambda t,k=k:(0,-.153*k*arc(t),0)):
   for j in SIDES:
    b.dowel((j*.419,.68*k,h),.033,.529,'Steel',Y,.007)
    b.dowel((j*.419,.956*k,h),.051,.067,'Inlet',Y,.011)
   b.chamfer((0,.428*k,h),(1.183,.096,.118),'EnamelRed',.04,.01)
   b.chamfer((0,.382*k,h),(1.265,.037,.108),'ShellPaint',.017,.009)
   for j in SIDES:
    b.rod2((j*.563,.414*k,h),(j*.772,.478*k,h),.04,'CopperTrim')
  for j in SIDES:
   b.plate((j*.899,.482*k,.827),(.091,.122,.207),'MintPaint',.018)
def rotary(b):
 b.disc((0,0,.71),.386,.117,'IronDark',UP,bev=.021)
 b.sleeve((0,0,.795),.318,.374,.082,'Brass',UP,.012)
 with b.link('Turntable',(0,0,.84),lambda t:360*smooth((t-.322)/.356),UP):
  b.dowel((0,0,.816),.335,.071,'Bottle',UP,.011)
  b.sleeve((0,0,.838),.333,.392,.041,'Bronze',UP,.006)
  b.dowel((0,0,.844),.342,.032,'Bottle',UP,.005)
  for x,y in circ(8):b.dowel((x*.3642,y*.3642,.853),.016,.012,'Inlet',UP,.002)
  b.chamfer((0,.301,.858),(.136,.04,.012),'HoneyGold',.018,.003)
 for k in SIDES:
  b.block((0,k*.512,.719),(.754,.084,.142),'PorcelainBlue',.011)
  b.chamfer((0,k*.51,.786),(.728,.092,.044),'Gold',.02,.006)
  for a in SIDES:b.disc((a*.249,k*.518,.815),.039,.036,'IronDark',UP,bev=.006)
def spin(b):
 plain(b,.4);rotary(b)
def raise_table(b):
 plain(b,.6,c='Cobalt')
 base=.696;low=.793;L=.835;up=.529
 def h(t):return low+up*arc(t)-base
 def angle(t):return math.asin(h(t)/L)/DEG
 def width(t):return sqrt(L*L-h(t)**2)/2
 for k in SIDES:
  y=k*.347
  b.chamfer((0,y,.678),(1.162,.167,.069),'IronDark',.03,.007)
  for q in SIDES:
   y2=y+.037*q
   with b.link('Bar'+pos(k)+pos(q),Z,lambda t,q=q:q*angle(t),Y,move=lambda t:(0,0,base+.5*h(t))):
    b.plate((0,y2,0),(L+.073,.061,.065),'ShellPaint'if q>0 else 'EnamelRed',.032,.006)
    for a in SIDES:
     b.disc((L*.5*a,y2,0),.047,.082,'Brass',Y,bev=.005)
     b.disc((L*.5*a,y2,0),.026,.088,'Steel',Y,bev=.004)
 with b.link('Hinge',Z,move=lambda t:(0,0,base+.5*h(t))):
  b.disc((0,0,0),.024,.891,'Gunmetal',Y)
  for k in SIDES:b.disc((0,k*.458,0),.043,.042,'Gold',Y,bev=.013)
 with b.link('Riser',Z,move=lambda t:(0,0,arc(t)*up)):
  b.chamfer((0,0,.835),(1.172,.933,.05),'Bottle',.065,.01)
  for k in SIDES:
   b.chamfer((0,k*.364,.811),(1.064,.153,.041),'HoneyGold',.027,.007)
   b.rod2((-.511,k*.402,.861),(.511,k*.402,.861),.017,'Brass')
   for a in SIDES:b.dowel((.489*a,.396*k,.857),.035,.05,'EnamelRed',UP,.007)
def polish(b):
 plain(b,c='Bottle',long=True,hand=False)
 for k in SIDES:
  y=k*.758
  b.chamfer((0,y,.716),(.343,.253,.141),'IronDark',.051,.009)
  for a in SIDES:b.dowel((a*.122,y,1.204),.029,.942,'Brass',UP,.005)
  b.plate((0,y,1.682),(.379,.218,.126),'EnamelRed',.048)
  b.plate((0,y,.916),(.374,.205,.073),'Bottle',.031)
 b.chamfer((0,0,1.689),(.184,1.506,.075),'EnamelRed',.048,.009)
 r=.179
 with b.link('BrushFrame',Z,move=lambda t:(0,0,-.207*arc(t))):
  h=RAM+.207+r
  for k in SIDES:b.plate((0,.756*k,h),(.337,.243,.204),'Bottle',.055,.011)
  with b.link('Brush',(0,0,h),lambda t:1080*t,Y):
   b.dowel((0,0,h),.042,1.822,'Steel',Y,.007)
   b.dowel((0,0,h),.087,.981,'Bronze',Y,.009)
   for k in SIDES:
    b.disc((0,k*.457,h),.112,.082,'EnamelRed',Y,bev=.013)
    b.disc((0,k*.91,h),.084,.052,'Brass',Y,bev=.008)
    b.plate((0,k*.938,h),(.09,.017,.036),'IronDark',.012)
   for i in range(11):
    b.disc((0,(i-5)*.073,h),r,.072,'CanvasTape'if i%3 else 'Brush',Y,bev=.014)

