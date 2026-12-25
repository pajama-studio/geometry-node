"""Ten different patterns of pentaradial life on the sand."""
from shore import *
def rosette(b,r,h,m,dec='Bone',k=5,z=0,s=.084):
 n=k*b.lod(8,5,4)
 b.loft([[(cos(a)*r*j*(1+s*(0<u<1)*cos(k*a)),sin(a)*r*j*(1+s*(0<u<1)*cos(k*a)),z+u*h)for a in [TAU*i/n for i in range(n)]]for u,j in [(0,.539),(.263,.934),(.408,1),(.654,.92),(.857,.661),(.977,.29),(1,.094)]],m,soft=True)
 if dec:
  skin=trace_skin(b)
  for i in range(k):
   a=TAU*i/k+.279
   p=skin((r*.224*cos(a),r*.224*sin(a),z))
   small(b,p,r*.064,dec)
def ochre(b,sun=False):
 n=14 if sun else 5
 m='Salmon' if sun else 'Poppy'
 rosette(b,.168 if sun else .156,.145 if sun else .133,m,'Belly')
 for i in range(n):
  with b.local(yaw=360*i/n-18 + (i%2*2.51 if sun else 0)):
   fat=(.037 if sun else .084);r=.291+.037*cos(i*.923)if sun else .396+.038*cos(i*1.642)
   p=(.089,0,.073)
   with mover(b,'Ray'+str(i),p,lambda t,i=i:-((36 if sun else (39 if i in[1,4]else 13))*cycle(t,2 if sun else 1,i*.171)),Y):
    x=.195 if sun else .236
    shape(b,p,(x+.018,0,.063),fat,.047 if sun else .059,m,bow=.007,form=[(.0,.91),(.204,1),(.619,.857),(1.,.622)])
    skin=trace_skin(b)
    for a in range(2 if sun else 4):
     px=.109+a*.035
     small(b,skin((px,.0,.052)),.012 if sun else .014,'Belly' if a%2==0 else 'Goldfish')
     if b.detail and not sun:
      for k in SIDES:pin(b,skin((px+.009,k*.032,.06)),.007,'Belly')
    mid=(x,0,.063)
    with mover(b,'Curl'+str(i),mid,lambda t,i=i:-23*cycle(t,2,i*.171-.086),Y):
     b.oval(mid,(.026,.64*fat,.032),m)
     shape(b,mid,(r,.021,.054),fat*.687,.035,m,bow=.011,form=[(.0,1),(.33,.83),(.74,.53),(.956,.233),(1,.108)])
     skin=trace_skin(b)
     for a in range(3):
      t=.204+a*.274
      small(b,skin((x+t*(r-x),t*.021,.059)),.013-.002*a,'Butter'if a==2 else 'Goldfish')
def brittle(b,branch):
 m='Peach' if branch else 'Clam'
 rosette(b,.118,.139,'Persimmon'if branch else 'Ocean','ShellInside',s=.029)
 for i in range(5):
  with b.local(yaw=i*72-17):
   k=str(i);p=(.085,0,.067);q=(.226,0,.064);r=(.326,.028,.058)
   small(b,(.064,0,.114),.019,m)
   with mover(b,'Link'+k,p,lambda t,i=i:18*beat(t,1,i*.297),UP):
    striped(b,p,q,.035,.029,[m,'Shell',m,'Spice',m,'Belly',m,'Shell'])
    b.peb(q,.03,m)
    with mover(b,'Kink'+k,q,lambda t,i=i:35*beat(t,1,i*.297-.138),UP):
     striped(b,q,r,.03,.023,['Shell',m,'Spice',m,'Belly',m,'Shell'])
     if not branch:
      for j in range(5 if b.detail else 3):
       for side in SIDES:
        a=(.241+j*.016,.0045*(1+j)+side*.016,.064-.001*j)
        b.rod2(a,plus(a,(-.014,side*.032,.019)),.009,'CoralTip',.002,5)
     with mover(b,'Bend'+k,r,lambda t,i=i:-29*cycle(t,2,i*.195),Y):
      b.peb(r,.024,m)
      if branch:
       for side in SIDES:
        stem=(.391,.031+.054*side,.081)
        b.bend([r,(.366,.026+.027*side,.061),stem],[.024,.021,.016],m)
        for s in SIDES:
         v=(.454,.05+.061*side+s*.037,.136-s*.02)
         b.bend([stem,(.436,.035+.068*side+.016*s,.092),v],[.017,.013,.006],'CoralTip')
         small(b,v,.011,'Butter')
      else:
       with mover(b,'Whip'+k,r,lambda t,i=i:39*beat(t,1,i*.297-.295),UP):
        c=(.437,.036,.053)
        striped(b,r,c,.024,.015,[m,'Belly',m,'Spice',m,'Shell'])
        b.bend([c,(.486,.01,.047),(.498,-.035,.046),(.469,-.085,.077)],[.016,.014,.01,.003],m)
def cushion(b):
 for i in range(10):
  with b.local(yaw=i*36):
   with mover(b,'Foot'+str(i),(.159,0,.017),None,size=lambda t:(1,1,.97+.32*cycle(t,2))):
    b.oval((.159,0,.064),(.039,.034,.047),'Cream')
   b.oval((.159,0,.022),(.044,.036,.022),'Apricot')
 with mover(b,'Rise',(0,0,.073),None,move=lambda t:(0,.0,.021*cycle(t,2))):
  rosette(b,.311,.196,'Goldfish','ShellInside',s=.114,z=.049)
  skin=trace_skin(b,-6)
  for i in range(5):
   a=i*TAU/5
   for j in range(5):
    r=.074+.045*j
    p=skin((cos(a)*r,sin(a)*r,.06))
    small(b,p,.019 if j%2==0 else .015,'Milk')
    for s in SIDES:
     aa=a+s*.22
     small(b,skin((cos(aa)*r,sin(aa)*r,.072)),.013,'Lobster')
def feather(b):
 rosette(b,.121,.152,'Berry','Shell')
 for i in range(10):
  with b.local(yaw=36*i):
   p=(.065,0,.081)
   with mover(b,'Frond'+str(i),p,lambda t,i=i:-8-46*cycle(t,1,i*.068),Y):
    q=(.365,0,.213)
    a=[p,(.147,0,.081),(.244,0,.097),(.304,0,.13),q]
    b.bend(a,[.029,.023,.018,.012,.005],'Tentacle')
    for n in range(8 if b.detail else 5):
     u=.143+n*(.104 if b.detail else .157)
     x=4*u;j=int(x);r=lerpv(a[j],a[j+1],x-j)
     for s in SIDES:
      v=plus(r,(.033,.066*s*sin(pi*u),.034))
      b.rod2(r,v,.011,'Apricot' if n%2 else 'Lemon',.002,6)
def urchin(b,j):
 r=.192 if j==5 else .147
 b.oval((0,0,r*.734),(r,r,.734*r),'Velvet' if j==5 else 'Bottle',n=b.lod(26,18,11))
 for row in range(3 if j==5 else 4):
  thick=j==5 and row!=1
  tilt=[0,26,52,69][row]
  n=([12,17,9] if j==5 else [19,16,14,9])[row]
  for i in range(n):
   k=i/n
   with b.local(yaw=k*360+row*41):
    p=(.86*r*cos(tilt*DEG),0,r*(.743+.618*sin(tilt*DEG)))
    l=(.188 if thick else .1 if j==5 else .237)+.042*sin(i*9.541+row)
    m='Crab' if thick else 'Peach' if j==5 else 'InkBlue'
    base=.032 if thick else .016
    with mover(b,'Spine'+str(row)+'x'+str(i),p,lambda t,k=k:-10*beat(t,2,k),Y):
     with b.local(p,roll=-(tilt+7)):
      if thick:
       with b.local(roll=90):
        b.lathe(Z,[(0,.028),(.039,.04),(.056,.03),(l*.738,.036),(l*.81,.035),(l*.95,.032),(l,.025)],['CoralTip','Milk','Lobster','Butter','Crab','Salmon'],n=b.lod(10,7,5))
      else:
       striped(b,Z,(l,0,0),base,.002,[m,'Lavender'if j==6 else 'Milk',m,m,m,m],n=b.lod(7,5,5))
    if b.detail:small(b,(r*.958*cos(tilt*DEG),.028,r*(.743+.668*sin(tilt*DEG))),.017,'Turquoise' if j==6 else 'Butter')
 b.oval((0,0,r*1.44),(.05,.05,.03),'Apricot' if j==5 else 'MintFin')
def dollar(b):
 rosette(b,.287,.083,'ShoreSand',None,s=.038)
 skin=trace_skin(b)
 for i in range(5):
  with b.local(yaw=72*i+18):
   for k in SIDES:
    marks=[]
    for j in range(10):
     v=.021+.019*j;w=k*.037*sin(j*pi/9)
     a=(72*i+18)*DEG;loc=skin((v*cos(a)-w*sin(a),v*sin(a)+w*cos(a),.02))
     marks.append((v,w,loc[2]))
    b.bend(marks,.008 if k==1 else .007,'Bone')
    if b.detail:
     for p in marks[1:-1]:pin(b,plus(p,(0,.012*k,-.002)),.005,'Toffee')
   with mover(b,'Felt'+str(i),(.229,0,.041),lambda t,i=i:-32*cycle(t,2,i*.2),Y):
    for j in range(-4,5):
     a=j*6.4*DEG
     x=.267+.011*cos(5*a)
     p=(x*.884*cos(a),x*.884*sin(a),.034)
     q=((x+.048)*cos(a),(x+.048)*sin(a),.039)
     b.rod2(p,q,.015,'Spice' if j%3==0 else 'Clay',.006,n=6)
def cucumber(b):
 b.oval((-.186,0,.04),(.145,.074,.04),'Sargasso')
 shape(b,(-.401,0,.134),(.223,0,.133),.137,.134,'Sargasso',form=[(0,.295),(.091,.82),(.31,1),(.742,.92),(.934,.74),(1,.568)],n=b.lod(24,14,9))
 skin=trace_skin(b)
 for j in range(7):
  for k in range(5):
   x=-.314+.076*j+.016*sin(k*3.62+j)
   a=(k-2)*.61
   direction=(0,sin(a),cos(a));p=skin((x,0,.133),direction)
   small(b,p,.021,'Marsh' if (k+j)%4 else 'Apricot')
 for j in range(9):
  with b.local((.183,0,.16),roll=-36):
   with b.at(axes=side_frame(X)):
    with b.local(yaw=40*j):
     p=(.046,0,.025)
     with mover(b,'Filter'+str(j),p,lambda t,j=j:-18+53*cycle(t,2,j*.047),Y):
      stem=(.104,0,.132)
      b.bend([p,(.091,0,.07),stem],[.021,.016,.009],'Sprout')
      for k in [-1,0,1]:
       end=(.118+.02*cos(k*2),k*.047,.189-.027*abs(k))
       b.rod2(stem,end,.012,'LimePeel',.008,6)
       small(b,end,.014,'Butter')
def make(b,j):
 if j in (0,2):ochre(b,j==2)
 if j in (1,9):brittle(b,j==9)
 if j==3:cushion(b)
 if j==4:feather(b)
 if j in (5,6):urchin(b,j)
 if j==7:dollar(b)
 if j==8:cucumber(b)

