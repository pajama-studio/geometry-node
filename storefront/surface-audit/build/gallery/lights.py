from detail import *
from variants import accents
from dataclasses import dataclass
@dataclass
class Design:
 id:int; ref:str; name:str; style:str; h:float; base:float; upper:float; mark:str; trim:str; roof:str; cap:str; wing:str; detail:str
 @property
 def code(self):return str(self.id).zfill(3)
 @property
 def file(self):return self.code+'-'+self.name.replace(' ','-')
 @property
 def family(self):return families[self.style]
 @property
 def key(self):return self.id%10
families={
'coast':'Round towers','flare':'Wave bases','course':'Coursed stone','needle':'Coastal spires','gothic':'Buttressed towers','oct':'Faceted towers','hex':'Faceted towers','quay':'Square towers','steps':'Stepped towers','guard':'Watch posts','pier':'Pier heads','column':'Columns','shaft':'Columns','frame':'Open ironwork','lattice':'Open ironwork','reef':'Reef stations','block':'Caisson houses','can':'Caisson towers','screw':'Pile houses','drum':'Pile houses','cabin':'Roof lights','manor':'Roof lights','squarehouse':'Keeper stations','gabled':'Keeper stations','signal':'Range lights','lookout':'Range lights','stage':'Open ironwork','battery':'Terrace stations','bridge':'Pile houses','turret':'Buttressed towers','pyramid':'Faceted towers','crown':'Stepped towers','iron':'Iron cladding','bell':'Wave bases'}
def catalog():
 a=[]
 for row in (D/'patterns.txt').read_text().splitlines():
  if not row or row.startswith('#'):continue
  key,title,features,note=row.split('|')
  style,h,r,t,mark,trim,roof,cap,wing=features.split()
  a.append(Design(len(a)+1,key,title,style,float(h),float(r),float(t),mark,trim,roof,cap,wing,note))
 return a
def lantern(b,d,z,dr,k=1):
 # dimensioned family of lanterns. Separate balcony, glazing, lens and metal roof.
 s=d.key; dark=d.trim
 edge='Brass' if s in (2,7) else dark
 a=min(dr-.40,max(.703,min(1.415,dr*(.49+.035*(s%4)))))*k
 n=8 if s in (2,4,5,7) else 10 if s in (1,6,9) else 12
 if d.cap in ('gable','cap4'):n=4
 if n==4:a=min(a,dr*.556)
 rn=b.info.get('rim_count',16)
 ht=max(1.43,min(2.36,a*1.92))
 sill=.41+.092*(s%4); top=z+ht+sill
 railn=rn if rn<=16 else (16 if rn==32 else 10 if rn==20 else 12)
 with b.at(layer='Gallery'):
  if rn==4:
   railn=4
   for j in range(4):
    r=dr-.134
    with b.at(xy(r,j*pi/2,z),j*pi/2):
     # Half-open run. The next side owns the corner at +r.
     for x in range(4):b.box(((x/2-1)*r,0,.472),(.063,.063,.97),dark)
     for hh in (.45,.91):b.box((0,0,hh),(2*r,.058,.061),dark)
  else:rail(b,z,dr-.116 if rn<=16 else (dr-.067)*cos(pi/railn),railn,.86+s%3*.052,dark,edge,2 if d.id%5==4 else 1)
  b.turned([(z,a+.111),(z+.11,a+.121),(z+.148,a+.03),(z+sill-.077,a+.03),(z+sill,a+.11)],dark,n)
  b.cyl((0,0,z+sill+.016),a+.087,.066,edge,n)
 z0=z+sill+.031
 with b.at(layer='Lantern'):
  b.tube((0,0,(z0+top)*.5),a-.02,a,top-z0,'Clear',n)
  for x,y,_ in ring(a,0,n):
   b.cyl((x,y,(z0+top)*.5),.0535,top-z0+.055,dark,6)
  b.tube((0,0,top-.11),a-.045,a+.041,.069,dark,n)
  if s%3!=0:b.tube((0,0,z0+ht*.384),a-.027,a+.026,.042,dark,n)
  if d.id%4==0:
   bot=ring(a,0,n);upper=ring(a,0,n)
   for j,(x,y,_) in enumerate(bot):
    u,v,_=upper[(j+1)%n]
    b.bar((x,y,z0+.06),(u,v,top-.1),.021,edge,5)
 with b.at(layer='Optic'):
  t=(z0+top)/2; q=a*.395
  b.cyl((0,0,z0+.10),q*.76,.245,'Brass',12)
  b.cyl((0,0,z0+.22),q*1.13,.066,'Iron',16)
  b.cyl((0,0,t),q*.77,ht-.41,'Flame',16)
  for j in range(-3,4):
   b.cyl((0,0,t+j*ht*.092),q*(1.07-.024*j*j),ht*.062,'Lamp' if j%2 else 'Prism',16,b=.018)
  for j in range(4):
   x,y,_=xy(q*.968,j*pi/2)
   b.bar((x,y,t-.304*ht),(x,y,t+.304*ht),.024,'Brass',6)
  b.cyl((0,0,t+ht*.338),q*.77,.075,'Brass',12)
 with b.at(layer='Cap'):
  e=a+.179
  b.turned([(top-.046,a+.058),(top+.08,e),(top+.16,e),(top+.205,a+.056)],dark,n)
  zc=top+.183
  kind=d.cap
  if kind in ('cap4','gable','peak','tent'):
   arch=[(0,1),(.106,1.008),(.65 if kind=='tent' else 1.08,.124)]
  elif kind=='flat':arch=[(0,1),(.147,1.015),(.32,.31)]
  elif kind=='bell':arch=[(0,1),(.108,1.025),(.23,.75),(.44,.59),(.89,.41),(1.126,.14)]
  elif kind=='bonnet':arch=[(0,1),(.13,1.025),(.415,.871),(.66,.666),(.84,.16)]
  elif kind=='cowl':arch=[(0,1),(.11,1.001),(.44,.63),(.50,.68),(.81,.16)]
  else:arch=[(0,1),(.090,1.02),(.294,.961),(.567,.821),(.738,.643),(.842,.419),(.9,.179)]
  pf=[(zc+h*min(e,1.5),e*r) for h,r in arch]
  b.turned(pf,d.roof,n)
  if s%4!=3:
   for i in range(0,n,1 if n<9 else 2):
    path=[ring(r,z,n)[i] for z,r in pf]
    for u,v in zip(path[1:],path[2:]):b.bar(u,v,.019,d.roof,5)
  f=pf[-1][0]
  b.cyl((0,0,f+.112),.132,.27,dark,10)
  b.cyl((0,0,f+.26),.20,.116,d.roof,10,.087)
  if d.id%3==2:flagstaff(b,0,0,f+.276,.984,'Poppy' if d.roof!='Poppy' else 'Saffron')
  else:
   b.globe((0,0,f+.385),.104,'Honey',8)
   b.cyl((0,0,f+.632),.029,.491,dark,6,.009)
  if s in (0,3,5):
   x,y,_=xy(dr-.12,-pi/2)
   b.cyl((x,y,z+1.572),.036,3.168,dark,7,.025)
   b.globe((x,y,z+3.191),.071,'Brass',7)
 b.info.update(lamp_center=[0,0,round((z0+top)*.5,5)],gallery_height=round(z,5),gallery_radius=round(dr,4))
def deck(b,d,z,stem,r,n,iron=False):
 b.info['rim_count']=n
 deckmat=d.trim if iron or d.id%4!=3 else 'Ivory'
 with b.at(layer='Gallery'):
  b.turned([(z-.343,stem-.01),(z-.281,stem+.071),(z-.205,r-.117),(z-.145,r),(z-.036,r),(z,r-.037)],[d.trim,deckmat,deckmat,deckmat,d.trim],n)
  if r-stem>.266:
   count=n if n<=12 else 12
   for i in range(count):
    with b.at(rot=TAU*i/count):
     if n==4 and d.style in ('stage','pier') and not i:continue
     a=stem-.039;f=r-.078; w=.11 if iron else .205
     if not iron:
      # Endgrain under the eaves
      with b.at((-w/2,0,0),axes=((0,1,0),(0,0,1),(1,0,0))):
       b.poly([(-a,z-.823),(-a,z-.198),(-f,z-.186),(-f,z-.328)],0,w,deckmat)
     else:b.bar((0,-a,z-.875),(0,-f,z-.165),.055,d.trim,6)
def body(b,d,z,h,r,u,n):
 # stripes are surface cells, with no decal seam or duplicate overlay
 key=d.mark.split(':');cols=key[0].split('+');pattern=key[-1] if len(key)>1 else ''
 if pattern in ('curl','reverse','double','diamonds'):
  diamond=pattern=='diamonds'
  n=32;nt=32 if diamond else 40
  vs=[];fs=[];ms=[]
  for i in range(nt+1):
   t=i/nt;vs.extend(ring(lerp(r,u,t),z+t*h,n))
  for i in range(nt):
   for j in range(n):
    a=i*n+j;c=i*n+(j+1)%n;f=(a,c,c+n,a+n)
    x=(j+.5)/(n/2);y=(i+.5)/(nt/2)
    if diamond:
     # diagonal grid intersects along one of two exact diagonals
     p=abs((x+y)-round(x+y))<.02
     faces=((0,1,3),(1,2,3)) if p else ((0,1,2),(0,2,3))
     for g in faces:
      xx=x+sum((-1,1,1,-1)[q] for q in g)/(3*n)
      yy=y+sum((-1,-1,1,1)[q] for q in g)/(3*nt)
      fs.append(tuple(f[q] for q in g));ms.append(cols[(floor(xx+yy)+floor(xx-yy))%2])
    else:pass
  if not diamond:
   # rotate each ring, leaving the bands part of the continuous tower
   vs=[];rep=4 if pattern=='double' else 2
   for i in range(nt+1):
    t=i/nt;vs.extend(ring(lerp(r,u,t),z+t*h,n,(1 if pattern=='reverse' else -1)*TAU*t*(1.00 if pattern=='double' else 1.18)))
   for i in range(nt):
    for j in range(n):
     a=i*n+j;c=i*n+(j+1)%n
     fs.extend([(a,c,c+n),(a,c+n,a+n)]);ms.extend([cols[(j*rep//n)%2]]*2)
  fs.extend([tuple(reversed(range(n))),tuple(range(n*nt,n*(nt+1)))]);ms.extend([cols[0]]*2)
  b.raw(vs,fs,ms)
 elif pattern=='flutes':
  b.turned([(z,r),(z+h,u)],[[cols[int(i*n//n)%len(cols)] for i in range(n)]],n)
 else:
  j=int(pattern) if pattern.isdigit() else len(cols)
  ends=[i/j for i in range(j+1)]
  if pattern=='high':ends=[0,.646,1]
  if pattern=='low':ends=[0,.248,1]
  if pattern=='sash':ends=[0,.528,.75,1]
  b.turned([(z+t*h,lerp(r,u,t)) for t in ends],[cols[k%len(cols)] for k in range(len(ends)-1)],n)
def sashes(b,d,z,h,r,u,n,offset=0,plain=False):
 slope=(r-u)/h
 s=d.key;trim='Milk' if d.mark.split('+')[0] not in ('Milk','Chalk') else ('Almond' if s%3==0 else 'Pearl')
 where=0
 rows=max(1,round((h-1.04)/(3.25 if n<9 else 4.06)))
 w=min(.749,(u+.155)*.43)
 with b.at(layer='Fittings'):
  for j in range(rows):
   zz=1.36+(h-2.21)*j/rows
   if rows==1:zz=min(h-.697,1.712)
   for i in range(4 if n!=6 else 3):
    if i==0 and j==0 and not plain:continue
    if i==3 and d.wing in ('hall','long','link','yard') and zz<4.85:continue
    if d.ref=='EN69' and abs(d.h-1.969-(z+zz))<1.37:continue
    if d.ref=='EN107' and abs(d.h*.526-(z+zz))<1.65:continue
    if d.ref=='FR32' and min(abs(d.h*f-(z+zz)) for f in (.225,.464,.778))<1.44:continue
    if h>14 and j%2!=i%2 and i and s%3!=0:continue
    if i==0 and zz<(4.22 if d.wing in ('gate','hut') else 2.95) and not plain:continue
    a=TAU*i/(4 if n!=6 else 3)+offset;dz=z+zz
    if n in (6,8,4):a=round(a*n/TAU)*TAU/n
    with b.at(xy(lerp(r,u,zz/h),a,dz),a,-atan(slope)):
     if d.style in ('guard','pier','column','can') and (j+s)%3==0:
      with b.at((0,-.052,0),tilt=pi/2):
       b.cyl((0,0,0),w*.498,.141,trim,14)
       b.cyl((0,0,.077),w*.382,.045,'Window',14)
       b.cyl((0,0,.101),w*.371,.019,'Glass',14)
      continue
     lite(b,0,0,w,min(1.24,w*1.56),trim,bar=1+(s+j)%2,dress=1 if s%2==0 else 0,warm=(i+j+s)%5==0)
    where+=1
 b.info['sashes']=where
def wing(b,d,r):
 code=d.wing
 if code not in ('hall','long','link','yard'):return
 length=2.606 if code=='link' else 1.817
 w=6.30 if code in ('hall','long') else 5.18
 e=5.53 if code!='long' else 7.16
 x0=-(r+length+w/2-.024)
 with b.at((x0,0,0),layer='Keeper'):
  paint='Poppy' if d.roof in ('Iron','Coal','Slate') else d.roof
  lodge(b,w,e,5.84 if code=='long' else 3.291,'Milk' if d.id%5!=0 else 'Almond',paint,'Bottle' if d.key%3!=0 else 'Navy',d.key,2 if code=='long' else 1)
  # short passage to the light. Its low roof lies below the main eave.
  with b.at((w*.5+length*.5,0,0),pi/2):
   b.box((0,0,1.136),(1.838,length+.65,2.272),'Pearl')
   roof(b,0,0,2.234,1.944,length+.468,.449,paint,'Milk',2)
   with b.at((-.92,0,1.216),-pi/2):
    lite(b,0,0,.641,.748,'Milk',bar=2)
def masonry(b,d):
 h=d.h;r=d.base;u=d.upper;s=d.key;st=d.style
 n={'quay':4,'steps':4,'gothic':4,'pier':4,'pyramid':4,'crown':4,'signal':4,'lookout':4,'turret':4,'hex':6,'oct':8,'iron':16,'course':24,'column':20}.get(st,32)
 primary=d.mark.split('+')[0].split(':')[0]
 plinth= .48 if d.wing!='apron' else 2.279
 if st=='pier':plinth=h*.215
 if st=='flare':plinth=min(3.420,h*.24)
 zt=h-.328
 if st in ('coast','course','needle','flare','bell','oct','iron') and h>11.3:zt=h-1.214
 if st in ('steps','gothic','crown'):zt=h-2.38
 pl='Pebble' if d.id%3!=0 else 'Ash'
 q=8 if d.wing=='apron' else n
 with b.at(layer='Foundation'):
  if st=='pier':
   b.box((0,0,.133),(r*2+.696,r*2+.695,.266),'Pebble',.081,True)
   for i in range(4):
    with b.at(rot=i*pi/2):
     b.timber((r-.084,-r+.078,.2),(r-.227,-r+.221,plinth-.05),.201,.203,d.trim)
     b.bar((-r+.084,-r+.078,.223),(r-.227,-r+.221,plinth-.139),.052,d.trim)
     b.bar((r-.084,-r+.078,.223),(-r+.227,-r+.221,plinth-.139),.052,d.trim)
   b.box((0,0,plinth-.093),(r*2+.21,r*2+.21,.211),d.trim)
   b.cyl((0,0,plinth*.5),.568,plinth,'Iron',12)
  elif d.wing=='apron':
   b.turned([(0,r+.724),(.246,r+.724),(.357,r+.556),(plinth-.325,r+.481),(plinth-.217,r+.635),(plinth-.077,r+.635),(plinth,r+.43)],[pl,'Ash','Brick','Ivory','Almond','Milk'],q)
   for j in range(8):
    with b.at(xy(r+.499,j*pi/4,0),j*pi/4):
     for k in (-1,1):b.box((k*(r+.56)*.369,-.037,1.144),(.307,.171,1.646),'Ivory')
     if j:
      for k in range(1,5):b.box((0,-.036,.351+.304*k),(2.444,.201,.047),'Rust')
  elif st=='flare':
   b.turned([(0,r*1.286),(.306,r*1.286),(.47,r*1.234),(.48*plinth,r*1.082),(plinth-.06,r+.01),(plinth,r)],[pl,pl,primary,primary,primary],n)
  else:
   b.turned([(0,r+.243),(.084,r+.286),(.286,r+.286),(.357,r+.152),(.42,r+.082),(.48,r+.082)],[pl,pl,'Dune',pl,pl],q)
 with b.at(layer='Tower'):
  body(b,d,plinth,zt-plinth,r,u,n)
  def rad(z):return lerp(r,u,(z-plinth)/(zt-plinth))
  if st in ('column','gothic','turret'):
   for i in range(n):
    with b.at(rot=TAU*i/n+pi/n):
     p0=xy(rad(.4)/cos(pi/n),0,.35);p1=xy(u/cos(pi/n),0,zt-.02)
     b.bar(p0,p1,.102 if n>6 else .252,primary,8)
     if n<=6:b.box((0,p1[1],p1[2]-.24),(.51,.542,.433),'Ivory',.048,True)
  if st in ('course','bell','iron','steps','column','gothic','turret','quay','oct','pier','crown') and "+" not in d.mark or (st in ('needle','coast') and '+' not in d.mark and s in (0,5,6,8)):
   step=.738 if st=='course' else 2.922 if st!='column' else 1.092
   count=max(1,round((zt-plinth)/step))
   for j in range(1,count):
    z=lerp(plinth,zt,j/count);ra=rad(z)
    b.cyl((0,0,z),ra+.048,.086 if st!='course' else .052,primary if st not in ('steps','turret','gothic') else 'Almond',n)
    if st=='course':
     for k in range(8):
      with b.at(xy(ra,(k*2+j%2)*pi/8,z-.168),(k*2+j%2)*pi/8):
       b.box((0,.014,0),(.27+(j*k%5)*.056,.1,.193),'Ash' if k%2==1 else 'Pebble')
  if st=='column':
   b.turned([(zt-.882,u+.03),(zt-.801,u+.128),(zt-.602,u+.128),(zt-.118,u+.27),(zt,u+.31)],'Pearl',n)
  if st in ('steps','crown','gothic'):
   b.cyl((0,0,zt-.101),u+.241,.203,'Ivory',n)
   b.cyl((0,0,zt+1.06),u*.824,2.138,primary,8 if st=='crown' else 4)
   for j in range(4):
    with b.at(xy(u*.824,j*pi/2,zt+1.052),j*pi/2):
     for x in (-.436,.436):lite(b,x,0,.539,1.05,d.trim,bar=1)
   u*=.824
  elif zt<h-.4:
   b.turned([(zt-.215,u+.008),(zt-.053,u+.157),(zt+.063,u+.157),(zt+.188,u-.015),(h-.192,u-.015)],[primary,d.trim,d.trim,d.trim],n)
  if st=='iron' and '+' not in d.mark:
   for i in range(16):
    a=(2*i+1)*pi/16
    b.bar(xy(r/cos(pi/16),a,plinth),xy(u/cos(pi/16),a,zt),.022,primary,5)
  if st=='pier':
   with b.at((0,-r-.035,0)):
    for x in (-.259,.259):b.cyl((x,0,plinth*.537),.037,plinth*1.074,d.trim,6)
    for j in range(int(plinth/.281)):b.box((0,0,.261+j*.28),(.57,.055,.06),d.trim)
 with b.at(layer='Fittings'):
  col='Poppy' if s in (0,1,6,7) and primary not in ('Poppy','Brick') else 'Bottle' if s%3!=0 else 'Navy'
  if d.wing in ('gate','hut'):
   w=2.53 if d.wing=='gate' else 3.08
   y=1.60 if d.wing=='gate' else 2.351
   with b.at((0,-r+.65-y/2,0)):
    lodge(b,w,y,2.81,'Milk' if d.wing=='gate' else 'Buff',d.roof,col,1,1,True,False,False)
  elif st=='pier':
   with b.at((0,-r,plinth)):door(b,0,.096,.815,1.797,col,'Ivory',port=1,step=0)
  elif d.wing=='apron':
   with b.at((0,-r-.55,0)):door(b,0,.338,1.02,1.747,'Bottle','Milk',step=2,port=1)
  else:
   rr=r if st!='flare' else r*1.248
   thick=(r-u)*2.48/(zt-plinth)+.162+(rr-r)
   with b.at((0,-rr-.058,0)):
    b.box((0,thick/2-.018,1.429),(1.51,thick+.044,2.242),'Ivory',.033,True)
    door(b,0,.364,1.011,1.971,col,'Almond' if primary=='Milk' else 'Milk',port=s%2,step=2)
    if s%3==0:
     roof(b,0,thick*.237,2.59,1.62,thick+.55,.415,d.roof,'Ivory',2)
 sashes(b,d,plinth,zt-plinth,r,d.upper,n)
 wing(b,d,r)
 dr=u+(.467 if n==4 else .664 if st!='column' else .796)
 deck(b,d,h,u,dr,n,st in ('iron','needle','pier'))
 lantern(b,d,h,dr)
def make(d):
 b=Maker(d.file)
 b.info.update(id=d.id,ref=d.ref,kind=d.family,title=d.name,cue=d.detail,style=d.style,mark=d.mark)
 if d.style in ('can','block','screw','drum','bridge','battery'):caisson(b,d)
 elif d.style in ('frame','reef','lattice','stage'):framehouse(b,d)
 elif d.style in ('cabin','manor','squarehouse','gabled'):light_house(b,d)
 else:masonry(b,d)
 accents(b,d)
 return b

def ladder(b,base,height,r,col='Iron',steep=.15,gate=.76):
 # At the south side of a platform, front handrails meet gate gap.
 out=(height-base)*steep
 for s in [-1,1]:
  x=s*gate*.396
  b.bar((x,-r-.072-out,base+.012),(x,-r-.072,height+.045),.046,col)
  b.bar((x,-r-.072,height),(x,-r+.017,height+.91),.04,col)
  b.bar((x,-r-.072,height+.048),(x,-r+.13,height+.048),.04,col)
 nr=max(3,round((height-base)/.327))
 for i in range(1,nr+1):
  t=i/nr
  b.box((0,-r-.08-out*(1-t),lerp(base,height,t)),(.84*gate,.128,.057),'Cedar' if i%4 else 'Brass')
def fence(b,rad,z,n,col,gaps=(0,),height=.904):
 length=2*rad*tan(pi/n); pieces=max(1,ceil(length/1.499))
 for j in range(n):
  intervals=[(-length/2,length/2)] if j not in gaps else [(-length/2,-.451),(.451,length/2)]
  with b.at(xy(rad,j*TAU/n,z),j*TAU/n):
   for a,c in intervals:
    if c<=a+.02:continue
    k=max(1,ceil((c-a)/1.4))
    for i in range(k+int(c<length*.499)):
     x=lerp(a,c,i/k)
     b.box((x,0,height*.5),(.059,.059,height+.04),col)
    for h in [.447,height]:b.box(((a+c)/2,0,h),(c-a+.021,.052,.057),col)
def bracing(b,z0,z1,n,r1,r2,m,rt=.093,braced=True):
 p=ring(r1,z0,n);q=ring(r2,z1,n)
 for j,a in enumerate(p):
  b.bar(a,q[j],rt,m,8)
  b.bar(q[j],q[j-1],rt*.69,m,6)
  if braced and not (j==1 and z0<1.15):
   b.bar(a,q[j-1],rt*.391,m,5)
   b.bar(p[j-1],q[j],rt*.389,m,5)
def caisson(b,d):
 h=d.h;r=d.base;u=d.upper;n=8;s=d.key;st=d.style;dark=d.trim
 main=d.mark.split('+')[0].split(':')[0]
 pile=st in ('screw','drum','bridge')
 n=4 if st in ('bridge','battery','block') else 6 if st=='screw' else 16 if st=='drum' else 20
 top=h- (5.11 if st in ('screw','bridge') else 3.84 if st=='drum' else 5.64 if st=='block' else h*.611)
 assert top>1.081,(d.name,top)
 with b.at(layer='Foundation'):
  if not pile:
   n0=16 if st!='battery' else 8
   b.turned([(0,r+.12),(.21,r+.12),(.32,r-.112),(top-.55,r-.197),(top-.18,r+.066),(top,r+.064)],['Granite','Iron',('Rust' if s in (3,5,8,9) and d.ref!='ME24' else 'Coal'),'Iron',dark],n0)
   for j in range(1,3):
    z=.33+j*((top-.81)/3)
    b.cyl((0,0,z),r-.068,.087,'Rust' if s in (3,5,8,9) and d.ref!='ME24' else 'Iron',n0)
  else:
   n0=8 if st=='drum' else n
   for x,y,z in ring(r-.369,0,n0):
    b.cyl((x,y,.164),.288,.328,'Pebble',8,.243)
   bracing(b,.146,top-.18,n0,r-.369,r-.785,dark,.123)
   if s%2 or st=='bridge':
    for p in ring(r-.37,0,n0):
     b.bar(plus(p,(0,0,.129)),(p[0]*.25,p[1]*.25,top-.186),.067,dark)
   b.cyl((0,0,top-.159),r,.317,'Beam',n)
  b.cyl((0,0,top-.044),r+.111,.149,'Teak' if pile else 'Ash',n)
  b.cyl((0,0,top+.065),r+.091,.087,'Cut' if pile else 'Pebble',n)
  fence(b,r-.034,top+.107,n if n<=16 else 16,dark)
  ladder(b,0,top+.113,r+.05,dark,.171)
 floor=top+.1
 with b.at(layer='Tower'):
  if st in ('can','battery'):
   a=r-.805
   if st=='battery':a=min(u+.622,r-.63)
   body(b,d,floor,h-.246-floor,a,u,n)
   b.cyl((0,0,floor+.167),a+.051,.279,main,n)
   b.cyl((0,0,h-.906),u+.214,.127,main,n)
   if h>10 and d.ref!='NJ12':
    z=lerp(floor,h,.53);b.cyl((0,0,z),lerp(a,u,.53)+.166,.124,'Ivory',n)
   with b.at((0,-a,0)):
    b.box((0,.142,floor+1.081),(1.22,.417,2.17),main)
    door(b,0,floor+.008,.875,1.936,dark,'Ivory',port=1,step=0)
   sashes(b,d,floor,h-.33-floor,a,u,n)
  elif st in ('screw','bridge','block','drum'):
   q=r-.93;wh=2.63 if st=='drum' else 3.14
   if st=='block':wh=3.301
   b.cyl((0,0,floor+wh/2),q,wh,main,n)
   b.cyl((0,0,floor+wh-.11),q+.058,.14,'Milk',n)
   if st!='drum':
    for j in range(1,10):
     b.tube((0,0,floor+.317*j),q-.026,q+.036,.034,main,n)
   for j in range(n):
    corner=ring(q,0,n)[j]
    if st!='drum':b.box((*corner[:2],floor+wh/2),(.151,.149,wh),dark)
    if n>8 and j%2:continue
    with b.at(xy(q,j*TAU/n,floor),j*TAU/n):
     if j==0:door(b,0,.054,.97,1.968,dark,'Ivory',step=0,port=s%2)
     else:
      count=2 if n<=6 else 1
      for i in range(count):lite(b,(i-(count-1)/2)*1.304,1.491,.794,1.28,'Ivory',bar=2,dress=1,shutters=dark if n==4 else None)
   z=floor+wh; roofcol='Rust' if d.id%4==0 else d.roof
   b.turned([(z-.075,q+.296),(z+.096,q+.309),(h-.244,u-.023)],[dark,roofcol],n)
   for i in range(n):
    a=ring(q+.32,z+.085,n)[i];e=ring(u,h-.227,n)[i]
    b.bar(a,e,.045,roofcol)
   if st=='block' or d.id%2:
    for j in range(n if n<=6 else 0):
     with b.at(xy(q-.491,TAU*j/n,z+.474),TAU*j/n):
      b.box((0,.167,.097),(1.164,1.49,1.206),main)
      roof(b,0,.123,.684,1.148,1.653,.36,roofcol,'Milk',0)
      lite(b,0,.16,.61,.735,'Ivory',depth=-.582,bar=2)
 dr=u+.472 if st in ('can','battery') else u+.429
 deck(b,d,h,u,dr,4 if st in ('battery','bridge','block') else 12,True);lantern(b,d,h,dr)
def framehouse(b,d):
 h=d.h;r=d.base;u=d.upper;s=d.key;st=d.style;main=d.mark.split('+')[0].split(':')[0];m=d.trim
 n=4 if st=='stage' else 6 if st=='frame' or s%2 else 8
 pod=st in ('reef','lattice')
 with b.at(layer='Foundation'):
  for x,y,z in ring(r,0,n):
   b.cyl((x,y,.228),.334,.456,'Ash',8,.211)
   b.cyl((x,y,.45),.18,.115,'Iron',8)
  b.cyl((0,0,.161),1.21,.322,'Granite',12)
  b.cyl((0,0,.268),.949,.204,m,12)
 fp=h*.32;lim=h-.277 if st!='stage' else h-3.016
 feet='Iron' if pod else m
 with b.at(layer='Ironwork'):
  count=max(1,int(lim//4.4));step=(lim-.444)/count
  for j in range(count):
   a=j/count;c=(j+1)/count
   rim=(m if j/count<.33 else main) if d.ref not in ('FL14','FL18','FL34','NJ5') else (('Poppy' if j/count>=.5 else 'Milk') if d.ref=='FL14' else m)
   bracing(b,lerp(.44,lim,a),lerp(.44,lim,c),n,lerp(r,u,a),lerp(r,u,c),rim,.132 if st=='reef' else .091,st!='stage' or j>0)
  rad=min(.817,u*.664)
  if st=='stage':rad=.57
  body(b,d,.313,lim-.307,rad,rad,16)
  for j in range(1,count):b.cyl((0,0,.444+j*step),rad+.083,.119,m,16)
  with b.at((0,-rad,0)):door(b,0,.327,.739,1.822,'Iron' if main!='Iron' else 'Poppy','Ivory',port=1,step=2)
  if st=='stage':
   b.cyl((0,0,lim-.082),u+.34,.18,m,n)
   b.cyl((0,0,lim+1.327),u+.025,2.816,main,n,u-.191)
   for j in range(n):
    with b.at(xy(u-.095,TAU*j/n,lim+1.533),j*TAU/n,-.075):
     if j==0 and d.ref in ('EN28','EN94'):continue
     lite(b,0,0,.741,1.08,'Ivory',bar=2,dress=1)
   b.cyl((0,0,lim+2.68),u+.035,.211,m,n)
  if pod:
   fp=.444+round(count*.384)*step
   q=lerp(r,u,(fp-.444)/(lim-.444));hh=min(3.13,h*.216)
   b.cyl((0,0,fp),q+.393,.221,m,n)
   fence(b,q+.244,fp+.111,n,m,())
   b.cyl((0,0,fp+hh/2),q-.732,hh,'Ivory' if main=='Milk' else main,n)
   b.cyl((0,0,fp+hh),q-.619,.16,m,n)
   for j in range(n):
    with b.at(xy(q-.732,TAU*j/n,fp+1.53),j*TAU/n):
     lite(b,0,0,.71,1.105,m,bar=2)
 dr=u+(.461 if n==4 else .616)
 deck(b,d,h,u,dr,n,True)
 lantern(b,d,h,dr)
def light_house(b,d):
 r=d.base;u=d.upper;h=d.h;main=d.mark.split('+')[0].split(':')[0]
 st=d.style;s=d.key
 top=st in ('manor','cabin')
 coat='Ivory' if main in ('Milk','Pearl','Poppy') else 'Milk'
 m='Poppy' if s in (1,2,3,7) and main!='Poppy' else 'Bottle'
 with b.at(layer='Keeper'):
  if top:
   hh=5.967 if st=='manor' else 3.24
   w=r*1.89;dd=w+.947
   roofcol=d.roof
   with b.at(rot=pi/2):
    lodge(b,w,dd,hh,main,roofcol,m,s,1+(st=='manor'),True,False)
   for k in (-1,1):
    chimney(b,k*dd*.352,0,hh+.264*w,'Brick' if main!='Brick' else 'Buff',.446,w*.19+.53)
   start=hh+.22
   assert h>start+1.
   n=4 if s%2 or d.ref in ('ME20','MI6') else 8
   with b.at(layer='Tower'):
    b.cyl((0,0,(start+h-.201)*.5),u+.092,h-start-.201,coat,n,u)
    for j in range(4 if n==4 else 8):
     if h-hh-w*(.265+.038*(s%4))<1.948 or st=='manor' and h<10.88:break
     with b.at(xy(u+.034,TAU*j/n,h-.977),j*TAU/n):lite(b,0,0,.522,.552,m,bar=1)
  else:
   n=4 if st=='squarehouse' or s%3!=2 else 8
   hh=5.728 if h>9.72 else 3.159
   w=5.84+s%3*.35;dd=5.173+s%4*.365
   east=1 if s%2==0 else -1
   paint='Milk' if main in ('Poppy','Cherry','Rust') else 'Navy'
   with b.at((east*(r+w*.5-.147),dd/2-r*1.01+.697,0)):
    lodge(b,w,dd,hh,main,'Cherry' if d.roof in ('Iron','Poppy') or d.ref=='CA24' else d.roof,paint,s,int(hh>4)+1)
   with b.at(layer='Tower'):
    b.cyl((0,0,.21),r+.152,.42,'Granite',n)
    body(b,d,.389,h-.58,r,u,n)
    for x,y,z in ring(r,.23,n):
     b.bar((x,y,z),(x*u/r,y*u/r,h-.216),.099,coat if st=='gabled' else main,6)
    for j in range(0,4):
     a=TAU*j/4
     if (j==1 and east==1) or (j==3 and east==-1):continue
     for k in range(3):
      zz=1.604+k*(h-3.406)/2
      if k==0 and j==0:continue
      with b.at(xy(lerp(r,u,(zz-.389)/(h-.58)),a,zz),a,-atan((r-u)/(h-.58))):
       lite(b,0,0,.855,1.253,paint if j%2 else coat,bar=2,dress=1)
    with b.at((0,-r,0)):door(b,0,.323,.984,2.018,m,coat,step=2)
 dr=u+.461
 deck(b,d,h,u,dr,n,False)
 lantern(b,d,h,dr)

