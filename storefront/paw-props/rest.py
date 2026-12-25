"""Net loft. A stitched cot and balanced dock board, built around actual pivot pins."""
from wharf import *
P.update(CanvasEdge='F5D8A3', Duck='D7B982', DeepCanvas='27645F', LightCanvas='7DB5A2', Stitch='FBDBA5', Reef='AE3E2A', Lamb='F2DFB6',TrimRed='D16444')
FIBRE.update('CanvasEdge Duck DeepCanvas LightCanvas Stitch Reef Lamb TrimRed'.split())
def fabric(a,t,delta=0):
 # A shallow central shelf for the front and hind paws, then a tensioned hem.
 u=abs(a);v=abs(t)
 y=t*(.327+.026*u*u)
 sweep=max(0.,(u-.346)/.654)**1.8
 rise=max(0.,(v-.465)/.535)**1.84
 folds=.0135*sin(t*12.4+a*.74)*sin(pi*u)**1.31*u**1.85
 folds+=.00355*sin(5.2*a+.23)*v**6*(1-u**2)
 z=.314+.252*sweep+.138*rise*(1-u**3.8)+folds
 return (.531*a,y,z+delta)
def cloth(b):
 u=14 if b.lite else 30
 rows=graded(-1,1,u)
 sel=[-1,-.937,-.866,-.792,-.706,-.64,-.49,-.26,0,.26,.49,.64,.706,.792,.866,.937,1]
 if b.lite:sel=[-1,-.866,-.706,-.49,0,.49,.706,.866,1]
 v=len(sel)-1
 vs=[fabric(a,t,h) for h in (0,-.0175)for a in rows for t in sel]
 faces=[];colors=[];smooths=[]
 def face(indices,col,s=True):
  faces.append(indices);colors.append(col);smooths.append(s)
 step=(u+1)*(v+1)
 for j in range(u):
  for i in range(v):
   n=j*(v+1)+i;f=(n,n+v+1,n+v+2,n+1)
   qi=abs((sel[i]+sel[i+1])/2)
   col='DeepCanvas' if qi>.934 or .705<qi<.864 else 'CanvasEdge' if qi>.858 or .638<qi<.706 else 'Sage'
   face(f,col);face(tuple(d+step for d in f[::-1]),'DeepCanvas'if qi<.87 else'CanvasEdge')
 border=[j*(v+1)for j in range(u)]+[u*(v+1)+i for i in range(v)]+[j*(v+1)+v for j in range(u,0,-1)]+[i for i in range(v,0,-1)]
 for n,m in zip(border,border[1:]+border[:1]):face((n,n+step,m+step,m),'DeepCanvas',False)
 b.raw(vs,faces,colors,smooths)
 for s in SIDES:
  b.rope([fabric(a,s,-.007) for a in rows],.012,'CanvasEdge',6 if b.lite else 8,guide=Y)
  if not b.lite:
   for j in range(16):
    a=-.914+j*.118
    b.rope([fabric(a+c,s*.607,.0008)for c in (0,.030,.064)],.0019,'Stitch',5,guide=Y)
 # Darned tear beside the hem, crossed thread tacks.
 if not b.lite:
  for k in range(5):
   a=.352+.05*k
   b.rope([fabric(a+.012*sin(pi*t),-.718-.181*t,.0012)for t in graded(0,1,4)],.0035,'TrimRed',6,guide=X)
def cot(lite=False):
 b=Kit('Hammock',lite)
 hh=.844
 with b.part('Cradle',note='Two grounded A-frames and a pair of stationary trunnions.'):
  for s in SIDES:
   x=.862*s
   b.chamfer((x,0,.039),(.164,1.001,.078),'Chestnut',.046,.009)
   for a in SIDES:
    b.rod((x,.399*a,.063),(x,0,.84),.085,.079+.003*a,'Teak',ref=X,bevel=.008)
    b.box((x,.38*a,.089),(.139,.159,.069),'Fir',.008)
    b.screw((x+s*.07,.38*a,.09),.016,(s,0,0))
   b.chamfer((x,0,.806),(.136,.155,.141),'Paint',.023,.009)
   b.chamfer((x,0,.887),(.149,.177,.042),'Teak2',.029,.005)
   b.dowel((s*.838,0,hh),.018,.229,'Iron',X,n=14)
   b.dowel((s*.937,0,hh),.041,.032,'Brass',X,.006,n=14)
   b.dowel((s*.721,0,hh),.026,.011,'Gold',X,.003,n=12)
   b.screw((s*.949,0,hh),.016,(s,0,0),'Oxide')
  for side in SIDES:
   b.chamfer((0,side*.383,.114),(1.676,.073,.071),'Paint',.014,.006)
   for x in [-.735,.735]:b.screw((x,side*.42,.115),.011,(0,side,0))
 with b.part('Sling',(0,0,hh),note='Rotate the canvas and its stays together about X. Centre of the curved seat at Seat.'):
  cloth(b)
  for s in SIDES:
   b.mount((s*.759,0,hh),.021,.039,.055,'Brass',X,n=14)
   b.dowel((s*.531,0,.546),.027,.796,'Teak2',Y,bevel=.005,n=12)
   for q in (-1,1):
    b.dowel((s*.531,q*.373,.546),.032,.039,'Brass',Y,.004,n=11)
    b.dowel((s*.531,q*.393,.546),.029,.019,'Flag',Y,.003,n=11)
   for t in (-1,0,1):
    p=(s*.550,.299*t,.549);end=(s*.758,.012*t,.811)
    b.roundbar(p,end,.010 if t else .012,'Manila',8)
    b.mount((s*.531,.299*t,.546),.024,.032,.043,'Burlap',Y,n=12)
   b.dowel((s*.753,0,.793),.022,.041,'Reef',bevel=.004,n=12)
  b.add('Seat',(0,0,.314),'Sling','Middle of the sleeping surface, follows the swing')
  for s in SIDES:b.add('EndEast'if s>0 else 'EndWest',(s*.531,0,.566),'Sling','Spreader bar at the end of the cloth')
 b.notes=dict(hinge=[0,hh,0],axis='X',rangeRadians=[-.29,.29],loweredSeat=.314)
 return b
def teeter(lite=False):
 b=Kit('SpringBoard',lite)
 pivot=.308
 with b.part('Trestles',note='Fixed pivot axle and padded travel stops.'):
  for s in SIDES:
   x=s*.367
   b.chamfer((x,0,.045),(.145,.724,.09),'Chestnut',.039,.009)
   for q in SIDES:
    b.rod((x,q*.263,.071),(x,0,.309),.081,.084+.003*q,'Fir',ref=X,bevel=.007)
    b.screw((s*.409,q*.225,.106),.014,(s,0,0))
   b.dowel((x,0,pivot),.075,.101,'Rim',X,.007,n=b.n)
   b.dowel((s*.422,0,pivot),.054,.031,'Brass',X,.004,n=b.n)
   b.dowel((s*.442,0,pivot),.022,.012,'Gold',X,0,n=8,smooth=False)
  b.dowel((0,0,pivot),.027,.851,'Iron',X,n=14)
  b.box((0,0,.054),(.716,.123,.081),'Rim',.01)
  for sx in (-.163,.163):
   b.chamfer((sx,0,.045),(.101,1.774,.072),'Chestnut',.042,.008)
   for u in SIDES:
    y=.783*u
    b.chamfer((sx,y,.096),(.125,.132,.049),'Sea',.026,.005)
    b.dowel((sx,y,.125),.049,.022,'Tar',bevel=.006,n=12)
    b.dowel((sx,y,.1368),.037,.011,'Tar',bevel=.005,n=12)
 with b.part('Rocker',(0,0,pivot),note='Rotate on X. Use the two attached end sockets for launch and landing.'):
  b.mount((0,0,pivot),.030,.054,.595,'Oxide',X,n=14)
  for x in (-.274,.274):b.mount((x,0,pivot),.053,.062,.035,'Brass',X,n=14)
  b.chamfer((0,0,.370),(.579,1.898,.062),'Paint',.058,.007)
  for i in range(3):
   b.chamfer(((i-1)*.189,0,.419),(.186,1.88,.044),('Teak2','Teak','Teak3')[i],.028,.004,2)
  for sign in SIDES:
   y=.606*sign;mat='Sage'if sign>0 else 'TrimRed'
   b.chamfer((0,y,.447),(.516,.542,.024),mat,.068,.004)
   for j in (-1,1):
    b.chamfer((0,y+sign*(.178+.029*j),.4585),(.445,.014,.002),'Sail',.006,.00055,2)
   for x in (-.214,.214):
    for q in SIDES:b.screw((x,y+.127*q,.459),.010,UP,'Gold')
   for side in SIDES:
    b.chamfer((side*.287,y,.377),(.022,.127,.078),'Brass',.008,.004)
    b.screw((side*.299,y,.379),.011,(side,0,0),'Oxide')
   b.add('PushEnd' if sign<0 else'LaunchEnd',(0,y,.459),'Rocker','Moving pad centre. Local normal +Y.')
  b.mark((0,0,.441),UP,.074)
 b.notes=dict(axis='X',pivotHeight=pivot,tiltLimit=.235,pad=[.48,.51])
 return b
if __name__=='__main__':
 for fn in (cot,teeter):writekit(fn)
