from ship import *
from check import pose
for i,(kind,b) in enumerate(maritime()):
 if 'new' in sys.argv and i<44:continue
 clean()
 nm=smallname(i,b)
 install(b,col('Harbour'))
 centre,v,span=pose(b,469,432,(4,-7,6.84) if kind=='Pier' else (5,-7,4.692) if kind=='Boats' else (4,-8,3.79),.097)
 studio(centre,v,span,base=b.bounds()[0][2]-.018,paper='CoolPaper',w=469,h=432)
 render(nm,7,W/'harbour')
