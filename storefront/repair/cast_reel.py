"""Private, true-motion proof from the ten supplied Blender files, five actors at a time."""
import sys,os,hashlib,json,math,zipfile
from pathlib import Path
import bpy
import numpy as np
from mathutils import Vector
from math import radians
home=Path(os.environ['D'])/'town-at-work'
sys.path.insert(0,str(home))
from studio import ctx,camera,render
from exchange import snapshot
work=Path(os.environ['TW'])/'reel'
work.mkdir(parents=True,exist_ok=True)
source=Path(os.environ['TW'])/'Readback'/'Town-at-Work'
sealed=Path(os.environ['TX'])/'Town-at-Work-v1.0.0.zip'
roster=json.loads((source/'Catalogue.json').read_text())['roles']
trial=os.getenv('TAKE','')
w,h=1920,632
def setup(roll):
    cast=roster[(roll-1)*5:roll*5]
    name=cast[0]['motion_file']
    file=source/name
    digest=hashlib.sha256(file.read_bytes()).hexdigest()
    with zipfile.ZipFile(sealed)as z:
        assert digest==hashlib.sha256(z.read('Town-at-Work/'+name)).hexdigest()
    bpy.ops.wm.open_mainfile(filepath=str(file),load_ui=False,use_scripts=False)
    scene=ctx.scene
    roots=sorted([o for o in scene.objects if o.type=='ARMATURE'],key=lambda o:o.name)
    use=roots[((roll-1)%2)*5:((roll-1)%2+1)*5]
    assert len(use)==5 and [o.name for o in use]==[p['code'] for p in cast] and scene.render.fps==24
    for r in roots:
        if r not in use:
            r.hide_render=True;r.hide_set(True)
            for ob in r.children:ob.hide_render=True;ob.hide_set(True)
        else:
            # Slightly open the carried arm to the camera. Keep one shared ground plane.
            r.location=(0,0,0)
            k=(r.get('tw_main_hand',0) or 0)
            angle={1:-9,6:-9,11:4,12:5,13:44,21:11,37:46,38:-4,47:11,84:12,86:16,97:0}.get(r['tw_number'],k*8)
            r.rotation_euler.z=radians(angle)
    height=1.90
    delta=Vector((0,-9.85,height))
    up=Vector((0,height,9.85)).normalized()
    hi=np.full((5,2),-100.)
    lo=np.full((5,2),100.)
    # A locked camera and placement based on full-frame extrema. No per-frame reframing.
    for frame in range(1,97):
        scene.frame_set(frame)
        for i,r in enumerate(use):
            verts=np.concatenate(list(snapshot(r).values()))
            pos=np.column_stack((verts[:,0],verts[:,1]*up.y+verts[:,2]*up.z))
            hi[i]=np.maximum(hi[i],pos.max(axis=0))
            lo[i]=np.minimum(lo[i],pos.min(axis=0))
    xspan=np.max((hi-lo)[:,0])
    base,top=lo[:,1].min(),hi[:,1].max()
    span=max(xspan*5*1.094,(top-base)*w/h*1.094,7.27)
    mid=(base+top)*.5/up.z
    for i,r in enumerate(use):
        r.location.x=(i-2)*span/5-(hi[i,0]+lo[i,0])*.5
    edge=(hi-lo)[:,0]
    bounds=[{'code':k.name,'left_right_px':float((span/5-edge[i])*.5*w/span),'top_px':float(h/2-(hi[i,1]-mid*up.z)*w/span),'bottom_px':float(h/2-(mid*up.z-lo[i,1])*w/span)} for i,k in enumerate(use)]
    for p in bounds:
        assert min(p['left_right_px'],p['top_px'],p['bottom_px'])>=12,p
    record={'file':name,'sha256':digest,'measured_frames':96,'bounds_px':bounds,'span_m':float(span),'camera_z_m':float(mid+height)}
    out=work/('%02d'%roll)
    out.mkdir(exist_ok=True)
    (out/'shot.json').write_text(json.dumps(record,indent=1))
    print('STAGE',roll,round(float(span),2),[k.name for k in use],flush=True)
    camera((0,0,mid),delta,span,w,h)
    scene.render.use_persistent_data=True
    scene.render.image_settings.file_format='PNG'
    scene.render.image_settings.compression=12
    scene.cycles.max_bounces=4
    scene.cycles.diffuse_bounces=2
    scene.cycles.glossy_bounces=1
    scene.cycles.use_animated_seed=False
    scene.cycles.use_denoising=True
    scene.cycles.adaptive_threshold=.035
    for frame in (list(map(int,trial.split(','))) if trial else range(1,97)):
        file=out/('%03d.png'%frame)
        if file.exists() and file.stat().st_size>100000:continue
        scene.frame_set(frame)
        render('%03d'%frame,6,out)
for item in sys.argv[sys.argv.index('--')+1:]:
    if item=='all':
        for k in range(1,21):setup(k)
    else:setup(int(item))
