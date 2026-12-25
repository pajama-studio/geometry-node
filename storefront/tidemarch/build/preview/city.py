from village import *
def models():
 return {**beacons(),**dock(),**pieces(),**shops(),**groves()}
def layout():
 items=[]
 def use(n,co=Z,a=0,q=None):
  items.append(node('Unit_%03d_%03d'%(n,len(items)),co,q or yaw(a),n,'Hull',GROUPS[(n-1)//10]))
 def at(n,x,y,a=0,z=0):use(n,(x,y,DECK+z),a)
 for i in (11,12,13):at(i,0,0)
 at(18,0,0,z=-8.71)
 at(14,0,-4.937)
 for i,z in [(1,0),(2,HEIGHT),(3,HEIGHT+.83),(5,HEIGHT+.83+5.1),(6,HEIGHT+.83+5.1+3.37)]:use(i,(0,0,MAIN+z))
 for i,p,a in [(7,WEST,-.684),(8,NORTH,pi),(9,EAST,.628)]:
  use(i,p,a);at(i+8,*p[:2],a)
 for s in [-1,1]:
  at(19,s*(RX-.073),0,s*pi*.5)
  at(10,s*(RX+5.57),0,s*pi*.5)
 for i,(x,y,a) in enumerate([(-10.65,-8.364,-.263),(9.965,-8.371,.07),(-14.82,1.664,-1.42),(12.757,7.248,2.59),(-7.86,9.65,-2.97),(17.293,-3.581,.879)]):
  at(41+i,x,y,a)
  if i in [0,2,4]:
   p=qvec(yaw(a),(.656,-[1.895,0,1.94,0,2.1][i]-.138,2.9))
   at(48,x+p[0],y+p[1],a,p[2])
 for i,x,y in [(91,-15.48,-8.092),(91,5.64,-11.61),(91,12.025,1.449),(91,-3.641,12.154),(92,-9.9,-2.426),(92,8.134,5.958),(92,-16.545,6.579),(92,4.996,11.261),(92,15.708,-8.716),(92,-5.651,-9.883),(92,15.852,3.351)]:at(i,x,y)
 return items
