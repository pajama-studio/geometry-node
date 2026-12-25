"""Sewn forms: closed fabric sheets, welted cushions and pleated sailcloth."""
from nature import *
P.update(Fawn='B8825F',Quilt='B3432D',Pillow='F6DBAC',Harbour='427674',Fern='89986B',ClayRed='B24F32',Oat='DDC29A',Lilac='8E6460',Apricot='EA946E',Meadow='5E8261',BloodOrange='CF5038',Felt='526F77',MistGreen='99BAA5')
FIBRE.update('Fawn Quilt Pillow Harbour Fern ClayRed Oat Lilac Apricot Meadow BloodOrange Felt MistGreen'.split())
def sgnpow(t,n):return (1 if t>=0 else -1)*abs(t)**n
def padded(b,c,w,d,h,fabric='Pillow',piping='Cream',shape=.49,pad=True):
 # A bulging shoulder above and below the cording. Quilting held low in the centre.
 x,y,z=c
 n=16 if b.lite else 32
 outline=[(.5*w*sgnpow(i,shape),.5*d*sgnpow(j,shape))for i,j in circ(n)]
 levels=[(-.47,.74),(-.3,.943),(-.012,1),(.3,.951),(.49,.795),(.482,.635),(.372,.27)]
 if b.lite:levels=[(-.47,.77),(-.03,1),(.426,.803),(.43,.45)]
 b.loft([[(x+a*k,y+v*k,z+h*u)for a,v in outline] for u,k in levels],fabric,soft=True)
 if piping:b.rope([(x+.999*a,y+.999*v,z-.012*h)for a,v in outline],min(.008,h*.075),piping,5 if b.lite else 8,True,guide=UP)
 if pad:
  for i in SIDES:
   for j in SIDES:
    u=i*.178*w;v=j*.175*d
    oval(b,(x+u,y+v,z+.388*h),(.019,.019,.058*h),piping or fabric,n=8,low=1)
def weave(b,sample,numU,numV,palette,back,edge=None,flip=False):
 # sample(u,v,0) is the face with normal dU cross dV. q=1 is the reverse face.
 rows=graded(0,1,numU);cols=graded(0,1,numV)
 vs=[sample(u,v,q) for q in (0,1)for u in rows for v in cols];step=len(vs)//2
 faces=[];colors=[];smooths=[]
 def face(ix,m,smooth=True):
  faces.append(ix if not flip else ix[::-1]);colors.append(m);smooths.append(smooth)
 D=numV+1
 for i in range(numU):
  for j in range(numV):
   x=i*D+j;a=(x,x+D,x+D+1,x+1)
   face(a,palette((i+.5)/numU,(j+.5)/numV)if callable(palette)else palette)
   face(tuple(k+step for k in a[::-1]),back)
 border=[i*D for i in range(numU)]+[numU*D+j for j in range(numV)]+[i*D+numV for i in range(numU,0,-1)]+[j for j in range(numV,0,-1)]
 for i,j in zip(border,border[1:]+border[:1]):face((i,i+step,j+step,j),edge or back,False)
 b.raw(vs,faces,colors,smooths)
def drape(b,outer,span,drop,hand,m='Harbour',binding='Pillow',folds=4):
 x,y,z=outer
 def at(u,v,q):
  a=TAU*folds*u+v*.38
  return(x+hand*span*u,y+.024*cos(a)*(.811+.177*v)+.012*sin(pi*v)+.012*q,z-drop*(1-v)+.011*sin(2*pi*u+.47)*((1-v)**3))
 def tint(u,v):return binding if v<.117 or u>.933 else m
 weave(b,at,folds*(4 if b.lite else 8),5 if b.lite else 9,tint,'DeepCanvas',flip=(hand<0))
 for k in range(folds+1):
  u=(k+.131)/(folds+.26);p=at(u,1,.5)
  box(b,(p[0],p[1],z+.018),.04,.015,.057,binding,.003)
  b.ring((p[0],p[1],z+.057),.028,.008,'Brass',10 if b.lite else 16,5,X)
def post4(b,w,d,z,h,r,mat='Teak'):
 for i in SIDES:
  for j in SIDES:
   disk(b,(i*w/2,j*d/2,z+h*.5),r,h,mat,n=12)
def canopy(l=False):
 b=Kit('CanopyBed',l)
 with fix(b,'Bedstead'):
  post4(b,1.179,.829,0,.173,.061,'Chestnut')
  squircle(b,(0,0,.186),1.358,1.004,.102,'Teak2',.082,.009)
  padded(b,(0,.064,.31),1.11,.73,.182,'Pillow','Harbour')
  padded(b,(-.296,.199,.442),.39,.427,.163,'Quilt','Pillow',.59)
  post4(b,1.198,.856,.202,.949,.036,'Teak')
  for s in SIDES:
   box(b,(s*.602,.02,.288),.057,.83,.116,'Sea',.008)
   box(b,(s*.608,0,1.083),.063,.891,.095,'Paint',.006)
   for j in SIDES:oval(b,(s*.6,j*.427,1.151),.049,'Gold')
  box(b,(0,.408,.376),1.184,.062,.341,'Sea',.01)
  box(b,(0,.408,.555),1.208,.086,.054,'Teak',.005)
  disk(b,(0,-.417,1.051),.017,1.297,'Brass',X)
  squircle(b,(0,0,1.147),1.326,.94,.061,'Tide')
  for i in range(7):squircle(b,((i-3)*.181,0,1.19),.179,.913,.036,'Harbour'if i%2 else 'MistGreen',.014)
  ship(b,'Rest',(0,0,.38),'Middle of the quilt')
 for i,n in zip(SIDES,('PortCurtain','StarboardCurtain')):
  p=(i*.54,-.43,.994)
  with b.part(n,p,note='Gather the fabric towards this corner.'):drape(b,p,.533,.704,-i,'Quilt')
 return b
register('CanopyBed',canopy)
schedule('CanopyBed',dict(Draw=(0,1,'Draw the privacy curtains to either side.')),[(n,'scale.x','Draw',-.765)for n in ('PortCurtain','StarboardCurtain')],lambda t:dict(Draw=cliptime(t)),(5.26,-10.92,4.78),.427,4.)
