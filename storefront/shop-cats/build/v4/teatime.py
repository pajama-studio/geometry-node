from shopmodel import *
@item('Tea-mug','Glazed mug',.29)
def mug(g):
    g.lathe('Sea-glass glaze',pool,(0,0,0),[(.36,2.78),(.31,2.89),(.06,2.92,cream),(0,2.98,cream),(0,3.38,cream),(.04,3.46,cream),(.34,3.51,cream),(.39,3.64,pine),(.5,3.89,pool),(.7,4.09),(.95,4.19),(1.25,4.2),(1.38,4.2),(1.40,4.2,'dbad60'),(1.53,4.2,'dbad60'),(1.55,4.2),(9.8,4.2),(9.82,4.2,cream),(10.27,4.2,cream),(10.29,4.2,pine),(10.89,4.2,pine),(10.99,4.2,'f3bd68'),(11.26,4.2,'f3bd68'),(11.38,4.13,cream),(11.4,4.024,cream),(11.38,3.96,cream),(11.27,3.887,milk),(1.53,3.887,milk),(1.23,3.74,milk),(1.08,3.45,milk),(1.05,3.04,milk)],seg=96)
    g.cord('Handle',pool,[(4.09+3.1*sin(t*pi/28),0,5.96+3.35*cos(t*pi/28)+.34*sin(t*pi/28))for t in range(29)],[.57+.16*(1-sin(t*pi/28))**4 for t in range(29)],(0,1,0),18)
    start=len(g.v)
    g.pod('Sun',gold,(0,0,5.83),(1.35,.051,1.35),seg=40,bands=8)
    for j in range(11):
      a=tau*j/11+.08;u=2.022
      g.pod('Ray',cream,(cos(a)*u,0,5.83+sin(a)*u),(.459,.048,.138),aim(y=-degrees(a)),seg=10,bands=6)
    for i in range(start,len(g.v)):
     x,y,z=g.v[i];a=x/4.225+.307;g.v[i]=((4.22-y)*sin(a),-(4.22-y)*cos(a),z)
@item('Serving-board','Maple bread board')
def platter(g):
    g.cube('Board',elm,(0,0,1.05),(30,21,2.10),.435,corner=3.27,q=6)
    g.cube('Handle',elm,(0,12.37,1.05),(7.2,8.65,1.74),.56,corner=3.41,q=6)
    g.loop('Brass eye',brass,(0,15.65,1.915),.64,.12)
    g.cord('Waxed cord',bark,[(.24,15.8,1.97),(.33,16.73,1.72),(.77,17.46,.41),(.94,18.56,.17),(.53,19.12,.17),(0,19.31,.17),(-.55,19.16,.17),(-1,18.62,.17),(-.87,17.44,.47),(-.43,16.84,1.72),(-.21,15.87,1.97)],.159,(0,0,1))
    for j in [-1,1]:g.cube('Through stripe',bark,(j*10,0,1.05),(.36,20.96,2.098),.12)
@item('Country-loaf','Scored sourdough')
def loaf(g):
    profile=[(0,(8.36,5.46),bark),(.18,(8.98,6.04),oak),(.65,(9.6,6.53),'b75722'),(1.78,(9.84,6.88),'bf622c'),(3.83,(9.55,6.69),'cf7429'),(5.67,(8.46,5.96),'dc893c'),(6.64,(6.98,4.91),'db8236'),(7.38,(4.96,3.62),'d87a30'),(7.79,(2.83,2.08),'da8537'),(7.89,(1.04,.773),'dc893c')]
    g.lathe('Baked base',oak,(0,0,0),profile,seg=50)
    def top(x,y):
     h=np.hypot(x,y*1.404)
     return np.interp(h,[v[1][0]for v in profile[3:][::-1]],[v[0]for v in profile[3:][::-1]])
    for j in range(3):
     pts=[];r=[]
     for i in range(17):
      u=(i/16-.5)*2;x=(j-1)*4.03+1.1*u;y=u*(5.58 if j==1 else 4.74)
      pts.append((x,y,top(x,y)-.196));r.append((.17+.766*(1-u*u)**.8,.11+.44*(1-u*u)))
     g.cord('Split crust',ecru,pts,r,seg=14)
     g.cord('Scored edge','e9aa5d',[(x-.605,y,z-.05)for x,y,z in pts],[(.098+.31*sin(i*pi/16),.09+.347*sin(i*pi/16))for i in range(17)],seg=12)
    for j in range(28):
     x=7.63*sin(2.173*j);y=4.21*cos(j*5.69)
     if np.hypot(x,y*1.404)>8.7 or min(abs(x-k*4.03-y*.2) for k in (-1,0,1))<1.05:continue
     g.pod('Oat',cream,(x,y,top(x,y)-.039),(.16,.37,.148),aim(x=-5*y,y=4*x,z=17*j),seg=10,bands=6)
@item('Counter-bell','Push bell',.328)
def bell(g):
    g.lathe('Cast base',night,(0,0,0),[(0,5.31),(.14,5.5),(.67,5.5),(.84,5.37),(1.02,4.93),(1.29,4.87),(1.44,4.59),(1.44,3.31)])
    g.lathe('Dome',brass,(0,0,0),[(1.37,3.76),(1.71,3.76),(1.75,4.57),(1.98,4.68),(2.18,4.68),(2.36,4.42),(3.15,4.36),(4.14,4.05),(5.12,3.47),(5.89,2.52),(6.45,1.37),(6.58,.807),(6.55,.585)])
    g.lathe('Button',bark,(0,0,0),[(6.33,.44),(7.35,.44),(7.43,.95),(7.61,1.04),(7.92,1.02),(8.06,.87),(8.08,.64)])
    g.loop('Brass trim',brass,(0,0,.47),5.49,.096)
@item('Flour-tin','Baker’s flour tin',.389)
def tin(g):
    g.lathe('Enamel',cream,(0,0,0),[(0,5.5),(.14,5.82),(.44,5.91),(.65,5.93),(15.82,5.93),(16.14,5.76),(16.2,5.44)])
    g.lathe('Lid',clay,(0,0,0),[(15.87,6.02),(15.94,6.26),(16.49,6.26),(16.61,6.01),(17.55,5.3),(18.03,3.66),(18.12,2.15),(18.15,.88)])
    g.lathe('Knob',pine,(0,0,0),[(18,.69),(18.88,.64),(19.01,1.54),(19.29,1.65),(19.69,1.54),(19.94,1.26),(19.98,.67)])
    g.loop('Base roll',clay,(0,0,.65),5.95,.18)
    g.loop('Pinstripe',clay,(0,0,1.22),5.917,.054)
    g.loop('Neck stripe',clay,(0,0,14.91),5.917,.064)
    g.pod('Label',clay,(0,-5.844,8.31),(3.76,.495,4.13),power=.863)
    g.cord('Stalk',cream,[(0,-6.312,5.73),(0,-6.336,8.36),(0,-6.283,10.56)],.078,axis=(1,0,0))
    for j in range(4):
     for k in [-1,1]:
      g.pod('Wheat ear',cream,(k*.613,-6.332+abs(j-1.5)**2*.021,6.88+j*.99),(.237,.103,.666),aim(0,k*51),seg=14,bands=8)
    g.pod('Wheat tip',cream,(0,-6.218,10.74),(.249,.094,.534),seg=14,bands=8)
@item('Croissant','Butter croissant')
def pastry(g):
    def point(u):
      a=u*1.33
      return V3((5.88*sin(a),4.42*cos(a)-2.3,.94+1.35*max(0,1-u*u)**.65))
    ps=[point(j/20-1)for j in range(41)]
    radii=[.582+1.617*(sin(pi*j/40))**.72 for j in range(41)]
    g.cord('Dough','e59639',ps,radii,axis=(0,1,0),seg=24)
    for j in range(-3,4):
     u=j*.2667;r=.93+1.36*(1-abs(u)**1.75)
     g.pod('Laminated fold',['d88426','e9942f','db7f21'][abs(j)%3],point(u),(1.15-abs(j)*.077,r,r*.972),aim(z=-degrees(u*1.29)),power=.741,seg=20,bands=12)
    g.pod('Last fold','edac4c',(0,1.46,4.09),(.66,1.48,.427),aim(x=25),power=.767)
    dz=g.bounds()[0][2];g.v=[(x,y,z-dz)for x,y,z in g.v]
