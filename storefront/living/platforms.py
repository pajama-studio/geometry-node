"""Static plinths. Dimensions in metres. The top surface is at the returned seat height."""
from prep import *
def paving(b,w,d,style):
 stone=style in ('river','pavers','porch')
 base='Teak' if not stone else 'SlateBlue'
 b.chamfer((0,0,.048),(w+.049,d+.046,.096),base,.081,.017)
 b.chamfer((0,0,.095),(w+.016,d+.018,.032),'TealWall' if style!='river' else 'Ivy',.064,.006)
 h=.17
 if style=='river':
  b.chamfer((0,0,.135),(w,d,.07),'Moss',.066,.009)
 else:
  cols=round(w/.62)if stone else 3
  rows=round(d/(.54 if stone else .272))
  for j in range(rows):
   for i in range(cols+(1 if j%2 else 0)):
    lo=max(-w/2,-w/2+w*(i-.5*(j%2))/cols)
    hi=min(w/2,-w/2+w*(i+1-.5*(j%2))/cols)
    x=(lo+hi)*.5;y=(j+.5)*d/rows-d*.5
    pal=['Dune','Pale','Dust','Dune','Dust','Pale']if stone else ['Teak','Fir','WetWood','Fir','Teak','WetWood']
    if style=='pavers':pal=['RainEdge','StoneBlue','RainStone','StoneBlue','RainStone','StoneBlue']
    b.block((x,y,.137),((hi-lo)-.008,d/rows-.009,.066),pal[(j*7+i*5+3*i*j)%6],.009)
 # A finished back, short enough to leave the signboards visible from the other side.
 y=d/2-.079
 if style=='river':
  for j in range(int(w/.39)):
   x=-w/2+.226+j*.392
   b.oval((x,y-.093,.18),(.206,.147,.116+.043*cos(1.68*j)),['RainStone','StoneBlue','RainEdge'][j%3])
   if j%3==0:
    for k in range(6):
     with b.local((x,y-.155,.257),yaw=k*137):
      b.leaf(Z,(.116+.084*(k%2),0,.176+.133*(k%3)),.068,['Ivy','Leaf','Sprout'][k%3],Y,.057)
 else:
  length=int(w/1.48)+1
  for j in range(length+1):
   x=-w/2+.097+(w-.194)*j/length
   b.block((x,y,.592),(.121,.119,.852),'Sea',.011)
   b.block((x,y,1.006),(.151,.15,.069),'Brass',.012)
  for j in range(3):b.block((0,y,.306+j*.252),(w-.101,.094,.181),'Fir'if j!=2 else 'Sea',.014)
 return h
def emit(n,name,b):
 file=W/'temp'/f'{n}bases'/(name+'.glb')
 file.parent.mkdir(exist_ok=True,parents=True)
 b.save(file)
if __name__=='__main__':
 n=int(sys.argv[1]);coords(n)
 if n==2:
  for name,w,d,kind in [('TramWalk',8.88,4.37,'pavers'),('DryYard',7.72,4.326,'timber'),('StonePath',5.97,3.34,'river'),('RainCafe',6.46,5.118,'porch')]:
   b=Art(name,0);paving(b,w,d,kind);emit(n,name,b)
 else:importlib.import_module('stage'+str(n)).build()

