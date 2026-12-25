from pathlib import Path
import os,sys,math
from mathutils import Vector
key=sys.argv[-1]
sys.path.insert(0,str(Path(os.environ['D'])/'revisions'/key))
from build import *
import hands
if key in ('LL','RT'):nums=PEOPLE
else:nums=[k for k,v in PARTS.items() if k in [p.stem for p in (Path(os.environ['WORKQC'])/'before'/'actors'/key).glob('*.glb')]]
print('NUM',key,len(nums),len(hands.POSES),nums[:4])
for j,p in enumerate(hands.POSES):
 for idx,rec in enumerate(p):
    s=2*idx-1
    e,w=map(Vector,rec[:2])
    a=Vector((s*.181,-.003,.946+(.279 if CAST[j][9] else 0))) if key=='RT' else Vector((s*.182,.007,1.181))
    alpha=(e-a).angle(w-e)
    print('ANG',key,j,s,round(math.degrees(alpha),1),round((e-a).length,4),round((w-e).length,4),round(math.tan(alpha/2)*.089,4))
