"""Two lighting states. Ordinary keyframes only, with no scripts or external dependencies."""
from studio import *
def change(target,key,v,at=2):
 target.keyframe_insert(data_path=key,frame=1)
 setattr(target,key,v)
 target.keyframe_insert(data_path=key,frame=at)
def variant(a):
 s=ctx.scene;s.frame_start=1;s.frame_end=2
 s.timeline_markers.new('Daylight',frame=1);s.timeline_markers.new('Blue hour',frame=2)
 change(s.view_settings,'exposure',.395)
 bg=s.world.node_tree.nodes.get('Background')
 change(bg.inputs[0],'default_value',(.183,.333,.736,1));change(bg.inputs[1],'default_value',.225)
 for o in [o for o in s.objects if o.type=='LIGHT']:
  if o.name=='Early sun':
   colr,power=(.644,.787,.979),.487;change(o.data,'angle',.171)
  elif o.name=='Sky':colr,power=(.254,.529,1),o.data.energy*.228
  elif o.name=='Afternoon rim':colr,power=(1,.491,.231),o.data.energy*.393
  else:colr,power=(1,.396,.168),o.data.energy*.097
  change(o.data,'energy',power);change(o.data,'color',colr)
 settings=[('Flame',33.3,'Gold'),('Lamp',9,'Honey'),('Prism',12,'Gold'),('Dusk',2.135,'Honey'),('Window',.188,'Sky'),('Light',4.1,'Honey')]
 for k,mul,c in settings:
  m=bpy.data.materials.get('BA | '+k)
  if not m:continue
  bs=m.node_tree.nodes['Principled BSDF']
  change(bs.inputs['Emission Color'],'default_value',(*rgb(c),1.))
  change(bs.inputs['Emission Strength'],'default_value',mul)
 m=bpy.data.materials['BA | Paper'];bs=m.node_tree.nodes['Principled BSDF']
 change(bs.inputs['Base Color'],'default_value',(*tint('436181'),1.))
 g=col('91 | Blue hour')
 def glow(parent,p,energy,soft,tag):
  o=point(g,p,0,soft,(1,.49,.154),parent);o.name=tag
  change(o.data,'energy',energy);o.hide_select=True
 models=json.loads((W/'models.json').read_text())
 for d in models:
  obj=bpy.data.objects[d['name']]
  glow(obj,(0,-d['gallery_radius']+.35,d['lamp_center'][2]-.744),107,.611,d['name']+' | Gallery light')
 for ob in list(s.objects):
  if ob.type=='EMPTY' and ob.get('kind')=='Street light':
   glow(ob,(0,0,2.791),56,.412,ob.name+' | Pavement light')
 group=bpy.data.node_groups.new('Evening | light bloom','CompositorNodeTree');s.compositing_node_group=group
 group.interface.new_socket(name='Image',in_out='OUTPUT',socket_type='NodeSocketColor')
 b=group.nodes.new('NodeGroupOutput');aa=group.nodes.new('CompositorNodeRLayers');node=group.nodes.new('CompositorNodeGlare')
 node.inputs['Type'].default_value='Fog Glow';node.inputs['Quality'].default_value='High'
 node.location=(0,0);aa.location=(-267,0);b.location=(379,0)
 for k,v in [('Threshold',1.16),('Size',.546),('Strength',0.)]:node.inputs[k].default_value=v
 group.links.new(aa.outputs['Image'],node.inputs['Image']);group.links.new(node.outputs['Image'],b.inputs['Image'])
 change(node.inputs['Strength'],'default_value',1.381)
 s['Lighting']='Frame 1 • Daylight     Frame 2 • Blue hour'
 s.frame_set(2);ctx.view_layer.update()
 assert bpy.data.objects['Early sun'].data.energy<1
 s.frame_set(1);ctx.view_layer.update()
 assert bpy.data.objects['Early sun'].data.energy>3
