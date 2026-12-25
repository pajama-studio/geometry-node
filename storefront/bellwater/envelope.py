"""Check vehicle projection bounds and four independent tread footprints."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from studio import *
import numpy as np
def dims(s):
    b,c=compose(s)
    a=np.array([list(v) for row in b.layers.values() for v in row[0]])
    lo,hi=a.min(0),a.max(0)
    nominal=np.array([c.back,-c.width/2,0.,c.front,c.width/2,c.height])
    return np.concatenate((lo,hi)),nominal
if __name__=='__main__':
    for key in MODELS:
        for wb in BASES:
            for be,bar in [(False,False),(True,True),(False,True),(True,False)]:
                s=replace(Spec.preset(key),base=wb,beacon=be,bullbar=bar)
                a,b=dims(s)
                if abs(a-b).max()>.00002:
                    print('Adjust',key,wb,be,bar,a.round(7),b.round(7),flush=True)
