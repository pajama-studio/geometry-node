"""One isolated part. The studio dinghy and the courier enter only temporary proof renders."""
from master import *
from photo import lights,place_cat,shot,add
def load(source):
 if source:
  bpy.ops.wm.open_mainfile(filepath=str(M/(NAME+'.blend')),load_ui=False,use_scripts=False)
 else:
  bpy.ops.wm.read_factory_settings(use_empty=True)
  assert bpy.ops.import_scene.gltf(filepath=str(M/(NAME+'.glb')))=={'FINISHED'}
 ctx.view_layer.update()
 return bpy.data.objects[MAIN]
def to_native(pts):
 a=np.asarray(pts).reshape(-1,3)[:,[0,2,1]]
 a[:,1]*=-1
 return a
def hull():
 for m in local('skiff')['geometry']:
  name=m['mat']
  mat=bpy.data.materials.new(name);mat.use_nodes=True
  bs=mat.node_tree.nodes.get('Principled BSDF')
  bs.inputs['Base Color'].default_value=(*m['col'],1.)
  bs.inputs['Roughness'].default_value=m['rough'];bs.inputs['Metallic'].default_value=m['metal']
  md=bpy.data.meshes.new('Reference / '+name)
  md.from_pydata(to_native(m['v']).tolist(),[],np.asarray(m['ix']).reshape(-1,3).tolist())
  md.materials.append(mat)
  md.polygons.foreach_set('use_smooth',[True]*len(md.polygons))
  md.update();md.normals_split_custom_set_from_vertices(to_native(m['n']).tolist())
  add('Proof / '+name,md,Z)
def lighting(lift=0.,onboard=False):
 lights()
 sc=ctx.scene
 sc.view_settings.exposure=.08
 ground=bpy.data.objects['Paper']
 if onboard:ground.location.z=lift-.00014
 for o in list(sc.objects):
  if o.type!='LIGHT':continue
  if o.name=='Soft sun':
   o.data.energy=2.84;o.data.angle=.238
  if o.name=='Rim':o.data.energy=345.
  if o.name=='Bounce':o.data.energy=87.
  if o.name=='Sky':o.data.energy=275.
SHOTS={
 'Seat':((.0,.0,.074),(6.85,-8.86,6.45),1.114,1780,1320),
 'Stern':((.0,.0,.075),(-4.,9.5,6.34),1.084,1600,1190),
 'Seams':((.206,-.132,.097),(7.8,-4.31,5.22),.390,1380,1036),
 'Plan':((0.,0.,.04),(0.,-.001,10.),.892,1240,1240),
 'Profile':((0.,0.,.072),(9.,.0,.0),.851,1400,660),
 'Notch':((.024,.238,.083),(-2.92,9.5,5.02),.795,1436,832),
 'Installed':((0.,-.04,.52),(9.38,-5.81,8.69),3.952,1872,1360),
 'Sitting':((.0,0.,.788),(6.56,-8.63,5.4),1.688,1670,1320),
 'Tail':((0.,.049,.713),(6.37,9.89,7.93),1.495,1580,1300),
 'Aboard':((.0,0.,.784),(7.26,-8.78,7.56),1.854,1700,1270),
 'Empty':((.0,.0,.46),(6.62,-8.61,7.53),1.388,1632,1252)}
def expose(key,quick,source=False):
 root=load(source)
 onboard=key in ['Installed','Sitting','Aboard','Tail','Empty']
 if onboard:
  height=float(bench()['hi'][1])
  root.location.z=height
  hull()
  if key!='Empty':place_cat('watch'if key=='Aboard'else'seat',(0.,0.,height+TOP),0.)
 lowest=min(float(a['lo'][1])for a in pieces(local('skiff')))if onboard else 0.
 lighting(lowest,onboard)
 ctx.view_layer.update()
 shot(('Edit-'if source else'')+key,*SHOTS[key],quick=quick,samples=19)
if __name__=='__main__':
 args=sys.argv[sys.argv.index('--')+1:]
 for key in args[1:]:
  source=key.startswith('Edit-')
  expose(key.split('-')[-1],args[0]=='quick',source)

