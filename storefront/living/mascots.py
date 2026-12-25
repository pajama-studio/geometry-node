"""Small animals for a sill or a shop counter."""
from art import *
def button_eye(b,p,s=1,m='Coffee'):
 with b.local(p,s=s):
  b.oval(Z,(.031,.021,.039),m)
  if not b.far:b.peb((-.009,-.019,.014),(.009,.006,.01),'Oyster')
def pet_head(b,p,animal='cat',m='Ginger',s=1,look=0,yaw=0,ears=None):
 with b.local(p,s=s,roll=look,yaw=yaw):
  b.oval(Z,(.239,.197,.208),m,n=b.lod(22,13,9))
  snub='Cream'
  if animal=='rabbit':
   for side in SIDES:
    with b.local((side*.109,.016,.125),roll=side*14):
     b.oval((0,0,.15),(.078,.054,.207),m)
     b.oval((0,-.034,.159),(.042,.026,.161),'Ear')
  elif animal=='mouse' or animal=='hamster':
   for side in SIDES:
    b.oval((side*.164,.021,.148),(.091,.05,.098),m)
    b.oval((side*.164,-.012,.148),(.065,.023,.07),'Ear')
  elif animal=='dog':
   for side in SIDES:
    with b.local((side*.204,.003,.093),roll=-side*19):
     b.oval((0,-.017,-.074),(.081,.084,.164),'Chocolate')
  elif animal=='owl':
   for side in SIDES:
    b.oval((side*.09,-.139,.035),(.111,.073,.108),'Cream')
    b.oval((side*.092,-.186,.035),(.074,.041,.079),'Amber')
    button_eye(b,(side*.091,-.222,.038),1.23)
   b.rod2((0,-.205,-.005),(0,-.251,-.079),.039,'Tangerine',.003)
   return
  else:
   for side in SIDES:
    with b.local((side*.144,.007,.119),roll=side*20):
     b.lathe(Z,[(-.061,.093),(.01,.097),(.143,.023),(.154,.012)],m,n=b.lod(12,8,5))
     b.lathe((0,-.045,.02),[(0,.051),(.016,.041),(.098,.006)],'Ear',n=b.lod(10,7,5))
   if b.detail:
    for j in [-1,0,1]:
     with b.local((j*.057,-.115,.136),roll=-j*11,tip=-31):
      b.oval(Z,(.016,.019,.064),'Cinnamon' if m=='Ginger' else 'Honey')
  for side in SIDES:
   b.oval((side*.042,-.165,-.055),(.074,.051,.065),snub)
   button_eye(b,(side*.097,-.179,.024),.96)
  b.peb((0,-.216,-.024),(.029,.021,.018),'Coffee' if animal=='dog' else 'Wine')
  if b.detail:
   for side in SIDES:
    if animal=='cat':
     for j in [0,1]:b.bend([(side*.073,-.201,-.048-j*.016),(side*.17,-.215,-.027-j*.039),(side*.26,-.211,-.009-j*.05)],[.0036,.003,.0013],'Cream',5)
    b.arc((side*.014,-.214,-.041),X,UP,.014,.01,.003,'Coffee',180,352,5)
def sit(b,p,animal='cat',m='Ginger',s=1,active='Nose',reach=False,yaw=0):
 with b.local(p,s=s,yaw=yaw):
  b.lathe((0,.052,0),[(0,.137),(.033,.167),(.135,.204),(.223,.183),(.364,.139),(.467,.147),(.533,.109)],m)
  b.oval((0,-.067,.26),(.117,.094,.164),'Cream')
  for sign in SIDES:
   b.oval((sign*.126,.048,.129),(.093,.173,.127),m)
   b.oval((sign*.152,-.034,.053),(.081,.145,.053),'Cream')
   if sign==1 and reach:continue
   b.bend([(sign*.079,-.072,.319),(sign*.098,-.134,.192),(sign*.072,-.167,.066)],[.064,.052,.046],m)
   b.oval((sign*.072,-.181,.0498),(.059,.084,.05),'Milk')
   if b.detail:
    for j in range(2):b.peb((sign*.072+.025*(j-.5),-.258,.046),(.004,.006,.011),'Cork')
  b.dowel((0,0,.403),.149,.044,'Sea')
  b.peb((0,-.152,.392),.029,'Brass')
  if animal=='rabbit':b.oval((-.153,.17,.162),(.084,.083,.081),'Milk')
  else:
   tail=[(-.126,.169,.095),(-.305,.177,.069),(-.415,.066,.059),(-.416,-.047,.136),(-.374,-.071,.201)]
   b.rodcurve(tail,(.051,.039),m,b.lod(14,8,6))
   b.peb(tail[-1],(.044,.041,.051),'Milk')
  if active:
   with b.moving(active,(0,0,.414),lambda t:13+19*pulse(t,.14,.34,.63,.86)-9*pulse(t,.72,.8,.86,.98),axis=UP):
    pet_head(b,(0,0,.589),animal,m,look=7)
  else:pet_head(b,(0,0,.589),animal,m,look=7)
def fish(b,p,s=1,m='Tangerine',turn=0,pattern=True,flip=1):
 with b.local(p,s=s,roll=turn,yaw=0 if flip==1 else 180):
  b.oval(Z,(.25,.11,.137),m)
  with b.local((-.235,0,0),roll=90):
   b.lathe(Z,[(-.136,.131),(-.102,.093),(-.012,.026),(.048,.036)],m,n=6)
  b.leaf((.081,0,.09),(-.13,0,.176),.061,'Glaze')
  b.leaf((.047,-.076,0),(-.061,-.108,-.086),.042,'Glaze')
  b.peb((.148,-.085,.039),.029,'Coffee')
  if pattern and not b.far:
   for x in (.005,-.093):b.oval((x,-.018,.013),(.025,.102,.114 if x>0 else .099),'Oyster')
  b.peb((.24,0,-.021),(.024,.045,.021),'Peach')
def bird(b,p,s=1,m='Wedge',side=1,tip=0):
 with b.local(p,s=s,roll=tip,yaw=0 if side==1 else 180):
  for x in [-.043,.05]:
   b.rod2((x,0,.136),(x,0,.013),.012,'Ochre')
   b.rod2((x-.018,0,.011),(x+.053,0,.011),.011,'Ochre')
  b.oval((0,0,.21),(.155,.127,.155),m)
  b.oval((.052,-.049,.176),(.105,.086,.108),'Butter')
  b.oval((.071,0,.34),(.106,.103,.114),m)
  for sign in SIDES:
   b.leaf((.028,sign*.095,.225),(-.227,sign*.146,.175),.076,'Harbour',(0,sign,0),.024)
   b.peb((.115,sign*.089,.363),.021,'Coffee')
  b.rod2((.159,-.01,.329),(.24,-.01,.31),.036,'Tangerine',.003)
  b.leaf((-.116,0,.207),(-.285,.019,.284),.036,m)
