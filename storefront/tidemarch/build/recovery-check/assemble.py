from city import *
from studio import *
from mathutils import Quaternion
import uuid
def scene_nodes(lib,nodes,groups=None,instance=True):
 groups=groups or {}
 live={};cache={} if instance else None
 for d in nodes:
  group=d['group'];label=d['name']
  if group not in groups:groups[group]=col(group)
  g=groups[group];m=d['mesh']
  if m:
   item=lib[m];root=install(item,g,d['at'],tag=label,parent=live.get(d['parent']),cache=cache)
   for obj in root.children:
    obj.name=label+' | '+item.info['title']+' | '+obj.data.name.split(' | ')[-1]
    obj.show_transparent=True
  else:
   root=put(g,label,None,d['at']);root.empty_display_size=.324
   if d['parent']:root.parent=live[d['parent']]
  root.rotation_mode='QUATERNION';root.rotation_quaternion=d['q']
  live[label]=root
 ctx.view_layer.update()
 return live
def night():
 s=ctx.scene
 s.view_settings.exposure=.37
 bg=s.world.node_tree.nodes['Background'];bg.inputs[0].default_value=(.194,.275,.552,1);bg.inputs[1].default_value=.278
 for obj in s.objects:
  if obj.type!='LIGHT':continue
  d=obj.data
  if obj.name=='Early sun':d.energy=.673;d.color=(.688,.836,.996);d.angle=.188
  elif obj.name=='Sky':d.color=(.362,.506,.956);d.energy*=.366
  elif obj.name=='Afternoon rim':d.color=(1,.44,.227);d.energy*=.545
  else:d.color=(1,.431,.235);d.energy*=.164
 for key,clr,strength in [('Flame','Gold',29.6),('Lamp','Honey',11.),('Light','Gold',5.2),('Prism','Gold',17.),('Window','Mist',.17),('Dusk','Honey',2.688)]:
  m=bpy.data.materials.get('TM | '+key)
  if not m:continue
  bs=m.node_tree.nodes['Principled BSDF'];bs.inputs['Emission Color'].default_value=(*rgb(clr),1);bs.inputs['Emission Strength'].default_value=strength
 m=bpy.data.materials['TM | Paper'];m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*tint('508CA5'),1)
 g=col('Evening lamps')
 for obj in list(s.objects):
  id=obj.get('id')
  if id in [90,7,8,9,3,47,41,42,43,44,45,46]:
   co,power={3:((0,-1.256,2.819),498),7:((0,0,9.001),106),8:((0,0,8.695),272),9:((0,0,5.083),103),47:((0,-.844,2.231),81),90:((0,0,3.005),54)}.get(id,((.543,-2.311,1.924),48))
   lamp=point(g,co,power,.366,(1,.471,.149),obj);lamp.name='Glow | '+obj.name
 comp=bpy.data.node_groups.new('Lantern haze','CompositorNodeTree')
 s.compositing_node_group=comp
 comp.interface.new_socket(name='Image',in_out='OUTPUT',socket_type='NodeSocketColor')
 target=comp.nodes.new('NodeGroupOutput');target.location=(440,0)
 src=comp.nodes.new('CompositorNodeRLayers');src.location=(-245,0)
 glare=comp.nodes.new('CompositorNodeGlare');glare.inputs['Type'].default_value='Fog Glow';glare.inputs['Quality'].default_value='High'
 for key,value in [('Threshold',1.32),('Size',.449),('Strength',.765)]:glare.inputs[key].default_value=value
 comp.links.new(src.outputs['Image'],glare.inputs['Image']);comp.links.new(glare.outputs['Image'],target.inputs['Image'])
def town_setup(edition='day',t=None):
 clean();lib=models();scene=ctx.scene
 if edition=='dock':
  live=scene_nodes(lib,quay_layout())
  studio((0,1.03,3.1),(10,-22,13),23.6,w=1600,h=1060)
 elif edition=='leg':
  live=scene_nodes(lib,rig(t,True))
  studio((5,0,6.64),(9,-26,6),21.3,w=1600,h=1200)
 else:
  live=scene_nodes(lib,rig(t)+layout())
  studio((0,0,18.67),(52,-65,31),84.16,w=1800,h=1380)
  if edition=='night':night()
 return lib,live
def point_at(spot,local):
 x,y,r=spot
 return plus((x,y,DECK),qvec(yaw(r),local))
def shot(aim,data,w=1000,h=725,samples=6):
 if aim.startswith('shop'):
  index=int(aim[-1]);spot=SHOPS[index];target=point_at(spot,(.23,-1.859,2.372))
  delta=qvec(yaw(spot[2]),(1.841,-9.387,1.079));camera(target,delta,6.381,w,h,45.5)
 elif aim=='legs':camera((-.6,-24.962,6.334),(-20,-19,4),19.81,w,h)
 elif aim=='drive':camera((12.454,-16.489,10.417),(11,-18,-3),12.2,w,h,58)
 elif aim=='light':camera((0,0,37.229),(5,-15,4.52),14.4,w,h)
 elif aim=='rear':camera((0,0,19.68),(-39,68,37),86,w,h)
 elif aim=='street':camera((-1,-9.886,16.763),(1.57,-13.457,3.604),18,w,h,31)
 elif aim=='front':camera((0,0,20),(1,-92,19.821),86,w,h)
 elif aim=='above':camera((0,0,15),(0,0,70),99,w,h)
 elif aim=='small':camera((0,1.09,3.499),(12,-23,12),22.8,w,h)
 elif aim=='under':camera((0,-12,7.122),(11,-31,-5),31,w,h)
 elif aim=='tender':camera((19.902,-.141,15.484),(12.817,-4.629,7.396),11.327,w,h,43.)
 elif aim=='tea':camera((15.063,6.267,16.146),(11.76,12.76,6.104),12,w,h,43)
 render(aim,samples,width=w,height=h)
if __name__=='__main__':
 args=sys.argv[sys.argv.index('--')+1:]
 data=town_setup(args[0],.1374)
 for a in args[1:]:shot(a,data)
