"""Cut-through openings, independent frames, sills, glazing and miniature fit-outs."""
from waterways import *
def bay(b,p,w,h,wall='RiverMilk',frame='DutchGreen',bottom=None,head=None,style='light',posts=1,panes=1,th=.077,side=.085,sill='Brass',transom=.494):
 with b.local(p):
  v=.015
  if bottom is None:bottom=.046 if style=='door'else .325*h
  if head is None:head=h*.876
  a=w/2;opening=w-side*2
  gap=head-bottom
  if style=='solid':
   b.block((0,.001,h*.5),(w-.003,th-.002,h),wall,.006)
   return
  # Fit upper and lower rails into the jambs. The opening is never a painted window.
  if bottom>0:b.block((0,-.001,bottom*.5),(w-.005,th+.003,bottom),wall,.011)
  b.block((0,.001,(h+head)*.5),(w-.007,th,h-head),wall,.005)
  for k in SIDES:
   b.block((k*(a-side*.5),.005,(h*.499)),(side-.001,th+.012,h-.006),wall,.005)
   b.block(((opening*.5+.016)*k,-.01,(head+bottom)*.5),(.063,th+.054,gap+.069),frame,.008)
  b.block((0,-.009,head+.015),(opening+.12,th+.059,.071),frame,.008)
  b.block((0,-.036,bottom+.002),(opening+.114,th+.104,.048),sill,.008)
  if style=='empty':return
  if style=='door':
   b.plate((0,.004,bottom+.212*gap),(opening+.006,th+.011,.424*gap),frame,.016)
   b.plate((0,-.053,bottom+.219*gap),(opening*.786,.022,.283*gap),wall,.032)
   b.disc((opening*.346,-.065,bottom+.387*gap),.05,.065,'Brass',Y)
   b.peb((opening*.346,-.104,bottom+.387*gap),.041,'Gold')
   bottom+=.387*gap
   b.block((0,-.016,bottom+.014),(opening+.031,th+.052,.093),frame,.006)
   gap=head-bottom
  b.block((.001,.008,(head+bottom)*.5),(opening,.024,gap-.012),'Glazing',.004)
  for i in range(posts):
   x=opening*((i+1)/(posts+1)-.5)
   b.block((x,0,(head+bottom)*.5),(.043,th+.012,gap+.017),frame,.006)
  for i in range(panes):
   z=bottom+gap*(transom if panes==1 else (i+1)/(panes+1))
   b.block((0,-.008,z),(opening+.022,th+.011,.041),frame,.004)
def cabin(b,p,l,w,h,wall='RiverMilk',frame='DutchGreen',roof='RailRed',kind='light',back=2,front=2,end='door',lid=True):
 with b.local(p):
  x=l*.5;y=w*.5
  b.chamfer((0,0,.055),(l+.102,w+.114,.121),'Jetty',.051,.012)
  # Housed deck floor, independently removable roof. The back and both ends carry glass.
  for k in SIDES:
   with b.local((0,y*k,0),yaw=180 if k>0 else 0):
    n=back if k>0 else front;d=l/n
    for i in range(n):
     bay(b,((i+.5-n*.5)*d,0,.086),d,h-.086,wall,frame,style='light' if k>0 else kind,posts=1 if n<4 else 0,panes=0 if k<0 and n==1 else 1,th=.064)
   with b.local((x*k,0,.001),yaw=90*k):
    if k>0:bay(b,(0,0,.084),w-.037,h-.096,wall,frame,style=end,posts=1,panes=0,side=.138)
    else:porthole_wall(b,(0,0,.50*h),w-.029,h-.077,min(.241,h*.178),'DutchGreen' if wall!='DutchGreen' else 'BoatCream',.089)
   for a in SIDES:
    b.block((k*x,a*y,h*.49),(.144,.143,h*1.03),frame,.019)
    for z in [.137,h-.141]:b.block((k*x,a*y,z),(.159,.161,.081),'Brass',.012)
  if lid:
   with b.stationary('Roof'):
    b.chamfer((0,0,h-.04),(l+.178,w+.241,.103),'Cill',.093,.016)
    b.chamfer((0,0,h+.007),(l+.284,w+.292,.061),'Brass',.099,.012)
    b.chamfer((0,0,h+.073),(l+.234,w+.279,.129),roof,.117,.024)
  b.block((0,y*.71,.313),(.918,.312,.411),'Teak',.023)
  b.chamfer((0,y*.706,.52),(.946,.349,.106),'Biscuit',.057,.015)
  for j in [-1,0,1]:
   b.plate((j*.29,y*.71-.158,.335),(.266,.021,.246),'Jetty',.021)
   b.rivet((j*.29,y*.71-.171,.403),.022,'Gold')
 return p[2]+h+.137
def awning(b,p,width,reach,hue='EngineRed',angle=13,tag='Canvas',steps=9,stroke=arc,box=.152):
 # A common slanted axis carries the moving front tube and the fabric. Stretching fabric hides inside the drum.
 with b.local(p,tip=angle):
  b.disc(Z,.105,width+.151,'Cill',X,bev=.015)
  for s in SIDES:
   b.disc((s*(width/2+.076),0,0),.117,.064,'Brass',X,bev=.016)
   b.block((s*width*.52,.054,-.028),(.068,.178,.147),'LeadBlack',.013)
  def d(t):return box+(reach-box)*stroke(t)
  with b.link(tag+'Roll',Z,lambda t:-d(t)/.107/DEG,X):
   for s in SIDES:
    b.disc((s*(width/2+.103),0,0),.081,.027,hue,X)
    b.block((s*(width/2+.121),0,0),(.023,.117,.029),'RiverMilk',.006)
  with b.link(tag+'Pull',Z,size=lambda t:(1,d(t)/reach,d(t)/reach)):
   for j in range(steps):
    x=width*((j+.5)/steps-.5)
    b.block((x,-.5*reach,.022),(width/steps-.0016,reach,.036),hue if not j%2 else 'RiverMilk',.005)
   for a in SIDES:b.rod2((a*(width/2-.026),-.017,-.009),(a*(width/2-.026),-reach*.976,-.009),.021,'Brass')
  with b.link(tag+'Fringe',Z,move=lambda t:(0,-d(t),0)):
   b.disc((0,0,.02),.043,width+.077,'OldMetal',X)
   for j in range(steps):
    x=width*((j+.5)/steps-.5)
    b.plate((x,-.037,-.041),(width/steps-.006,.033,.208),hue if not j%2 else 'RiverMilk',min(.079,width/steps*.478),.009)
   for a in SIDES:b.peb((a*(width*.5+.039),0,.021),.048,'Gold')
def tray(b,p,L=.744,W=.343,wood='Wicker'):
 with b.local(p):
  b.chamfer((0,0,.019),(L,W,.041),wood,.045,.006)
  for k in SIDES:
   b.block((0,k*(W/2-.011),.048),(L-.049,.031,.069),'Teak',.005)
   b.block((k*(L/2-.026),0,.064),(.037,W-.029,.113),'Teak2',.006)
def mug(b,p,m='RiverMilk',s=1):
 with b.local(p,s=s):
  b.lathe(Z,[(-.009,.066),(.021,.082),(.136,.083),(.15,.074),(.15,.065),(.127,.063)],[m,m,m,'Brass',m])
  b.disc((0,0,.128),.06,.012,'Coffee',UP)
  b.loop((.08,0,.085),.049,.015,m,Y)
def stool(b,p,h=.417,r=.189,m='Bunting'):
 with b.local(p):
  for a,c,d in around(3,r*.928):
   b.rod2((a,c,-.011),(a*.65,c*.65,h-.03),.024,'Jetty')
  b.loop((0,0,h*.289),r*.761,.017,'Brass',UP)
  b.disc((0,0,h-.042),r,.083,m,UP,bev=.019)
def cupboard(b,p,L,H,W,wood='Teak',skin='DuskWall'):
 with b.local(p):
  b.block((0,0,H*.496),(L,W,H),wood,.024)
  b.chamfer((0,0,H),(L+.086,W+.039,.084),'Teak2',.05,.015)
  n=round(L/.412)
  for i in range(n):
   x0=L*((i+.5)/n-.5)
   b.plate((x0,-W/2,H*.483),(L/n-.041,.066,H*.809),skin,.038)
   b.disc((x0,-W/2-.035,H*.688),.041,.051,'Brass',Y)

