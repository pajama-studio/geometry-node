import bpy
from controls import *
from catalog import KITS,LAYOUT
from mathutils import Vector
ctx=bpy.context
V=np.eye(4);V[:3,:3]=[[1,0,0],[0,0,1],[0,-1,0]]
def test(key,load=True,lib=False):
 b=KITS[key]().center()
 if load:
  bpy.ops.wm.open_mainfile(filepath=str(HOME/'Source'/(key+'.blend')),load_ui=False,use_scripts=False)
 get=lambda n:bpy.data.objects[(key+' / 'if lib and n!=key else'')+n]
 root=get(key)
 origin=LAYOUT[key]if lib else Z
 inputs,rules=defs(key)
 assert len(bpy.data.objects)==len(b.nodes)or lib
 vals=[{k:v[t]for k,v in inputs.items()}for t in ['rest','max','min']]
 vals.extend(example(key,i/20)for i in range(21))
 dim=0.;verts=0;native=0
 for n,m in b.layers.items():
  ob=get(n);native+=sum(len(f.vertices)-2 for f in ob.data.polygons)
  assert len(ob.data.vertices)==len(m.v)
  vertices=np.empty(len(m.v)*3,'float32')
  ob.data.vertices.foreach_get('co',vertices)
  verts=max(verts,float(np.max(np.abs(vertices.reshape(-1,3)-np.asarray(m.v)))))
 assert native==b.ntri() and verts<1e-6
 for v in vals:
  for k,val in v.items():root[k]=float(val)
  root.update_tag();ctx.view_layer.update()
  mx=matrices(b,v)
  for n,goal in mx.items():
   o=get(n)
   if o.animation_data:
    for d in o.animation_data.drivers:
     assert d.driver.is_valid and d.driver.is_simple_expression
   actual=np.asarray(o.matrix_world).copy()
   actual[:3,3]-=origin
   err=float(np.max(abs(V@actual@V.T-goal)))
   assert err<2e-6,(n,v,err,actual,goal)
   dim=max(dim,err)
 assert not bpy.data.libraries
 for img in bpy.data.images:
  if img.source=='FILE':assert img.packed_file and img.packed_file.size>0
 return dict(asset=key,controls=list(inputs),bindings=len(rules),poses=len(vals),nodeTransformMax=dim,vertexMax=verts,triangles=native,packed=[im.name for im in bpy.data.images if im.source=='FILE'])
if __name__=='__main__':
 for key in sys.argv[sys.argv.index('--')+1:]:
  if key=='PawIsland':
   bpy.ops.wm.open_mainfile(filepath=str(HOME/'Source'/(key+'.blend')),load_ui=False,use_scripts=False)
   res=[test(n,False,True) for n in LAYOUT]
  else:res=test(key)
  print('Reopened',res)
  (W/(key+'-reopen.json')).write_text(json.dumps(res,indent=2))
