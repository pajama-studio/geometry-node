"""Install the single-file add-on with a temporary user profile. Run against the extracted copy."""
from pathlib import Path
import os,sys,bpy,hashlib,json
from mathutils import Vector,Matrix
root=Path(os.environ['O'])
isolated=Path(os.environ['BLENDER_USER_SCRIPTS']).resolve()
workspace=Path(os.environ['W']).resolve()
source=Path(os.environ.get('BW_TEST_KIT',str(root/'Frostwick')))/'Add-on'/'frostwick.py'
assert workspace in isolated.parents and isolated==Path(bpy.utils.user_resource('SCRIPTS')).resolve()
assert workspace in Path(os.environ['BLENDER_USER_CONFIG']).resolve().parents
assert source.is_file() and 'frostwick' not in sys.modules
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.context.preferences.use_preferences_save=False
assert bpy.ops.preferences.addon_install(filepath=str(source),overwrite=True)=={'FINISHED'}
installed=isolated/'addons'/'frostwick.py'
assert installed.read_bytes()==source.read_bytes()
assert bpy.ops.preferences.addon_enable(module='frostwick')=={'FINISHED'}
assert bpy.context.preferences.addons.get('frostwick')
assert hasattr(bpy.types,'FW_PT_toys')
wh=sys.modules['frostwick']
assert Path(wh.__file__).resolve()==installed
ctx=bpy.context
s=ctx.scene
s.cursor.location=(7,-9,.3);s.frame_start=10
report=[];old=set()
for i,(style,n,r,roof,rev,lift,duration,moving) in enumerate([('SCARLET',6,2,True,False,.145,192,True),('SPRUCE',8,1.9,True,True,.16,72,True),('MIDNIGHT',4,3.6,False,True,0,720,True),('SCARLET',4,1.9,False,False,.16,96,False),('MIDNIGHT',8,3.6,True,True,.1,240,True)]):
    s.frame_set(10)
    assert bpy.ops.mesh.frostwick_carousel(preset=style,count=str(n),radius=r,cap=roof,reverse=rev,lift=lift,duration=duration,motion=moving)=={'FINISHED'}
    ctrl=ctx.active_object
    assert ctrl not in old and (ctrl.location-s.cursor.location).length<1e-6
    old.add(ctrl)
    assert len(ctrl.children)==2+n
    c=[x for x in ctrl.children if x.animation_data and x.animation_data.action]
    assert len(c)==(1+n if moving else 0)
    singers=[x for x in ctrl.children if x.get('fw_layer','').startswith('Singer')]
    assert len(singers)==n
    for j,t in enumerate(sorted(singers,key=lambda e:e['fw_layer'])):
        angle=j*wh.TAU/n
        local=[Matrix.Rotation(-angle,3,'Z')@v.co for v in t.data.vertices]
        assert all(abs(v.y)<v.x*wh.sin(wh.pi/n)/wh.cos(wh.pi/n) and .72<v.z-lift and v.z+lift<2.298 for v in local)
    if moving:
        for fraction in (.125,.5,1.):
            s.frame_set(10+int(duration*fraction))
            for obj in c:
                a=fraction*wh.TAU*(-1 if rev else 1)
                name=obj['fw_layer']
                z=lift*wh.sin(2*a)*(-1 if int(name[-2:])%2==0 else 1) if 'Singer' in name else 0
                mat=Matrix.Translation((0,0,z))@Matrix.Rotation(a,4,'Z')
                assert max(abs(obj.matrix_local[k][j]-mat[k][j]) for j in range(4) for k in range(4))<.0001
    report.append(dict(paint=style,count=n,roof=roof,radius=r,frames=duration if moving else 0,reverse=rev,objects=len(ctrl.children),animated=len(c)))
assert bpy.ops.preferences.addon_disable(module='frostwick')=={'FINISHED'}
assert not hasattr(bpy.types,'FW_PT_toys')
(root/'Verification'/'Install.json').write_text(json.dumps(dict(pass_tests=report,sha256=hashlib.sha256(source.read_bytes()).hexdigest(),blender=bpy.app.version_string),indent=1))
print('PASS',len(report))
