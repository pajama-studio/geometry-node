"""Surface elevations in the local prop space, for fitting carried objects."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from grips import *
from newcast import *
clean()
g=col('Support')
for i,code in enumerate(PLAN['People']):
    if i==1:continue
    b=Builder()
    vendor(b,i)
    root=assemble(g,code,b.pack(code))
    hand_groups(root)
    ctx.view_layer.update()
    kids={c['md_layer']:c for c in root.children}
    h=kids['Right hand' if i==2 else 'Left hand']
    verts,_,_=details(h)
    px,py,z= [ (0,-.415,.95836), (0,0,0), (-.378,-.603,1.1389),(.157,-.47,1.06873) ][i]
    for group in h.vertex_groups:
        selected=[]
        for v in h.data.vertices:
            if not any(g.group==group.index for g in v.groups):continue
            q=verts[v.index]
            dx,dy,dz=q.x-px,q.y-py,q.z-z
            r=sqrt(dx*dx+dy*dy)
            if i==0 and (abs(dx)>.266 or abs(dy)>.123):continue
            if i==2 and r>.198:continue
            selected.append([dz*1000,r*1e3,dx*1e3,dy*1e3])
        if selected:print(code,group.name,'highest',np.array(max(selected)).round(2).tolist(),'closest XY',np.array(min(selected,key=lambda a:a[1])).round(2).tolist())

