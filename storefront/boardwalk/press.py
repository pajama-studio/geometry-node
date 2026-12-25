"""Boardwalk press. All design lengths in millimetres, X across, +Y towards the nose."""
from craft import *
from dataclasses import dataclass,asdict
from functools import lru_cache
import bisect
# Ink, stock, two mid-tones, hot colour, keyline.
SWATCHES=[s.split() for s in '''192F43 F9EDCD 317187 6AB7B1 EA5436 F9B544
19382F FBF0CA 58875D 9ABD7E EC6A40 F3BD46
4B2232 FCE4B5 CB4632 FB9066 F5B038 77AB9A
202E50 F6EACC 395AA2 88ADC4 F05744 FBCD62
31283C FFEECC 725685 D39388 E55639 F7B749
283937 F9DFA3 B84630 F1774C 73A895 C5D280
1C3230 FFF0D6 166B68 74B8A6 F29B43 BE5139
24233E FEEBB9 346487 45B3AC F46675 FDD251
27233A FFF2D8 48467B 9887BD FA775C F7C670
182F3B FFDDA9 D74932 EF8242 49A09B 85D2B9
263946 F9E7BE 557B99 91BFC5 ED9049 CF4E40
3C2933 FCE7BB A04F47 E9AA7E F05439 61978E
143B49 FCEBCC 24807E 8DC8A6 E4513E EEA930
2A263F FCE4D1 AC3B5C DE7390 61BBB4 F9B753
24332A F5ECCB 418468 8DAF56 EAB947 D65839
3A2D40 FFF0DA B85B66 EDA19B F8833D 88B5AF
343136 FCE7AB 805877 D58396 F7AE2E EB6144
243D4A FDEFCF 466C74 78BFB5 D95532 FFAD49
37302E F6E7CA 956045 D39656 D9372B 459888
252C55 FAE5CA 4065A1 65ABCF EE6B42 FBBF4B'''.splitlines()]
P.update(Maple='EEC384',Amber='BE703C',CutPly='F7D89B',Fibre='88442F',Rail='FCECCD',Gasket='282934',Magnesium='C0C7C5',Steel='798993',SteelBlue='556781',Stainless='DFE4E1',Bore='272928',Oxlip='F2E6C9',Grease='434A49',Zest='F1A02B',Varnish='BE8857',Quartz='A7B5B7')
@dataclass
class Blank:
 n:int;code:str;cut:str;use:str;gear:str;note:str;series:str
 L:int;W:int;span:int;shift:int;dia:int;breadth:int;track:int;tail:int;nose:int;arch:int;crown:int;feature:int;ink:int;name:str
 @property
 def ident(self):return f'{self.n:03}'
 @property
 def label(self):return self.ident+' '+self.name
 @property
 def slug(self):return self.label.replace(' ','-')
 @property
 def thru(self):return self.gear=='Through'
 @property
 def reverse(self):return self.gear in ('RKP','Through')
 @property
 def pneumatic(self):return self.n in (85,90,100)
 @property
 def powered(self):return self.n in (45,75,100)
 @property
 def thick(self):return 9.6 if self.code in ('free','mini') else 13.3 if self.reverse and self.code!='dance' else 12.3 if self.W>=231 or self.L>870 else 11.25
 @property
 def riser(self):
  if self.gear=='Surf':return 14
  if self.thru:return 0
  if self.reverse:return 3 if self.dia<68 else 6
  return 0 if self.dia<=55 else 3 if self.dia<=59 else 6 if self.dia<=63 else 10 if self.dia<=67 else 13
 @property
 def axleheight(self):return 65 if self.thru else 60 if self.reverse else 52.5 if self.code in ('free','mini') else 55
 @property
 def plate(self):return self.dia/2+self.axleheight+self.riser
 @property
 def base(self):return self.plate-(self.thick if self.thru else 0)
 def axley(self,s):return self.shift+s*self.span*.5
 def sensor(self,s):return 0 if self.thru else -5 if self.reverse else -7 if self.gear=='Surf' and s>0 else -17
 def centre(self,s):return self.axley(s)+s*self.sensor(s)
 @property
 def palette(self):return SWATCHES[self.ink]
 @property
 def identwheel(self):return 'Wheel '+self.ident
 @property
 def identtruck(self):return 'Truck '+self.ident
 @property
 def deckmat(self):return 'Print '+self.ident
 @property
 def gripmat(self):return 'Grip '+self.ident
 @property
 def stripe(self):return 'Band '+self.ident
 @property
 def core(self):return 'Core '+self.ident
 @property
 def treatment(self):
  if self.n==90:return 'Mountainboard with straps'
  if self.n==85:return 'All-terrain wheels'
  if self.n==100:return 'Trail e-board'
  if self.powered:return 'Hub e-board'
  return 'Slide rails' if self.code in ('hammer','reissue') else 'Skid plates' if self.code=='free' else 'Slotted deck' if self.thru else 'Swivel front' if self.gear=='Surf' else 'Standard'
 def colors(self):
  a,b,c,d,e,f=self.palette
  return {self.identwheel:'31363C' if self.pneumatic else [b,b,c,b,f,d,b,e,b,a][(self.n-1)%10],self.identtruck:['C2C9CA','BFC3B9','BAC5C7','495865','CCBC9E','647677','C7D0D1','BEC3C3','A7AEB4','B7BEC3'][(self.n-1)%10],self.stripe:[e,c,a,c,a,a,e,b,c,b][(self.n-1)%10],self.deckmat:b,self.gripmat:a,self.core:[c,e,c,a,e,e,f,a,e,c][(self.n-1)%10]}
 def json(self):
  return dict(**asdict(self),id=self.ident,slug=self.slug,base=self.base,thickness=self.thick,plate=self.plate,wheel=self.identwheel,truck=self.identtruck,bot=self.deckmat,top=self.gripmat,band=self.stripe,colors=self.colors(),palette=self.palette,extra=self.treatment,air=self.pneumatic,powered=self.powered)
def catalog():
 a=[]
 for row in (D/'press.txt').read_text().splitlines():
  row=row.strip()
  if not row or row[0]=='#':continue
  if row[0]=='@':
   meta=[s.strip() for s in row[1:].split('|')];continue
  cells=row.split(maxsplit=13)
  p=Blank(len(a)+1,*meta,*map(int,cells[:13]),cells[13])
  P.update(p.colors())
  a.append(p)
 assert len(a)==len(set(p.name for p in a))==len(set((p.L,p.W,p.span) for p in a))==100
 return a
BOOK=catalog()
def ease(t):t=max(0,min(1,t));return t*t*(3-2*t)
def path(p):
 # Ordered widths in tenths of a percent of plan length. Endpoints remain open chords.
 t=p.code;k=p.feature;v=p.W;f=k/v
 if t=='pop':
  return [(0,f),(3,.271+f*.27),(14,.528),(33,.747),(62,.901),(101,.97),(208,.993),(435,1),(642,1),(807,.996),(881,.983),(925,.941),(958,.826),(982,.616),(995,.356),(1000,.062)]
 if t=='spade':
  a=[(0,f),(3,f+(1-f)*.323),(16,f+(1-f)*.656),(41,.959),(81,.998),(301,1),(500,.988)]
 elif t=='egg':
  a=[(0,.098),(5,.27),(21,.479),(59,.681),(118,.834-k*.0028),(257,1-k*.0039),(448,1),(506,1),(712,1-k*.0022),(864,.88-k*.0016),(928,.76),(969,.582),(992,.31),(1000,.05)];return a
 elif t=='bowl':
  return [(0,f),(5,.59),(23,.729),(64,.808),(158,.871),(242,.869),(366,.925),(614,.982),(733,1),(850,.988),(918,.923),(956,.802),(981,.61),(996,.32),(1000,.106)]
 elif t=='hammer':
  return [(0,.55),(5,.65),(28,.777),(64,.818),(133,.803),(204,.735),(254,.766),(292,.909),(371,.962),(668,1),(772,.994),(838,.933),(872,.903),(929,.933),(964,.959),(994,.955-(.85-f)*.33),(1000,f)]
 elif t=='reissue':
  return [(0,.74),(7,.805),(41,.873),(71,.865),(146,.746-k*.0019),(213,.714-k*.002),(251,.739),(307,.905),(424,.965),(674,1),(795,.99),(873,.929),(932,.79),(980,.497),(996,.274),(1000,.107)]
 elif t=='free':
  return [(0,.48),(8,.712),(28,.88),(67,.969),(146,.998),(414,1),(786,1),(895,.981),(955,.927),(985,.896-(.7-f)*.11),(997,.794-(.716-f)*.53),(1000,f)]
 elif t=='mini':
  return [(0,f),(8,.543),(26,.702),(72,.806),(212,.889),(464,.994),(544,1),(802,.922),(906,.779),(965,.547),(990,.343),(1000,.128)]
 elif t=='commuter':
  return [(0,f),(6,.629),(22,.76),(68,.821),(198,.877),(419,.977),(597,1),(738,.973),(851,.866),(931,.677),(978,.413),(994,.226),(1000,.08)]
 elif t=='swallow':
  return [(0,.619),(6,.673),(79,.696),(126,.713),(139,.782),(188,.829),(464,.997),(524,1),(728,.932),(857,.733),(940,.466),(986,.197),(1000,.065)]
 elif t=='diamond':
  return [(0,.67),(14,.7),(123,.763),(316,.923),(543,1),(622,.99),(816,.828),(933,.535),(988,.209),(1000,.06)]
 elif t=='squash':
  return [(0,f),(4,.645+f*.121),(21,.762),(66,.803),(224,.905),(462,.994),(546,1),(788,.923),(910,.771),(964,.542),(995,.219),(1000,.063)]
 elif t=='slalom':
  return [(0,f),(9,.435),(28,.559),(188,.67),(398,.773),(641,.954),(758,1),(889,.929),(952,.698),(980,.47),(995,.255),(1000,.07)]
 elif t=='pin':
  return [(0,f),(21,.205),(114,.438),(362,.82),(538,.98),(631,1),(789,.91),(928,.605),(984,.297),(1000,.086)]
 elif t=='kick':
  return [(0,f),(9,.622),(41,.709),(126,.795),(247,.904),(477,.99),(648,1),(799,.959),(915,.718),(979,.372),(1000,.096)]
 elif t=='dance':
  a=[(0,f),(6,.57),(28,.679),(79,.672),(126,.631),(151,.692),(198,.95),(263,1),(500,.969)]
 elif t=='bullet':
  return [(0,f),(7,.58),(32,.637),(117,.599),(156,.621),(218,.896),(302,.944),(627,.994),(722,1),(779,.983),(832,.776),(881,.578),(936,.559),(971,.438),(994,.228),(1000,.065)]
 elif t in ('drop','double','thru'):
  u=(p.L-p.span)/2*1000/p.L
  z=.389 if t=='double' else .415 if t=='drop' else .449
  a=[(0,f),(6,.322),(24,z+.019),(u-24,z+.009),(u+19,z),(u+44,z+.009),(u+58,z+.045)]
  if t=='drop':a += [(u+96,.832),(u+126,.96),(u+211,1),(500,.971)]
  elif t=='double':a += [(u+85,.552),(u+105,.908),(u+117,.98),(u+165,1),(500,.994)]
  else:a += [(u+92,.747),(u+143,.976),(u+184,1),(500,.929)]
 else:raise ValueError(t)
 return a+[(1000-x,w) for x,w in a[-2::-1]]
def pchip(coords):
 x,y=zip(*coords)
 d=[(b-a)/(v-u) for a,b,u,v in zip(y,y[1:],x,x[1:])]
 slopes=[d[0]]+[0 if p*q<=0 else 2*p*q/(p+q) for p,q in zip(d,d[1:])]+[d[-1]]
 def get(u):
  if u<=x[0]:return y[0]
  if u>=x[-1]:return y[-1]
  i=bisect.bisect_right(x,u)-1;r=x[i+1]-x[i];t=(u-x[i])/r
  return lerp(y[i],y[i+1],ease(t))+r*t*(1-t)*((1-t)*slopes[i]-t*slopes[i+1])
 return get
class Form:
 def __init__(self,p):
  self.p=p;self.profile=path(p)
  # Ease the end grain into the rail. Keep the intended straight chisel faces.
  for sign in (1,-1):
   a,b=self.profile[::sign][:2];u,w=a;v,q=b
   if q>w and abs(v-u)>2.5:
    for z in (.17,.5):
     self.profile.append((lerp(u,v,z),lerp(w,q,z**.68)))
    self.profile.sort()
  self.curve=pchip(self.profile)
  self.l=p.L/2;self.w=p.W/2
 def half(self,y):return self.w*self.curve((y/self.p.L+.5)*1000)
 def surface(self,x,y):
  p=self.p
  a=abs(y-p.shift)-p.span/2
  if p.code in ('drop','double'):rock=p.arch*ease((-a-50)/107)
  else:rock=p.arch*(1-min(1,max(0,(a+p.span/2)/(p.span/2-61)))**2)**2
  rise=p.tail if y<p.shift else p.nose
  over=self.l+(p.shift if y<p.shift else -p.shift)-44
  s=rise*(max(0,a-44)/max(12,over-p.span/2))**1.58
  side=p.crown*(max(0,abs(x)-30)/(self.w-30))**1.72
  return p.base+rock+s+side
 def edge_y(self,x,y):
  p=self.p
  if p.code in ('swallow','diamond','reissue'):
   h=self.half(-self.l)
   s=max(0,1-(y+self.l)/(p.L*.19))**1.4
   u=min(1,abs(x)/h)
   if p.code=='diamond': offset=u**1.25
   elif p.code=='swallow':offset=(1-u**1.29)
   else:offset=(1-ease(u))
   return y+offset*p.feature*s
  return y
if __name__=='__main__':
 (W/'specs.json').write_text(json.dumps([p.json() for p in BOOK],indent=1))
 for p in BOOK:
  g=Form(p)
  assert all(y[0]>x[0] for x,y in zip(g.profile,g.profile[1:]))
  assert all(0<q<=1 for _,q in g.profile)
  minwidth=min(g.half(p.centre(s)+i) for s in [-1,1] for i in range(-37,38))
  if minwidth<31:print('Tight:',p.label,minwidth)
 print(len(BOOK),'complete designs')
