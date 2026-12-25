from platforms import *
from waterways import *
def build():
 for level in(0,1):
  b=Canal("Basin",level);slab(b,2,True);emit(7,'Basin'+str(level),b)
  b=Canal("Plinth",level);elevation(b);emit(7,'Plinth'+str(level),b)

