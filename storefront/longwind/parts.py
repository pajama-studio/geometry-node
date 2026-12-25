from fittings import *
import importlib
GENERATORS=['forest','brine','glen','harvest','rail']
BUILDINGS=(1,28,41,53,61,81)
def piece(n,lod=0):
 b=Mini(n,lod)
 module=importlib.import_module('houses' if n in BUILDINGS else GENERATORS[(n-1)//20])
 module.build(b)
 assert not set(b.axes)-set(b.layers),b
 assert b.nv()>0
 return b
def seq(args):
 for group in args:
  for piece in group.split(','):
   pair=piece.split('-')
   yield from range(int(pair[0]),int(pair[-1])+1)
