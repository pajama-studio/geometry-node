"""Fold-cast membrane, tapered foot and sensory fans of the slug garden."""
from shore import *
def frill(b,p,k,length,reach,depth,amp,nr,m,edge,swing=0):
 # Curved ribbon with two faces and a rolled edge. Construct +X profiles with a convex start and end.
 n=nr*b.lod(6,4,4)
 rings=[];finish=[]
 for i in range(n+1):
  u=i/n;x=(u-.5)*length
  wave=sin(u*TAU*nr+.314*k)
  d=(.113+.887*sin(pi*u)**.58)
  width=d*reach*(1.+.129*wave)
  a=amp*wave*d
  ctr=plus(p,(x,0,swing*sin(pi*u)+.012*cos(u*5)))
  xx=[(t*width,a*t+v*depth) for t,v in [(0,.17),(.49,.84),(.913,.62),(1.,.1),(.916,-.42),(.511,-.614),(.031,-.31)]]
  q=[plus(ctr,(0,k*y,z))for y,z in xx]
  if k>0:q=q[::-1]
  rings.append(q)
  finish.append(plus(ctr,(0,k*width,a)))
 b.loft(rings,[[edge if j in (2,3) else m for j in range(7)]for i in range(n)],True)
def plume(b,p,h,k,m,tip,tufts=7):
 q=plus(p,(0,.032*k,h))
 b.rod2(p,q,.022,m,.015)
 for i in range(tufts):
  f=(i+.5)/tufts
  ctr=lerpv(p,q,f)
  r=.046-.015*f
  b.oval(ctr,(r,r*.812,.021),tip if i+1==tufts else m,n=b.lod(9,6,5),l=4)
 small(b,q,.023,tip)
def make(b,j):
 body,rim,mark,accent,span,r=[
 ('Plaster','Milk','InkBlue','Velvet',.43,.161),('NavyFin','Goldfish','Lemon','Pacific',.61,.142),
 ('Lobster','Crab','Custard','Tangerine',.73,.142),('MintFin','Belly','LimePeel','Leaf',.44,.142),
 ('Grape','Lavender','Milk','Orchid',.72,.081),('Peach','CoralTip','Ochre','OakShell',.57,.147),
 ('Pacific','Plaster','Cream','Lemon',.5,.14),('Persimmon','Tangerine','Apricot','Lemon',.51,.13),
 ('Blush','SeaLily','Orchid','Milk',.56,.114),('Cobalt','BlueFin','NavyFin','Turquoise',.653,.087)
 ][j]
 with b.local(Z,yaw=43):
  foot=.5*span
  b.oval((0,0,.043),(span*.597,r*.949,.043),rim,n=b.lod(24,14,8))
  # Arched back tapers away from the broad head.
  n=b.lod(17,11,8)
  rings=[];colors=[]
  for x,w,z0,h in [(-.537,.39,.086,.052),(-.413,1,.132,.106),(-.217,1,.148,.111),(0,.91,.126,.104),(.252,.741,.104,.078),(.462,.415,.071,.044),(.659,.086,.05,.009)]:
   rings.append([(.0+span*x,r*w*c,z0+h*s)for c,s in circ(n)])
  b.loft(rings,body,True)
  skin=trace_skin(b)
  head=(-.427*span,0,.154)
  with mover(b,'Gather',head,lambda t:8*beat(t,2),UP,move=lambda t:(-.037*cycle(t),0,.011*cycle(t,2))):
   b.oval(head,(.112,r*.937,.105),body)
   for k in SIDES:
    eye=(head[0]-.091,r*k*.537,.168)
    if j!=8:bead(b,eye,.022,'InkBlue',(-1,k,.082))
    brow=(head[0]-.023,k*r*.588,.208)
    with mover(b,'Feel'+str(k),brow,lambda t,k=k:k*(14+16*beat(t,2,.074*k)),Y):
     if j in (0,6):
      plume(b,brow,.164 if j==0 else .117,k,mark,'Butter' if j==6 else 'NavyFin',7)
     elif j==5:
      with b.local(brow,tip=-26*k,roll=13):
       b.lathe(Z,[(0,.023),(.091,.042),(.158,.036),(.172,.023),(.166,.016),(.094,.012)],[rim,body,accent,accent,mark])
     else:
      q=plus(brow,(-.086,.047*k,.124 if j!=4 else .221))
      striped(b,brow,q,.018,.012,[rim,mark,accent,mark])
      small(b,q,.019,accent)
    if j in (1,3,4,5,9):
     whisk(b,plus(head,(-.061,k*.039,-.03)),plus(head,(-.132,.091*k,.011)),plus(head,(-.198,k*.141,.067 if j!=4 else .119)),.012,rim)
   if j==8:
    p=plus(head,(-.062,0,-.012))
    for k in SIDES:
     with mover(b,'Cup'+str(k),p,lambda t,k=k:k*((39-36*cycle(t,2))if k==1 else 8-6*cycle(t,2)),Y):
      q=plus(p,(-.188,0,k*.021))
      shape(b,p,q,.137,.024,'Peony',UP,k*.021,form=[(0,.368),(.37,.763),(.774,1.),(1.,.891)])
      b.arc(q,Y,X,.116,.055,.011,'Peony',180,360,14)
      for i in range(7):
       q1=plus(q,(-.055*math.sqrt(1-(.038*(i-3)/.116)**2),.038*(i-3),0))
       b.rod2(q1,plus(q1,(-.035,(i-3)*.007,.034*k)),.01,'SeaLily',.006)
  if j in (1,2,4,5,6):
   for k in SIDES:
    base=(0,r*.553*k,.138)
    with mover(b,'Mantle'+str(k),base,lambda t,k=k:k*(33+24*beat(t,2,k*.092) if j in(2,5) else 9+14*beat(t,3,k*.092)),X):
     frill(b,base,k,span*.756,.206 if j in (2,5)else .114,.021,.057 if j==2 else .026,6 if j!=5 else 2,rim,mark,.026 if j==5 else -.013)
  if j in (0,1,2,4,6,7):
   for k in [-1,1]:
    for i in range(6):
     x=span*(-.313+i*.112);height=.244-.018*i**1.25+.011*sin(i*1.2+k*.9)
     y=k*r*(.356+.116*sin(i*1.347))
     z=skin((x,y,0),UP,(x,y,max(.136,height)))[2]
     if j in (0,1,6):tint(b,(x,y,z-.006),.021 if j==0 else .016,mark)
     elif j==7:
      with mover(b,'Feather'+str(k)+str(i),(x,y,z-.046),lambda t,k=k,i=i:13*beat(t,2,.117*i+k*.09),Y):
       fingertip(b,(x,y,z-.039),(x+.048,y*1.63,z+.061),.031,rim,accent)
     else:
      b.leaf((x*.98,y,z-.063),(x+.074,y*1.61,z+.054+.015*(i%2)),.025,accent,Y,.019)
   if j in (0,4,6):
    p=(.246*span,0,.134)
    with mover(b,'Gills',p,lambda t:14*beat(t,3),Y,size=lambda t:(.8+.23*cycle(t,2),1,.552+.526*cycle(t,2))):
     for k in range(5):
      with b.local(p,yaw=72*k,roll=27):
       if j==6:
        shape(b,Z,(0,0,.198),.041,.021,'Cream',X,.015)
        for t in range(5):
         for s in SIDES:b.rod2((0,0,.067+t*.021),(.009,.049*s,.109+t*.018),.011,'Milk',.004)
       else:
        b.bend([Z,(.0,0,.071),(.041,.015,.146)],[.015,.024,.016],mark);small(b,(.041,.015,.146),.022,accent)
  if j in (3,9):
   for s in SIDES:
    for i in range(5):
     x=span*(.153*i-.316);v=(1-i*.122)
     p=(x,s*r*.416*v,.174*v+.016)
     with mover(b,'Leaf'+str(s)+'_'+str(i),p,lambda t,i=i,s=s:(19 if j==9 else 11)*beat(t,2,.139*i+.069*s),X):
      if j==3:
       for k in range(3):
        q=(x+.081+i*.003,s*v*(.087+.068*k),p[2]+(.187-.049*k)*v)
        shape(b,p,q,.049*v,.026,accent if k==2 else mark,Y if k<2 else UP,.013)
        small(b,lerpv(p,q,.905),.014*v,'Sprout' if k==1 else 'Marsh')
      else:
       for k in range(4):
        q=plus(p,((.031+.041*k)*v,s*v*(.257-.012*k),.073+.03*sin(k)))
        striped(b,p,q,.022*v,.0045,[mark,'BlueFin',accent,mark])

