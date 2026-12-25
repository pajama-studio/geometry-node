"""Exercise the shipped F12 experience using saved render settings without importing a product module."""
import bpy, os, json, struct, hashlib, sys, time
from pathlib import Path
O=Path(os.environ['O'])
P=Path(os.environ['BW_TEST_KIT'])
D=Path(os.environ['W'])/'checks'
D.mkdir(parents=True,exist_ok=True)
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def inspect(key):
    f=P/'Scenes'/(key+'.blend')
    before=h(f)
    bpy.ops.wm.open_mainfile(filepath=str(f),load_ui=True,use_scripts=False)
    assert 'bellwater' not in sys.modules and 'bellwater' not in bpy.context.preferences.addons
    s=bpy.context.scene
    c=s.camera
    lights=[o for o in s.objects if o.type=='LIGHT' and not o.hide_render]
    assert c and len(lights)>=4 and not bpy.data.libraries and not bpy.data.texts
    assert s.render.engine=='CYCLES' and s.cycles.samples==32
    assert s.render.resolution_percentage==100 and s.render.image_settings.file_format=='PNG'
    path=s.render.filepath
    assert path=='//Render/Bellwater.png'
    original=(tuple(c.matrix_world),c.data.ortho_scale,s.frame_current)
    start=time.perf_counter()
    assert bpy.ops.render.render(write_still=False)=={'FINISHED'}
    duration=time.perf_counter()-start
    out=D/('Opened-'+key+'.png')
    bpy.data.images['Render Result'].save_render(filepath=str(out),scene=s)
    blob=out.read_bytes()
    assert blob[:8]==b'\x89PNG\r\n\x1a\n'
    size=list(struct.unpack_from('!II',blob,16))
    assert size==[s.render.resolution_x,s.render.resolution_y] and len(blob)>60000
    assert original==(tuple(c.matrix_world),c.data.ortho_scale,s.frame_current)
    assert path==s.render.filepath and before==h(f)
    print('Unaltered scene rendered',key,size,f'{duration:.2f}s',flush=True)
    return dict(sha256=before,render_sha256=h(out),size=size,seconds=round(duration,3),device=s.cycles.device,
                lights=len(lights),frame=s.frame_current,camera=c.name,span=c.data.ortho_scale,samples=s.cycles.samples)
if __name__=='__main__':
    run={k:inspect(k) for k in ('Last-Turn','First-Out','Fleet','Roll-Call','Through-Shift','Modules')}
    (O/'Verification'/'First-render.json').write_text(json.dumps(dict(
        blender=bpy.app.version_string,summary='Opened the six extracted native files in factory-startup Blender with scripts disabled. Rendered frame 1 using saved cameras, materials, studio, samples and resolution. Only the render result was saved, outside the buyer tree.',scenes=run),indent=1))
