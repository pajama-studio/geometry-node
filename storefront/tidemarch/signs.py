from form import *
def fan(b,pts,a,depth,m):
 with b.at((0,a,0),tilt=pi/2):b.poly(pts,-depth/2,depth,m)
def signals():
 result={}
 for n,title,h,w in [(61,'Pilot swallowtail',5.8,2.67),(62,'Quarantine check',4.6,1.87),(63,'Mail streamer',3.986,2.66)]:
  b=part(n,title,'Plant a weighted signal standard. Cloth is modelled in a fixed breeze.')
  b.cyl((0,0,.159),.257,.318,'Sea',10)
  b.cyl((0,0,h/2),.081,h,'Tarnish',8,r2=.051)
  orb(b,(0,0,h+.025),.117,'LightBrass')
  hi=h-.217;hh=1.334 if n!=63 else .788
  for j in [0,1]:b.cyl((0,0,hi-j*hh),.098,.141,'LightBrass',8)
  for j in range(3 if n==62 else 1):
   for k in range(6):
    if n==62:m='Poppy' if (k//2+j)%2 else 'Milk'
    elif n==61:m='Canvas' if k==1 else 'Tile'
    else:m='LightBrass' if k in [0,2] else 'Sea'
    def row(u):
     q=u*w;z=hi-.206*u+.083*sin(9*u)
     if n==62:r,s=j/3,(j+1)/3
     elif n==63:r,s=.425*u,1-.425*u
     else:r,s=0.,1.
     y=.189*sin(5.21*u)+.16*u
     return [(q,y+v*.022,z-t*hh) for v,t in [(1,s),(1,r),(-1,r),(-1,s)]]
    if n==61 and k>=4:
     us=k/6;ue=(k+1)/6
     for j1 in [-1,1]:
      def half(f):
       vs=row(f)
       for i,(x,y,z) in enumerate(vs):
        if (i in [0,3])==(j1>0):vs[i]=(x,y,hi-.206*f+.083*sin(9*f)-hh*(.5-j1*(f-2/3)*1.24))
       return vs
      b.loft([half(us),half(ue)],m)
    else:b.loft([row(k/6),row((k+1)/6)],m)
  result[n]=b
 b=part(64,'Market bunting','Span a 6 m crossing with seven flags and anchored masts.')
 for s in [-1,1]:
  b.cyl((s*3,0,1.748),.061,3.496,'Sea',8);orb(b,(s*3,0,3.498),.098,'Brass')
  b.cyl((s*3,0,.224),.189,.448,'Tarnish',8)
 catenary=lambda x:2.854+.513*(x/3)**2
 pts=[(x*.184,0,catenary(x*.184)) for x in range(-16,17)]
 curve(b,[(-3,0,catenary(3))]+pts+[(3,0,catenary(3))],.021,'Rope')
 for x,m in zip([-2.415,-1.63,-.808,0,.804,1.612,2.371],['Poppy','Milk','LightBrass','Sea','Milk','Poppy','Marigold']):
  fan(b,[(x-.31,catenary(x-.31)),(x+.08,catenary(x)-.702),(x+.31,catenary(x+.31))],0,.041,m)
 result[64]=b
 b=part(65,'Wind sock','Mark the exposed end of a jetty.')
 b.cyl((0,0,.118),.277,.236,'Iron')
 b.cyl((0,0,2.216),.067,4.432,'Sea',8)
 for z in [-1,1]:b.bar((0,0,4.224),(.468,0,4.224+z*.429),.034,'Iron')
 with b.at((.432,0,4.224),axes=(B,C,A)):
  pr=[(i*.404,.438-.037*i) for i in range(7)]
  pr=pr+[(z,r-.035) for z,r in pr[::-1]]
  b.loft([[(x,y-.064*z*z,z) for x,y,_ in ring(r,0,10)] for z,r in pr],['Tile','Milk']*3+['Rust']+['Milk','Tile']*3+['Brass'],seal=False)
 result[65]=b
 b=part(66,'Channel semaphore','Point ships to the working dock with a raised arm and coloured lenses.')
 b.cyl((0,0,.176),.393,.352,'Iron')
 b.box((0,0,2.415),(.244,.241,4.83),'Milk')
 for z in [1,2,3,4]:b.box((0,0,z),(.253,.252,.421),'Tile')
 for s in [-1,1]:
  a=(0,-.193,3.692+s*.69);p=(s*1.536,-.193,a[2]+s*.611)
  b.timber(a,p,.32,.147,'Poppy' if s>0 else 'Sea')
  b.timber(linear(a,p,.613),linear(a,p,.737),.324,.153,'Sail')
  face(b,a,.286,.274,'Iron',12);face(b,plus(a,(0,-.151,0)),.188,.081,'Lamp' if s>0 else 'Foam',12)
 result[66]=b
 b=part(67,'Lightning rod','Top a cupola with a brass finial.')
 b.turned([(0,.186),(.152,.186),(.213,.099),(.463,.07),(1.64,.038),(1.88,.011)],['Iron','Brass','Dark','Brass','LightBrass'],10)
 orb(b,(0,0,.618),.138,'Copper');orb(b,(0,0,.935),.077,'LightBrass')
 result[67]=b
 b=part(68,'Radio yard','Add a braced signal mast with a collapsible yardarm.')
 for k,x,y in circle(.734,3):
  b.bar((x,y,.099),(0,0,4.3),.086,'Sea')
  b.cyl((x,y,.091),.172,.182,'Brass',8)
 for h in [1.526,3.103]:
  b.tube((0,0,h),.734*(1-h/4.3)-.088,.734*(1-h/4.3)+.053,.157,'Tarnish',10)
 b.cyl((0,0,5.041),.088,2.578,'Chestnut',8,r2=.05)
 for w,h in [(2.045,4.386),(1.407,5.405)]:
  b.bar((-w,0,h),(w,0,h),.086,'Oak')
  for s in [-1,1]:b.bar((w*s,0,h),(0,0,h+.864),.024,'Rope',5)
 orb(b,(0,0,6.328),.159,'Tile')
 result[68]=b
 b=part(69,'Masthead lamp','Stand alone or stack on a level post.')
 b.turned([(0,.286),(.108,.302),(.181,.223),(.585,.201),(.616,.276),(.682,.287),(.803,.089)],['Copper','Brass','Lamp','Iron','Brass','Bottle'],10)
 for a,x,y in circle(.22,5):b.cyl((x,y,.379),.019,.502,'Sea',6)
 wheel(b,(0,0,.851),.111,.031,.077,'Brass',10)
 result[69]=b
 b=part(70,'Pier directions','Mark a fork in a path or an approach to the shipyard.')
 b.cyl((0,0,1.327),.082,2.654,'Chestnut',8)
 b.cyl((0,0,.193),.197,.386,'Sea',8)
 orb(b,(0,0,2.716),.127,'Brass')
 for s in [-1,1]:
  with b.at((.273*s,-.098,2.147+.246*s),rot=pi if s<0 else 0):
   fan(b,[(-.606,-.19),(.613,-.19),(.848,0),(.613,.19),(-.606,.19)],0,.097,'Poppy' if s<0 else 'Sea')
   b.box((0,-.007,0),(.897,.121,.068),'Milk')
   for k in [-1,1]:b.timber((.373,0,.122*k),(.601,0,0),.056,.126,'Milk')
 result[70]=b
 return result
