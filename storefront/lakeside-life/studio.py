"""Pajama Miniatures | Lakeside Life • render and scene helpers."""
import os,sys,time,json,math
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from core import *
BASE=Path(os.environ.get('MD_OUT',str(HERE/'Output'))).resolve()
WORK=Path(os.environ.get('MD_WORK',str(HERE.parent/'build'/'lakeside-life'))).resolve()
STAGE=WORK/'previews'
KIT=BASE/'Lakeside-Life'
MEDIA=BASE/'Listing'/'Media'
CHECK=BASE/'Verification'
for p in [WORK,STAGE,KIT,MEDIA,CHECK]:
    p.mkdir(exist_ok=True,parents=True)
PALETTE.update(Paper='9DACA4',WarmPaper='DACDB4',LakePaper='91A7AA',Parchment='E8DBC4')
ctx=bpy.context

def clean():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    ctx.preferences.filepaths.save_version=0
    ctx.scene.unit_settings.system='METRIC'
    ctx.scene.unit_settings.length_unit='METERS'

def col(name,parent=None):
    g=bpy.data.collections.new(name)
    (parent if parent is not None else ctx.scene.collection).children.link(g)
    return g

def put(group,name,data,loc=(0,0,0)):
    obj=bpy.data.objects.new(name,data)
    obj.location=loc
    group.objects.link(obj)
    return obj

def camera(target,delta,span,w=1800,h=1350,lens=None):
    s=ctx.scene
    o=s.camera
    o.location=Vector(target)+Vector(delta)
    o.rotation_euler=(-Vector(delta)).to_track_quat('-Z','Y').to_euler() if delta[0] or delta[1] else (0,0,0)
    o.data.type='PERSP' if lens else 'ORTHO'
    if lens:
        o.data.lens=lens
    else:
        o.data.ortho_scale=span
    o.data.clip_start=.03
    o.data.clip_end=500.
    s.render.resolution_x=w
    s.render.resolution_y=h
    return o

def point(g,loc,energy,radius=.382,color=(1,.638,.352),parent=None):
    light=bpy.data.lights.new('Warm bulb','POINT')
    light.energy=energy
    light.color=color
    light.shadow_soft_size=radius
    o=put(g,'Interior | Practical',light,loc)
    if parent is not None:
        o.parent=parent
    return o

def studio(target,delta,span,base=-.001,paper='Paper',w=1800,h=1350,lightsize=None,weather='am'):
    s=ctx.scene
    s.render.engine='CYCLES'
    s.cycles.samples=32
    s.cycles.use_denoising=True
    s.cycles.max_bounces=8
    s.cycles.transparent_max_bounces=12
    s.cycles.diffuse_bounces=3
    s.cycles.glossy_bounces=2
    s.cycles.sample_clamp_indirect=5
    s.cycles.adaptive_threshold=.026
    s.render.resolution_percentage=100
    s.render.image_settings.file_format='PNG'
    s.render.image_settings.color_mode='RGB'
    s.view_settings.view_transform='AgX'
    s.view_settings.look='AgX - Medium High Contrast'
    s.view_settings.exposure=-.025
    s.world=bpy.data.worlds.new('Fresh air')
    if not s.world.use_nodes:
        s.world.use_nodes=True
    bg=s.world.node_tree.nodes.get('Background')
    bg.inputs[0].default_value=(.694,.805,1,1)
    bg.inputs[1].default_value=.505
    g=col('90 | Studio')
    mesh=bpy.data.meshes.new('Seamless backdrop')
    mesh.from_pydata([(-200,-200,0),(200,-200,0),(200,200,0),(-200,200,0)],[],[(0,1,2,3)])
    mesh.materials.append(pigment(paper))
    floor=put(g,'Paper floor',mesh,(0,0,base))
    floor.hide_select=True
    floor.display_type='WIRE'
    sf=(lightsize or span)/13
    def lamp(name,v,power,color,size,sun=False):
        light=bpy.data.lights.new(name,'SUN' if sun else 'AREA')
        light.energy=power if sun else power*sf**2
        light.color=color
        if sun:
            light.angle=size
        else:
            light.shape='DISK'
            light.size=size*sf
        p=Vector(v)*sf
        o=put(g,name,light,Vector(target)+p)
        o.rotation_euler=(-p).to_track_quat('-Z','Y').to_euler()
    lamp('Early sun',(-6.85,-8.52,12.12),3.47,(1,.797,.572),.118,True)
    lamp('Sky', (6,-5,8),485,(.785,.883,1),7.5)
    lamp('Afternoon rim', (1,6,7),516,(1,.835,.612),5.3)
    lamp('Bounce', (-5,-5,4),139,(1,.766,.598),5.7)
    data=bpy.data.cameras.new('Lakeside Life | Lens')
    s.camera=put(g,'Lakeside Life | View',data)
    camera(target,delta,span,w,h)
    s.render.filepath='//Render/Lakeside-Life.png'
    return g

def setup_view():
    scene=ctx.scene
    ctx.view_layer.update()
    bpy.ops.object.select_all(action='DESELECT')
    ctx.view_layer.objects.active=None
    for screen in bpy.data.screens:
        for area in screen.areas:
            for space in area.spaces:
                if space.type=='FILE_BROWSER' and space.params:
                    # Clear the entire fixed directory buffer before assigning the
                    # portable project path. A short assignment leaves stale bytes.
                    space.params.directory=b'//'+b' '*1020
                    space.params.directory=b'//'
            if area.type=='VIEW_3D':
                v=area.spaces.active
                v.overlay.show_extras=False
                v.overlay.show_relationship_lines=False
                v.overlay.show_floor=False
                v.overlay.show_axis_x=False
                v.overlay.show_axis_y=False
                v.shading.type='SOLID'
                v.shading.light='STUDIO'
                v.shading.color_type='MATERIAL'
                v.shading.show_cavity=True
                v.shading.cavity_type='BOTH'
                v.shading.show_object_outline=False
                v.region_3d.view_perspective='CAMERA'
                v.region_3d.view_camera_zoom=18
                v.region_3d.view_distance=scene.camera.data.ortho_scale*.82
                v.region_3d.view_location=scene.camera.location+scene.camera.rotation_euler.to_matrix()@Vector((0,0,-scene.camera.data.ortho_scale))
    for o in scene.objects:
        if o.type=='LIGHT':
            o.hide_select=True

def render(name,samples=10,folder=STAGE,width=None,height=None):
    s=ctx.scene
    s.cycles.samples=samples
    if os.environ.get('MD_CPU','0')!='1':
        try:
            pref=ctx.preferences.addons['cycles'].preferences
            pref.compute_device_type='METAL'
            pref.refresh_devices()
            for d in pref.devices:
                d.use=d.type=='METAL'
            if any(d.use for d in pref.devices):
                s.cycles.device='GPU'
        except Exception as error:
            print('CPU fallback:',error)
    if width:
        s.render.resolution_x=width
    if height:
        s.render.resolution_y=height
    s.render.filepath=str(folder/(name+'.png'))
    start=time.monotonic()
    bpy.ops.render.render(write_still=True)
    print('Rendered:',name,s.render.resolution_x,s.render.resolution_y,s.cycles.device,round(time.monotonic()-start,2),flush=True)

