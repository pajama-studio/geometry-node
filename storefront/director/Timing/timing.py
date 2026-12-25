"""Put the exported cue into the Duet director, then render it with the original camera."""
from pathlib import Path
import os,bpy,sys,json,hashlib,time
import numpy as np
sys.dont_write_bytecode=True
sd=Path(__file__).resolve().parents[1]
temp=Path(os.environ['SW'])/'conduct';batch=temp/'alternate';batch.mkdir(exist_ok=True)
library=Path(os.environ['SW'])/'extracted/Town-at-Work-Studio'
os.environ['ARENA']=str(library)
d=Path(os.environ['D'])
sys.path[:0]=list(map(str,[library/'Director',sd,d/'duets',d/'town-at-work']))
import town_duets as plugin
from check import examine
from exchange import snapshot,clean
from take_two import configure,sha,src,meta,ctx
def read(f):return json.loads(f.read_text())
takes=read(temp/'Export.json')
old=read(Path(os.environ['QA'])/'Exports.json')['cases'][0]
assert takes[0]['sha256']==old['sha256']
def compare(row):
    clean()
    code=plugin.parse(row['code']);row['stage']=old['stage']
    assert plugin.spacing(code)==row['stage']['mm']
    hub,arms,_=plugin.build(ctx,library/'Town-at-Work',code,first=1,set_range=True,markers=True)
    assert hub['Cue code']==row['code']
    s=ctx.scene
    assert sorted(row['marks'])==sorted(m.frame for m in s.timeline_markers)
    samples=[[],[]]
    for f in range(97):
        s.frame_set(f+1)
        for i,r in enumerate(arms):samples[i].append(snapshot(r))
    report=examine(row,samples,temp)
    print('IMPORTED',row['code'],report['worst_mm'],report['hands_mm'],flush=True)
    return report,samples
checks=[]
for case in takes:
    proof,samples=compare(case);checks.append(proof)
assert plugin.parse(case['code'])==(13,45,0,24,0)
bpy.ops.wm.open_mainfile(filepath=str(src),use_scripts=False,load_ui=False)
s=ctx.window.scene=bpy.data.scenes[meta['scenes'][0]['scene']];ctx.view_layer.update()
luc,ana=sorted((o for o in s.objects if o.type=='ARMATURE'),key=lambda r:r.location.x)
assert (luc.name,ana.name)==('013-Chef','045-Dancer')
assert ana['Cue offset in frames']==32
# Translate all keys and Bezier handles together. Preserve the original repeat modifier.
curves=ana.animation_data.action.layers[0].strips[0].channelbags[0].fcurves
for c in curves:
    assert len(c.modifiers)==1 and c.modifiers[0].type=='CYCLES' and tuple(c.range())==(33.,129.)
    for k in c.keyframe_points:
        a,b,t=k.handle_left.copy(),k.handle_right.copy(),k.co.copy()
        assert k.handle_left_type==k.handle_right_type=='FREE'
        k.co=t.x-32,t.y;k.handle_left=a.x-32,a.y;k.handle_right=b.x-32,b.y
    c.update()
ana['Cue offset in frames']=0
next(m for m in s.timeline_markers if m.frame==67).frame=35
assert sorted(m.frame for m in s.timeline_markers)==[35,56]
worst=0.;minimum=100;count=0;side=float('inf')
view=np.asarray(s.camera.matrix_world.inverted())
half=s.camera.data.ortho_scale*.5*np.array([1.,.7])
for f in range(97):
    s.frame_set(f+1)
    xs=[]
    for i,actor in enumerate((luc,ana)):
        point=snapshot(actor)
        for name,v in point.items():
            count+=len(v)
            worst=max(worst,float(np.linalg.norm(v-samples[i][f][name],axis=1).max())*1000)
            xy=v@view[:2,:3].T+view[:2,3]
            minimum=min(minimum,float(((half-abs(xy))/(2*half)).min()))
        pts=np.vstack(list(point.values()))
        xs.append(pts[:,0].max()if i==0 else pts[:,0].min())
    side=min(side,float((xs[1]-xs[0])*1000))
print('STAGE',count,worst,minimum,side,flush=True)
assert worst<.002 and minimum>.069 and side>120
configure(s)
log=dict(blender=bpy.app.version_string,source=sha(src),camera=s.camera.name,angle=-38,code=case['code'],curves=len(curves),
         marks=case['marks'],addon_sha=sha(library/'Director/town_duets.py'),version=sha(Path(__file__)),frames=96,control_points=count,screen_margin=minimum,side_mm=side,max_mm=worst,glb=checks)
report=temp/'Control.json'
if report.is_file():assert read(report)==log
report.write_text(json.dumps(log,indent=1))
def path(f):return batch/('%03d.png'%f)
def wrote(s,*_):
    f=s.frame_current
    p=path(f)
    assert p.exists()and p.stat().st_size>50000
    p.with_suffix('.sha256').write_text(sha(p))
    print('RENDER',f,flush=True)
missing=[i for i in range(1,97) if not path(i).exists() or not path(i).with_suffix('.sha256').exists() or sha(path(i))!=path(i).with_suffix('.sha256').read_text()]
if missing:
    s.render.filepath=str(batch/'###.png')
    s.frame_start=min(missing);s.frame_end=max(missing)
    bpy.app.handlers.render_write.append(wrote)
    try:assert 'FINISHED'in bpy.ops.render.render(animation=True,scene=s.name)
    finally:bpy.app.handlers.render_write.remove(wrote)
print('COMPLETE',len(missing),sha(src),flush=True)

