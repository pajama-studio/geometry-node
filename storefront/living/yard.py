"""Small repairs outside the garden gate."""
from mending import *
def assemble(b,j):[birds,mower,barrow,cold,water,plant,hose,box,swing,rain][j](b)
def birds(b):
 b.plinth(.307,.274,.032,'Varnish',.018)
 b.plate((0,.112,.166),(.214,.021,.278),'Beech',.01,.003)
 for k in SIDES:
  b.plate((.101*k,0,.158),(.021,.223,.268),'Linden',.006,.003)
 b.plate((0,-.099,.111),(.203,.021,.174),'Beech',.007,.003)
 b.plate((0,-.099,.27),(.206,.021,.072),'Beech',.007,.003)
 b.sleeve((0,-.102,.199),.046,.062,.039,'TeaGreen',Y,.004)
 b.disc((0,-.106,.199),.047,.01,'Carbon',Y,bev=.002)
 b.dowel((0,-.148,.124),.012,.1,'Walnut',Y,.002)
 for k in SIDES:
  b.plate((.079*k,-.098,.212),(.056,.02,.103),'Beech',.01,.003)
  b.rod2((.087*k,-.109,.067),(.086*k,-.109,.115),.004,'Walnut')
  with b.local((0,.105*k,.2845),tip=90):b.fan([(-.111,0),(.111,0),(0,.067)],-.009,.009,'Beech'if k<0 else 'Linden')
  with b.split(hand(k)+'Roof',vz(.354),(.087*k,0,.143),-14 if k>0 else 0,Y,(.012,0,.004)if k>0 else Z,order=.46):
   with b.local(vz(.358),roll=32*k):
    b.chamfer((k*.093,0,0),(.18,.323,.028),'TeaGreen',.013,.005)
    for j in range(5):b.chamfer((k*.096,-.126+j*.063,.011),(.17,.059,.015),'LakePaint',.008,.003)
 with b.split('Capping',vz(.36),(.02,0,.218),order=.12):
  b.rod2((0,-.165,.36),(0,.165,.36),.021,'CopperLeaf')
def mower(b):
 for k in SIDES:
  x=.164*k
  b.rod2((x,0,.103),(x,.311,.497),.014,'LakePaint')
  b.rod2((x,.311,.496),(x,.319,.523),.015,'Brass')
  b.plate((x,-.008,.092),(.037,.219,.071),'LakePaint',.018,.006)
 b.dowel((0,.32,.521),.021,.402,'Walnut',X,.008)
 b.dowel(vz(.104),.016,.489,'Cast',X,.004)
 for k in SIDES:
  p=(.205*k,0,.104)
  with b.split(hand(k)+'Wheel',p,(.18*k,0,0),13 if k>0 else 0,Y,(.004,0,.0066)if k>0 else Z,order=.2):
   b.wheel(p,.104,X,'Carbon','Fire',.055)
 with b.split('BladeBar',vz(.104),(.0,-.188,.067),order=.74):
  b.dowel(vz(.104),.052,.309,'Cast',X,.005)
  for i in range(6):
   with b.local(vz(.104),tip=60*i):b.chamfer((0,.061,0),(.301,.031,.016),'Blade',.006,.002)
def barrow(b):
 p=(-.256,0,.113)
 b.dowel(p,.017,.226,'Cast',Y,.004)
 for k in SIDES:
  y=.081*k
  b.rod2((-.27,y,.109),(.417,y,.233),.018,'Walnut')
  b.rod2((.336,y,.219),(.436,y,.237),.021,'Carbon')
  b.rod2((.177,y,.176),(.203,y,.013),.014,'CopperLeaf')
  b.chamfer((.202,y,.011),(.066,.055,.022),'Cast',.01,.004)
 b.rod2((.201,.082,.028),(.201,-.082,.028),.012,'CopperLeaf')
 with b.split('Wheel',p,(0,-.241,.024),order=.32):b.wheel(p,.113,Y,'Carbon','Fox',.078,7)
 with b.split('Pan',(.118,.084,.209),(-.025,0,.177),-17,X,(.012,-.012,.002),.69):
  with b.local((0,0,.174),roll=-10):
   b.chamfer(vz(.021),(.378,.227,.046),'LakePaint',.044,.008)
   for k in SIDES:
    with b.local((0,.136*k,.097),tip=-19*k):b.chamfer(Z,(.442,.021,.185),'LakePaint',.009,.005)
    with b.local((.205*k,0,.091),roll=22*k):b.plate(Z,(.021,.302,.172),'TeaGreen',.01,.005)
    b.rod2((-.248,.163*k,.182),(.245,.163*k,.182),.011,'CopperLeaf')
    b.rod2((.241*k,-.165,.182),(.241*k,.165,.182),.011,'CopperLeaf')
def cold(b):
 b.plinth(.644,.407,.033,'Walnut',.016)
 for k in SIDES:
  b.chamfer((0,.184*k,.083+.022*k),(.638,.022,.142+.043*k),'Beech',.01,.004)
  b.chamfer((.302*k,0,.086),(.024,.382,.133),'Beech',.009,.004)
 b.chamfer(vz(.032),(.58,.342,.023),'Snuff',.03,.005)
 for j in range(6):
  with b.local((-.23+(j%3)*.222,-.083+(j//3)*.164,.042)):
   for k in range(4):
    with b.local(Z,yaw=k*93+j*9):b.leaf(Z,(.056,0,.037+.024*(k%2)),.023,'Leaf'if k%2 else 'Celery',UP,.012)
 for k in SIDES:
  p=(k*.155,.186,.197)
  b.dowel(p,.014,.169,'Tarnish',X,.002)
  with b.split(hand(k)+'Sash',p,(.074*k,0,.202),-22 if k==-1 else 0,X,order=.31):
   with b.local(p,tip=12.2):
    b.chamfer((0,-.187,0),(.281,.348,.011),'Glazing',.004,.001)
    for a in SIDES:
     b.chamfer((.136*a,-.183,0),(.021,.375,.03),'TeaGreen',.005,.003)
     b.chamfer((0,-.184+.175*a,0),(.267,.021,.032),'TeaGreen',.005,.003)
    b.dowel((0,-.349,.018),.009,.084,'Brass',X,.002)
def water(b):
 b.lathe(Z,[(0,.104),(.012,.124),(.021,.123),(.194,.113),(.202,.119),(.214,.119),(.217,.108),(.023,.112)],['Tarnish','Gold','TeaGreen','LakePaint','Brass','Brass','Cast','Cast'],seal=False)
 b.dowel(vz(.013),.111,.016,'Tarnish',UP,.003)
 b.arc((.101,0,.114),X,UP,.128,.088,.013,'LakePaint',-94,93,19)
 b.arc(vz(.193),X,UP,.112,.112,.009,'Tarnish',0,180,21)
 b.arc(vz(.193),X,UP,.111,.111,.016,'Walnut',61,119,10)
 p=(-.26,0,.194)
 with b.split('Spout',(-.119,0,.056),(-.106,0,.086),order=.58):
  b.rod2((-.089,0,.034),p,.039,'LakePaint',.017)
  b.rod2((-.088,0,.147),(-.203,0,.132),.008,'Cast')
 with b.split('Rose',p,(-.191,0,.185),-74,Y,order=.16):
  with b.local(p,roll=-43):
   b.dowel(Z,.021,.05,'Tarnish',UP,.005)
   b.lathe(vz(.018),[(0,.017),(.039,.068),(.053,.074),(.056,.068)],'CopperLeaf')
   b.dowel(vz(.072),.062,.011,'Gold',UP,.003)
   for u,v in circ(9):b.dowel((.041*u,.041*v,.078),.005,.003,'Carbon',UP,.001)
def plant(b):
 b.plinth(.287,.249,.042,'Cast',.036)
 b.dowel((.098,0,.179),.019,.319,'Cast',UP,.003)
 b.arc((-.062,0,.31),X,UP,.163,.149,.014,'CopperLeaf',-88,1,19)
 b.rod2((-.061,0,.159),(-.061,0,.326),.013,'Cast')
 for i,(name,h) in enumerate([('Shelf',.118),('Planter',.3)]):
  with b.split(name,(.095,0,.318),(0,0,h),-22,Y,order=.66 if not i else .11):
   if not i:
    b.dowel((-.021,0,.326),.137,.027,'Varnish',UP,.006)
    b.dowel((-.021,0,.314),.11,.017,'Beech',UP,.004)
   else:
    with b.local((-.021,0,.337)):
     b.lathe(Z,[(0,.061),(.021,.062),(.124,.083),(.128,.09),(.154,.091),(.159,.079)],['Whistle','Fox','Fire','Fox','Fire'])
     b.dowel(vz(.159),.077,.013,'Walnut',UP,.003)
     for j in range(8):
      with b.local(vz(.16),yaw=j*137.5):b.leaf(Z,(.074+.012*(j%4),0,.083+.033*(j%3)),.033,'TeaGreen'if j%3 else'Celery',UP,.018)
def hose(b):
 for k in SIDES:
  b.chamfer((0,.131*k,.014),(.352,.046,.028),'Cast',.014,.003)
  for j in SIDES:b.rod2((j*.131,.131*k,.023),(0,.131*k,.216),.014,'Cast')
 b.dowel(vz(.21),.022,.339,'Blade',Y,.003)
 b.dowel(vz(.21),.081,.197,'LakePaint',Y,.007)
 b.rope([(.095*cos(a),-.08+a*.00461,.21+.095*sin(a))for a in graded(0,5.5*TAU,b.lod(153,85,73))],.012,'Celluloid',8)
 b.dowel((-.091,.074,.212),.017,.068,'Tarnish',UP,.004)
 for k in SIDES:
  p=(0,k*.104,.21)
  with b.split(hand(k)+'Flange',p,(.02*k,.195*k,0),9 if k<0 else 0,X,order=.61):
   b.sleeve(p,.112,.152,.023,'LakePaint',Y,.005)
   for a,c in circ(6):b.rod2((.019*a,k*.104,.21+.019*c),(.124*a,k*.104,.21+.124*c),.011,'TeaGreen')
   b.dowel(p,.034,.031,'CopperLeaf',Y,.004)
 with b.split('Handle',(0,-.157,.21),(.019,-.28,.027),order=.22):
  b.plate((0,-.163,.25),(.031,.021,.113),'Brass',.011,.004)
  b.dowel((0,-.192,.294),.018,.069,'Walnut',Y,.003)
def box(b):
 b.plinth(.332,.203,.032,'Walnut',.015)
 b.chamfer(vz(.104),(.314,.189,.164),'Beech',.012,.006)
 for j in range(2):
  z=.064+.08*j
  with b.split(['Bottom','Top'][j]+'Drawer',(-.124,-.104,z),(.029*j,-.146-j*.086,.046*j),7*j,Y,(.002*j,-.031*j,0),.6 if not j else .2):
   b.chamfer((0,-.075,z),(.259,.137,.052),'Walnut',.013,.005)
   b.plate((0,-.14,z),(.289,.019,.072),'Varnish'if j else 'LakePaint',.008,.003)
   b.knob((0,-.149,z),.016,'Brass',(0,-1,0))
 b.chamfer(vz(.196),(.331,.211,.031),'Walnut',.013,.004)
 for k in SIDES:
  b.dowel((k*.083,0,.238),.044,.063,'Fox',UP,.005)
  b.dowel((k*.083,0,.269),.049,.019,'Whistle',UP,.004)
  b.dowel((k*.083,0,.278),.038,.006,'Snuff',UP,.001)
def swing(b):
 for k in SIDES:
  x=k*.31
  b.chamfer((x,0,.024),(.072,.454,.048),'Walnut',.013,.006)
  for j in SIDES:b.rod2((x,j*.187,.036),(x,0,.581),.022,'Beech')
 b.dowel(vz(.585),.032,.754,'TeaGreen',X,.006)
 for k in SIDES:b.loop((.22*k,0,.587),.038,.009,'Brass',Y)
 with b.split('Seat',(-.215,0,.205),(.007,-.207,.091),12,Y,order=.87):
  b.chamfer(vz(.19),(.51,.213,.038),'Beech',.014,.004)
  b.plate((0,.093,.253),(.514,.026,.133),'TeaGreen',.019,.003)
 for k in SIDES:
  with b.split(hand(k)+'Rope',(.22*k,0,.585),(.253*k,-.039,.125),0,Y,order=.15):
   if k>0:b.motion('RightRope',size=lambda t:(1,1,1+.231*(1-cut(repairtime(t),.07,.199))))
   for u in SIDES:b.rod2((.22*k,0,.565),(.22*k,.085*u,.19),.006,'Twine')
   b.disc((.22*k,0,.579),.021,.085,'CopperLeaf',UP,bev=.004)
def rain(b):
 b.lathe(Z,[(0,.106),(.021,.123),(.105,.14),(.185,.144),(.29,.128),(.322,.126),(.326,.113),(.277,.108),(.157,.13),(.028,.112)],'Beech',seal=False)
 b.dowel(vz(.017),.119,.028,'Walnut',UP,.005)
 for z,r in[(.048,.133),(.157,.148),(.273,.137)]:b.sleeve(vz(z),r-.014,r,.029,'Cast',UP,.004)
 for a,v in circ(15):b.rodcurve([(.123*a,.123*v,.021),(.148*a,.148*v,.121),(.147*a,.147*v,.184),(.126*a,.126*v,.319)],.0017,'Varnish',9)
 b.dowel((0,-.132,.099),.023,.061,'Tarnish',Y,.003)
 with b.split('Spigot',(0,-.155,.099),(.082,-.115,.053),68,Y,(0,-.003,0),.38):
  b.dowel((0,-.173,.099),.018,.087,'Brass',Y,.003)
  b.rodcurve([(0,-.192,.099),(0,-.237,.099),(0,-.23,.071),(0,-.23,.048)],.011,'CopperLeaf',13)
  b.dowel((0,-.181,.123),.009,.048,'Brass',UP,.002)
  b.dowel((0,-.181,.147),.008,.062,'Fire',X,.002)
 with b.split('Cover',vz(.329),vz(.141),order=.54):
  b.dowel(vz(.331),.134,.019,'Walnut',UP,.005)
  b.strap((-.048,0,.336),(.048,0,.336),.041,.008,'Cast')

