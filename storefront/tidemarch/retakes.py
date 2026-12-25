"""Additional photographs, photographed from the native release."""
from photograph import *
def portrait_shop():
 spot=SHOPS[2]
 target=point_at(spot,(.231,-1.72,2.12))
 camera(target,qvec(yaw(spot[2]),(-1.547,-5.713,.644)),5.4,1620,1194,32.44)
def photograph():
 load('Tidemarch',14)
 portrait_shop();render('shop2',14,PICS)
 macro('lantern',(0,0,38.339),(6,-18,5.327),19.212,1680,1456,n=16)
 macro('entry',(-.091,-9.37,18.02),(1.65,-15.817,4.058),18,1620,1320,32.79,n=14)
 load('Night-Watch',29)
 macro('beacon',(0,0,38.339),(-7,-18,5.338),19.212,1680,1456,n=21)
if __name__=='__main__':photograph()
