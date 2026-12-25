"""Build an editable studio example and render directly with Cycles."""
import bpy, os, sys, math, time
from pathlib import Path
from mathutils import Vector
base=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base))
import quayside as q

def studio(scene):
    scene.render.engine='CYCLES'
    scene.cycles.samples=32
    scene.cycles.use_denoising=True
    scene.cycles.max_bounces=6
    scene.cycles.transparent_max_bounces=8
    scene.cycles.diffuse_bounces=3
    scene.cycles.glossy_bounces=2
    scene.cycles.sample_clamp_indirect=5
    scene.cycles.adaptive_threshold=.03
    scene.render.resolution_percentage=100
    scene.render.image_settings.file_format='PNG'
    scene.render.image_settings.color_mode='RGB'
    scene.render.resolution_x=2160
    scene.render.resolution_y=1215
    scene.view_settings.view_transform='AgX'
    scene.view_settings.look='AgX - Medium High Contrast'
    scene.view_settings.exposure=-.065
    scene.world=bpy.data.worlds.new('Light over the water')
    bg=scene.world.node_tree.nodes.get("Background")
    bg.inputs[0].default_value=(.68,.81,1,1)
    bg.inputs[1].default_value=.29
    group=bpy.data.collections.new("Studio  /  lights, cameras and floor")
    scene.collection.children.link(group)
    def obj(name,data,pos,target=None):
        ob=bpy.data.objects.new(name,data)
        group.objects.link(ob)
        ob.location=pos
        if target:
            ob.rotation_euler=(Vector(target)-Vector(pos)).to_track_quat('-Z','Y').to_euler()
        return ob
    me=bpy.data.meshes.new("Infinite paper")
    sweep=[(-160,0)]+[(11+8*math.sin(math.pi*j/48),8-8*math.cos(math.pi*j/48)) for j in range(25)]+[(19,50)]
    me.from_pydata([(x,y,z) for y,z in sweep for x in (-160,160)],[],
                   [(j,j+1,j+3,j+2) for j in range(0,len(sweep)*2-2,2)])
    for f in me.polygons:f.use_smooth=True
    me.materials.append(q.material('Studio floor','7f9393'))
    floor=obj("Infinite paper",me,(0,0,-.192))
    floor.hide_select=True
    def lamp(name,pos,target,energy,color,size,sun=False):
        light=bpy.data.lights.new(name,'SUN' if sun else 'AREA')
        light.energy=energy
        light.color=color
        if sun:light.angle=size
        else:light.size=size
        obj(name,light,pos,target)
    lamp("West sun",(-8,-5,9),(0,0,.6),3.25,(1,.776,.557),.081,True)
    lamp("Sky softbox",(5,-5,7),(0,.6,1),671,(.804,.898,1),7.5)
    lamp("Rim",(1,5,7),(0,0,2),858,(1,.807,.546),5.3)
    lamp("Bounce",(-6,-5,5),(-1,.6,1),156,(1,.79,.626),4.8)
    def cam(name,pos,target,scale,lens=0):
        data=bpy.data.cameras.new(name)
        camera=obj(name,data,pos,target)
        if lens:data.lens=lens
        else:
            data.type="ORTHO"
            data.ortho_scale=scale
        data.clip_end=375
        data.passepartout_alpha=1
        return camera
    scene.camera=cam("01 Overview",(-.26,-19,4.874),(0,.65,2.085),12.66)
    cam("02 At eye level",(-.36,-17.4,2.285),(0,.38,1.918),0,69)
    cam("03 Cutter",(-5.63,-3.25,2.058),(-2.91,1.978,1.907),0,73)
    cam("04 Frames",(5.27,-3.111,2.256),(2.792,1.83,1.653),0,69)
    cam("05 Door",(-1.336,-5.654,2.803),(0,.03,1.966),0,41)
    cam("06 Fittings",(2.26,-4.0,2.597),(.29,-.07,2.728),0,65)
    cam("07 Jules",(1.245,-5.887,1.755),(1.46,-.99,.951),0,65)
    cam("08 Nell",(-4.786,-3.69,1.935),(-3.91,1.539,1.032),0,58)
    cam("09 Visitors",(-1.369,-14.142,2.563),(-.076,.42,1.95),0,44)
    return group

def gpu(scene):
    pref=bpy.context.preferences.addons['cycles'].preferences
    try:
        pref.compute_device_type='METAL'
        pref.refresh_devices()
        for d in pref.devices:d.use=d.type=='METAL'
        if any(d.use for d in pref.devices):scene.cycles.device='GPU'
    except Exception:pass

def setup_view(scene):
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type=='VIEW_3D':
                space=area.spaces.active
                space.region_3d.view_perspective='CAMERA'
                space.region_3d.view_camera_zoom=9
                space.overlay.show_overlays=False
                space.shading.color_type='MATERIAL'
                space.shading.show_cavity=True
                space.shading.cavity_type='BOTH'
                space.shading.show_shadows=True
                space.shading.light='STUDIO'
                space.shading.show_object_outline=False

def run():
    q.register()
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene=bpy.context.scene
    preset=os.getenv('PRESET','MARINA')
    bpy.ops.quay.preset(key=preset)
    t=time.time()
    if os.getenv("BARE"):
        scene.quay_settings.artisan=scene.quay_settings.visitor=False
    bpy.ops.quay.build()
    root=bpy.context.active_object
    print('BUILD',round(time.time()-t,2),len(root.children_recursive),flush=True)
    studio(scene)
    w=scene.quay_settings.width
    if preset!='MARINA':
        scene.camera.data.ortho_scale=max(11.34,12.66+1.61*(w-4.2))
    setup_view(scene)
    if os.getenv('SAVE'):
        scene.render.filepath="//Render/Marina.png"
        scene.unit_settings.system="METRIC"
        scene.unit_settings.length_unit="METERS"
        bpy.ops.wm.save_as_mainfile(filepath=str(base/'build/Quayside.blend'),compress=True)
    if os.getenv("ITCH"):
        cam=scene.camera
        cam.data.ortho_scale=12.45
        cam.location=(-.55,-19,8.235)
        cam.rotation_euler=(Vector((0,.64,2.11))-Vector(cam.location)).to_track_quat("-Z","Y").to_euler()
    gpu(scene)
    for arg in sys.argv[sys.argv.index('--')+1:]:
        key,x,y,samples=arg.split(',')
        scene.camera=next(o for o in scene.objects if o.type=='CAMERA' and o.name.startswith(key))
        scene.render.resolution_x=int(x)
        scene.render.resolution_y=int(y)
        scene.cycles.samples=int(samples)
        scene.render.filepath=str(base/'build'/(('ITCH' if os.getenv('ITCH') else ('BARE' if os.getenv('BARE') else preset))+key+'.png'))
        t=time.time()
        bpy.ops.render.render(write_still=True)
        print('RENDER',arg,round(time.time()-t,2),flush=True)

if __name__=='__main__':run()

