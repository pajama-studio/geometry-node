"""Photograph the real static product. Only the inspection camera moves.
A cut removes the roof. Three different lengths are built with the supplied add-on.
"""
import hashlib,json,sys,os,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
if os.environ.get('BW_TEST_KIT'):
    sys.path.insert(0,str(Path(os.environ['BW_TEST_KIT'])/'Add-on'))
    import bellwater
from photos import *
HASH=lambda f:hashlib.sha256(Path(f).read_bytes()).hexdigest()
TRIAL=os.environ.get('TOUR_TRIAL')=='1'
OUT=WORK/('tour-tiny' if TRIAL else 'tour')
OUT.mkdir(exist_ok=True)
SIZE=(1120,900)
def clamp(t):return max(0,min(t,1))
def ease(t):return t*t*(3-2*t)
def orbit(t,az,el,r):
    a=radians(az);e=radians(el)
    return Vector(t),Vector((r*sin(a)*cos(e),-r*cos(a)*cos(e),r*sin(e)))
def project(rootlist):
    return np.concatenate([vertices for inst in Measured(rootlist).parts.values() for vertices,faces in inst])
def render_clip(label,nframes,w,h,fn,targets,samples=14):
    scene=ctx.scene
    scene.camera.animation_data_clear();scene.camera.data.animation_data_clear()
    scene.cycles.samples=samples if not TRIAL else 5
    scene.cycles.seed=8
    scene.cycles.use_animated_seed=False
    scene.cycles.use_denoising=True
    scene.render.fps=24
    scene.render.use_persistent_data=True
    if os.environ.get('BW_CPU')!='1':
        pref=ctx.preferences.addons['cycles'].preferences
        try:
            pref.compute_device_type='METAL'
            pref.refresh_devices()
            for d in pref.devices:d.use=d.type=='METAL'
            if any(d.use for d in pref.devices):scene.cycles.device='GPU'
        except Exception as ex:print(ex)
    # Check the projected union of the active meshes at each camera angle.
    cloud=targets if isinstance(targets,np.ndarray) else project(targets)
    if len(cloud)>4000:cloud=cloud[convex(cloud)]
    worst=1
    scene.frame_start=1
    scene.frame_end=nframes
    timeline=[]
    cam=scene.camera
    for i in range(nframes):
        t=i/(nframes-1)
        target,axis,span=fn(t)
        camera(target,axis,span,w,h)
        cam.keyframe_insert(data_path='location',frame=i+1)
        cam.keyframe_insert(data_path='rotation_euler',frame=i+1)
        cam.data.keyframe_insert(data_path='ortho_scale',frame=i+1)
        rot=np.array(cam.rotation_euler.to_matrix())
        view=(cloud-np.array(target))@rot
        ext=np.abs(view[:,:2]).max(0)
        margin=1-2*max(ext[0],ext[1]*w/h)/span
        worst=min(worst,margin)
        timeline.append([*cam.location,*cam.rotation_euler,span])
    print('FIT',label,nframes,w,h,'smallest margin',round(worst,4),flush=True)
    if 'measure' in sys.argv:return
    assert worst>.032,(label,worst)
    pref=OUT/(label+'-')
    scene.render.filepath=str(pref)
    scene.render.resolution_percentage=34 if TRIAL else 100
    if TRIAL:
        for i in [1,nframes//2,nframes]:
            scene.frame_set(i)
            scene.render.filepath=str(pref)+str(i).zfill(4)+'.png'
            bpy.ops.render.render(write_still=True)
        return
    scene.render.use_overwrite=True
    scene.frame_set(1)
    assert bpy.ops.render.render(animation=True)=={'FINISHED'}
    src=Path(bpy.data.filepath) if bpy.data.filepath else ROOT/'Add-on'/'bellwater.py'
    digests=[HASH(OUT/(label+'-%04d.png'%n)) for n in range(1,nframes+1)]
    assert len(set(digests))==nframes
    evidence=OUT/'Shots.json'
    results=json.loads(evidence.read_text()) if evidence.is_file() else {}
    results[label]=dict(frames=nframes,source=src.name,source_sha256=HASH(src),camera_script_sha256=HASH(__file__),
        projected_margin=float(worst),first_lens=timeline[0],last_lens=timeline[-1],clip_sha256=hashlib.sha256(''.join(digests).encode()).hexdigest(),
        size=[w,h],samples=scene.cycles.samples)
    evidence.write_text(json.dumps(results,indent=1))
    print('COMPLETE',label,flush=True)
def convex(cloud):
    import bmesh
    bm=bmesh.new()
    vs=[bm.verts.new(q) for q in cloud]
    for i,v in enumerate(vs):v.index=i
    # Keep a dictionary because bmesh operators can re-index their input.
    indices={v:i for i,v in enumerate(vs)}
    hull=bmesh.ops.convex_hull(bm,input=vs,use_existing_faces=False)
    result=[indices[v] for v in hull['geom'] if isinstance(v,bmesh.types.BMVert)]
    if not result:result=[indices[v] for f in bm.faces for v in f.verts]
    assert result
    bm.free()
    return result
def subjects(r):
    arr=[]
    for ob in r:
        for c in ob.children:
            if c.type!='MESH' or c.hide_render:continue
            arr.extend(list(c.matrix_world@Vector(v)) for v in c.bound_box)
    return np.array(arr)

def make(key):
    if key=='Signal':
        group=native('Roll-Call')
        for o in group:
            if o['bw_code'] in ('Line-pack','Air-set'):
                for c in o.children:c.hide_render=True
        select=[r for r in group if r['bw_id']==175 or 180<=r['bw_id']<=184]
        assert len(select)==6
        render_clip(key,72,*SIZE,lambda t:(*orbit((10.592,2.691,1.41),9+11*t,21-5.5*t,12),7.489),select,15)
    elif key.startswith('Body'):
        roots=native('Fleet')
        unit=next(o for o in roots if o['bw_code']==PUMPER)
        for o in roots:
            for c in o.children:c.hide_render=o!=unit
        i=int(key[-1])-1
        s=Spec.preset('WATCH')
        builds=[replace(s,base='SHORT',paint='CANARY',beacon=False,bullbar=False),s,replace(s,base='LONG',paint='FIR')]
        replace_vehicle(unit,builds[i])
        ctx.view_layer.update()
        focus=unit.location+Vector((-1.68,0,1.472))
        def lens(t):
            u=(i*32+31*t)/95
            return *orbit(focus,9+18*u,17+2.5*ease(u),11),7.26
        render_clip(key,32,*SIZE,lens,[unit],11)
    elif key in ('Outside','Inside'):
        group=native('First-Out')
        outside=key=='Outside'
        if not outside:
            for o in group:
                for c in o.children:c.hide_render=c.get('bw_layer','').startswith('Roof · ') or c.type=='LIGHT'
        def lens(t):
            u=(t*41 if outside else 42+t*53)/95
            k=.61*u+.39*ease(u)
            return *orbit((6.,7.5,2.566-1.19*k),16-25*k,23+40*k,28),24.396-1.046*k
        render_clip(key,42 if outside else 54,*SIZE,lens,subjects(group),12)
    elif key in BLOCKS:
        group=native(key)
        def lens(t):
            u=(47*t+(48 if key=='Through-Shift' else 0))/95
            return *orbit((13.5,13.5,1.),14+21*u,36+7.1*u,91),67.188
        render_clip(key,48,*SIZE,lens,subjects(group),11)
if __name__=='__main__':
    args=[a for a in sys.argv[sys.argv.index('--')+1:] if a!='measure']
    for k in args or ['Signal','Body1','Body2','Body3','Outside','Inside','Roll-Call','Through-Shift']:make(k)
