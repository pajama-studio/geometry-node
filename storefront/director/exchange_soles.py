"""Measure sub-frame contact in the unmodified 24 Hz GLB walk through Blender's importer."""
import bpy,os,sys,json,time,hashlib
from pathlib import Path
from mathutils import Matrix
import numpy as np
sys.path.insert(0,str(Path(os.environ['D'])/'town-at-work'))
from exchange import import_model
qa=Path(os.environ['SQA'])
root=Path(os.environ.get('TRIAL',os.environ['ARENA']))
kit=root/'Town-at-Work'
records=json.loads((kit/'Catalogue.json').read_text())['roles']
data=[]
t0=time.monotonic()
for index,r in enumerate(records,1):
    p=kit/r['model']
    assert hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256']
    arm=import_model(p)
    arm.animation_data.action=None
    for t in arm.animation_data.nla_tracks:t.mute=True
    for pb in arm.pose.bones:pb.matrix_basis=Matrix.Identity(4)
    a=next(a for a in bpy.data.actions if tuple(a.frame_range)==(0.,32.))
    arm.animation_data.action=a
    arm.animation_data.action_slot=a.slots[0]
    ctx=bpy.context;ctx.view_layer.update()
    s=ctx.scene;assert s.render.fps==24
    shoes=next(o for o in arm.children if o.get('tw_layer')=='Shoes')
    sequence=[]
    for k in range(257):
        s.frame_set(k//8,subframe=(k%8)/8)
        ev=shoes.evaluated_get(ctx.evaluated_depsgraph_get())
        raw=np.empty(len(ev.data.vertices)*3,dtype='f')
        ev.data.vertices.foreach_get('co',raw)
        tr=np.array(ev.matrix_world)
        z=raw.reshape(-1,3)@tr[2,:3]+tr[2,3]
        sequence.append(float(z.min()*1000))
    frame=max(range(257),key=lambda k:abs(sequence[k]))
    integer=max(abs(a)for a in sequence[::8])
    assert integer<.15,(r['number'],integer)
    data.append(dict(actor=r['code'],sha256=r['sha256'],integer_mm=integer,subframe_mm=sequence[frame],frame=frame/8))
    if index%10==0:print('CHECKED',index,round(time.monotonic()-t0,1),flush=True)
out=dict(blender=bpy.app.version_string,actors=len(data),samples=257*len(data),fps=24,samples_per_second=192,extracted='TRIAL'in os.environ,
    integer_max=max(d['integer_mm']for d in data),including_inbetweens=max(abs(d['subframe_mm'])for d in data),items=data)
(qa/('Imported-soles-extracted.json'if out['extracted']else 'Imported-soles.json')).write_text(json.dumps(out,indent=1))
print('ACTORS',len(data),'integer',out['integer_max'],'including inbetweens',out['including_inbetweens'],flush=True)

