"""Three-metre shopfront and apartment cutaways, with practical lighting."""
from art import *
# Plaster, door paint, stonework, paper, cloth, wood, accent, dado.
finishes=[
 ('Dust','Sea','Pale','Wheat','Rose','Teak','Glaze','DuckEgg'),
 ('GreenWall','Cream','Pale','Oyster','Flake','Honey','Brick','OchreWall'),
 ('YellowBrick','Harbour','Dune','Pale','Amber','Timber','Rim','SeaGlass'),
 ('LightGrain','Ivory','Linen','Peony','Berry','Teak2','Clay','Wedge'),
 ('NightWall','Flake','Limestone','Butter','Porcelain','Teak','Lava','Wake'),
 ('Brick','Linen','Straw','Mist','RedShade','Oak','Sea','Pale'),
 ('DuckEgg','Ink','Foam','Wheat','Lagoon','Old','Amber','Teal'),
 ('Charcoal','Teak2','Limestone','OchreWall','Cream','Teak','Rose','SlateBlue'),
 ('Dune','Berry','Pale','Custard','Teal','Chestnut','Red','Flake'),
 ('TealWall','Butter','Sand','Linen','Tangerine','Honey','Lagoon','RedShade'),
 ('Pale','Coast','Dune','Mist','Petal','Oak','Berry','Leaf'),
 ('Rose','Coffee','Sand','Peach','Wheat','Teak','Poppy','Mist'),
]
P['Ivory']='F6E8C5'
def seal(b,x,z,metal='Gold'):
 b.disc((x,-.011,z),.027,.068,'Old',n=9)
 b.disc((x,-.045,z),.068,.052,metal,n=10)
 b.disc((x,-.073,z),.044,.012,'Sea',n=10)
 b.star((x,-.084,z),.035,.009,'Gold')
def masonry(b,a,idx,stone,plaster):
 # Four corner blocks let the joint read across neighbouring panels.
 for sign in SIDES:
  with b.at((sign*(1.5+a)/2,0,0)):
   if b.far:continue
   for j in range(9):
    if (idx%5==0 and j not in (0,1,6,8)) or (b.lite and j%2):continue
    w=min(1.5-a-.023,.13+(.117 if j%2==0 else .036))
    if idx%4==2:
     b.block((sign*((1.50-a-w)*.5-.007),-.008,j/3+.161),(w,.044,.31),[stone,plaster,stone][j%3],.011)
    elif idx%4==0 and j not in (1,4,7):b.block((0,-.006,j/3+.17),(w*.75,.031,.074),stone,.005)
    elif idx%4==1 and j%3==1:b.block((0,-.011,j/3+.16),(w,.044,.297),stone,.008)
   if idx%4==3:
    b.block((0,-.018,1.48),(.104,.062,2.85),stone,.006)
    b.block((0,-.048,1.48),(.038,.021,2.8),plaster,.004)
def curtain(b,a,bottom,top,material,style):
 if b.far:return
 y=.247;z=top+.045
 b.dowel((0,y,z),.016,2.82,'Brass',X)
 for s in SIDES:
  b.dowel((s*1.36,y,z),.029,.069,'Gold',X)
  b.bar((s*1.32,.145,z),(s*1.32,y,z),.013,'Brass')
  n=b.lod(18,10,6);loops=[]
  for j in range(8):
   t=j/7;w=a*(.175+.025*style+.11*t-.105*sin(t*pi)**4)
   outer=s*(a+.107)
   row=[]
   for k in range(n+1):
    u=k/n;wave=TAU*u*3
    h=bottom+.08+t*(z-bottom-.088)+.024*(1-t)**5*cos(wave+1.1)
    row.append((outer-s*w*u,y+.024*sin(wave+.21*t),h))
   # A closed concave corrugated cross-section uses explicit end triangles.
   loops.append([plus(p,(0,-.006,0))for p in row]+[plus(p,(0,.006,0))for p in reversed(row)])
  surf=[];smooth=[];l=(n+1)*2
  for j in range(len(loops)-1):
   for i in range(l):
    k=(i+1)%l;surf.append((j*l+i,j*l+k,(j+1)*l+k,(j+1)*l+i));smooth.append(i not in [n,l-1])
  for start in (0,(len(loops)-1)*l):
   for i in range(n):
    f=[start+i,start+i+1,start+l-2-i,start+l-1-i]
    surf.append(f if start else f[::-1]);smooth.append(False)
  if s==1:surf=[f[::-1]for f in surf]
  b.raw([p for l in loops for p in l],surf,material,smooth)
  if b.detail:
   for i in range(0,n+1,3):b.loop((loops[-1][i][0],y,z-.004),.022,.005,'Gold',X,n=10)
   for row in (1,3,6):
    if row==3 or style==0:
     b.bend([plus(q,(0,-.002,0))for q in loops[row][:n+1]],.0039 if row==3 else .0031,'Gold'if row==3 else 'Cream',5)
def onglass(b,a,bottom,top):
 # Very thin box pane, no overlapping doubled sheets.
 b.box((0,.082,(bottom+top)*.5),(2*a+.024,.009,top-bottom+.021),'Glazing')
def panel(b,idx):
 fac,rail,stone,paper,fabric,wood,accent,dado=b.colors
 a=b.a;l=b.lo;h=b.hi;mid=(l+h)*.5
 with b.group('Brickwork'):
  for s in SIDES:b.block((s*(1.498+a)*.5,.084,1.5),(1.498-a,.168,2.996),fac,.002)
  b.block((0,.083,(l+.002)/2),(2*a,.164,l-.002),fac,.003)
  b.block((0,.085,(h+2.998)/2),(2*a,.163,2.998-h),fac,.002)
  masonry(b,a,idx,stone,fac)
  b.block((0,-.021,.105),(2.995,.084,.175),stone,.006)
  if not b.far:
   b.block((0,-.042,.202),(2.993,.124,.041),rail,.008)
   b.block((0,-.041,2.932),(2.995,.121,.114),stone,.01)
   b.block((0,-.023,2.856),(2.991,.082,.054),rail,.005)
   if idx%4 in [0,1]:
    for s in SIDES:
     b.block((s*.59,-.018,.391),(1.12,.062,.238),rail,.012)
     b.block((s*.59,-.049,.391),(1.018,.042,.157),fac,.01)
   elif idx%4==2:
    for j in range(-7,8):b.block((j*.159,-.02,.405),(.148,.06,.338),rail,.008)
   if b.detail:seal(b,1.347 if idx%2 else -1.347,2.41)
 with b.group('Casement'):
  for s in SIDES:
   b.block((s*(a+.003),.051,mid),(.113,.266,h-l+.12),rail,.008)
   if not b.far:b.block((s*(a-.054),-.003,mid),(.027,.135,h-l-.012),stone,.005)
  for z in [l,h]:b.block((0,.054,z),(2*a-.07,.248,.096),rail,.007)
  b.block((0,-.038,l-.056),(2*a+.296,.445,.104),stone,.017)
  b.block((0,-.03,h+.074),(2*a+.225,.246,.098),stone,.01)
  if not b.far:
   b.block((0,-.092,l-.115),(2*a+.165,.237,.039),rail,.005)
   b.block((0,-.092,h+.132),(2*a+.315,.213,.047),rail,.005)
   for s in SIDES:
    with b.local((s*(a-.18),-.051,l-.20)):
     b.block(Z,(.15,.149,.194),stone,.017)
     b.block((0,-.071,.041),(.129,.11,.102),stone,.009)
   if b.detail:
    for j in range(2):
     b.chip(a*.6-.21*j,-.071,l+.006,.046-.013*j,.012,'LightGrain')
  # Keep an uninterrupted stage where the particular story plays.
  tr=h if idx%9 in (2,6) else h-[.298,.368,.255,.342][idx%4]
  if idx%9 not in [2,6]:
   b.block((0,.027,tr),(2*a-.083,.098,.05),rail,.004)
   panes=[4,3,5,6][(idx//2)%4]
   for i in range(1,panes):b.block((a*(i*2/panes-1),.026,(tr+h)*.5),(.028,.089,h-tr-.046),rail,.003)
   if idx%3==0 and not b.lite:
    for i in range(panes):
     x=a*((2*i+1)/panes-1)
     with b.local((x,.068,(tr+h)*.5),roll=45):b.block(Z,(.105,.026,.105),accent,.007)
  if idx%6 in (2,3,4):
   for s in SIDES:
    b.block((s*(a-.229),.021,(tr+l)*.5),(.036,.096,tr-l-.054),rail,.004)
    for u in (.39,.72):b.block((s*(a-.132),.024,lerp(l,tr,u)),(.189,.084,.034),rail,.003)
  if idx%5 in [1,3] and b.detail:
   b.plate((.13,-.075,l+.022),(.178,.031,.053),'Brass',.009)
   b.bar((.14,-.09,l+.026),(.08,-.096,l+.078),.011,'Gold')
  if idx%10 in (5,8,9) and not b.far:
   # Short pitched shop canopy. End braces lead back to the wall.
   for s in SIDES:b.bar((s*(a-.058),.032,h-.068),(s*(a-.058),-.427,h+.005),.015,'Brass')
   for i in range(11):
    x=2*(a+.11)*(i-5)/11;cl=fabric if i%2==0 else 'Cream'
    with b.at((x,-.272,h+.056),tilt=.35):
     b.block(Z,(2*(a+.11)/11-.001,.45,.048),cl,.004)
    b.plate((x,-.479,h-.065),(2*(a+.11)/11-.002,.042,.15),cl,.053)
 with b.group('Glass'):onglass(b,a,l,h)
 with b.group('Interior'):
  # Hidden head and foot rails locate modules without co-planar interfaces.
  for s in SIDES:b.box((s*1.435,1.099,1.501),(.121,1.88,2.986),paper)
  b.box((0,2.085,1.505),(2.983,.113,2.98),paper)
  b.box((0,1.096,.069),(2.766,1.873,.109),wood)
  b.box((0,1.095,2.93),(2.755,1.889,.126),'Pale')
  b.box((0,2.022,.566),(2.761,.056,.90),dado)
  b.box((0,1.989,1.043),(2.767,.095,.087),wood,.006)
  if not b.far:
   for s in SIDES:
    b.block((s*1.363,1.09,.516),(.038,1.838,.791),dado)
    b.block((s*1.359,1.086,.92),(.076,1.868,.063),wood)
   for j in range(-5,6):
    b.block((j*.249,1.979,.556),(.027,.039,.879),wood,.004)
    if b.detail and idx%4 in (0,1):
     b.box((j*.245,2.022,1.96),(.025,.021,1.788),pick(['Oyster','Linen','Dune','Peach'],idx))
    b.box((j*.249,1.096,.127),(.247,1.863,.014),pick(['Teak','Teak2','Teak3','Oak'],idx+j))
   for s in SIDES:b.block((s*1.287,1.05,2.773),(.176,1.77,.189),wood,.007)
 with b.group('Drapery' if not b.far else 'Interior'):curtain(b,a,l,h,fabric,idx%3)
def furniture(b,idx):
 fac,rail,stone,paper,fabric,wood,accent,dado=b.colors
 x=(-1 if idx%2 else 1)*.69;z=1.89
 with b.group('BackWall'):
  if not b.far:
   # Four kinds of back wall dressings.
   if idx%10 in (6,7,9):
    # Small utility rail with a hung utensil set or drying wildflowers.
    b.rod2((x-.399,1.925,2.117),(x+.399,1.925,2.117),.018,'Brass')
    for s in SIDES:b.rod2((x+s*.327,1.919,2.116),(x+s*.327,2.052,2.116),.021,wood)
    for i in range(3):
     u=x+(i-1)*.207
     b.loop((u,1.925,2.107),.034,.009,'Gold',X,12)
     if idx%10==7:
      b.rod2((u,1.91,2.093),(u,1.858,1.716),.013,'Moss')
      for j in SIDES:b.leaf((u,1.878,1.863),(u+j*.087,1.885,1.752),.033,'Leaf')
      blossom(b,(u,1.855,1.698),.082,pick(['Petal','Rose','Amber'],i))
     else:
      b.block((u,1.9,1.961),(.036,.034,.263),wood)
      b.oval((u,1.898,1.793),(.063,.027,.098),pick([accent,rail,'Gold'],i))
   elif idx%10 in (1,4) and idx>=20:
    for j in range(2):
     xx=x+.397*(j-.5)
     faceboard(b,xx,2.01,1.967-.214*j,.374,.467,pick(['Cream','DuckEgg'],j),wood)
     b.leaf((xx-.113,1.989,1.874-.214*j),(xx+.094,1.991,2.119-.214*j),.066,rail,curve=.01)
     b.disc((xx+.072,1.974,1.889-.214*j),.036,.024,accent,n=9)
   elif idx%4==0:clockface(b,(x,1.996,z),.268,rail)
   elif idx%4==1:
    faceboard(b,x,2.008,1.823,.793,.635,'Rain',wood)
    b.disc((x+.139,1.978,1.901),.106,.013,'Wheat',n=16)
    for q in range(2):
     with b.at((x,1.985-.012*q,1.588+.006*q),tilt=pi*.5):
      b.poly([(-.335,0),(.324,0),(.285-q*.44,.18+.106*q)],0,.02,pick(['Ivy','Sea'],q))
    b.block((x,1.953,1.636),(.714,.031,.104),'Lagoon',.005)
   elif idx%4==2:
    b.rod2((x-.402,1.984,2.174),(x+.402,1.984,2.174),.022,'Teak')
    for dx in (-.303,.303):b.rod2((x+dx,2.04,2.174),(x+dx,1.982,2.174),.017,'Brass')
    b.block((x,1.991,1.82),(.657,.031,.712),accent)
    b.star((x,1.967,1.86),.21,.014,'Milk',6)
   else:
    b.block((x,1.888,1.619),(.929,.319,.052),wood)
    lineup(b,(x-.21,1.753,1.645),0,idx)
    lineup(b,(x+.237,1.766,1.645),1,idx)
   if b.detail:
    for q in range(1 if idx%7 in (1,2,3) and idx>10 else 2):
     b.block((-x,1.885,1.398+q*.599),(1.078,.304,.059),wood,.008)
     for s in SIDES:
      b.rod2((-x+s*.39,2.021,1.201+q*.599),(-x+s*.39,1.778,1.384+q*.599),.014,'Old')
      lineup(b,(-x+s*.246,1.775,1.4275+q*.599),(idx+q*3+s)%5,idx+q)
  else:
   faceboard(b,x,2.008,1.823,.7,.62,dado,wood)
   b.disc((x,1.976,1.85),.116,.019,fabric)
 with b.group('Worktop'):
  h=b.z
  b.block((0,.824,h-.049),(2.46,1.014,.098),wood,.017)
  if b.detail:
   b.block((0,.319,h-.057),(2.391,.018,.036),'LightGrain',.003)
 
  if idx%3==0:
   for s in SIDES:
    for j in (.441,1.218):b.box((s*1.087,j,(.123+h-.072)*.5),(.124,.13,h-.194),wood,.01)
   b.box((0,.462,h-.17),(2.137,.105,.176),rail,.006)
  else:
   b.block((0,.835,(.121+h-.08)*.5),(2.36,.877,h-.198),rail,.014)
   if b.detail:
    for i in [-1,0,1]:
     b.block((i*.763,.397,h-.279),(.718,.073,.256),wood,.01)
     b.disc((i*.763,.343,h-.267),.037,.08,'Gold')
def hanging(b,idx):
 # One opaque bell outside, a luminous torus and a point emitter below the throat.
 rail=b.colors[1];x=(-1 if idx%2==0 else 1)*.676;y=1.355
 z=2.09+.047*(idx%4)
 with b.group('Pendant'):
  b.dowel((x,y,2.84),.093,.07,'Brass')
  b.rod2((x,y,2.842),(x,y,z+.118),.011,'Coffee')
  b.dowel((x,y,z+.166),.043,.099,'Brass')
  m=pick(['Sea','Brick','Lagoon','Amber','Rose','Harbour'],idx//2)
  with b.at((x,y,z)):
   if idx%3==1:
    b.lathe(Z,[(0,.224),(.172,.132),(.172,.115),(.001,.209)],m,soft=False,seal=False)
    if b.detail:b.loop((0,0,.004),.224,.01,'Gold',UP)
   elif idx%3==2:
    b.lathe(Z,[(0,.156),(.023,.183),(.122,.122),(.163,.058),(.15,.042),(.11,.101),(.013,.153)],m,seal=False)
   else:
    b.lathe(Z,[(0,.245),(.038,.201),(.051,.149),(.131,.107),(.169,.045),(.152,.028),(.119,.093),(.036,.138),(.021,.193),(-.009,.239)],m,seal=False)
   b.dowel((0,0,.072),.047,.144,'Gold')
   b.dowel((0,0,.159),.147 if idx%3==1 else .064,.031,'Brass')
   b.oval((0,0,-.028),(.074,.074,.096),'LightBulb')
   if not b.far:
    b.loop((0,0,.007),.104,.009,'Glow',UP)
    for i in [-.102,.102]:b.rod2((i,0,.007),(i*.35,0,.083),.007,'Gold')
 b.light('RoomLight',(x,y,z-.168),3.5,color=(1.,.618,.313),reach=2.78)
def room(idx,story,level=0):
 b=Art('Pane%03d'%idx,level,seconds=6,clip=slug(story[0]))
 b.nodes[b.root]['note']='Front centre of a 3 m by 3 m wall bay at ground level. The street faces positive Z in glTF.'
 b.colors=pick(finishes,(idx*7+idx//10)%len(finishes));b.num=idx
 b.a=pick([1.132,1.207,1.164,1.187],idx)
 b.lo=pick([.673,.716,.702,.678],idx//3);b.hi=pick([2.604,2.64,2.593],idx)
 b.z=pick([.868,.905,.914,.886],idx)
 panel(b,idx);furniture(b,idx);hanging(b,idx)
 with b.group('Story',pt=(0,.79,b.z),note=story[1]):
  with b.at((0,.79,b.z)):story[-1](b)
 return b
