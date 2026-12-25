"""Profile the eaves and corner intersections against the roof finish, in unscaled metres."""
from pathlib import Path
import os,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from opened import *
def scan(o,fine=.012):
    key=o['bw_code']
    h=HOUSES[key]
    top=select_geo(o,lambda k,c:k.startswith('Roof · ') and k!='Roof · frame',True)
    wall=select_geo(o,lambda k,c:not k.startswith(('Room · ','Roof · ')),True)
    out={}
    for xbase,sx in [(0,1),(h.w,-1)]:
        for ybase,sy in [(0,1),(h.d,-1)]:
            high={};n=0;outside=0;clear=0;entry=None
            samples=np.arange(.11,1.066,fine)
            for u in samples:
                for v in samples:
                    p=(xbase+sx*u,ybase+sy*v,h.h+4.0)
                    a=top.ray_cast(p,(0,0,-1),4.4)[0]
                    b=wall.ray_cast(p,(0,0,-1),4.4)[0]
                    if not b:continue
                    if not a:
                        outside+=1
                        if u>.37 and v>.37:clear+=1
                        continue
                    if b.z>a.z+.00002:
                        n+=1
                        k='drain' if u<.33 and v>.65 else 'corner'
                        gap=round((b.z-a.z)*1000,4)
                        if k not in high:high[k]=[0,gap,u,v]
                        high[k][0]+=1
                        if gap>high[k][1]:high[k][1:]=[gap,u,v]
            out[str(xbase)+' / '+str(ybase)]={'probes':len(samples)**2,'exposed':n,'through':high,'clear':clear,'outside':outside}
    return out
if __name__=='__main__':
    negative='trial' in sys.argv
    if negative:
        clean()
        roots=batch([rec(k) for k in HOUSES])
    result={}
    for glb in ((False,) if negative else (False,True)):
        if not negative:roots=opened('Modules',glb)
        for r in roots:
            key=r['bw_code']
            if key not in HOUSES:continue
            report=scan(r)
            print(key,glb,'exposed',sum(q['exposed'] for q in report.values()),'roof holes',sum(q['clear'] for q in report.values()),'sample',next(iter(report.values()))['through'],flush=True)
            result[('GLB' if glb else 'Blend')+' / '+key]=report
    if not negative:
        assert len(result)==10
        assert all(not q['clear'] and not q['through'] for item in result.values() for q in item.values())
        save_json('Roof-corners.json',result)
