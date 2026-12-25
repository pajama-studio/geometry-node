"""Production stills. Read only the saved Blender delivery."""
from ship import *
from check import pose
F=W/'plates';F.mkdir(exist_ok=True)
A=json.loads((W/'map.json').read_text());L={l['id']:l for l in A['lots']}
spec=json.loads((W/'models.json').read_text())
def site(i,alt,east,south=0):
 x,y,z=L[i]['anchor'];return (x+east,y+south,z+alt)
def relative(i,angle=31,elev=29):
 a=L[i]['rot']+radians(angle);v=radians(elev)
 return (.98*637*sin(a)*cos(v),-.98*637*cos(a)*cos(v),.98*637*sin(v))
def reopen(filename='Beacon-Hill',dir=NATIVE):
 bpy.ops.wm.open_mainfile(filepath=str(dir/(filename+'.blend')),load_ui=False,use_scripts=False)
 ctx.view_layer.update()
def evening(glow=False):
 # Render a second lighting study with the same positions and geometry.
 s=ctx.scene;s.view_settings.exposure=.405
 bg=s.world.node_tree.nodes.get('Background');bg.inputs[0].default_value=(.183,.333,.736,1);bg.inputs[1].default_value=.225
 for o in [o for o in s.objects if o.type=='LIGHT']:
  if o.name=='Early sun':o.data.energy=.497;o.data.color=(.64,.755,.95);o.data.angle=.178
  elif o.name=='Sky':o.data.color=(.235,.514,1);o.data.energy*=.244
  elif o.name=='Afternoon rim':o.data.color=(1,.491,.205);o.data.energy*=.44
  else:o.data.color=(1,.409,.153);o.data.energy*=.086
 for k,mul,c in [('Flame',35,'Gold'),('Lamp',9,'Honey'),('Prism',12,'Gold'),('Dusk',1.715,'Honey'),('Window',.197,'Sky')]:
  m=bpy.data.materials.get('BA | '+k)
  if not m:continue
  bs=m.node_tree.nodes['Principled BSDF'];bs.inputs['Emission Color'].default_value=(*rgb(c),1.);bs.inputs['Emission Strength'].default_value=mul
 g=col('91 | Trim lights')
 for n,d in enumerate(spec):
  ang=L[n+1]['rot'];z=d['lamp_center'][2]
  v=site(n+1,z-1.399,0);p=plus(v,xy(d['gallery_radius']-.35,ang,.655))
  o=point(g,p,102,.646,(1,.48,.147));o.name=d['name']+' glow'
 if glow:
  group=bpy.data.node_groups.new('Evening | light bloom','CompositorNodeTree')
  s.compositing_node_group=group
  out=group.interface.new_socket(name='Image',in_out='OUTPUT',socket_type='NodeSocketColor')
  b=group.nodes.new('NodeGroupOutput');a=group.nodes.new('CompositorNodeRLayers');node=group.nodes.new('CompositorNodeGlare')
  node.inputs['Type'].default_value='Fog Glow';node.inputs['Quality'].default_value='High';node.location=(0,0);a.location=(-267,0);b.location=(379,0)
  print('Glare inputs',[(p.name,str(p.default_value)[:38]) for p in node.inputs],flush=True)
  for key,val in [('Threshold',1.131),('Size',.516),('Strength',1.337)]:
   if key in node.inputs:node.inputs[key].default_value=val
  group.links.new(a.outputs['Image'],node.inputs['Image']);group.links.new(node.outputs['Image'],b.inputs['Image'])
def shot(name,t,vec,span,w,h,q):
 camera(t,vec,span,w,h);render(name,q,F)
def contact():
 reopen()
 for name,t,v,span in [('All',(0,2,18),(95,-488,392),532),('West',(-14,-4,15),(-208,-513,231),356),('Hills',(1,39,27),(94,-472,213),357),('Coast',(0,-11,13),(108,-570,253),226),('Ferry',(1,-19,6),(103,-549,319),78),('South',(6,-85,5),(-38,-591,163),262),('Westward',(-87,-106,8),(208,-543,228),91),('Steps',(15,21,15),(238,-571,303),68),('Clock',site(86,6,0),relative(86,17,26),41),('Spire',site(1,14,0,4),relative(1,39,23),61),('Twist',site(2,6,0),relative(2,14,24),42),('Point',site(3,11,0,-3),relative(3,10,25),69),('Jetty',site(12,6,0),relative(12,25,19),39),('Back',(2,60,23),(-63,531,352),377)]:
  shot('Test-'+name,t,v,span,864,581,5)
def nightprobe():
 reopen();evening(True)
 for name,t,v,span in [('Dusk',(0,-1,12),(-46,-550,284),418),('Lights',site(2,5,0),relative(2,23,24),39),('Moon',(0,-19,7),(140,-549,261),87)]:
  shot('Test-'+name,t,v,span,926,600,8)
if __name__=='__main__':
 if 'probes' in sys.argv:contact()
 if 'night' in sys.argv:nightprobe()
