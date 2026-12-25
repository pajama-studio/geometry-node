from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).parent))
from opened import *
folder=WORK/'movie'; folder.mkdir(exist_ok=True)
out=BASE/'Listing'/'Preview'
out.mkdir(exist_ok=True)
for n,(name,pt,delta,span,start) in enumerate([('Morning-Milk',(13.45,4.2,1.7),(4,-14,5.9),13.8,423),('Evening-Post',(6.71,19.58,1.3),(-12,8,9.2),20.97,34)]):
    a=native(name,False)
    if n==0:
        for o in a:
            if o['jl_code'] in ['Postbox','Semaphore','Bollard','Border']:
                for c in o.children:c.hide_render=True
    camera(pt,delta,span,1152,648)
    s=ctx.scene;s.render.use_persistent_data=True
    for j in range(80):
        dest=f'{n*80+j:04d}'
        if (folder/(dest+'.png')).exists():continue
        s.frame_set((start+j*2-1)%s.frame_end+1)
        render(dest,6,folder,1152,648)
