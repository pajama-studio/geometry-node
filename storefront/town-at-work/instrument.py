import sys,os
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from maker import *
from hands import zone
import numpy as np
ids=sys.argv[sys.argv.index('--')+1:]
clean()
for j in map(int,ids):
    p=entries[j-1]
    b=make(p,False)
    meshes=b.pack(p.code)
    x='Left hand' if p.hand==1 else 'Right hand'
    me=meshes[x]
    local=b.socket.inverted()
    groups={}
    for t in me.loop_triangles:
        label=zone(me,t.polygon_index)
        groups.setdefault(label,set()).update(t.vertices)
    print(p.code,b.socket.translation)
    for k,t in groups.items():
        vs=[tuple(local@me.vertices[v].co) for v in t]
        best=max(vs,key=lambda a:a[2])
        print(k,tuple(round(q,4) for q in best),len(t))
        if os.getenv('TRACK') and k in ('Palm','Middle','Little','Index','Thumb'):
            y=sorted({round(v[1]*100) for v in vs})
            print(" ".join(str(u)+"="+str(round(max(v[2] for v in vs if round(v[1]*100)==u)*1000,1)) for u in y[:25]))
    for me in meshes.values():bpy.data.meshes.remove(me)
