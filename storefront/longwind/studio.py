"""Native studio, materials, scene assembly and export."""
from fittings import *
import bpy,time
from mathutils import Vector,Matrix
ctx=bpy.context
def material(key):
 m=bpy.data.materials.get('LW | '+key)
 if m:return m
 m=bpy.data.materials.new('LW | '+key);m.use_nodes=True
 bs=m.node_tree.nodes.get('Principled BSDF');base=rgb(key)
 def val(n,v):bs.inputs[n].default_value=v
 val('Base Color',(*base,1))
 glass=key in ('Glass','Clear')
 alpha=.163 if key=='Clear' else (.299 if glass else 1.)
 metal=.446 if key in ('Copper','Gold','Brass','LightBrass','Tarnish','Tin','Steel') else .145 if key in ('Zinc','Iron','Slate','Coal') else 0.
 rough=.103 if glass else .318 if metal else .446 if key in ('Water','Shallow','Deep','Reef') else .642
 val('Roughness',rough);val('Metallic',metal);val('Alpha',alpha)
 if glass:
  m.surface_render_method='DITHERED'
  val('Coat Weight',.4);val('Coat Roughness',.17)
 if key in ('Light','Lamp','Prism','Flame','Dusk'):
  val('Emission Color',(*base,1));val('Emission Strength',{'Flame':3.2,'Light':1.67,'Prism':.928,'Lamp':1.347,'Dusk':.26}[key])
 if not glass and key not in ('Light','Lamp','Prism','Flame','Dusk','Paper','White'):
  # A subtle paint binder in the native edition. Use Object so patch size follows metres.
  tree=m.node_tree;create=tree.nodes.new;link=tree.links.new
  coords=create('ShaderNodeTexCoord');coords.location=(-1160,40)
  mapping=create('ShaderNodeVectorMath');mapping.operation='MULTIPLY';mapping.location=(-958,62)
  wood=key in ('Wood','Teak','Bole','Pinewood','Parchment','Plank','Oak','Beam','Chestnut','Sanded','Sawn','Cedar','Teak','Brawn','Pinewood')
  mapping.inputs[1].default_value=(.85,6.,7.) if wood else (1.2,1.2,2.643)
  link(coords.outputs['Object'],mapping.inputs[0])
  noise=create('ShaderNodeTexNoise');noise.location=(-724,57)
  noise.inputs['Scale'].default_value=2.735 if not wood else 3.17
  noise.inputs['Detail'].default_value=3.5;noise.inputs['Roughness'].default_value=.635
  link(mapping.outputs[0],noise.inputs['Vector'])
  ramp=create('ShaderNodeValToRGB');ramp.location=(-475,60)
  ramp.label='Enamel • glint to shade'
  dark=.781 if metal else .855 if wood else .896
  for elt,k,fac in zip(ramp.color_ramp.elements,(.205,.789),((dark+.014,dark,dark-.026),(1.096,1.078,1.051))):
   elt.position=k;elt.color=(*[min(1.,max(.001,u*v)) for u,v in zip(base,fac)],1.)
  link(noise.outputs['Fac'],ramp.inputs[0]);link(ramp.outputs[0],bs.inputs['Base Color'])
  bump=create('ShaderNodeBump');bump.location=(-412,-247)
  bump.inputs['Distance'].default_value=.0045 if wood else .0035
  bump.inputs['Strength'].default_value=.226 if wood else .146
  link(noise.outputs[0],bump.inputs['Height']);link(bump.outputs[0],bs.inputs['Normal'])
 m.diffuse_color=(*base,alpha);m.metallic=metal;m.roughness=rough
 return m
def reflect(obj,p):
 for k,v in p.items():
  if type(v) in (int,float,str):obj[k]=v
def meshdata(d,name,origin=Z):
 mesh=bpy.data.meshes.new(name)
 mesh.from_pydata(d.v if origin==Z else [sub(q,origin) for q in d.v],[],d.f)
 names=list(dict.fromkeys(d.codes));index={k:i for i,k in enumerate(names)}
 for k in names:mesh.materials.append(material(k))
 mesh.polygons.foreach_set('material_index',[index[k] for k in d.codes])
 if any(d.smooth):mesh.polygons.foreach_set('use_smooth',d.smooth)
 mesh.update()
 return mesh
def install(b,g,loc=Z,rot=0,tag='',parent=None,cache=None,move=True,hide=()):
 name=tag or b.name
 root=put(g,name,None,loc);root.rotation_euler.z=rot
 if parent:root.parent=parent
 reflect(root,b.info)
 root.empty_display_type='CIRCLE';root.empty_display_size=.297
 root.hide_render=False
 for key,d in b.layers.items():
  if key in hide:continue
  label=f'{name} | {key}'
  pivot=b.axes.get(key,{})
  anchor=pivot.get('at',Z)
  k=(b.name,key)
  if cache is not None and k in cache:mesh=cache[k]
  else:
   mesh=meshdata(d,f'{b.name} | {key}',anchor)
   if cache is not None:cache[k]=mesh
  obj=put(g,label,mesh,anchor);obj.parent=root
  if pivot:
   obj['Longwind axis']=pivot.get('axis','Z')
   m=pivot.get('motion')
   if move and m:
    axis='XYZ'.index(pivot['axis'])
    obj['Loop in seconds']=m['seconds']
    for t,rad in angles(m):
     obj.rotation_euler[axis]=rad
     obj.keyframe_insert(data_path='rotation_euler',index=axis,frame=1+round(24*t))
    action=obj.animation_data.action
    action.name=name+' | '+key+' | Loop'
    for layer in action.layers:
     for strip in layer.strips:
      for bag in strip.channelbags:
       for fc in bag.fcurves:
        for knot in fc.keyframe_points:knot.interpolation='LINEAR'
    obj.rotation_euler[axis]=0.
 return root
def clean():
 bpy.ops.wm.read_factory_settings(use_empty=True)
 ctx.preferences.filepaths.save_version=0
 ctx.scene.unit_settings.system='METRIC'
 ctx.scene.unit_settings.length_unit='METERS'
def col(name,parent=None):
 g=bpy.data.collections.new(name)
 (parent if parent is not None else ctx.scene.collection).children.link(g)
 return g
def put(g,name,data,loc=(0,0,0)):
 obj=bpy.data.objects.new(name,data);obj.location=loc;g.objects.link(obj);return obj

def camera(target,delta,span,w=1800,h=1350,lens=None):
    s=ctx.scene
    o=s.camera
    o.location=Vector(target)+Vector(delta)
    o['aim']=[float(v) for v in target]
    o.rotation_euler=(-Vector(delta)).to_track_quat('-Z','Y').to_euler() if delta[0] or delta[1] else (0,0,0)
    o.data.type='PERSP' if lens else 'ORTHO'
    if lens:
        o.data.lens=lens
    else:
        o.data.ortho_scale=span*max(1.,h/w)
    o.data.clip_start=.03
    o.data.clip_end=4000.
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
    s.cycles.samples=16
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
    bg.inputs[0].default_value=(.726,.864,1,1)
    bg.inputs[1].default_value=.411
    g=col('90 | Studio')
    mesh=bpy.data.meshes.new('Seamless backdrop')
    mesh.from_pydata([(-2500,-2500,0),(2500,-2500,0),(2500,2500,0),(-2500,2500,0)],[],[(0,1,2,3)])
    mesh.materials.append(material(paper))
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
    lamp('Early sun',(-6.85,-8.52,12.12),3.65,(1,.832,.655),.159,True)
    lamp('Sky', (6,-5,8),485,(.785,.883,1),7.5)
    lamp('Afternoon rim', (1,6,7),516,(1,.835,.612),5.3)
    lamp('Bounce', (-5,-5,4),139,(1,.766,.598),5.7)
    data=bpy.data.cameras.new('Longwind | Lens')
    s.camera=put(g,'Longwind | View',data)
    camera(target,delta,span,w,h)
    s.render.filepath='//Render/Longwind.png'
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
                v.region_3d.view_location=Vector(scene.camera['aim'])
    for o in scene.objects:
        if o.type=='LIGHT':
            o.hide_select=True

def render(name,samples=10,folder=W/'preview',width=None,height=None):
    s=ctx.scene
    s.cycles.samples=samples
    if os.environ.get('LONGWIND_CPU','1')!='1':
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
