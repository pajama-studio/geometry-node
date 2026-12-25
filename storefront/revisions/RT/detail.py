from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from grips import *
def hit(o,d):
    p,t,a=details(o)
    q,u,b=details(d)
    found=a.overlap(b)
    if not found:return
    c=Counter()
    for i,k in found:
        c[o.data.materials[o.data.loop_triangles[i].material_index].name[5:],d.data.materials[d.data.loop_triangles[k].material_index].name[5:]]+=1
    v=np.array([list(p[m]) for i,k in found for m in t[i]])
    print(' ',o.get('rt_layer'),d.get('rt_layer'),c.most_common(4),v.min(0).round(3),v.max(0).round(3))
clean()
for j,k in enumerate(ACTORS):
    if k not in PARTS:add_asset(THEMES[j//3],k,'People','Seated or standing.',figure,j)
for j in sys.argv[sys.argv.index('--')+1:]:
    j=int(j)
    chair='Myrtle-Chair' if j!=4 else 'Butternut-Chair'
    o,d=create([rec(ACTORS[j]),rec(chair)],lighting=False)
    print(ACTORS[j],CAST[j][8])
    v={c.get('rt_layer'):c for c in o.children}
    for c in ('Left hand','Right hand'):
        hit(v[c],v['Wardrobe'])
    if not CAST[j][9]:
        for c in o.children:
            for h in d.children:hit(c,h)
    if 'Palm prop' in v:
        a=v['Palm prop']; w=v['Left hand' if CAST[j][8][1] in 'tp' else 'Right hand']
        p,t,h=details(a)
        z=min(q.z for q in p)
        print(' base',round(z,4),sorted([(round(q.x,3),round(q.y,3),round(q.z,4)) for q in details(w)[0] if q.z>=z])[:7])
