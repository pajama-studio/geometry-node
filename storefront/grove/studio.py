"""Open and photograph the packed, indexed models. Blender 5.0.1."""
import bpy,os,sys,math
import numpy as np
from mathutils import Vector,Matrix
from binary import *
C=bpy.context
def clean():
 bpy.ops.wm.read_factory_settings(use_empty=True)
 C.preferences.filepaths.save_version=0
 C.scene.unit_settings.system='METRIC'
 C.scene.unit_settings.length_unit='METERS'
def col(name,parent=None):
 g=bpy.data.collections.new(name)
 (parent if parent is not None else C.scene.collection).children.link(g)
 return g
def put(g,name,data,loc=(0,0,0)):
 obj=bpy.data.objects.new(name,data)
 obj.location=loc;g.objects.link(obj)
 return obj
def paint():
 name='Grove | Brush colour'
 if bpy.data.materials.get(name):return bpy.data.materials[name]
 m=bpy.data.materials.new(name);m.use_nodes=True
 tree=m.node_tree;create=tree.nodes.new;link=tree.links.new
 bs=tree.nodes.get('Principled BSDF')
 bs.inputs['Roughness'].default_value=.816
 bs.inputs['Specular IOR Level'].default_value=.214
 attr=create('ShaderNodeVertexColor');attr.layer_name='Color';attr.location=(-745,311)
 coord=create('ShaderNodeTexCoord');coord.location=(-1130,-86)
 noise=create('ShaderNodeTexNoise');noise.location=(-872,-61)
 noise.inputs['Scale'].default_value=18.4;noise.inputs['Detail'].default_value=2.65
 noise.inputs['Roughness'].default_value=.731
 link(coord.outputs['Object'],noise.inputs['Vector'])
 ramp=create('ShaderNodeValToRGB');ramp.location=(-621,20);ramp.label='Undercoat and dry brush'
 for e,x,v in zip(ramp.color_ramp.elements,[.201,.746],[(.773,.751,.711,1),(1.116,1.115,1.094,1)]):
  e.position=x;e.color=v
 link(noise.outputs[0],ramp.inputs[0])
 mix=create('ShaderNodeMixRGB');mix.location=(-326,308);mix.blend_type='MULTIPLY';mix.inputs[0].default_value=.886
 link(attr.outputs['Color'],mix.inputs[1]);link(ramp.outputs[0],mix.inputs[2]);link(mix.outputs[0],bs.inputs['Base Color'])
 bump=create('ShaderNodeBump');bump.location=(-328,-104)
 bump.inputs['Distance'].default_value=.0016
 bump.inputs['Strength'].default_value=.174
 link(noise.outputs[0],bump.inputs['Height']);link(bump.outputs[0],bs.inputs['Normal'])
 return m
def tree(k,g,level=2,loc=(0,0,0),editable=False):
 a,doc=decode(destination(k,level))
 name=title(k);mesh=bpy.data.meshes.new(name+' | '+kinds(level))
 v=a['POSITION'][:,[0,2,1]].copy();v[:,1]*=-1
 ix=a['INDICES'];mesh.from_pydata(v.tolist(),[],ix.tolist())
 mesh.polygons.foreach_set('use_smooth',np.full(len(ix),True,dtype='?'))
 color=mesh.color_attributes.new(name='Color',type='BYTE_COLOR',domain='POINT')
 color.data.foreach_set('color',(a['COLOR_0'].astype('f4')/255).ravel())
 mesh.color_attributes.active_color=color
 mesh.materials.append(paint());mesh.update()
 o=put(g,name,mesh,loc)
 if editable:
  config(o,k,a,doc)
 return o
def config(o,k,a,doc):
 m=o.data;b=a['_BUD'];wind=a['_FLEX'][:,1]
 v=b[:,[0,2,1]].copy();v[:,1]*=-1
 for n,typ,node,values in [('wind','FLOAT','value',wind),('detail','INT','value',b[:,3]),('offset','FLOAT_VECTOR','vector',v)]:
  z=m.attributes.new(n,typ,'POINT')
  z.data.foreach_set(node,values.astype('i4' if typ=='INT' else 'f4').ravel())
 xs=spec(k)
 o['tree_id']=code(k);o['variety']=xs['title'];o['family']=xs['family']
 o['height_m']=xs['h'];o['crown_m']=xs['d']
 o['units']='metres'
 rec=json.loads(track(k).read_text());groups={}
 for part,t,i,n,j,f,solid in rec['pieces']:
  key='Leaves' if part in ['Leaf','Leaflet','Fan leaf','Needle','Midrib','Pinna'] else 'Flowers' if part in ['Petal','Stamen','Flower eye','Flower stalk'] else 'Fruit and cones' if part.startswith('Fruit') or part in ['Calyx','Cone','Cone scale','Nut','Nut stem'] else 'Wood'
  groups.setdefault(key,[]).extend(range(i,i+n))
 for name,idx in groups.items():o.vertex_groups.new(name=name).add(idx,1.,'REPLACE')
 wg=o.vertex_groups.new(name='Wind')
 buckets=np.rint(wind*255).astype('i4')
 for i in sorted(set(buckets)):
  if i:wg.add(np.where(buckets==i)[0].tolist(),float(i/255),'REPLACE')
def mat(n,c):
 if bpy.data.materials.get(n):return bpy.data.materials.get(n)
 m=bpy.data.materials.new(n);m.use_nodes=True
 m.diffuse_color=(*c,1)
 bs=m.node_tree.nodes.get('Principled BSDF');bs.inputs['Base Color'].default_value=(*c,1);bs.inputs['Roughness'].default_value=.86
 return m
def fit(center,view,width,w=1000,h=1000):
 s=C.scene;cam=s.camera
 cam.location=Vector(center)+Vector(view)
 cam.rotation_euler=(-Vector(view)).to_track_quat('-Z','Y').to_euler()
 cam['aim']=[float(w) for w in center]
 cam.data.type='ORTHO';cam.data.ortho_scale=width*max(1,h/w)
 cam.data.clip_start=.017;cam.data.clip_end=1200.
 s.render.resolution_x=w;s.render.resolution_y=h
def setup(samples=10,transparent=False,paper=True,scale=1.0):
 s=C.scene
 s.render.engine='CYCLES';s.cycles.samples=samples
 s.cycles.use_denoising=True;s.cycles.max_bounces=6;s.cycles.diffuse_bounces=3;s.cycles.glossy_bounces=2
 s.cycles.sample_clamp_indirect=4;s.cycles.adaptive_threshold=.042
 s.render.resolution_percentage=100;s.render.image_settings.file_format='PNG'
 s.render.image_settings.color_mode='RGBA' if transparent else 'RGB'
 s.render.film_transparent=transparent
 s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
 s.view_settings.exposure=.095
 s.world=bpy.data.worlds.new('Morning air');s.world.use_nodes=True
 bg=s.world.node_tree.nodes.get('Background')
 bg.inputs[0].default_value=(.785,.856,1,1)
 bg.inputs[1].default_value=.62
 g=col('Studio | South garden')
 def lamp(n,x,power,c,size,sun=False):
  light=bpy.data.lights.new(n,'SUN' if sun else 'AREA')
  light.energy=power if sun else power*scale*scale
  light.color=c
  if sun:light.angle=size
  else:light.shape='DISK';light.size=size*scale
  vec=Vector(x)*scale
  p=put(g,n,light,vec+Vector((0,0,2.2)))
  p.rotation_euler=(-vec).to_track_quat('-Z','Y').to_euler()
  p.hide_select=True
 lamp('Sun',(-6.85,-8.52,12.12),3.425,(1,.836,.664),.177,True)
 lamp('Sky',(6,-5,8),465,(.785,.901,1),7.5)
 lamp('Rim',(1,6,7),586,(1,.829,.612),5.3)
 lamp('Bounce',(-5,-5,4),185,(1,.766,.598),5.7)
 if paper:
  mesh=bpy.data.meshes.new('Paper sweep')
  mesh.from_pydata([(-500,-500,0),(500,-500,0),(500,500,0),(-500,500,0)],[],[(0,1,2,3)])
  mesh.materials.append(mat('Warm paper',(.805,.734,.596)))
  floor=put(g,'Paper',mesh,(0,0,-.0001));floor.hide_select=True;floor.display_type='WIRE'
 s.camera=put(g,'Grove | Lens',bpy.data.cameras.new('Grove | Lens'))
 s.render.filepath='//Render/Grove.png'
 return g
def shot(path,samples=None):
 path.parent.mkdir(parents=True,exist_ok=True)
 if samples:C.scene.cycles.samples=samples
 C.scene.render.filepath=str(path)
 bpy.ops.render.render(write_still=True)
 print('RENDERED',path.name,flush=True)
def portrait(k,level=2,px=480,directory='proof',samples=7,globe=(6,-15,3.7),clear=False,imported=False):
 clean();setup(samples,clear,not clear)
 xs=spec(k);h=xs['h'];d=xs['d'];target=(0,0,h*.52)
 if imported:
  bpy.ops.import_scene.gltf(filepath=str(destination(k,level)))
  o=C.object
  o.data.materials[0]=paint()
 else:o=tree(k,col('Study'),level)
 v=Vector(globe)
 basis=np.array((-v).to_track_quat('-Z','Y').to_matrix())
 full=decode(destination(k,2))[0]['POSITION'][:,[0,2,1]].copy()
 full[:,1]*=-1
 q=full@basis
 target=(q.max(0)+q.min(0))*.5@basis.T
 width=float(np.ptp(q,axis=0)[:2].max())*1.1714
 fit(target,globe,width,px,px)
 shot(W/directory/(code(k)+'-'+str(level)+'.png'))
if __name__=='__main__':
 for k in which(sys.argv):portrait(k,px=int(os.getenv('PX','630')),level=int(os.getenv('TIER','2')),directory=os.getenv('DIR','proof'),samples=int(os.getenv('SAMPLES','9')),clear=os.getenv('CLEAR')=='1')
