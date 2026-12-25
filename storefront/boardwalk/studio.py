"""Native, metre-scale exhibition and studio. Standard glTF PBR materials."""
from axles import *
import bpy,time,uuid
from mathutils import Vector,Matrix,Euler
ctx=bpy.context
def material(key):
 m=bpy.data.materials.get('BW | '+key)
 if m:return m
 m=bpy.data.materials.new('BW | '+key);m.use_nodes=True;m.use_backface_culling=True
 bs=m.node_tree.nodes.get('Principled BSDF');base=rgb(key)
 def val(n,v):bs.inputs[n].default_value=v
 val('Base Color',(*base,1))
 metal=.71 if key in ('Magnesium','Steel','Stainless','SteelBlue','Brass') else .564 if key.startswith('Truck') else .15 if key in ('Bore','Zinc','Gasket') else 0.
 rough=.25 if key=='Stainless' else .316 if metal else .477 if key.startswith(('Wheel','Band','Core')) else .902 if key.startswith('Grip') else .388 if key.startswith('Print') else .535
 val('Roughness',rough);val('Metallic',metal)
 if key in ('Light','Lamp','Prism','Flame','Dusk'):
  val('Emission Color',(*base,1));val('Emission Strength',{'Flame':3.2,'Light':1.67,'Prism':.928,'Lamp':1.347,'Dusk':.26}[key])
 if key=='PaneDay':
  val('Roughness',.156);val('Alpha',.221);val('Coat Weight',.25)
  m.surface_render_method='DITHERED'
 if key.endswith('Tile'):
  val('Emission Color',(*base,1));val('Emission Strength',1.21 if key in ('SkyTile','CloudTile','GoldTile') else .62)
 if key.startswith(('Print ','Grip ')):
  p=BOOK[int(key.split()[1])-1]
  path=W/('prints' if key.startswith('Print') else 'tops')/(p.slug+'.png')
  if path.is_file():
   # Load encoded bytes directly into a named packed datablock. No path into a user folder.
   image=bpy.data.images.new(key,width=1,height=1,alpha=False)
   relative='//Prints/'+key.replace(' ','-')+'.png'
   image.source='FILE';image.filepath_raw='//'+' '*1021
   image.filepath_raw=relative
   buf=path.read_bytes();image.pack(data=buf,data_len=len(buf))
   for owner in image.packed_files:
    owner.filepath='//'+' '*1021
    owner.filepath=relative
   image.colorspace_settings.name='sRGB'
   assert image.size[0]>=200,(key,list(image.size))
   node=m.node_tree.nodes.new('ShaderNodeTexImage');node.image=image;node.location=(-440,355)
   node.name='Face print';node.label='Replace print here'
   m.node_tree.links.new(node.outputs['Color'],bs.inputs['Base Color'])
  elif not os.environ.get('BW_DRAFT'):raise FileNotFoundError(path)
 m.diffuse_color=(*base,.221 if key=="PaneDay" else 1);m.metallic=metal;m.roughness=rough
 return m
def reflect(obj,p):
 for k,v in p.items():
  if type(v) in (int,float,str):obj[k]=v
def meshdata(d,name,p=None,pivot=None):
 mesh=bpy.data.meshes.new(name)
 points=[scale(sub(a,pivot),.001) for a in d.v] if pivot else [scale(a,.001) for a in d.v]
 mesh.from_pydata(points,[],d.f)
 names=list(dict.fromkeys(d.codes));index={k:i for i,k in enumerate(names)}
 for k in names:mesh.materials.append(material(k))
 mesh.polygons.foreach_set('material_index',[index[k] for k in d.codes])
 if p and p.deckmat in index:
  layer=mesh.uv_layers.new(name='Boardwalk')
  uvs=[]
  for face,k in zip(d.f,d.codes):
   for i in face:
    x,y,_=d.v[i]
    uvs.extend((.5+(x if k==p.gripmat else -x)/p.W,.5+y/p.L))
  layer.data.foreach_set('uv',uvs)
 if any(d.smooth):mesh.polygons.foreach_set('use_smooth',d.smooth)
 mesh.update()
 if any(d.smooth):mesh.set_sharp_from_angle(angle=radians(48))
 return mesh
def install(b,g,loc=(0,0,0),rot=0,tag='',parent=None,cache=None):
 name=tag or b.name
 root=put(g,name,None,loc);root.rotation_euler.z=rot
 if parent:root.parent=parent
 reflect(root,b.info);p=getattr(b,'p',None)
 root.empty_display_type='CIRCLE';root.empty_display_size=.079 if p else .145
 if cache is None:cache={}
 for key,d in b.layers.items():
  label=f'{name} | {key}'
  k=(b.name,key);pivot=None;flip=False
  if p and 'wheel' in key:
   pivot=scale(b.axes[key],.001);k=(b.name,'Wheel')
   flip=key.endswith('L')
  elif p and (key.endswith('truck') or key.endswith('bolts')):
   rear=key.startswith('Rear')
   pivot=(0,p.axley(-1 if rear else 1)*.001,p.dia*.0005)
   if p.gear!='Surf' and not (key.endswith('truck') and p.powered):k=(b.name,key.split(' ')[1]);flip=rear
  if k in cache:mesh=cache[k]
  else:
   mesh=meshdata(d,f'{b.name} | {k[1]}',p,scale(pivot,1000) if pivot else None)
   cache[k]=mesh
  obj=put(g,label,mesh,pivot or (0,0,0));obj.parent=root
  if p:
   obj['Part']=key
   if 'wheel' in key:obj['Spin']=(-1 if flip else 1)
  if flip:obj.rotation_euler.z=pi
 return root
def clean():
 bpy.ops.wm.read_factory_settings(use_empty=True)
 ctx.preferences.filepaths.save_version=0
 ctx.scene.unit_settings.system='METRIC'
 ctx.scene.unit_settings.length_unit='MILLIMETERS'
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
    o.data.clip_start=.002
    o.data.clip_end=140.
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
    bg.inputs[1].default_value=.411
    g=col('90 | Studio')
    mesh=bpy.data.meshes.new('Seamless backdrop')
    mesh.from_pydata([(-140,-140,0),(140,-140,0),(140,140,0),(-140,140,0)],[],[(0,1,2,3)])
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
    lamp('Early sun',(-6.85,-8.52,12.12),3.47,(1,.797,.572),.118,True)
    lamp('Sky', (6,-5,8),485,(.785,.883,1),7.5)
    lamp('Afternoon rim', (1,6,7),516,(1,.835,.612),5.3)
    lamp('Bounce', (-5,-5,4),139,(1,.766,.598),5.7)
    data=bpy.data.cameras.new('Boardwalk | Lens')
    s.camera=put(g,'Boardwalk | View',data)
    camera(target,delta,span,w,h)
    s.render.filepath='//Render/Boardwalk.png'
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

def render(name,samples=10,folder=W/'proofs',width=None,height=None):
    s=ctx.scene
    s.cycles.samples=samples
    if os.environ.get('BOARD_CPU','0')!='1':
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
