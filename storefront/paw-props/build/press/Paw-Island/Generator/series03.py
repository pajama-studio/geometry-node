"""Treat puzzles. Open compartments, real arcs and meaningful mechanisms."""
from nature import *
def biscuit(b,c,r=.047,m='Balsa'):
 x,y,z=c
 disk(b,(x,y,z+r*.265),r,r*.53,m,n=10)
 if b.lite:return
 for u,v in ((-.32,.31),(.32,.31),(0,-.335)):
  b.dowel((x+u*r,y+v*r,z+r*.522),r*.085,.0024,'Chestnut',n=7)
def curved(b,c,inner,outer,lo,hi,start,end,m,n=28):
 # Segmented shell. A working opening is cut out of the ring.
 x,y,z=c;pts=[]
 for a in graded(start,end,max(4,int(n*(.48 if b.lite else 1)))):
  pts.append([(x+cos(a)*r,y+sin(a)*r,z+h)for r,h in [(inner,lo),(inner,hi),(outer,hi),(outer,lo)]])
 b.loft(pts,m)
def chamber(b,x,y,z,w,d,h,mat='Teak',r=.015):
 # Clear interior above the floor, with a distinct front lip.
 squircle(b,(x,y,z+.012),w,d,.024,mat,r)
 for s in SIDES:
  box(b,(x+s*(w*.5-.016),y,z+h*.54),.028,d-.022,h*.92,'Walnut',.003)
  box(b,(x,y+s*(d*.5-.015),z+h*.505),w-.018,.029,h*.956,mat,.003)
def drawer(l=False):
 b=Kit('SniffDrawer',l)
 with fix(b,'Apothecary'):
  footing(b,1.331,.618,.067,paint='Rim')
  for i in range(4):box(b,((i-1.5)*.411,0,.216),.034,.552,.315,'Paint',.004)
  box(b,(0,.256,.21),1.213,.028,.287,'Walnut',.005)
  squircle(b,(0,0,.389),1.34,.61,.06,'Teak',.027,.005)
  planks(b,(0,0,.431),1.29,.563,.032,3)
  for x in (-.411,0,.411):
   for s in SIDES:box(b,(x+s*.108,-.012,.083),.028,.466,.036,'Brass',.003)
 for j,n in enumerate(('Mint','Lavender','Catnip')):
  x=(j-1)*.411
  with b.part(n,(x,-.278,.211),note='Pull this scent drawer towards +Z.'):
   chamber(b,x,-.026,.102,.344,.486,.145)
   plate(b,(x,-.275,.213),.365,.234,.046,('Sea','Cobalt','Tide')[j],.018)
   b.dowel((x,-.327,.227),.029,.076,'Brass',SOUTH,.005,n=12)
   disk(b,(x,-.362,.227),.049,.025,'Teak2',SOUTH)
   for k in range(j+1):button(b,(x+(k-j*.5)*.038,-.3,.146),SOUTH,.011)
   oval(b,(x,-.078,.188),(.143,.151,.092),('Burlap','Denim','Sage')[j])
   disk(b,(x,-.072,.278),.041,.041,'Marker',n=12)
   for q in [-1,0,1]:
    leaf(b,(x,-.068,.291),(x+.084*q,.061,.325),.026,('Cypress','Plum','NewLeaf')[j],None,.022)
   ship(b,n+'Grip',(x,-.376,.227),'Front knob')
 return b
register('SniffDrawer',drawer)
schedule('SniffDrawer',{n:(0,.372,'Drawer extension in metres.')for n in ('Mint','Lavender','Catnip')},
 [(n,'position.z',n)for n in ('Mint','Lavender','Catnip')],lambda t:{n:.372*cliptime(t,.02+i*.201,.188+i*.201,.401+i*.201,.56+i*.201)for i,n in enumerate(('Mint','Lavender','Catnip'))},(4.87,-10,7.5),.51,5.)
def dial(l=False):
 b=Kit('TreatWheel',l)
 with fix(b,'BiscuitTray'):
  disk(b,(0,0,.046),.416,.092,'Rim',n=24)
  disk(b,(0,0,.102),.39,.039,'Teak2',n=24)
  b.mount((0,0,.143),.371,.394,.062,'Teak',n=24)
  disk(b,(0,0,.16),.066,.123,'Brass',n=12)
  for i in range(6):
   a=TAU*i/6
   with b.at(rot=a):
    disk(b,(0,-.253,.121),.091,.009,'Chestnut',n=14)
    biscuit(b,(0,-.253,.124),.063,('Balsa','Toffee','Balsa','Chestnut','Teak','Balsa')[i])
    with b.at(rot=pi/6):box(b,(0,-.224,.145),.021,.313,.05,'Teak',.004)
 with b.part('Lid',(0,0,.186),note='Six positions. Advance by one sixth of a turn.'):
  curved(b,Z,.095,.409,.177,.217,-pi*.5+.464,pi*1.5-.464,'Sea',45)
  b.mount((0,0,.198),.069,.119,.043,'Rim',n=18)
  for i in range(5):
   with b.at(rot=(i+1)*pi/3):
    disk(b,(0,-.326,.224),.038,.03,'Gold',n=12)
    disk(b,(0,-.326,.245),.046,.042,'Tangerine' if i==2 else'Teak2',n=10)
  ship(b,'Notch',(0,-.253,.158),'Exposed snack position')
 return b
register('TreatWheel',dial)
def dialcycle(t):
 return sum(smooth((t-i/6)/.106) for i in range(6))/6
one('TreatWheel','Select','Lid','rotation.y',TAU,'One full turn with six detents.',curve=dialcycle,span=5.,eye=(4.3,-9.,9.65),t=.14)
def piano(l=False):
 b=Kit('PawPiano',l)
 with fix(b,'Keybed'):
  footing(b,1.044,.728,.065,paint='Rim')
  for i in range(4):
   x=(i-1.5)*.308
   box(b,(x,0,.138),.042,.673,.147,'Teak',.007)
   box(b,(x,.223,.18),.048,.198,.219,'Paint',.005)
  disk(b,(0,0,.173),.018,.989,'Brass',X,14)
  for s in SIDES:button(b,(s*.489,0,.173),scale(X,s),.029)
 for j,n in enumerate(('FirstKey','SecondKey','ThirdKey')):
  x=(j-1)*.308;col=('Tangerine','Cream','Sea')[j]
  with b.part(n,(x,0,.173),note='Press the wide tongue. The sign at the back rises on the same lever.'):
   b.mount((x,0,.173),.021,.035,.206,'Dull',X,n=14)
   box(b,(x,-.036,.219),.09,.536,.039,'Chestnut',.004)
   squircle(b,(x,-.207,.251),.251,.27,.049,col,.032)
   for i in range(j+1):button(b,(x+(i-j*.5)*.042,-.203,.276),UP,.012,'Gold')
   box(b,(x,.203,.308),.04,.037,.172,'Teak2',.004)
   plate(b,(x,.201,.443),.172,.134,.039,col,.029)
   if j==1:fish(b,(x,.18,.441),.126,'Rim','Flag')
   else:b.mark((x,.181,.445),SOUTH,.043,'Cream'if j==2 else'Gold')
   ship(b,n+'Target',(x,-.206,.276),'Press the front pad.')
 return b
register('PawPiano',piano)
schedule('PawPiano',{n:(0,1,'Depress this lever.')for n in ('Left','Middle','Right')},
 [(n,'rotation.x',k,.338)for n,k in zip(('FirstKey','SecondKey','ThirdKey'),('Left','Middle','Right'))],lambda t:{n:max(cliptime(t,a,a+.072,a+.104,a+.177)for a in seqs)for n,seqs in [('Left',[.02,.49]),('Middle',[.174,.79]),('Right',[.324,.642])]},(4.1,-9.,5.1),.41,4.)
def cups(l=False):
 b=Kit('CupShuffle',l)
 with fix(b,'PicnicBench'):
  footing(b,1.13,.824,.082,paint='Teak2',p=(0,.11))
  for s in SIDES:
   x=s*.259
   disk(b,(x,0,.084),.141,.012,'Rim',n=20)
   biscuit(b,(x,0,.088),.082,'Balsa')
   for d in SIDES:
    box(b,(x+.148*d,.239,.121),.035,.07,.086,'Rim',.004)
   disk(b,(x,.226,.131),.013,.338,'Iron',X,10)
 for s,n in ((-1,'BlueCup'),(1,'RedCup')):
  x=s*.259
  with b.part(n,(x,.226,.131),note='Tip up from the rear axle to reveal a biscuit.'):
   b.turned([(.093,.19),(.114,.195),(.148,.185),(.329,.134),(.351,.13),(.348,.109),(.322,.11),(.131,.163),(.099,.169)],['Cream','Brass','Sea'if s<0 else'Flag','Cream','Rim','Old','Old','Old','Cream'],b.n,(x,0),seal=False)
   disk(b,(x,0,.33),.124,.025,'Teak2')
   disk(b,(x,0,.366),.064,.069,'Teak')
   disk(b,(x,0,.406),.082,.04,'Gold')
   b.mount((x,.226,.131),.016,.046,.197,'Oxide',X,12)
   ship(b,n+'Top',(x,0,.427),'Crown of cup')
 return b
register('CupShuffle',cups)
schedule('CupShuffle',dict(Blue=(0,1,'Blue cup reveal.'),Red=(0,1,'Red cup reveal.')),[
 ('BlueCup','rotation.x','Blue',-1.607),('RedCup','rotation.x','Red',-1.607)],lambda t:dict(Blue=cliptime(t,.03,.205,.337,.504),Red=cliptime(t,.479,.671,.79,.954)),(5.,-9.6,6.7),.324,4.)
def maze(l=False):
 b=Kit('NutMaze',l)
 with fix(b,'MazeFrame'):
  footing(b,1.119,.986,.073,paint='Teak2')
  for s in SIDES:
   box(b,(s*.521,0,.123),.052,.941,.112,'Paint',.008)
   box(b,(0,s*.452,.124),1.017,.05,.115,'Sea',.007)
   squircle(b,(s*.105,s*.153,.134),.828,.041,.127,'Cobalt',.014,.006)
   for x in (-.215,.212):button(b,(x,s*.153,.197),UP,.01)
  for x,y in ((-.361,-.309),(.361,.31)):
   for d in SIDES:box(b,(x+d*.092,y,.074),.027,.128,.004,'Sail',.001)
 b.add('Row',(0,-.309,.149),note='Advance to the next channel at a free end.')
 b.add('Travel',(-.361,-.309,.149),'Row','Turn across each run.')
 with b.part('Nut',(-.361,-.309,.149),'Travel','Rolling bead. Animate both direction changes.'):
  bead(b,(-.361,-.309,.149),.0756,'Flag','Gold')
 return b
register('NutMaze',maze)
def mazeF(t):
 u=1-abs(2*t-1)
 return dict(Across=.722*(smooth(u/.236)-smooth((u-.382)/.236)+smooth((u-.764)/.236)),Row=.309*(smooth((u-.236)/.146)+smooth((u-.618)/.146)))
schedule('NutMaze',dict(Across=(0,.722,'Advance along the open lane.'),Row=(0,.618,'Change rows only at the open end of each rail.')),[
 ('Row','position.z','Row',-1),('Travel','position.x','Across'),('Travel','rotation.z','Across',1/.076),('Nut','rotation.x','Row',-1/.076)],mazeF,(4.,-6.,11.),.248,6.)
def podtree(l=False):
 b=Kit('SnackTree',l)
 with fix(b,'Branch'):
  pot(b,0,.073,0,.237,.229,'Teak')
  b.rope([(0,.073,.172),(.023,.094,.276),(-.071,.126,.501),(-.027,.048,.664),(0,-.065,.711)],[.066,.057,.038,.033,.022],'Chestnut',10,guide=X)
  for s in SIDES:
   q=(.307*s,.118,.604+.036*s)
   cable(b,(-.05,.108,.467),q,.021,'Teak')
   leaf(b,q,(.456*s,.078,.668),.067)
   leaf(b,q,(.369*s,.127,.819),.064,'NewLeaf')
   leaf(b,(-.065,.137,.516),(.221*s,.186,.391),.053)
  disk(b,(0,-.128,.688),.137,.027,'Cypress')
  disk(b,(0,-.128,.742),.010,.104,'Brass')
  disk(b,(0,-.128,.81),.067,.049,'Balsa',n=12)
  for s in SIDES:
   box(b,(s*.119,-.128,.697),.028,.095,.052,'Rim',.003)
   disk(b,(s*.119,-.128,.718),.012,.131,'Brass',Y)
 for s,n in ((-1,'WestPod'),(1,'EastPod')):
  with b.part(n,(s*.119,-.128,.718),note='Half of the fruit. The outer edge rolls away from the snack.'):
   # Tapered shell lofted from outer hinge to rounded point.
   vs=[];faces=[];cols=[]
   res=7 if l else 13
   rings=[]
   for i in range(res+1):
    a=pi*(.04+.919*i/res)
    row=[]
    for j in range(res+1):
     phi=pi*(.007+.986*j/res)
     row.append((s*.147*sin(a)*sin(phi),-.128-.143*sin(a)*cos(phi),.861-.137*cos(a)))
    rings.append(row)
   for h in (1,.923):
    for row in rings:
     for p in row:vs.append(plus((0,-.128,.861),scale(sub(p,(0,-.128,.861)),h)))
   step=(res+1)**2
   for i in range(res):
    for j in range(res):
     m=i*(res+1)+j
     f=(m,m+1,m+res+2,m+res+1)
     faces.extend([f,tuple(n+step for n in f[::-1])]);cols.extend(['Tangerine'if s>0 else 'Flag','Peach'])
   boundary=[i for i in range(res)]+[res+i*(res+1)for i in range(res)]+[res*(res+1)+i for i in range(res,0,-1)]+[j*(res+1)for j in range(res,0,-1)]
   for i,k in zip(boundary,boundary[1:]+boundary[:1]):faces.append((i,i+step,k+step,k));cols.append('Gold')
   b.raw(vs,[f if s>0 else f[::-1]for f in faces],cols,True)
   b.rod((s*.119,-.128,.719),(s*.119,-.128,.785),.022,.031,'Brass',ref=Y,bevel=.002)
   disk(b,(s*.119,-.128,.718),.017,.044,'Brass',Y)
   ship(b,n+'Tip',(s*.019,-.128,.996),'Top of the shell')
 return b
register('SnackTree',podtree)
schedule('SnackTree',dict(Peel=(0,1,'Spread the fruit shells.')),[
 ('WestPod','rotation.z','Peel',1.131),('EastPod','rotation.z','Peel',-1.131)],lambda t:dict(Peel=cliptime(t)),(5.7,-10.,4.5),.311)
def ribbon(l=False):
 b=Kit('RibbonBox',l)
 with fix(b,'PulleyStand'):
  footing(b,.919,.58,.063,paint='Teak2')
  for x in (-.324,.324):
   box(b,(x,.201,.529),.09,.089,.953,'Sea',.007)
   box(b,(x,.201,.116),.124,.13,.102,'Rim',.008)
   button(b,(x,.137,.135),SOUTH,.016)
  box(b,(0,.201,.994),.823,.09,.087,'Teak',.009)
  b.dowel((0,.057,.984),.017,.261,'Iron',Y,n=12)
  button(b,(0,-.074,.984),SOUTH,.035)
  arc(b,(0,0,.984),.189,.0094,0,pi,'Marker',SOUTH,24)
  disk(b,(-.189,.153,.503),.016,.862,'Dull',n=12)
  for z in (.108,.901):box(b,(-.256,.155,z),.169,.059,.054,'Walnut',.003)
 with b.part('Roller',(0,0,.984),note='Front drum. The webbing runs over a 189 mm pitch radius.'):
  wheel(b,(0,0,.984),.181,.063,Y,'Brass','Gold',6)
 with b.part('Rack',(-.189,0,.227),note='Snack shelf. Rides the vertical rear rod.'):
  squircle(b,(-.189,0,.195),.341,.245,.051,'Paint')
  disk(b,(-.189,-.015,.218),.116,.026,'Balsa')
  biscuit(b,(-.189,-.064,.228),.054,'Toffee')
  b.mount((-.189,.153,.203),.019,.035,.057,'Brass',n=12)
  b.rope([(-.321,0,.208),(-.293,0,.317),(-.189,0,.374),(-.083,0,.317),(-.057,0,.208)],.011,'Burlap',7,guide=Y)
  ship(b,'Sniff',(-.189,-.064,.257),'Snack position')
 with b.part('RedLoop',(.189,0,.709),note='Pull down to bring the biscuit into reach.'):
  disk(b,(.189,0,.7),.026,.056,'Brass')
  b.ring((.189,0,.602),.083,.015,'Flag',axis=Y)
  ship(b,'Tug',(.189,0,.521),'Lower edge of ring')
 for x,z,n in [(-.189,.368,'Shorten'),(.189,.706,'PayOut')]:
  with b.part(n,(x,0,.984),note='Scale from the crown, along Y.'):
   box(b,(x,0,(z+.985)/2),.015,.029,.985-z,'Marker',.001)
 return b
register('RibbonBox',ribbon)
schedule('RibbonBox',dict(Tug=(0,.403,'Pull length in metres.')),[
 ('RedLoop','position.y','Tug',-1),('Roller','rotation.z','Tug',-1/.189),('Rack','position.y','Tug'),('Shorten','scale.y','Tug',-1/.616),('PayOut','scale.y','Tug',1/.278)],lambda t:dict(Tug=.403*cliptime(t)),(4.,-10.,4.85),.425)
def barrel(l=False):
 b=Kit('TreasureLog',l)
 with fix(b,'Cradle'):
  footing(b,1.093,.756,.079)
  for x in (-.421,.421):
   plate(b,(x,0,.253),.46,.379,.085,'Teak',.045,X)
   disk(b,(x,0,.426),.105,.119,'Rim',X,n=14)
   for y in (-.179,.179):button(b,(1.11*x,y,.255),X if x>0 else WEST,.015)
  disk(b,(0,0,.426),.023,1.009,'Iron',X,12)
 with b.part('Drum',(0,0,.426),note='Pause at each of the four serving pockets.'):
  disk(b,(0,0,.426),.197,.683,'Walnut',X,n=16)
  for s in SIDES:
   disk(b,(s*.311,0,.426),.286,.067,'Sea',X,n=16)
   disk(b,(s*.338,0,.426),.294,.015,'Brass',X,n=16)
  for j in range(4):
   with b.at((0,0,.426),tilt=TAU*j/4):
    box(b,(0,0,.204),.607,.301,.035,'Balsa',.004)
    for y in (-.137,.137):box(b,(0,y,.244),.564,.032,.067,'Tangerine'if j==0 else'Teak2',.005)
    for x in (-.155,0,.155):biscuit(b,(x,0,.218),.053,'Teak' if j%2 else'Cork')
  ship(b,'Pocket',(0,-.225,.425),'One of four feeding pockets')
 return b
register('TreasureLog',barrel)
one('TreasureLog','Index','Drum','rotation.x',TAU,'Advance by a quarter-turn for each pocket.',curve=lambda t:sum(smooth((t-i*.25)/.153)for i in range(4))*.25,span=5.,eye=(6.51,-10.,5.2))
def bowlpins(l=False):
 b=Kit('KnockPins',l)
 with fix(b,'BowlingLane'):
  footing(b,.762,1.665,.062,paint='Teak2')
  for s in SIDES:
   box(b,(s*.336,0,.094),.048,1.611,.077,'Sea',.009)
   button(b,(s*.336,-.611,.133),UP,.014)
  for x in (-.208,-.116,.116,.208):box(b,(x,-.529,.062),.013,.378,.004,'Sail',.001)
  for x,y in ((-.119,.344),(0,.169),(.119,.344)):
   for s in SIDES:box(b,(x+.075*s,y,.097),.023,.058,.079,'Brass',.004)
   disk(b,(x,y,.123),.009,.167,'Iron',X,10)
 for i,(x,y)in enumerate(((-.119,.344),(0,.169),(.119,.344))):
  with b.part('Pin'+str(i+1),(x,y,.123),note='Hinged pin. A negative X angle tips it towards the back.'):
   b.turned([(.101,.029),(.135,.047),(.193,.063),(.261,.031),(.285,.028),(.316,.034),(.349,.046),(.387,.027),(.394,.013)],['Teak2','Cream','Cream','Flag','Cream','Flag','Cream','Cream'],10 if l else 16,(x,y),smooth=True)
   ship(b,'Head'+str(i+1),(x,y,.388),'Pin tip')
 with b.part('BowlingBall',(0,-.567,.165),note='Roll north and dock under the first fallen pin.'):
  bead(b,(0,-.567,.165),.1025,'Sea','Gold')
 return b
register('KnockPins',bowlpins)
def pins(t):
 return dict(Bowl=cliptime(t,.056,.47,.515,.885))
schedule('KnockPins',dict(Bowl=(0,1,'Push the rolling ball along its lane.')),[
 ('BowlingBall','position.z','Bowl',-.597),('BowlingBall','rotation.x','Bowl',-.597/.103)]+[('Pin'+str(i+1),'rotation.x','Bowl',-1.384,section)for i,section in enumerate(([.977,1],[.955,.991],[.981,1]))],pins,(6.4,-8.1,6.073),.277,4.)
def balance(l=False):
 b=Kit('WhiskerScale',l)
 with fix(b,'BalanceStand'):
  footing(b,.553,.51,.067,wood='Walnut')
  disk(b,(0,0,.134),.154,.137,'Brass')
  stake(b,(0,0,.171),.428,.048,'Teak')
  disk(b,(0,0,.577),.074,.072,'Rim')
  for s in SIDES:box(b,(0,.077*s,.631),.081,.036,.158,'Brass',.006)
  disk(b,(0,0,.681),.016,.205,'Iron',Y)
 with b.part('Beam',(0,0,.681),note='The pans counterrotate to remain horizontal.'):
  box(b,(0,0,.681),1.066,.08,.06,'Sea',.008)
  for s in SIDES:
   disk(b,(s*.499,0,.681),.046,.098,'Brass',Y)
   button(b,(s*.499,-.053,.681),SOUTH,.024)
  convex(b,(0,0,.743),[(-.04,-.037),(.04,-.037),(0,.146)],.027,'Flag')
 for s,n in ((-1,'Kibble'),(1,'Weights')):
  x=s*.499
  with b.part(n,(x,0,.681),'Beam','Suspended pan and cargo.'):
   for j in range(3):
    a=TAU*j/3
    cable(b,(x,0,.653),(x+.184*cos(a),.184*sin(a),.329),.006,'Dull')
   disk(b,(x,0,.291),.193,.033,'Teak2',n=18)
   b.mount((x,0,.319),.165,.201,.049,'Brass',n=18)
   if s<0:
    for i in (-1,0,1):biscuit(b,(x+.094*i,-.022,.303),.043)
   else:
    disk(b,(x,0,.354),.089,.101,'Iron',n=12)
    disk(b,(x,0,.409),.043,.045,'Gold',n=12)
   ship(b,n+'Contact',(x,-.08,.326),'Inside the pan')
 return b
register('WhiskerScale',balance)
schedule('WhiskerScale',dict(Weigh=(-.31,.31,'Tilt the beam, leaving each pan level.')),[
 ('Beam','rotation.z','Weigh'),('Weights','rotation.z','Weigh',-1),('Kibble','rotation.z','Weigh',-1)],
 lambda t:dict(Weigh=.289*sin(2*TAU*t)*(1-t*.77)),(4.26,-10.,4.72),.109,4.)
