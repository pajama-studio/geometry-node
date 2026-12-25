"""Four painted study trays. Authored in X, depth, height. The blue surfaces are solid."""
from platforms import *
from shore import *
from rounding import Art as Sculpt,Original
class Art(Sculpt):
 def radial(self,r,kind=0):return max(8,round(super().radial(r,kind)*.671))
 def oval(self,p,r,m,n=None,l=None):
  Original.oval(self,p,r,m,max(self.radial(max(vec(r))),n or 9),max(l or 5,6))
P.update(Silt='E7C691',ShellDust='F1DDAF',Wash='83C8BD',SeaFoam='96D5C2',OceanFloor='40768A',PoolRim='205461',FoamLine='DCECCF')
def blade(b,p,h,idx,m):
 with b.local(p,yaw=idx*59):
  def row(t,r):
   x=h*.095*sin(t*pi*1.781+idx)
   y=h*.168*sin(t*pi*.847)
   a=sin(3.4*t+idx)*.84
   return [(x+cos(a)*r*u-sin(a)*.28*r*v,y+sin(a)*r*u+cos(a)*.28*r*v,h*t)for u,v in circ(7)]
  b.loft([row(t,h*.107*f)for t,f in[(0,.213),(.235,.851),(.499,.913),(.637,1),(.827,.831),(.956,.537),(1,.149)]],m,soft=True)
def grass(b,p,h,i):
 for k in range(5):
  with b.local(p,yaw=k*72+i*64):
   with b.local((.031,0,0),roll=10+7*(k%3)):blade(b,Z,h*(.87+.156*sin(k*1.47+i)),k+i,['Ivy','Sprout','Marsh','Bottle','LimePeel'][(i+k)%5])
def barnacles(b,p,s):
 with b.local(p,s=s):
  for j in range(6):
   with b.local((.063*cos(j*2.45),.06*sin(j*2.45),.005),roll=7*sin(j*4)):
    u=.059+.012*cos(j*76)
    b.lathe(Z,[(-.026,.024),(u*.62,.021),(u,.017),(u+.003,.012),(u*.82,.009)],['Shell','Bone','Cream','OakShell'],n=8)
def coral(b,p,h,i):
 m,c=('CoralTip','Peony')if i%2 else ('Persimmon','Peach')
 with b.local(p,s=h,yaw=24*cos(i)):
  b.bend([Z,(.063,0,.301),(-.017,0,.573),(-.021,0,.941)],[.081,.063,.053,.026],m)
  b.peb((-.021,0,.941),.029,c)
  for k in SIDES:
   for j in range(3):
    y=.037*sin(i+j*5+k)
    u=.387-.082*j+.027*k
    root=(.038 if j<2 else -.017,0,.207+j*.216)
    q=(u*k,y,.369+j*.177+.065*k);end=(k*u*.937,y,.605+j*.189+.067*k)
    b.bend([root,((.114-.011*j)*k,y*.44,root[2]-.022),q,end],[.053,.05,.045,.028],m)
    b.peb(end,.03,c)
    r=lerpv(q,end,.361);f=plus(r,(.111*k,.027,.131))
    b.bend([r,plus(r,(.079*k,.016,.036)),f],[.038,.024,.016],m)
    b.peb(f,.02,c)
def bank(b,p,w,d,h,i,plant=0):
 x,y,z=p
 b.serial=getattr(b,'serial',0)+1
 bury=.014+.001827*b.serial
 stone(b,(x,y,z-bury),(w,d,h+bury),['DampRock','SeaStone','PoolRim','SeaStone'][i%4],i+2,'Sargasso'if i%3==0 else None)
 if plant==1:grass(b,(x+.023,y,z+h-.034),.46+.203*cos(i*2),i)
 if plant==2:coral(b,(x+.023,y,z+h-.05),.37+.243*abs(cos(i*2)),i)
 if plant==3:barnacles(b,(x+.021,y,z+h-.017),.949)
def seabed(b,w,d,j):
 depth=.16
 low=['ShoreSand','Teak','Night','SeaGrape'][j];m=['Wash','Silt','OceanFloor','SeaFoam'][j]
 # Profiled timber cut edge and two waterline bands.
 b.chamfer((0,0,.046),(w+.092,d+.087,.092),low,.337,.018,6)
 b.chamfer((0,0,.091),(w+.063,d+.066,.036),'Cream' if j!=2 else 'Tidepool',.329,.009,6)
 b.chamfer((0,0,.127),(w,d,.066),m,.296,.013,6)
 for i in range(12+j):
  x=(w-.483)*((i+.5)/(12+j)-.5)
  y=d*.5-.153-.031*cos(i*5)
  r=.225+.046*cos(2.371*i)
  h=(.237+.124*sin(i*1.72))*(1.2 if j in(0,2) else .785)
  bank(b,(x,y,depth),r,.162+.052*cos(i*1.212),h,i+j,[1,3,0,2,1,0,0][(2*i+j*3)%7])
 for k in SIDES:
  for i in range(4):
   y=(d-.346)*(.348-i*.219)
   x=k*(w*.5-.115-.034*sin(i*2.47+k))
   bank(b,(x,y,.16),.16,.226,.121+.093*(1+cos(1.49*i)),i+5+j+2*k,(1 if j%2 else 2)if i==(1 if k<0 else 0)else (3 if i==2 else 0))
  grass(b,(k*(w*.5-.189),-.321*d,.137),.304 if k==1 else .212,j+6+k)
 for i in range(36):
  x=(w-.45)*((i+.352)/36-.5)
  y=-d*.5+.137+.056*sin(4.353*i+.217)
  r=.037+.042*(.5+.5*cos(i*2.457))
  b.oval((x,y,.151+(.007 if i%2 else .0)),(r,.872*r,r*.622),['ShoreSand','Bone','SeaStone','LimeStone','Teak','Plaster','Clam'][i%7],n=10,l=5)
  if i%6==2:
   for k in [1,2,3]:
    b.oval((x+.042*k,y+.066+.033*cos(k),.159),(.018,.01,.006),'ShellDust'if j==1 else 'FoamLine',n=8,l=4)
 if j==0:
  # The open bed of a boat lost overboard is now a low green hide at the back.
  with b.local((-.384,d*.5-.399,.145),yaw=-5):
   for k in SIDES:
    b.bend([(-.69,0,.166),(-.473,.155*k,.119),(.214,.171*k,.096),(.597,.113*k,.114)],[.033,.028,.031,.041],'Sea')
    for i in range(4):
     x=-.38+i*.243
     b.rod2((x,.14*k,0),(x,.172*k,.129),.036,'Old',.024)
   for i in range(5):b.block((-.394+.213*i,.006,.02),(.198,.329,.046),'Teak',.012)
   for i in range(2):b.block((-.301+.495*i,.0,.109),(.11,.35,.063),'Coast',.013)
   grass(b,(.037,.03,.016),.423,14)
 if j==1:
  for k in SIDES:
   bank(b,(k*.776,d*.5-.515,depth),.313,.246,.514,13+k,1)
   bank(b,(k*.693,d*.5-.477,.599+.01*k),.332,.226,.269,8+k,0)
  bank(b,(.04,d*.5-.48,.771),.896,.253,.287,12,3)
  for i in [-1,0,1]:
   grass(b,(.42*i,d*.5-.474,1.034),.261,i)
 if j==2:
  for i in range(4):
   x=1.231-i*.837
   bank(b,(x,d*.5-.375,depth),.24,.17,.422-.076*i,i+22,2)
   for k in SIDES:grass(b,(x+.163*k,d*.5-.491,.151),.531+.131*cos(i+k),i+k)
 return depth
def build():
 for j,(base,w,d) in enumerate([('Salvage',4.372,3.126),('Arch',4.126,3.24),('Blue',4.616,3.277),('StudyPool',3.707,2.934)]):
  b=Art(base,0);seabed(b,w,d,j);emit(3,base,b)

