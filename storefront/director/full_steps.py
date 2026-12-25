"""Compare every integral-frame surface from the revised native library to the original walk."""
from pathlib import Path
import bpy,os,sys,time,json
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent))
from precision import actors,target,sha,qa,ctx,WALKS
from exchange import snapshot
proof=json.loads((qa/'Foot-controls.json').read_text())
trial=os.getenv('TRIAL')
updated=Path(trial)/'Town-at-Work/Walk-Cycles.blend' if trial else target
assert sha(updated)==proof['output']
def verify(g):
    cast=actors(g,WALKS)
    ref={a.name:[]for a in cast}
    for f in range(1,34):
        ctx.scene.frame_set(f)
        for r in cast:ref[r.name].append(snapshot(r))
    cast=actors(g,updated)
    actors_data={r.name:dict(frames=0,points=0,worst_mm=0.,exact=True)for r in cast}
    for f in range(1,34):
        ctx.scene.frame_set(f)
        for r in cast:
            a=ref[r.name][f-1];b=snapshot(r)
            assert a.keys()==b.keys() and len(a)==10
            row=actors_data[r.name]
            row['frames']+=1
            for key in a:
                assert a[key].shape==b[key].shape
                row['points']+=len(b[key])
                if np.array_equal(a[key],b[key]):continue
                delta=np.linalg.norm(a[key]-b[key],axis=1).max()*1000
                assert delta<.001,(r.name,f,key,delta)
                row['exact']=False
                if row['worst_mm']<delta:row.update(worst_mm=float(delta),frame=f,part=key)
    return actors_data
started=time.monotonic()
all_data={}
for g in range(1,11):
    all_data.update(verify(g))
    print('WALK',g,len(all_data),round(time.monotonic()-started,1),flush=True)
rows=all_data.values()
result=dict(blender=bpy.app.version_string,reference=sha(WALKS),studio=sha(updated),extracted=bool(trial),
    people=len(all_data),frames=sum(a['frames']for a in rows),points=sum(a['points']for a in rows),
    exact_count=sum(int(a['exact'])for a in rows),peak_mm=max(a['worst_mm']for a in rows),actors=all_data)
assert result['people']==100 and result['frames']==3300 and result['points']>40e6
print('SAMPLES',result['points'],'exact',result['exact_count'],'max',result['peak_mm'],flush=True)
(qa/('Stride-extracted.json' if trial else 'Stride.json')).write_text(json.dumps(result,indent=1))

