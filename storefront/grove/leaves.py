"""Individual leaves, folded petal cups and hanging edible fruit. Every blade
is a separate connected sheet. There is no hidden mass inside the crown."""
from timber import *
# Half outlines. x is distance along midvein, y is in half leaf widths.
OUTLINES={
 'oval':[(.155,.23),(.36,.88),(.62,1.),(.83,.67)],
 'round':[(.135,.24),(.25,.78),(.48,1.),(.76,.91),(.93,.5)],
 'heart':[(.11,.16),(.055,.67),(.21,1.),(.5,.96),(.79,.44)],
 'long':[(.29,.62),(.56,1.),(.83,.49)],
 'fine':[(.31,.84),(.67,.83)],
 'needle':[(.44,1.)],
 'twist':[(.24,.81),(.58,.91),(.83,.38)],
 'scale':[(.22,.9),(.44,1.),(.77,.59)],
 'feather':[(.35,1.),(.76,.64)],
 'tooth':[(.18,.5),(.35,.88),(.39,.72),(.56,1.1),(.59,.85),(.78,.82),(.8,.58)],
 'oak':[(.14,.36),(.18,.69),(.286,.722),(.379,.628),(.45,1.),(.55,.95),(.6,.62),(.73,.88),(.83,.74),(.86,.38),(.94,.34)],
 'fan':[(.32,.065),(.56,.64),(.70,1.06),(.84,.92),(.95,.54),(.995,.16)],
 'plume':[(.27,.67),(.56,1.),(.85,.55)],
 'petal':[(.28,.51),(.6,.96),(.85,.97),(.98,.60),(.99,.18)],
 'sakura':[(.32,.54),(.64,1.),(.88,.96),(.99,.57),(.97,.28)],
 'sepal':[(.4,1.),(.69,.61)],
}
WIDTH={'oval':.327,'round':.42,'heart':.385,'long':.185,'tooth':.308,'oak':.292,'star':.445,'maple':.455,'fan':.412,'fine':.159,'plume':.276,'needle':.092,'scale':.17,'twist':.106,'feather':.098}
# The ordered lobes pivot at .37 of the length, without cutting across the centre.
LOBES={
 'maple':[(.11,.115),(.17,.76),(.34,.57),(.52,1.02),(.57,.71),(.72,.77),(.625,.28),(.83,.29),(.81,.164)],
 'star':[(.16,.1),(.109,.67),(.35,.37),(.533,1.),(.52,.51),(.875,.69),(.63,.22),(.78,.15)],
}
def leaf(m,a,vec,width,c,form='oval',tier=0,hint=U,roll=0.,anchor=None,cut=1,key='Leaf',bow=.12,keel=.32):
 d=vec.unit();v=d.cross(hint)
 if v.dot(v)<1.e-8:v=d.cross(X if abs(d[0])<.85 else Y)
 # B points left. The pivot is offset from the margins, giving the blade a fold.
 B=-v.unit()
 N=d.cross(B)
 x=B*cos(roll)+N*sin(roll);n=d.cross(x);L=vec.norm()
 if form in LOBES:
  edge=LOBES[form] if cut else [LOBES[form][j] for j in ([0,1,2,3,6] if form=='maple' else [0,1,2,3,4,5,6])]
  pivot=.37
 elif cut>=2 or form in ('fan','petal','sakura','needle','feather'):
  edge=OUTLINES[form];pivot=.48 if form not in ('fan','petal','sakura') else .61
 elif cut==1:
  edge=[(.27,.65),(.53,1),(.81,.55)] if form not in ('long','twist','fine','scale') else [(.36,.93),(.69,.74)]
  pivot=.49
 else:edge=[(.48,1.)];pivot=.47
 if form in ('petal','sakura') and cut==0:edge=[(.4,.74),(.83,.94),(.989,.48)]
 if form=='fan' and cut==0:edge=[(.31,.065),(.7,1.),(.98,.45)]
 notch={'fan':.829,'sakura':.858,'petal':1.015}.get(form,1.)
 pigment=key=='Petal'
 tip=blend(c,WHITE,.155) if pigment else c*1.17
 # A blade may curl in two directions. Use a narrow, asymmetric spine.
 def dot(t,w):
  q=L*bow*(4*t*(1-t))
  return a+vec*t+x*(w*width*(1.0 if w>0 else .927))+n*(q+width*w*(.04+.18*(t-.5)))
 vs=[a];cs=[c*(.57 if not pigment else .7)]
 for t,w in edge:vs.append(dot(t,-w));cs.append(c*(.72+.24*t))
 vs.append(dot(notch,0));cs.append(tip)
 for t,w in reversed(edge):vs.append(dot(t,w));cs.append(c*(.86+.27*t))
 faces=fan(len(vs),0,len(vs))
 vs.append(dot(pivot,0)+n*width*keel)
 cs.append(blend(c,CREAM,.065 if not pigment else .025)*1.12)
 m.atom(key,vs,faces,cs,tier,anchor if anchor is not None else a,False,(form,))
 if key=='Leaf' and cut>=2 and form not in ('needle','scale','fine','twist') and tier==0:
  # Fold a shallow, light midrib straight along the two edges of the central spine.
  high=vs[-1]
  end=vs[(len(vs)-1)//2]
  hinge=width*.026
  l0=blend(a,high,.065);r0=blend(high,end,.817)
  rise=n*hinge*.387
  rib=[l0,high-x*hinge+rise,r0,high+x*hinge+rise,high+2.4*rise]
  tone=blend(c,CREAM,.304)
  m.atom('Midrib',rib,fan(4,0,4),[tone*.57,tone,tone*.8,tone,tone*1.07],2,a,False)
 return vs[-1]
WHITE=rgb(0xfff8e4);CREAM=rgb(0xffdf92);GLAZE=rgb(0xffac36);SEED=rgb(0xad5625);PALM=rgb(0x634227)
def flower(m,k,a,normal,r,c,g,tier=0,hook=None):
 """Open petals, a contrasting centre and a second whorl on selected flowers."""
 q=normal.unit();u,v=frame(q);phase=g.random()*tau
 double=k in (2,9,64)
 pointed=k in (5,94,96)
 form='sakura' if k in (1,2,4,6,7,8,64,65) else 'petal'
 count=6 if k in (5,8,10,91,92) else 5
 ratio=.54 if k not in (5,91,92,95,96) else .412
 anchor=hook if hook is not None else a
 for j in range(count):
  angle=phase+(j+g.uniform(-.045,.045))*tau/count
  side=u*cos(angle)+v*sin(angle)
  lift=.79 if pointed else .32 if k in (9,10,95,97,98) else .18
  direction=side+q*(lift+g.uniform(-.08,.11))
  cc=blend(c,WHITE,g.uniform(.0,.155))*(.924+.12*g.random())
  leaf(m,a,direction*r*g.uniform(.91,1.05),r*ratio,cc,form,tier,q,.10*g.random()+.162,anchor,0 if tier==0 else 2,'Petal',-.10,-.14)
  if double and tier==0:
   direction=(u*cos(angle+.51)+v*sin(angle+.51))*.69+q*.426
   leaf(m,a,direction*r,r*.388,blend(cc,WHITE,.32),form,1,q,.19,anchor,2,'Petal',-.072,-.12)
 # A low ochre disc attaches to the same socket. Small pollen grains only up close.
 tube= .42 if pointed else .23
 pt=a+q*(tube*r)
 m.drop('Flower eye',a-q*.03*r,pt,[(.48,.221*r)],GLAZE,n=5,tier=max(1,tier),anchor=anchor,tint=CREAM)
 if tier<2:
  for j in range(3):
   z=phase+j*tau/3
   w=u*cos(z)+v*sin(z)
   b=blend(a,pt,.65)+w*(.055*r)
   end=pt+q*r*g.uniform(.05,.115)+w*(.19*r)
   # Painted stamens grow from the disc and share its collapse point.
   leaf(m,b,end-b,r*.041,CREAM,'needle',2,q,0,anchor,0,'Stamen',.03,.161)
def hanging(m,k,start,out,r,accent,lc,bc,g,tier=0,hook=None):
 """The stem, shoulder, apex and calyx express ten different orchard silhouettes."""
 h=hook if hook is not None else start
 top=start+out*(r*.23)-U*r*.77
 axis=(U+out*g.uniform(-.136,.106)).unit()
 m.tube('Fruit stem',[start,top-axis*(.44*r)],[.079*r,.054*r],bc*.91,4,tier,h)
 leaf(m,blend(start,top-axis*(.44*r),.386),(out+Y*.43+U*.08).unit()*(1.21*r),r*.346,lc,'oval',max(1,tier),U,g.uniform(-.5,.3),h,1,'Leaf',.068,.22)
 specs={
  11:(2.47,[(.093,.58),(.295,1.),(.56,.82),(.79,.42),(.95,.285)]),
  12:(2.06,[(.11,.54),(.35,.96),(.65,.96),(.866,.64)]),
  13:(1.84,[(.024,.313),(.088,.594),(.262,.816),(.55,1.007),(.749,.978),(.925,.842),(1.017,.576),(1.037,.352),(1.012,.226)]),
  14:(1.92,[(.075,.52),(.29,.906),(.61,1.),(.871,.858),(.981,.523),(1.02,.314)]),
  15:(2.41,[(.04,.18),(.143,.423),(.376,.864),(.59,.894),(.85,.492),(.934,.205)]),
  16:(2.16,[(.111,.52),(.367,.885),(.643,.87),(.89,.54)]),
  17:(2.18,[(.101,.584),(.39,.938),(.67,.978),(.927,.56)]),
  18:(1.54,[(.086,.53),(.34,.985),(.71,.954),(.951,.531)]),
  19:(1.76,[(.139,.61),(.56,.91),(.87,.624)]),
  20:(2.02,[(.065,.459),(.355,.951),(.658,.993),(.86,.79),(.947,.46)]),
 }
 height,rings=specs[k]
 bottom=top-axis*(r*height)
 paint=blend(accent,GLAZE,g.uniform(0,.135) if k not in (14,17) else .027)
 m.drop('Fruit',bottom,top,[(u,v*r) for u,v in rings],paint,(12 if k in (11,13,14,15,18,20) else 9) if k not in (16,19) else 5,tier,h,.029,blend(paint,CREAM,.086))
 if k in (18,20):
  p=bottom+axis*(r*.06) if k==20 else top-axis*r*.13
  for j in range(5):
   v=rad(j*tau/5)
   leaf(m,p,(v*.345-axis*.4 if k==20 else v*.86+axis*.047)*r,r*.265,SEED if k==20 else lc*.7,'sepal',max(1,tier),U,.07,h,2,'Calyx',.12,.225)
 if k in (11,13,14,15,17):
  m.drop('Fruit scar',bottom-U*(.029*r),bottom+U*(.058*r),[(.428,.113*r)],SEED*.65,5,2,h)
def cone(m,a,vec,size,c):
 t=vec.unit()
 m.drop('Cone',a,a+vec,[(.2,size*.75),(.48,size),(.83,size*.64)],c*.82,6,1,a,.11,c*1.45)
 # Imbricate scales in short spirals
 e,f=frame(t)
 for j in range(9):
  q=2.39996*j;v=e*cos(q)+f*sin(q);s=.1+.59*j/8
  leaf(m,a+vec*s+v*(size*.414),v*(size*.89)+vec*.171,size*.52,c*(.93+.24*s),'round',2,t,.07,a,1,'Cone scale',.06,.266)
