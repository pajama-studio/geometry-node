"""ScratchTree. Stock in metres. The workshop uses +Y north and +Z up."""
from exporter import *
A=(-.61,.39,.5)
S=(-.58,1.49,1.14)
C=(.46,2.53,1.8)
F=(.62,-.060,.46)
GX=-1.093
GYS=(1.202,1.699)
WY=1.978;WZ=2.151;WR=.15
HUB=(GX,WY,WZ)
LINE_Y=WY-WR; WT_Y=WY+WR
STUD=1.127; HOOK=1.795
PAWL=(-1.021,.982,.968)
NEG_Y=(0,-1,0)
def deck(b,p,level):
 x,y,z=p
 with b.at(p):
  w=.934 if level==2 else .964
  d=.942 if level==2 else .968
  b.chamfer((0,0,-.077),(w+.014,d+.014,.073),'Sea'if level!=2 else 'Rim',.056,.009)
  b.chamfer((0,0,-.111),(w-.027,d-.024,.026),'Rim'if level!=2 else'Flag',.044,.004)
  # Five separately sawn planks. The top of each is the specified paw plane.
  for j in range(5):
   yy=(j-2)*d/5
   b.chamfer((0,yy,-.023),(w,d/5-.003,.046),('Teak2','Teak','Teak3','Teak2','Teak')[(j+level)%5],.029 if j in(0,4)else.012,.004,2)
  for s in (-1,1):
   for i in (-1,1):b.screw((s*(w/2-.089),i*(d/2+.006),-.071),.012,(0,i,0))
  b.box((0,-d*.5-.012,-.075),(.22,.018,.055),'Old',.004)
  for j in range(level):b.dowel(((j-(level-1)/2)*.044,-d*.5-.022,-.075),.012,.007,'Gold',NEG_Y,n=8)
  if not b.lite:
   for s in (-1,1):
    for j in (0,1):b.chip(s*(.298-.041*j),-d*.5-.006,-.059-j*.015,.053-j*.026,.006,'Wake' if not j else 'Grain',s*.23)
def porch(b):
 with b.part('Waiting',A,note='First landing. Keep the south and north sides open.'):
  deck(b,A,1)
  for m in (-1,1):
   x=A[0]+m*.341
   b.box((x,.39,.046),(.151,.868,.092),'Chestnut',.012)
   for dy in (-.303,.303):
    y=.39+dy
    b.box((x,y,.224),(.115,.119,.302),'Fir',.008)
    b.box((x,y,.112),(.138,.137,.047),'Rim',.006)
    b.screw((x,y-.062,.198),.016)
   b.box((x,.39,.356),(.138,.839,.053),'Teak',.006)
  for j in (-1,1):
   b.box((-.61,.39+j*.302,.261),(.595,.077,.072),'Chestnut',.007)
  b.add('PawWait',A,'Waiting','First landing centre')
 with b.part('Lookout',C,note='Top step. Leave the east edge open to the loft.'):
  deck(b,C,3)
  x,y,_=C
  b.chamfer((x,y,.052),(.797,.805,.104),'Chestnut',.081,.012)
  b.chamfer((x,y,.117),(.672,.676,.048),'Rim',.072,.007)
  for s in SIDES:
   for u in SIDES:b.screw((x+.25*s,y+.25*u,.141),.02,UP)
  b.turned([(.128,.217),(.169,.217),(.208,.172),(.262,.162),(.287,.14)],'Fir',b.n,(x,y))
  b.wind((x,y,.841),.143,1.147,.034,'Manila','Sisal',18 if not b.lite else 10)
  for z in (.261,1.434):
   b.dowel((x,y,z),.157,.054,'Rim',bevel=.007)
   b.dowel((x,y,z+.008),.16,.015,'Brass')
  b.dowel((x,y,1.549),.131,.273,'Chestnut',bevel=.01)
  for v in (X,Y,NEG_Y,(-1,0,0)):
   b.rod(plus((x,y,1.461),scale(v,.105)),plus((x,y,1.679),scale(v,.344)),.078,.072,'Paint',ref=UP,bevel=.007)
  b.add('PawHigh',C,'Lookout','Third landing centre')
  b.add('LoftExit',(.935,2.53,1.8),'Lookout','Continue east, +X, to the window')
def pad(b):
 x=.62
 with b.part('ScratchFrame',(.62,.127,0.),note='The guides stay still. Approach from +Z.'):
  b.chamfer((x,.153,.033),(.827,.532,.066),'Chestnut',.042,.007)
  b.chamfer((x,.151,.072),(.737,.451,.029),'Rim',.034,.005)
  b.box((x,.085,.467),(.554,.059,.78),'Old',.013)
  for s in SIDES:
   u=x+s*.330
   b.box((u,.053,.478),(.084,.149,.818),'Paint',.013)
   b.box((u,.049,.124),(.088,.167,.077),'Sea',.007)
   b.box((u,.061,.811),(.107,.18,.051),'Chestnut',.006)
   b.rod((u,.097,.51),(u,.332,.082),.066,.072,'Teak',ref=X,bevel=.005)
   b.dowel((x+s*.26,.028,.467),.011,.767,'Brass',UP,n=10)
   for z in (.129,.772):b.screw((u,-.023,z),.015)
  b.chamfer((x,.054,.881),(.819,.209,.102),'Fir',.031,.011)
  b.chamfer((x,.055,.946),(.852,.235,.041),'Teak2',.029,.007)
  b.mark((x,-.05,.882),NEG_Y,.043)
  for s in SIDES:
   b.box((x+s*.171,-.052,.881),(.185,.009,.014),'Cream',.0014)
   for a in range(4):
    if s<0 and a==3:continue
    b.box((x+s*.33,-.022,.264+.125*a),(.035,.009,.012),'Gold' if a==0 else'Cream',.003)
 with b.part('ScratchPad',F,note='Face origin. Slide down by 0.080 m from rest, then return.'):
  b.box((x,.004,.46),(.491,.055,.552),'Chestnut',.011)
  b.box((x,-.022,.46),(.466,.048,.513),'ShadowTwist',.006)
  # The crowns of the sisal runs share the z=0.060 GLB contact plane.
  count=13 if b.lite else 26
  for i in range(count):
   z=.46+(i-(count-1)/2)*(.506/count)
   h=.506/count
   with b.at((x,-.046,z),tilt=pi/2):
    b.chamfer(Z,(.46,h-.0007,.028),('Manila','Sisal','Bleach','Sisal','Manila')[i%5],.0075,.0042,1)
  for s in SIDES:
   b.box((x+s*.236,-.032,.46),(.017,.033,.506),'Canvas',.004)
   b.box((x,-.011,.46+s*.267),(.492,.077,.033),'Teak',.005)
   for side in SIDES:
    z=.46+side*.204
    b.mount((x+s*.26,.028,z),.013,.023,.068,'Brass',n=10)
    b.screw((x+s*.162,-.05,.46+side*.268),.01)
  b.add('ScratchLeft',(.501,-.06,.523),'ScratchPad','Left claw target, facing the pad')
  b.add('ScratchRight',(.739,-.06,.523),'ScratchPad','Right claw target, facing the pad')
def mast(b):
 with b.part('WestRail',(GX,1.54,0),note='Side guides and bearings. Keep the moving stage clear.'):
  b.chamfer((-.963,1.634,.043),(.399,1.47,.086),'Chestnut',.03,.009)
  b.box((-1.085,1.645,.115),(.154,1.433,.089),'Rim',.013)
  for i,y in enumerate((1.031,1.965,2.286)):
   h=2.054 if i==0 else 1.956
   b.box((-1.111,y,(h+.144)/2),(.101,.115,h-.144),'Paint',.008)
   b.box((-1.102,y,.214),(.129,.146,.125),'Fir',.009)
   b.box((-1.106,y,.258),(.122,.154,.024),'Brass',.004)
   for z in (.195,h-.098):b.screw((-1.056,y,z),.016,X)
  for y in GYS:
   b.dowel((GX,y,1.067),.024,1.834,'Blue',UP,n=12)
   for z in (.217,1.967):
    b.dowel((GX,y,z),.042,.083,'Chestnut',bevel=.007)
    b.dowel((GX,y,z),.046,.031,'Brass',bevel=.004)
  b.box((-1.116,1.374,2.004),(.103,.820,.093),'Sea',.009)
  b.box((-1.115,1.37,2.061),(.103,.834,.043),'Teak2',.005)
  # Outside bearing cheek. Carry the sheave on a through pin.
  b.box((-1.154,2.008,2.041),(.021,.668,.22),'Rim',.009)
  b.box((-1.15,1.978,2.165),(.027,.183,.15),'Paint',.009)
  b.dowel((-1.1,WY,WZ),.019,.14,'Iron',X,n=12)
  b.dowel((-1.033,WY,WZ),.03,.018,'Gold',X,.003)
  b.dowel((GX,WT_Y+.0735,1.046),.009,1.81,'Iron',UP,n=10)
  for side in SIDES:b.box((GX,WT_Y+.08*side,1.915),(.099,.123,.058),'Fir',.006)
  b.mount((GX,WT_Y,1.915),.014,.031,.062,'Brass',n=12)
  # A lower stop, a rack and a pivot bracket, all outside the landing.
  b.box((-1.101,1.032,.952),(.119,.151,.122),'Chestnut',.006)
  for j in range(7):
   b.box((-1.069,1.031,1.026+j*.13),(.024,.075,.036),'Brass',.004)
  b.dowel((-1.041,.982,.968),.014,.074,'Iron',X,n=10)
 with b.part('Shuttle',S,note='Top centre at 1.140 m. Add between 0 and 0.780 m on local Y.'):
  deck(b,S,2)
  for y in GYS:
   b.mount((GX,y,.979),.027,.043,.235,'Oxide',n=12)
   for z in (.893,1.074):
    b.mount((GX,y,z),.042,.049,.03,'Brass',n=12)
   b.box((-.664,y,.991),(.787,.078,.064),'Fir',.009)
   b.rod((-1.054,y,.881),(-.68,y,.992),.054,.057,'Chestnut',ref=Y,bevel=.005)
  b.box((-.999,LINE_Y,1.016),(.211,.056,.08),'Sea',.006)
  b.dowel((GX,LINE_Y,1.079),.021,.105,'Brass',bevel=.004)
  b.add('LoadSocket',(GX,LINE_Y,STUD),'Shuttle','Hoist line lower end')
  b.add('PawRide',S,'Shuttle','Moving landing centre')
 with b.part('Pawl',PAWL,note='Quarter catch. Local +X rotation. Zero holds, -0.61 rad releases at the bottom.'):
  b.rod(PAWL,(-1.021,1.093,1.007),.023,.022,'Flag',ref=X,bevel=.004)
  b.dowel(PAWL,.024,.03,'Brass',X,n=12)
 with b.part('Sheave',HUB,note='Rotate about +X by -lift / 0.15 radians.'):
  b.mount(HUB,.112,.139,.042,'Brass',X,24 if not b.lite else 16)
  for s in SIDES:
   b.mount(plus(HUB,(.024*s,0,0)),.117,.154,.012,'Oxide',X,24 if not b.lite else 16)
  b.mount(HUB,.021,.039,.064,'Brass',X,14)
  for i in range(6):
   v=(0,cos(i*pi/3),sin(i*pi/3))
   b.rod(plus(HUB,scale(v,.034)),plus(HUB,scale(v,.117)),.022,.018,'Gold' if i else 'Red',ref=X,bevel=.003)
 with b.part('CrownLine',HUB,note='Fixed bend. No runtime redraw is needed.'):
  b.rope([(GX,WY-WR*cos(a),WZ+WR*sin(a))for a in graded(-.022,pi+.022,20 if not b.lite else 12)],.012,'Manila',8,guide=X)
 with b.part('LoadLine',(GX,LINE_Y,WZ),note='Scale Y about the upper tangent to reach LoadSocket.'):
  b.dowel((GX,LINE_Y,(WZ+STUD)/2),.0118,WZ-STUD,'Manila',n=8)
 with b.part('ReturnLine',(GX,WT_Y,WZ),note='Scale Y about the upper tangent to reach WeightSocket.'):
  b.dowel((GX,WT_Y,(WZ+HOOK)/2),.0118,WZ-HOOK,'Manila',n=8)
 with b.part('Counterweight',(GX,WT_Y,HOOK),note='Pay out the return side. Translate down by the rise of Shuttle.'):
  b.turned([(1.436,.042),(1.458,.063),(1.509,.063),(1.518,.054),(1.697,.054),(1.708,.063),(1.749,.063),(1.774,.036)],['Rim','Brass','Rim','Paint','Rim','Brass','Sea'],b.n,(GX,WT_Y))
  b.dowel((GX,WT_Y,1.774),.028,.05,'Brass',bevel=.004)
  b.dowel((GX,WT_Y,1.657),.056,.038,'Flag')
  for z in (1.479,1.726):
   b.mount((GX,WT_Y+.0735,z),.012,.022,.036,'Oxide',n=12)
  b.add('WeightSocket',(GX,WT_Y,HOOK),'Counterweight','Return line lower end')
def linkage(b):
 with b.part('TripHousing',(.262,.118,.14),note='Closed under-bench trip linkage from the scratch head to the ratchet.'):
  # Cable cover, carried by the scratch frame and the waiting platform.
  b.box((.051,.313,.046),(.562,.113,.073),'Fir',.007)
  b.box((-.991,.856,.045),(.11,.255,.073),'Fir',.006)
  b.box((.24,.206,.328),(.071,.071,.535),'Rim',.009)
  b.box((.244,.137,.621),(.069,.227,.081),'Chestnut',.008)
  b.dowel((.243,.012,.61),.058,.072,'Brass',NEG_Y,.006)
  b.dowel((.243,-.021,.61),.039,.02,'Flag',NEG_Y,.004)
  b.screw((.243,-.034,.61),.013)
  b.dowel((.186,.015,.356),.009,.516,'Red',UP,n=8)
  b.box((.205,.114,.103),(.08,.23,.062),'Chestnut',.005)
  b.dowel((.186,.015,.109),.023,.054,'Matte',bevel=.004)
  b.rope([(.186,.015,.606),(.19,.019,.64),(.204,.027,.658),(.231,.039,.669),(.262,.053,.668),(.293,.063,.648),(.294,.067,.606)],.009,'Red',6)
def tree(lite=False):
 b=Kit('ScratchTree',lite);porch(b);pad(b);mast(b);linkage(b)
 b.notes=dict(placement=[-6,0,0],landings=[dict(centre=gl(k),node=n,flat=[w,d]) for n,k,w,d in [('Waiting',A,.94,.94),('Shuttle',S,.92,.92),('Lookout',C,.94,.94)]],face=dict(x=[.40,.84],z=.06,y=[.22,.70],stroke=.080),lift=[0,.78],ratio=dict(pitchRadius=WR,load=WZ-STUD,returnLength=WZ-HOOK))
 return b
if __name__=='__main__':print(writekit(tree)['bounds'])
