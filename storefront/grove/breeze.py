"""Two smooth travelling harmonics in the native scene. Exactly eight seconds at 24 fps."""
from studio import *
def breeze():
 name='Grove | Eight second breeze'
 if bpy.data.node_groups.get(name):return bpy.data.node_groups[name]
 g=bpy.data.node_groups.new(name,'GeometryNodeTree')
 g.is_modifier=True
 i=g.interface
 i.new_socket(name='Geometry',in_out='INPUT',socket_type='NodeSocketGeometry')
 for name,d,l,h,info in [('Strength',0.,0.,1.75,'Amount of lean and lift. Zero returns the tree to its rest pose.'),('Phase',0.,0.,6.28319,'Offset the wind across a group of trees.'),('Heading',0.,-6.284,6.284,'Compensate a rotated local frame in radians.'),('Height',4.,.1,24.,'Original height in metres. Leave unchanged when scaling the object.')]:
  a=i.new_socket(name=name,in_out='INPUT',socket_type='NodeSocketFloat')
  a.default_value=d;a.min_value=l;a.max_value=h;a.description=info
 i.new_socket(name='Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry')
 def unit(t,x,y,label):
  o=g.nodes.new(t);o.location=(x,y);o.label=label
  return o
 def wire(arg,p):
  if isinstance(arg,(int,float)):p.default_value=float(arg)
  else:g.links.new(arg,p)
 def mathop(key,a,b,x,y,label=''):
  o=unit('ShaderNodeMath',x,y,label);o.operation=key
  wire(a,o.inputs[0])
  if b is not None:wire(b,o.inputs[1])
  return o.outputs[0]
 inp=unit('NodeGroupInput',-1676,350,'Breeze settings')
 out=unit('NodeGroupOutput',1342,411,'Bent tree')
 base=unit('GeometryNodeInputPosition',-1710,-200,'Local surface')
 pos=unit('ShaderNodeSeparateXYZ',-1512,-200,'Local coordinates')
 wire(base.outputs[0],pos.inputs[0])
 time=unit('GeometryNodeInputSceneTime',-1702,33,'Time')
 omega=mathop('MULTIPLY',time.outputs['Seconds'],math.pi/4,-1451,89,'Eight second loop')
 weight=mathop('DIVIDE',pos.outputs['Z'],inp.outputs['Height'],-1217,-323,'Free length')
 root=mathop('MULTIPLY',weight,weight,-1003,-330,'Stay planted')
 force=mathop('MULTIPLY',root,inp.outputs['Strength'],-759,-371,'Tip weight')
 angle=mathop('ADD',omega,inp.outputs['Phase'],-1199,74,'Start phase')
 drift=mathop('MULTIPLY',pos.outputs['X'],.36,-1197,-101)
 wave=mathop('ADD',angle,drift,-964,26,'Travelling gust')
 fast=mathop('MULTIPLY',wave,3,-745,-144,'Leaf movement')
 high=mathop('SINE',fast,None,-530,-135)
 low=mathop('SINE',wave,None,-533,103)
 fine=mathop('MULTIPLY',high,.031,-309,-135)
 slow=mathop('MULTIPLY',low,.118,-309,100)
 lean=mathop('ADD',slow,fine,-88,110)
 offset=mathop('MULTIPLY',lean,force,132,110,'Push')
 tip=mathop('MULTIPLY',fine,force,133,-130,'Tip lift')
 y=mathop('MULTIPLY',offset,.422,342,99)
 z=mathop('MULTIPLY',tip,.382,342,-128)
 axes=unit('ShaderNodeCombineXYZ',587,133,'Wind vector')
 for j,r in enumerate((offset,y,z)):wire(r,axes.inputs[j])
 rotate=unit('ShaderNodeVectorRotate',785,177,'Wind direction')
 rotate.rotation_type='Z_AXIS'
 wire(axes.outputs[0],rotate.inputs['Vector'])
 wire(inp.outputs['Heading'],rotate.inputs['Angle'])
 move=unit('GeometryNodeSetPosition',1051,445,'Deform the shared surface')
 wire(inp.outputs[0],move.inputs[0]);wire(rotate.outputs[0],move.inputs['Offset'])
 wire(move.outputs[0],out.inputs[0])
 return g
def bind(o,height,strength=0.,phase=0.):
 m=o.modifiers.get('Grove breeze') or o.modifiers.new('Grove breeze','NODES')
 g=breeze();m.node_group=g
 for n,v in (('Strength',strength),('Phase',phase),('Height',height),('Heading',-o.rotation_euler.z)):
  m[g.interface.items_tree[n].identifier]=float(v)
 return m
