from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from measure import *
clean()
p=LOTS['Railway']()
m=Measured(create(p))
for i,o in enumerate(p):
    if o.code in ('Rail-stop','Lake-Railcar'):
        print('base',i,m.boxes[i])
        for v,t in m.parts[i]:
            for B in v[v[:,2]<.1661][:2]:
                print(B,[(j,m.tree(j).ray_cast((B[0],B[1],.174),(0,0,-1),.02)[0]) for j in range(24,30)])
    elif o.code=='Station-track-3x3':print('track',i,m.boxes[i])
print(m.inspect())
