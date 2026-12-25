from pathlib import Path
import sys,os
sys.path.insert(0,str(Path(os.getenv('D'))/'revisions'/'RT'))
from grips import *
clean()
out=[]
for j,person in enumerate(create([rec(a) for a in ACTORS],lighting=False)):
    parts={c['rt_layer']:c for c in person.children}
    if 'r' not in CAST[j][8]:continue
    xyz,tris,knee=details(parts['Trousers'])
    for i,n in enumerate(('Right hand','Left hand')):
        if CAST[j][8][i]!='r':continue
        pts,faces,palm=details(parts[n])
        rays=[]
        for v in pts:
            pt,_,_,d=knee.ray_cast(v,(0,0,-1),.17)
            if pt:rays.append((d,tuple(pt)))
        for v in xyz:
            pt,_,_,d=palm.ray_cast(v,(0,0,1),.17)
            if pt:rays.append((d,tuple(pt)))
        q=min(rays)
        gap=min(knee.find_nearest(p)[3] for p in pts)
        print('REST',j,n,round(q[0]*1000,4),round(gap*1000,4),len(knee.overlap(palm)),q[1])
        out.append(dict(name=ACTORS[j],index=j,hand=n,vertical=q[0],contact=q[1],gap=gap,cross=len(knee.overlap(palm))))
(Path(os.environ['R'])/'Reports'/os.environ.get('RNAME','trial-rests.json')).write_text(json.dumps(out,indent=2))

