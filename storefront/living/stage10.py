"""Four display cases for the twenty-five individually movable pieces."""
from platforms import *
from sailcloth import *
def plinth(b,w,d,trim):
 b.chamfer(vz(.064),(w-.061,d-.061,.128),'Oiled',.174,.029)
 b.chamfer(vz(.128),(w-.028,d-.028,.051),trim,.14,.016)
def tuft(b,p,h):
 with b.local(p,s=h):
  for j in range(6):
   with b.local(yaw=j*137.61):
    b.leaf(Z,(.11+.023*(j%3),0,.091+.028*j),.051,'Ivy' if not j%3 else 'Leaf',Y,.048)
def lawn(b,w,d):
 # A single watertight top. Inlay the path flush so the paving meets the real
 # mill step without a layer of grass behind it or a floating decal at the edge.
 x=-1.06+1.933*sin(56*DEG);y=1.216-1.933*cos(56*DEG)
 course=[56,36,13,-7,-18,-22,-14,-8,-2,0]
 offsets=[0.,.372,.375,.37,.364,.356,.355,.367,.354,.34]
 strip=[]
 for j,theta in enumerate(course):
  avg=(theta+course[max(0,j-1)])*.5*DEG
  x+=offsets[j]*sin(avg);y-=offsets[j]*cos(avg)
  r=.368+.016*cos(4.648*j)
  strip.append([(x+s*r*cos(theta*DEG),y+s*r*sin(theta*DEG),.218)for s in [-1,1]])
 assert min(v[1]for v in strip[-1])>-d*.5+.082
 rows=[];road=[];fillet=.142
 def band(l,r,col):
  def bank(s,y):
   k=max(0.,abs(y)-d*.5+fillet)
   return (s*(.5*w-fillet+sqrt(max(0.,fillet**2-k*k))),y,.218)
  rows.append([bank(-1,l[1]),l,r,bank(1,r[1])]);road.append(col)
 def grass(y):band((-.391,y,.218),(.391,y,.218),'Lilypad')
 for a in graded(0,pi*.5,6):grass(.5*d-fillet+fillet*cos(a))
 band(*strip[0],'Lilypad')
 for j,(pre,next_)in enumerate(zip(strip,strip[1:])):
  for t,c in [(.028,'Lilypad'),(.971,'LimeStone'if j%3 else 'Dust'),(1.,'Lilypad')]:
   band(*[lerpv(u,v,t)for u,v in zip(pre,next_)],c)
 for a in graded(0,pi*.5,6):grass(-.5*d+fillet-fillet*sin(a))
 assert all(rows[j][k][1]>rows[j+1][k][1]for j in range(len(rows)-1)for k in range(4))
 verts=sum(rows,[]);off=len(verts);verts+=[(a,b,.136)for a,b,_ in verts]
 faces=[];tags=[]
 def add(r,c):faces.append(r);tags.append(c)
 for j in range(len(rows)-1):
  for k in range(3):
   q=j*4+k
   f=(q,q+4,q+5,q+1)
   add(f,road[j+1]if k==1 else 'Lilypad')
   add(tuple(i+off for i in f[::-1]),'Lilypad')
 rim=[*range(0,off,4),off-3,off-2,*range(off-1,-1,-4),2,1]
 for a,z in zip(rim,rim[1:]+rim[:1]):add((a,a+off,z+off,z),'Lilypad')
 b.raw(verts,faces,tags,False)
def garden(b):
 w=10.67;d=6.803
 plinth(b,w,d,'Creek')
 lawn(b,w,d)
 for k in range(18):
  x=-4.981+k*.588
  with b.local((x,3.133,.209),yaw=6*cos(k*3.7)):
   b.oval(vz(.043),(.334,.184,.15+.044*sin(k*1.648)),'MossBrick'if k%3 else 'Dune',n=12)
   if k%3==1:tuft(b,(0,-.047,.08),1.216)
 for side in [-1,1]:
  for k in range(6):
   y=2.641-.943*k
   b.plate((side*5.118,y,.559),(.093,.097,.738),'Oiled',.019,.006)
   b.chamfer((side*5.118,y,.944),(.121,.118,.049),'Swede',.011,.005)
  for z in [.437,.76]:
   b.chamfer((side*5.069,.269,z),(.041,4.861,.129),'Linseed',.009,.004)
  for k in [0,2,3,4]:tuft(b,(side*5.028,2.552-k*.916,.207),1.017)
def pier(b):
 w=10.483;d=4.88
 plinth(b,w,d,'SprucePaint')
 b.chamfer(vz(.172),(w-.064,d-.017,.062),'Clove',.121,.018)
 for k in range(18):
  z=(k-8.5)*d/18
  for j in range(3):
   left=w/3*(j-1)
   b.chamfer((left,z,.238),(w/3-.007,d/18-.01,.084),['Linseed','Board','Rum','Rum','Rum','Board'][(j+3*k+1)%6],.019,.006)
  for side in [-1,1]:b.dowel((side*(w/2-.091),z,.275),.02,.022,'Oiled',bevel=.004)
 # Hemp rails run behind the row, never across the central path.
 for j in range(7):
  x=-5.026+j*1.681
  b.dowel((x,2.238,.612),.113,.819,'Creek',bevel=.029)
  b.dowel((x,2.238,.996),.119,.083,'Swede',bevel=.014)
  if j:b.rodcurve([(x-1.681,2.238,.874),(x-.87,2.241,.501),(x,2.238,.874)],.024,'RopeWhite',13)
 for x in [-5.013,5.013]:
  b.dowel((x,-2.215,.466),.14,.41,'TarBlue',bevel=.031)
  b.dowel((x,-2.215,.659),.177,.078,'Oiled',bevel=.019)
def pavement(b,w,d,court):
 plinth(b,w,d,'Creek'if court else 'Gale')
 palette=['Dune','LimeStone','Dust','Dune','Dust']if court else['SeaGlass','BlueTin','SeaGlass','Tin','Tin']
 nx=12 if court else 9;ny=9 if court else 8
 for j in range(ny):
  y=(.5+j)*d/ny-d/2;r=.5*(j%2)
  for k in range(nx+j%2):
   a=max(0,k-r)*w/nx;c=min(nx,k+1-r)*w/nx
   b.chamfer(((a+c-w)*.5,y,.168),(c-a-.006,d/ny-.007,.064),palette[(j*j+k*3+j*k)%5],.011,.003)
 if court:
  for j in range(3):
   for k in range(16+j%2):
    x0=max(0.,k-.5*(j%2));x1=min(16.,k+1-.5*(j%2))
    b.chamfer(((x1+x0-16)*(w-.086)/32,d*.5-.198,.289+.186*j),((x1-x0)*(w-.086)/16-.007,.29,.188),'Baked'if (k+3*j)%4==0 else 'Rum',.024,.013)
  b.chamfer((0,d*.5-.198,.777),(w-.04,.353,.124),'Oat',.029,.013)
  b.plate((0,d*.5-.193,.465),(w-.186,.223,.553),'Rum',.029,.005)
 else:
  y=d*.5-.167
  for j in range(6):
   x=(j/5-.5)*(w-.294)
   b.dowel((x,y,.524),.051,.704,'SprucePaint',bevel=.009)
   b.oval((x,y,.889),.073,'Brass')
   b.dowel((x,y,.263),.082,.163,'Creek',bevel=.013)
  for z in [.413,.825]:b.dowel((0,y,z),.03,w-.203,'SprucePaint',X,.007)
def build():
 for j,name in enumerate(['Downs','Pier','Court','Quay']):
  b=Wind(name,0)
  if j==0:garden(b)
  elif j==1:pier(b)
  elif j==2:pavement(b,9.61,4.839,True)
  else:pavement(b,6.236,3.953,False)
  emit(10,name,b)

