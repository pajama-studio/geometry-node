from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from proof_views import *
R=WORK/'pilots'
w=native('Roll-Call')
for o in w:
    if o['bw_code'] in ('Line-pack','Air-set'):
        for c in o.children:c.hide_render=True
for i,key in enumerate([
    [(10.6,2.785,2.189),(2.037,-11,2.771),8.398,1260,1000],
    [(10.694,2.82,2.106),(4.426,-11,2.317),8.953,1260,1000],
    [(10.74,2.763,1.38),(3.58,-11,3.93),7.311,1260,1000],
    [(10.492,3.829,2.746),(4.082,-11,2.371),10.26,1260,1000],
    [(10.681,2.809,1.375),(4.453,-11,3.36),9.936,2208,1242],
    [(10.682,2.801,2.343),(3.228,-11,3.058),7.79,1480,1480],
    [(12.228,2.897,.855),(.48,-7,2.044),3.986,1780,1272]]):
    camera(*key)
    render('Second'+str(i),9,R,810,round(810*key[-1]/key[-2]))
