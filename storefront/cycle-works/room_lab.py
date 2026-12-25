from pathlib import Path
import os,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from houses import *
from shells import *
for key in HOUSES:
    h=HOUSES[key]
    b=building(Builder(),key)
    ms=anchored(b,key)
    print('MODEL',key,flush=True)
    g=Audit(rawdata(ms),False)
    for (a,c),pairs in g.hits.items():
        if (a.startswith('Room') or c.startswith('Room')) and not a.startswith('Floor'):
            i,j=pairs[0]
            print(a,c,len(pairs),g.desc(i)[1:],g.desc(j)[1:])
    fo=g.gather(lambda l,m:l.startswith('Floor'))
    for lx in b.hints['furniture']:
        n,fn,(x,y,z),az=lx
        if z<=.1:
            q=fo.ray_cast((x,y,1),(0,0,-1),2)[0]
            if not q or abs(q.z-z)>.0005:print('floor',n,(x,y,z),q)
    for m in ms.values():bpy.data.meshes.remove(m)

