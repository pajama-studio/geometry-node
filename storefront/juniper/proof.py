from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).parent))
from opened import *
R=CHECK/'Review';R.mkdir(exist_ok=True)
proof=[]
for key in BLOCKS:
    roots=native(key,False)
    shelf=next(o for o in roots if o['jl_code']=='Baggage-shelf')
    bag=next(o for o in roots if o['jl_code']=='Suitcase')
    for obj in list(bag.children)+[bag]:bpy.data.objects.remove(obj,do_unlink=True)
    f=BASE.parent/'010-Boardwalk/Boardwalk/Boards/001-Night-Ferry.glb'
    skateboard,=import_glb(f,False)
    skateboard.location=shelf.location+Vector((0,0,.825))
    skateboard.rotation_mode="XYZ"
    skateboard.rotation_euler.z=shelf.rotation_euler.z+pi/2
    ctx.view_layer.update()
    name=skateboard.name;sname=shelf.name
    path=WORK/'test'/('Board-'+key+'.blend')
    bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=True)
    bpy.ops.wm.open_mainfile(filepath=str(path),use_scripts=False,load_ui=False)
    skateboard=bpy.data.objects[name];shelf=bpy.data.objects[sname]
    inv=shelf.matrix_world.inverted()
    pts=[inv@o.matrix_world@v.co for o in skateboard.children if o.type=='MESH' for v in o.data.vertices]
    lo=np.min(pts,axis=0);hi=np.max(pts,axis=0)
    print('CHECK',lo,hi,flush=True)
    assert abs(lo[2]-.825)<.0001 and max(abs(lo[0]),abs(hi[0]))<.60 and max(abs(lo[1]),abs(hi[1]))<.295
    assert all(abs(v-1)<.0001 for v in skateboard.scale)
    proof.append(dict(scene=key,board=f.name,sha256=sha(f),shelf_local_min=lo.tolist(),shelf_local_max=hi.tolist(),reopened=True))
save_json('Boardwalk.json',proof)
for key in ['Last-Bell','Platform-One','Morning-Milk','Evening-Post']:
    for glb in (False,True):
        a=opened(key,glb)
        if glb:studio(*CAMS[key],-.241 if key=='Last-Bell' else -.346,'Paper',1736,1350)
        s=ctx.scene
        if key in BLOCKS:
            s.frame_set(88-glb)
            if key=='Morning-Milk':camera((18.3,3.9,1.25),(6.1,-8.7,4.23),12.7,1736,1350)
        render(key+('-GLB' if glb else '-Native'),7,R,908,706)
print('PASS')
