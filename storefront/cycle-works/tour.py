"""Photograph the real static product. Only the inspection camera moves.
A hard cut removes the roof. Cargo cuts change between addon builds.
"""
import hashlib,json,sys,os,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
if os.environ.get('WH_TEST_KIT'):
    sys.path.insert(0,str(Path(os.environ['WH_TEST_KIT'])/'Add-on'))
    import wheelhouse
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
    if os.environ.get('WH_CPU')!='1':
        pref=ctx.preferences.addons['cycles'].preferences
        try:
            pref.compute_device_type='METAL'
            pref.refresh_devices()
            for d in pref.devices:d.use=d.type=='METAL'
            if any(d.use for d in pref.devices):scene.cycles.device='GPU'
        except Exception as ex:print(ex)
    # The frame check uses every vertex on the active subject. Wide layouts
    # use the eight bounding corners of the plot and its highest roof.
    cloud=targets if isinstance(targets,np.ndarray) else project(targets)
    if len(cloud)>1900:cloud=cloud[convex(cloud)]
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
    assert worst>.014,(label,worst)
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
    src=Path(bpy.data.filepath) if bpy.data.filepath else SOURCE/'Add-on'/'wheelhouse.py'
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
    if key=='Bell':
        r=load_native('Test-Loop',SOURCE)
        visible(r,lambda o,c:o['wh_code'] not in ('Floor-pump','Open-sign','Hoop-bench','Route-post','Flower-tub','Garden-bed'))
        group=[o for o in r if o['wh_code'] in (MAE,OTIS,SEATCODE,STAND,SERVICE,RATCHET,'Repair-mat')]
        render_clip(key,60,*SIZE,lambda t:(*orbit((11.66,19.451,.804),-6+19*(.58*t+.42*ease(t)),21-3*t,6.4),4.08-.093*t),group,17)
    elif key.startswith('Load'):
        clean()
        studio((.964,0,.559),(1.514,-4.263,1.902),3.45,-.0003,'Paper',1600,750,lightsize=3.484)
        index=int(key[-1])-1
        load,paint=[('FLAT','INK'),('BOX','PERSIMMON'),('LIDS','PEA')][index]
        frame=create_cycle(replace(Spec.preset('DECK'),paint=paint,load=load),col('Deckhand'))
        ctx.view_layer.update()
        def lens(t):
            k=(t*35+index*36)/107
            v=.77*k+.23*ease(k)
            return *orbit((.948,0,.577),-25.87+55.479*v,16+6.1*sin(pi*k),4.7),3.358-.053*sin(pi*k)
        render_clip(key,36,1600,750,lens,[frame],16)
    elif key in ('Exterior','Interior'):
        r=load_native('Open-Bay',SOURCE)
        outside=key=='Exterior'
        if not outside:visible(r,lambda o,c:not c.get('wh_layer','').startswith('Roof · ') and c.type!='LIGHT')
        def lens(t):
            u=(35*t if outside else 36+t*47)/83
            k=.41*u+.59*ease(u)
            return *orbit((4.5,4.5,2.444-1.224*k),21-28*k,22+43*k,18.5),15.629-1.246*k
        render_clip(key,36 if outside else 48,*SIZE,lens,subjects(r))
    elif key in ('Test-Loop','Hire-Row'):
        r=load_native(key,SOURCE)
        def lens(t):
            u=(47*t+(48 if key=='Hire-Row' else 0))/95
            return *orbit((13.5,13.5,.741),19+18*u,41-3.2*u,72),68.398
        render_clip(key,48,*SIZE,lens,subjects(r))
if __name__=='__main__':
    for k in sys.argv[sys.argv.index('--')+1:] or ['Bell','Load1','Load2','Load3','Exterior','Interior','Test-Loop','Hire-Row']:make(k)

