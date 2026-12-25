"""The work table, fixed guides, weighing mechanism and inspection lamp."""
from factory import *
def assemble(b,j):[sorter,scales,fork,callipers,inspect][j](b)
def sorter(b):
 plain(b,.6,c='IronDark',long=True)
 for k in SIDES:
  x=k*.36
  b.disc((x,0,.729),.036,1.745,'Steel',Y,bev=.005)
  for q in SIDES:
   c='BlueTin'if q>0 else'EnamelRed'
   b.plate((x,.841*q,.765),(.181,.146,.267),c,.055,.01)
   b.disc((x,.912*q,.733),.052,.053,'Brass',Y,bev=.008)
  y=k*.859;c='BlueTin'if k>0 else'EnamelRed'
  b.chamfer((0,y,.751),(.652,.126,.172),c,.04,.01)
  b.plate((0,y,.927),(.338,.091,.241),c,.105,.01)
  b.disc((0,y,.941),.092,.11,'Gold',Y,bev=.011)
  b.disc((0,y,.941),.071,.131,c,Y,bev=.01)
 b.plate((0,0,.689),(.167,1.689,.057),'Bronze',.021,.005)
 # The builder can reverse the slide to visit the red gate.
 with b.link('SortDeck',Z,move=lambda t:(0,.36*arc(t),0)):
  b.chamfer((0,0,.827),(1.169,.713,.066),'WallGreen',.067,.009)
  for k in SIDES:
   b.dowel((k*.36,0,.745),.066,.426,'Bronze',Y,.008)
   for q in SIDES:b.disc((k*.36,q*.216,.745),.054,.03,'IronDark',Y,bev=.005)
   b.chamfer((0,k*.309,.867),(1.002,.044,.039),'Brass',.019,.007)
   for q in SIDES:b.disc((.463*q,k*.309,.886),.016,.017,'Steel',UP,bev=.004)
  for side in SIDES:b.arc((0,0,.858),X,(0,side,0),.241,.241,.007,'HoneyGold',57,123,b.lod(18,10,8))
def scales(b):
 plain(b,.4,c='EnamelRed',long=True)
 post(b,0,.769,1.716,w=.245,c='Cobalt')
 for q in SIDES:
  b.rod2((q*.437,.754,.714),(q*.119,.754,1.279),.039,'Brass')
  b.chamfer((q*.44,.769,.716),(.136,.177,.109),'Cobalt',.031)
 x=0;y=.531;z=1.682
 b.disc((0,.688,z),.192,.331,'CopperTrim',Y,bev=.024)
 dial(b,(x,y,z),.471,'EnamelRed',25)
 for k in SIDES:
  b.disc((x+k*.399,y,z-.25),.049,.147,'Gunmetal',Y,bev=.009)
  b.fasten((x+k*.399,y-.074,z-.25),.029,'Gold')
 b.plate((0,.449,1.552),(.245,.028,.058),'CopperTrim',.021)
 b.disc((0,.436,z),.046,.127,'IronDark',Y,bev=.006)
 with b.link('ScaleHand',(0,.393,z),lambda t:-113+182*arc(t),Y):
  needle(b,0,.393,z,.322,'EnamelRed')
 for k in SIDES:
  b.disc((.227*k,0,.694),.082,.095,'Bronze',UP,bev=.009)
  b.rope([(.227*k+.09*cos(a),.09*sin(a),.677+.00325*a)for a in graded(0,3.2*TAU,b.lod(82,44,37))],.0075,'Gold')
 with b.link('WeighPan',Z,move=lambda t:(0,0,-.044*arc(t))):
  for k in SIDES:b.dowel((k*.227,0,.779),.043,.117,'Steel',UP,.009)
  b.chamfer((0,0,.837),(.779,.868,.046),'Brass',.111,.009)
  b.chamfer((0,0,.811),(.677,.861,.029),'Cobalt',.093,.007)
  for side in SIDES:b.arc((0,0,.858),X,(0,side,0),.274,.274,.006,'IronDark',53,127,b.lod(18,10,8))
def fork(b):
 plain(b,.4,c='Bottle',long=True)
 for k in SIDES:
  x=.267*k
  b.chamfer((x,.781,1.471),(.102,.122,1.644),'Gunmetal',.023,.008)
  b.disc((x,.638,1.444),.041,1.547,'Steel',UP,bev=.006)
  for h in (.707,2.176):
   b.chamfer((x,.732,h),(.199,.327,.106),'PorcelainBlue',.04,.011)
   b.dowel((x,.638,h+.01),.061,.057,'Gold',UP,.008)
  b.chamfer((x,.771,2.295),(.113,.139,.049),'Brass',.026)
 b.chamfer((0,.812,2.237),(.706,.164,.088),'Gunmetal',.02)
 b.block((0,.886,1.559),(.107,.083,1.354),'Bronze',.008)
 for i in range(19):
  b.chamfer((0,.856,1.0365+.061*i),(.119,.057,.016),'Gold'if i%3 else'EnamelRed',.012,.003)
 # A visible chain return at the back of the column.
 for x in [-.137,.137]:
  b.dowel((x,.803,1.45),.016,1.617,'IronDark',UP)
 with b.link('Forks',Z,move=lambda t:(0,0,.723*arc(t))):
  b.chamfer((0,0,.844),(.764,.836,.032),'Nut',.036,.006)
  b.chamfer((0,.587,.961),(.695,.081,.39),'PorcelainBlue',.035,.009)
  for k in SIDES:
   x=k*.267
   b.dowel((x,.634,.961),.079,.326,'CopperTrim',UP,.013)
   b.chamfer((x,.101,.801),(.112,1.026,.071),'PoppyPaint',.047,.01)
   b.chamfer((x,.521,.952),(.109,.089,.311),'PoppyPaint',.022,.01)
   b.rod2((x,.519,1.081),(x,.273,.812),.019,'Gold')
   b.fasten((x,.465,1.066),.027)
  ax=(0,.737,1.067)
  for k in SIDES:b.plate((.091*k,.672,1.063),(.05,.168,.097),'IronDark',.017,.005)
  with b.link('HoistGear',ax,lambda t:-.723*arc(t)/(.61/TAU)/DEG,X):
   b.disc(ax,.079,.104,'CopperTrim',X,bev=.009)
   b.disc(ax,.031,.235,'IronDark',X,bev=.004)
   for j in range(10):
    with b.local(ax,tip=j*36):b.block((0,.087,0),(.099,.036,.017),'Brass',.005)
 b.block((-.476,.719,1.617),(.141,.069,1.048),'ShellPaint',.014)
 for i in range(17):
  b.block((-.456,.679,1.179+.053*i),(.098 if i%4==0 else .055,.016,.014),'EnamelRed'if i%4==0 else 'Gunmetal',.003)
 b.rod2((-.23,.765,1.999),(-.51,.758,1.999),.05,'Bottle')
def callipers(b):
 plain(b,0,c='WallGreen',long=True)
 # Both jaws share one centre shaft. A short straight extension on each tip holds the tin without intercepting the rollers.
 y=.066;z=1.849
 post(b,0,.779,z+.123,c='EnamelRed',w=.207)
 b.plate((0,.47,z),(.173,.714,.237),'EnamelRed',.051,.014)
 b.disc((0,.034,z),.069,.401,'Bronze',Y,bev=.009)
 b.disc((0,.281,z),.324,.069,'Bottle',Y,bev=.011)
 for j in range(17):
  a=(-52+j*6.5)*DEG
  b.rod2((.24*sin(a),.239,z+.24*cos(a)),(.297*sin(a),.239,z+.297*cos(a)),.009 if j%2 else .014,'PearlPaint')
 for k in SIDES:
  y=k*.06
  p=(0,y,z)
  with b.link('Jaw'+pos(k),p,lambda t,k=k:-k*18*(1-arc(t)),Y):
   b.disc(p,.108,.093,'Gold',Y,bev=.009)
   b.rod2((0,y,z),(.327*k,y,1.379),.057,'Brass')
   b.rodcurve([(.299*k,y,1.411),(.365*k,y,1.273),(.364*k,y,1.031),(.245*k,y,.969)],.042,'Brass',b.lod(16,9,7))
   b.plate((k*.267,y,.971),(.112,.111,.108),'IronDark',.031,.008)
   b.disc((k*.327,y,1.369),.072,.111,'CopperTrim',Y,bev=.01)
   b.fasten((k*.327,y-.06,1.369),.035,'ShellPaint')
   b.rod2((0,y,z),(-.111*k,y,z+.245),.021,'EnamelRed')
 b.disc((0,-.167,z),.091,.065,'IronDark',Y,bev=.01)
 b.fasten((0,-.201,z),.047,'Brass')
def inspect(b):
 plain(b,c='Bottle',long=True)
 p=(-.529,.727,1.504)
 post(b,p[0],p[1],1.562,w=.195,c='CopperTrim')
 b.dowel(p,.124,.18,'IronDark',UP,.011)
 b.dowel((p[0],p[1],1.632),.068,.215,'Gold',UP,.008)
 with b.link('SwingArm',p,lambda t:26-41*arc(t),UP):
  q=(.0,0,1.903)
  for k in SIDES:
   b.mount2((p[0]+.082*k,p[1]+.056*k,1.665),(.072*k,.052*k,1.919),.025,'Brass','Steel')
  b.disc((p[0],p[1],1.675),.046,.287,'Bottle',(.82,.58,0),bev=.008)
  b.disc(q,.065,.247,'Bottle',(.82,.58,0),bev=.009)
  b.rodcurve([(-.543,.725,1.691),(-.397,.36,2.06),(-.196,.295,2.066),(0,0,1.956)],.015,'IronDark',b.lod(20,9,7))
  b.disc((0,0,1.881),.092,.163,'Brass',UP,bev=.012)
  # Double wall with a warm inner lining and a round, rolled lip.
  b.lathe(pad(1.52),[(.0,.261),(.01,.269),(.034,.266),(.041,.251),(.11,.239),(.18,.215),(.251,.168),(.29,.117),(.306,.072),(.306,.037),(.289,.039),(.278,.098),(.236,.151),(.164,.195),(.103,.22),(.036,.232),(.012,.237),(.0,.245)],['Gold','Gold','CopperTrim']+['EnamelRed']*6+['ShellPaint']*8+['Gold'],seal=False)
  b.dowel((0,0,1.743),.073,.121,'IronDark',UP,.011)
  b.oval((0,0,1.59),(.099,.099,.147),'LightBulb')
  b.light('LampPool',(0,0,1.406),2.4,(1,.629,.316),1.97,parent='SwingArm')

