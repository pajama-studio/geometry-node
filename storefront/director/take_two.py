"""Render each native pair, from its saved camera. All characters, timing and staging are read back from Duets.blend."""
import sys,os,hashlib,json,time,math
from pathlib import Path
import bpy
ctx=bpy.context
root=Path(os.environ['ARENA'])
src=root/'Duets/Duets.blend'
qa=Path(os.environ['SQA'])
home=Path(os.environ['SW'])/'two'
home.mkdir(exist_ok=True)
base=Path(os.environ['QA'])
meta=json.loads((base/'Native.json').read_text())
contacts=json.loads((qa/'Contacts.json').read_text())
checked=json.loads((base/'Readback.json').read_text())
digest=hashlib.sha256(src.read_bytes()).hexdigest()
assert digest==meta['sha256']==contacts['archive_source']==checked['source']
assert checked['min_image_border']>.07 and not contacts['flags']
def sha(f):
    with open(f,'rb') as stream:return hashlib.sha256(stream.read()).hexdigest()
def configure(s):
    if os.environ.get('MD_CPU','0')!='1':
        try:
            pref=ctx.preferences.addons['cycles'].preferences
            pref.compute_device_type='METAL'
            pref.refresh_devices()
            for d in pref.devices:d.use=d.type=='METAL'
            if any(d.use for d in pref.devices):s.cycles.device='GPU'
        except Exception as ex:print('CPU fallback',ex,flush=True)
    s.render.use_persistent_data=True
    s.render.resolution_percentage=100
    s.render.resolution_x=1120
    s.render.resolution_y=784
    s.render.image_settings.file_format='PNG'
    s.render.image_settings.compression=12
    s.render.image_settings.color_mode='RGB'
    s.cycles.max_bounces=4
    s.cycles.diffuse_bounces=2
    s.cycles.glossy_bounces=1
    s.cycles.use_animated_seed=False
    s.cycles.use_denoising=True
    s.cycles.adaptive_threshold=.035
    s.cycles.samples=6
def render_action(n):
    row=meta['scenes'][n-1]
    scene=row['scene']
    folder=home/('%02d'%n);folder.mkdir(exist_ok=True)
    bpy.ops.wm.open_mainfile(filepath=str(src),use_scripts=False,load_ui=False)
    s=ctx.window.scene=bpy.data.scenes[scene];ctx.view_layer.update()
    first=s.frame_start;last=s.frame_end
    assert (first,last,s.render.fps)==(1,96,24) and s.camera and s.camera.data.type=='ORTHO'
    assert s.render.resolution_x/s.render.resolution_y==1120/784
    assert abs(s.camera.data.ortho_scale-row['frame_width'])<.00001
    assert sorted(m.frame for m in s.timeline_markers)==sorted([row['actor_a_frame'],row['actor_b_frame']])
    assert len([o for o in s.objects if o.type=='ARMATURE'])==2
    configure(s)
    info=dict(version=bpy.app.version_string,source=digest,file=src.name,scene=scene,frame_a=row['actor_a_frame'],
              frame_b=row['actor_b_frame'],angle=row['yaw'],lens=s.camera.data.ortho_scale,first=first,last=last,
              fps=24,samples=s.cycles.samples,width=s.render.resolution_x,height=s.render.resolution_y)
    log=folder/'source.json'
    if log.exists():assert json.loads(log.read_text())==info
    log.write_text(json.dumps(info,indent=1))
    frames=[folder/('%03d.png'%i)for i in range(1,97)]
    s.render.filepath=str(folder/'###.png')
    # Record each completed file. Resuming only skips frames whose hash and context match.
    fresh=[]
    for i,p in enumerate(frames,1):
        record=p.with_suffix('.sha256')
        if not record.exists()or not p.is_file()or sha(p)!=record.read_text().strip():fresh.append(i)
    if not fresh:return
    t=time.monotonic()
    def written(scene,*_):
        f=scene.frame_current
        p=frames[f-1]
        assert p.is_file()and p.stat().st_size>50000 and p.read_bytes()[16:24]==bytes.fromhex('0000046000000310'),p
        p.with_suffix('.sha256').write_text(sha(p))
        print('FRAME',n,f,round(time.monotonic()-t,2),flush=True)
    s.frame_start=min(fresh)
    s.frame_end=max(fresh)
    if 'PILOT_END'in os.environ:s.frame_end=min(int(os.environ['PILOT_END']),s.frame_end)
    print('SET',n,scene,s.cycles.device,s.frame_start,s.frame_end,flush=True)
    if s.frame_start>s.frame_end:return
    bpy.app.handlers.render_write.append(written)
    try:assert 'FINISHED' in bpy.ops.render.render(animation=True,scene=scene)
    finally:bpy.app.handlers.render_write.remove(written)
    for i in range(s.frame_start,s.frame_end+1):
        p=frames[i-1];assert sha(p)==p.with_suffix('.sha256').read_text()
    print('DONE',n,s.frame_end,flush=True)
ids=sys.argv[sys.argv.index('--')+1:]
for n in (range(1,17) if ids==['all']else map(int,ids)):render_action(n)
