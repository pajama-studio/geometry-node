from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from contacts import *
for key in BLOCKS:
 r=load_native(key);m=Measured(r)
 for i,rows in m.parts.items():
    if r[i]['wh_code'] in SURFACES:continue
    pts=np.concatenate([v for v,t in rows])
    low=pts[np.min(np.minimum(pts[:,:2]+3,30-pts[:,:2]),axis=1)<-.0001]
    if len(low):print('EDGE',key,i+1,r[i]['wh_code'],low.min(0).round(4).tolist(),low.max(0).round(4).tolist(),flush=True)
 for h in conflicts(m,PLANS[key]()):print('PAIR',*h)

