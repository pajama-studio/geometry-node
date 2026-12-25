"""Contact sheets of generated meshes for internal inspection. One consistent camera.
Study plates present unequal scale. They are outside the buyer ZIP.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from checks import *
from bounty import *
import importlib.util
for file in ['larder','tableware','furnishings','garden','harbour','animals','trades','town','shops','newcast','booth','vendors','transport']:
    if Path(__file__).with_name(file+'.py').is_file():
        __import__(file)
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else list(PLAN)
out=WORK/'studies'
out.mkdir(exist_ok=True)
for family in args:
    clean()
    group=col(family)
    if family=='Presets':
        codes=[c for c in TENTS]
    else:
        codes=[c for c in PLAN[family] if c in MODELS]
        print('Still in design',family,[c for c in PLAN[family] if c not in MODELS],flush=True)
    if not codes:continue
    cols=6 if len(codes)>=26 else 5 if len(codes)>=13 else 4 if len(codes)>=7 else 3 if len(codes)>=5 else len(codes)
    rows=ceil(len(codes)/cols)
    fine=family in ('People','Buildings')
    pitch=434 if fine else 263 if len(codes)<24 else 203
    delta=Vector((.366,-1.326,.928 if not fine else .492))
    view=np.array((-delta).to_track_quat('-Z','Y').to_matrix())
    data={}
    for i,key in enumerate(codes):
        if key in MODELS:
            fn,layer,note,lot=MODELS[key]
            b=Builder()
            b.layer=layer
            fn(b)
            mesh=b.pack(key)
        else:
            mesh=make(key)
        o=assemble(group,key,mesh)
        ctx.view_layer.update()
        snap=Measured([o])
        lo,hi=snap.boxes[0]
        if abs(lo[2])>.0001 or snap.invalid:print(key,'zmin',round(lo[2],5),'issues',dict(snap.invalid),flush=True)
        data[key]={'triangles':snap.count,'min':lo.round(6).tolist(),'max':hi.round(6).tolist(),'invalid':dict(snap.invalid)}
        cloud=np.concatenate([v for v,t in snap.parts[0]])@view
        mid=(cloud.max(0)+cloud.min(0))*.5
        k=.81/max((cloud.max(0)-cloud.min(0))[:2])
        o.scale=(k,)*3
        dt=np.array([(i%cols-(cols-1)/2),((rows-1)/2-i//cols),0.])
        centre=(dt-k*mid)@view.T
        # Collapse apparent depth onto one backing plane while retaining alignment.
        centre+=delta.normalized() * ((-centre[2]-lo[2]*k)/delta.normalized()[2])
        o.location=centre
    (out/(family+'.json')).write_text(json.dumps(data,indent=2))
    studio((0,0,0),delta*(cols*2.5),max(cols,rows),-.004,paper='WarmPaper',w=cols*pitch,h=rows*pitch)
    render(family,9 if fine else 6,out)
    print('Plate',family,len(codes),sum(i['triangles'] for i in data.values()),flush=True)
