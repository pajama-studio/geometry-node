from native import *
import time
def camera(point,eye,width,w,h):
 s=ctx.scene
 o=s.camera;o.location=Vector(point)+Vector(eye)
 o.rotation_euler=(-Vector(eye)).to_track_quat('-Z','Y').to_euler()
 o.data.type='ORTHO'
 o.data.ortho_scale=width*max(1.,h/w)
 s.render.resolution_x=w;s.render.resolution_y=h
def add(name,md,loc):
 obj=bpy.data.objects.new(name,md);ctx.scene.collection.objects.link(obj)
 obj.location=loc
 return obj
def place_cat(name,at,yaw):
 d=json.loads(((BASE.parent/'cat-lift'/'build')/(name+'.json')).read_text())
 pic=bpy.data.images.load(str((BASE.parent/'cat-lift'/'build')/(name+'.png')))
 anchor=add('Proof | '+name,None,plus(at,(0.,0.,-d['lo'][1])))
 anchor.rotation_euler[2]=yaw
 for k,q in d['parts'].items():
  verts=np.array(q['v']).reshape(-1,3)[:,[0,2,1]]
  verts[:,1]*=-1
  faces=np.array(q['ix']).reshape(-1,3)
  uv=np.asarray(q['uv']).reshape(-1,2)
  md=bpy.data.meshes.new(name+' '+k)
  md.from_pydata(verts.tolist(),[],faces.tolist())
  md.polygons.foreach_set('use_smooth',[True]*len(md.polygons))
  tex=md.uv_layers.new(name='Fur')
  tex.data.foreach_set('uv',uv[faces.ravel()].flatten().astype('float32'))
  mat=bpy.data.materials.new(name+' | '+k);mat.use_nodes=True
  img=mat.node_tree.nodes.new('ShaderNodeTexImage');img.image=pic;img.interpolation='Linear'
  bs=mat.node_tree.nodes['Principled BSDF']
  mat.node_tree.links.new(img.outputs['Color'],bs.inputs['Base Color'])
  bs.inputs['Roughness'].default_value=q['mat']['r']
  bs.inputs['Metallic'].default_value=q['mat']['m']
  md.materials.append(mat);md.update()
  o=add(name+' '+k,md,Z);o.parent=anchor
 return anchor
def lights():
 s=ctx.scene
 s.render.engine='CYCLES';s.cycles.device='CPU'
 s.cycles.use_denoising=True;s.cycles.use_adaptive_sampling=True
 s.cycles.transparent_max_bounces=8;s.cycles.max_bounces=7
 s.cycles.diffuse_bounces=3;s.cycles.glossy_bounces=2
 s.cycles.sample_clamp_indirect=5;s.cycles.adaptive_threshold=.021
 s.render.resolution_percentage=100
 s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB'
 s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=.0
 s.world=bpy.data.worlds.new('Paint room');s.world.use_nodes=True
 bg=s.world.node_tree.nodes.get('Background')
 bg.inputs[0].default_value=(.724,.87,1.,1.);bg.inputs[1].default_value=.438
 md=bpy.data.meshes.new('Paper')
 md.from_pydata([(-90,-90,0),(90,-90,0),(90,90,0),(-90,90,0)],[],[(0,1,2,3)])
 P['Paper']='E0D8C7'
 md.materials.append(paint('Paper'))
 gl=add('Paper',md,(0.,0.,-.00035))
 def lamp(name,p,en,c,size,sun=False):
  data=bpy.data.lights.new(name,'SUN'if sun else'AREA')
  data.energy=en;data.color=c
  if sun:data.angle=size
  else:data.shape='DISK';data.size=size
  v=Vector(p)
  o=add(name,data,v+Vector((0.,0.,1.38)))
  o.rotation_euler=(-v).to_track_quat('-Z','Y').to_euler()
 lamp('Soft sun',(-6.85,-8.52,12.12),3.39,(1,.846,.677),.211,True)
 lamp('Sky', (4.,-3.,5.5),198,(.821,.926,1),4.8)
 lamp('Rim', (1.5,3.5,6.),277,(1.,.854,.623),3.7)
 lamp('Bounce', (-2.4,-4.,2.2),63,(1.,.804,.653),2.8)
 s.camera=add('Proof eye',bpy.data.cameras.new('Lens'),Z)
