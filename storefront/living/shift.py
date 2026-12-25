"""The line's last shift. All figures are wooden and brass automata."""
from factory import *
def assemble(b,j):[count,signal,tea,pump,finch][j](b)
def count(b):
 plain(b,long=True)
 p=(0,.439,1.748)
 for k in SIDES:
  post(b,.449*k,.742,1.653,c='Bottle',w=.124)
 b.plate((0,.754,1.691),(1.134,.155,.232),'Bottle',.077,.019)
 b.disc((0,.541,1.748),.073,.561,'Steel',Y,bev=.009)
 b.disc((0,.531,1.748),.61,.145,'CopperTrim',Y,bev=.019)
 b.disc(p,.59,.086,'ShellPaint',Y,bev=.013)
 # Ten miniature painted counters, each made from strokes on the vitreous dial.
 for i,t in enumerate(['abcdef','bc','abdeg','abcdg','fgbc','afgcd','afgecd','abc','abcdefg','abcdfg']):
  a=i*TAU/10
  x=.454*sin(a);z=1.748+.454*cos(a)
  for j in t:
   dx=0 if j in 'adg'else .032 if j in 'bc'else -.032
   dz=.063 if j=='a'else -.063 if j=='d'else 0 if j=='g'else .0315 if j in 'bf'else -.0315
   b.plate((x+dx,.395,z+dz),(.041 if dx==0 else .017,.018,.017 if dx==0 else .041),'IronDark'if i!=0 else 'EnamelRed',.008)
  b.disc((.546*sin(a),.388,1.748+.546*cos(a)),.024,.027,'Brass',Y,bev=.006)
 for i in range(10):
  a=(i+.5)*TAU/10
  b.disc((.328*sin(a),.395,1.748+.328*cos(a)),.011,.02,'Cobalt',Y,bev=.002)
 def tick(t):
  return sum(smooth((t-(j+.38)/10)/.044)*36 for j in range(10))
 b.steps=192
 with b.link('TallyHand',(0,.322,p[2]),tick,Y):
  h=p[2]
  b.plate((0,.32,h+.076),(.062,.066,.589),'EnamelRed',.029,.007)
  b.disc((0,.32,h-.196),.081,.074,'EnamelRed',Y,bev=.008)
  b.disc((0,.287,h-.196),.046,.035,'Gold',Y,bev=.009)
  b.disc((0,.328,h),.126,.153,'Bottle',Y,bev=.011)
  jewel(b,(0,.239,h),.092)
def signal(b):
 plain(b,c='Cobalt',long=True)
 b.chamfer((0,.754,1.161),(.758,.277,1.037),'EnamelRed',.069,.013)
 b.plate((0,.693,1.256),(.632,.192,.593),'CopperTrim',.079,.008)
 b.plate((0,.659,1.259),(.514,.104,.451),'Bottle',.065,.013)
 for j in range(5):b.plate((0,.589,1.105+.071*j),(.327,.043,.032),'Gunmetal',.014,.005)
 b.chamfer((0,.654,1.618),(.873,.617,.146),'BlueTin',.094,.012)
 b.chamfer((0,.651,1.673),(.833,.588,.064),'Gold',.093,.01)
 b.lathe((0,.471,1.681),[(0,.203),(.079,.227),(.104,.205),(.263,.188),(.392,.243),(.439,.224),(.465,.107)],['IronDark','Brass','Bottle','Bottle','MintPaint','Inlet'])
 b.disc((0,.471,2.156),.12,.067,'Gold',UP,bev=.01)
 for j in range(3):b.disc((0,.256+j*.009,2.046-.098*j),.026,.074,'Gold',Y,bev=.006)
 with b.link('Lookout',(0,.47,2.124),lambda t:-21+40*arc(t,.18,.415,.61,.801),UP):
  b.disc((0,.47,2.191),.074,.17,'Gunmetal',UP,bev=.009)
  for k in SIDES:
   b.disc((k*.218,.474,2.336),.096,.086,'CopperTrim',X,bev=.015)
   b.disc((k*.256,.474,2.336),.049,.035,'Gold',X,bev=.008)
  b.oval((0,.47,2.332),(.228,.207,.209),'AshBoard')
  for k in SIDES:
   b.oval((k*.085,.286,2.345),(.031,.03,.052),'Inlet')
   b.peb((k*.087-.003,.26,2.361),.01,'PearlPaint')
   b.rod2((k*.035,.276,2.282),(k*.133,.307,2.247),.039,'DarkWood',.014)
  b.oval((0,.246,2.306),(.057,.073,.054),'CopperTrim')
  b.lathe((0,.47,2.464),[(0,.187),(.041,.211),(.082,.216),(.121,.252),(.169,.246),(.189,.19)],['IronDark','Gold','Cobalt','BlueTin','Cobalt'])
  b.chamfer((0,.297,2.49),(.304,.299,.037),'Gunmetal',.121,.006)
  b.disc((0,.248,2.564),.048,.054,'Brass',Y,bev=.006)
 # One mechanical elbow is fixed. The right spindle lifts the stop disc.
 for k in SIDES:
  x=k*.245;z=2.076
  b.disc((x,.472,z),.092,.222,'Brass',Y,bev=.009)
  b.disc((x,.393,z),.113,.125,'CopperTrim',Y,bev=.014)
 b.rod2((-.239,.365,2.079),(-.409,.297,1.864),.071,'MintPaint')
 b.oval((-.408,.295,1.853),.074,'Brass')
 b.rod2((-.409,.297,1.853),(-.253,.257,1.819),.046,'Bottle')
 b.oval((-.242,.249,1.824),(.061,.057,.056),'Gold')
 with b.link('ClearToGo',(.245,.331,2.076),lambda t:49-96*arc(t,.126,.319,.682,.92),Y):
  b.disc((.245,.319,2.076),.092,.082,'Bottle',Y,bev=.009)
  b.plate((.388,.315,2.076),(.399,.115,.139),'MintPaint',.063,.009)
  b.disc((.578,.315,2.076),.071,.136,'Brass',Y,bev=.009)
  b.rod2((.575,.316,2.076),(.921,.316,2.076),.028,'DarkWood')
  b.disc((.914,.316,2.076),.167,.063,'ShellPaint',Y,bev=.014)
  b.disc((.914,.316,2.076),.14,.076,'EnamelRed',Y,bev=.013)
  for k in SIDES:b.chamfer((.915,.316+.038*k,2.075),(.183,.012,.04),'PearlPaint',.006,.003)
def tea(b):
 plain(b,long=True)
 x=-.237;y=.157
 for k in SIDES:post(b,k*.644,.709,2.211,c='EnamelRed',w=.159)
 b.plate((0,.706,2.178),(1.584,.211,.212),'EnamelRed',.083,.011)
 b.chamfer((x,.382,2.188),(.226,.828,.137),'Bottle',.041,.011)
 b.dowel((x,y,2.181),.091,.368,'Brass',UP,.009)
 b.oval((x,y,2.391),.099,'CopperTrim')
 # One continuous rolled lip, hollow sound bowl and inner clapper.
 b.lathe((x,y,1.389),[(0,.347),(.009,.366),(.027,.378),(.057,.377),(.079,.343),(.143,.293),(.253,.256),(.408,.232),(.51,.201),(.567,.15),(.592,.093),(.631,.079),(.643,.115),(.709,.106),(.726,.061),(.709,.024),(.594,.034),(.561,.072),(.521,.139),(.431,.183),(.305,.201),(.213,.218),(.132,.25),(.057,.305),(.025,.319),(.0,.331)],['Brass']*4+['Gold']*2+['Brass']*5+['CopperTrim']*4+['Nut']*10+['Brass'],seal=False)
 b.dowel((x,y,1.682),.029,.74,'IronDark',UP,.005)
 b.oval((x,y,1.322),.109,'IronDark')
 b.dowel((.389,.409,1.974),.069,.548,'CopperTrim',Y,.009)
 b.rod2((.389,.696,2.178),(.389,.692,1.932),.074,'Brass')
 with b.link('BellHammer',(.389,y,1.974),lambda t:-27+27*max(peak(t,.406,.201),peak(t,.649,.156)),Y):
  b.dowel((.389,y,1.974),.116,.168,'Bottle',Y,.009)
  b.rod2((.389,y,1.974),(.24,y,1.419),.038,'DarkWood')
  b.oval((.242,y,1.421),(.097,.109,.103),'CopperTrim')
  b.fasten((.389,.068,1.974),.056)
def pump(b):
 plain(b,long=True)
 for k in SIDES:
  x=.608*k
  post(b,x,.749,1.156,c='Cobalt',w=.206)
 b.dowel((0,.738,1.182),.165,1.598,'Cobalt',X,.047)
 for k in SIDES:b.dowel((k*.554,.738,1.182),.176,.093,'Brass',X,.016)
 p=(-.435,.691,1.81)
 b.rodcurve([(-.478,.745,1.22),(-.478,.745,1.342),(-.436,.691,1.463),p],.044,'CopperTrim',12)
 dial(b,p,.333,'Bottle')
 b.disc((p[0],.617,p[2]),.078,.106,'Gold',Y,bev=.008)
 def air(t):return cycle(t,2)
 with b.link('Pressure',(p[0],.567,p[2]),lambda t:-68+134*air(t),Y):
  needle(b,p[0],.557,p[2],.236)
 x=.398;y=.694
 b.lathe((x,y,1.27),[(0,.114),(.077,.145),(.127,.158),(.207,.154),(.23,.139),(.573,.139),(.591,.164),(.668,.164),(.683,.141),(.722,.093)],['Bronze','Bronze','Brass','CopperTrim','EnamelRed','Brass','Brass','Gunmetal','CopperTrim'])
 for a,c in circ(6):
  b.dowel((x+.149*a,y+.149*c,1.67),.013,.565,'Steel',UP,.003)
  b.dowel((x+.149*a,y+.149*c,1.947),.024,.043,'Brass',UP,.005)
 b.rodcurve([(x-.095,.696,1.47),(.233,.681,1.767),(-.046,.717,1.311),(-.434,.744,1.32)],.034,'CopperTrim',19)
 with b.link('Plunger',Z,move=lambda t:(0,0,-.358*air(t))):
  b.dowel((x,y,2.204),.048,.562,'Steel',UP,.008)
  b.dowel((x,y,2.481),.083,.106,'Gunmetal',UP,.014)
  b.dowel((x,y,2.573),.058,.621,'Linseed',X,.019)
  for k in SIDES:b.dowel((x+.246*k,y,2.573),.063,.039,'Brass',X,.004)
def finch(b):
 plain(b,c='Cobalt',long=True)
 p=(.568,0,1.448)
 for k in SIDES:
  post(b,p[0],.703*k,1.512,c='Bottle',w=.163)
  b.disc((p[0],.695*k,p[2]),.132,.171,'Brass',Y,bev=.012)
 b.disc(p,.028,1.6,'Steel',Y,bev=.005)
 with b.link('BrassFinch',p,lambda t:43-43*arc(t),Y):
  b.oval((.519,0,1.457),(.296,.224,.205),'HoneyGold')
  b.oval((.484,0,1.375),(.231,.195,.151),'ShellPaint')
  b.oval((.239,0,1.298),(.172,.167,.162),'EnamelRed')
  for k in SIDES:
   b.oval((.149,k*.129,1.306),(.052,.034,.051),'ShellPaint')
   b.oval((.134,k*.151,1.299),(.027,.019,.029),'Inlet')
   b.oval((.129,k*.168,1.312),.008,'PearlPaint')
   b.oval((.541,k*.194,1.463),(.209,.079,.135),'Bottle')
   for i in range(3):
    with b.local((.631+.047*i,k*(.209-.011*i),1.397+.046*i),roll=-12):
     b.oval(Z,(.116,.043,.032),'MintPaint')
  for k in SIDES:
   b.disc((.568,.266*k,1.448),.072,.059,'CopperTrim',Y,bev=.009)
   b.disc((.568,.301*k,1.448),.061,.038,'Brass',Y,bev=.01)
  b.rod2((.153,0,1.223),(.032,0,1.031),.074,'CopperTrim',.009,18)
  with b.link('Tail',(.726,0,1.5),lambda t:7+15*beat(t,2),Y):
   for i in range(3):
    with b.local((.895,.081*(i-1),1.502),yaw=15*(i-1),roll=-13+5*i):
     b.oval(Z,(.201,.064,.047),'EnamelRed'if i==1 else 'CopperTrim')
  with b.link('ClockKey',(.521,0,1.63),lambda t:360*t,UP):
   b.disc((.521,0,1.683),.026,.123,'Brass',UP,bev=.004)
   for k in SIDES:b.loop((.521+.069*k,0,1.75),.052,.014,'Brass',Y)

