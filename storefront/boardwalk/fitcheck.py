"""Assemble the actual saved browser parts again and instance native collections."""
from roundtrip import *
def instantiate(base):
 clean()
 path=base/'Blender/Boardwalk-100.blend'
 with bpy.data.libraries.load(str(path),link=False,assets_only=True) as (src,out):
  out.collections=[q.slug for q in BOOK]
 assert len(out.collections)==100
 # Pull every library asset into a blank file with no display offset supplied.
 g=col('Origin checks')
 public={}
 for p in BOOK:
  c=bpy.data.collections[p.slug]
  o=put(g,'Test '+p.ident,None,(.175,-.45,.33));o.instance_type='COLLECTION';o.instance_collection=c
  public[o.name]=p
 ctx.view_layer.update();deps=ctx.evaluated_depsgraph_get()
 vcount=Counter();drift={};ground={}
 for obj in deps.object_instances:
  if not obj.is_instance:continue
  ob=obj.object;name=obj.parent.name;p=public[name]
  if ob.type=='EMPTY':
   drift[p.ident]=(obj.matrix_world.translation-Vector((.175,-.45,.33))).length*1000
  elif ob.type=='MESH':
   vcount[p.ident]+=1
   if 'wheel' in ob.get('Part',''):
    floor=abs(obj.matrix_world.translation.z*1000-330-p.dia/2)
    ground[p.ident]=max(floor,ground.get(p.ident,0))
 assert len(drift)==len(ground)==len(vcount)==100
 assert max(drift.values())<.002 and max(ground.values())<.002
 assert all(vcount[p.ident]==len(board(p).layers) for p in BOOK)
 return {'asset_instances':len(drift),'children':sum(vcount.values()),'anchor_error_mm':max(drift.values()),'wheel_centre_height_error_mm':max(ground.values())}
def fit(p,folder):
 clean()
 found={}
 for which in ['deck','front','rear','equipment']:
  file=folder/(p.slug+'-'+which+'.glb')
  assert 'FINISHED' in bpy.ops.import_scene.gltf(filepath=str(file),import_shading='NORMALS',merge_vertices=False)
  ctx.view_layer.update()
  for o in ctx.scene.objects:
   if o.type=='MESH':
    key=o['Part']
    if key in found:assert found[key]==o
    found[key]=o
 h=board(p);assert set(found)==set(h.layers)
 error=0;sets={}
 for key,o in found.items():
  v,t=geo(o,True);w=h.layers[key].v
  e=max(bounds_error(v,w),bounds_error(w,v));error=max(error,e)
  assert len(t)==h.layers[key].triangles() and e<.001
  sets[key]=len(t)
  if 'wheel' in key:assert on_ground(v,t,h.axes[key])[0]
 read(folder/(p.slug+'-wheel.glb'));ob=parts(roots()[p.ident])['Front wheel R']
 assert ob.matrix_world.translation.length<.000001
 v,t=geo(ob,True);w=np.array(h.layers['Front wheel R'].v)-np.asarray(h.axes['Front wheel R'])
 assert max(bounds_error(v,w),bounds_error(w,v))<.001
 return {'assembled':sets,'max_vertex_error_mm':error,'centred_wheel_mm':ob.matrix_world.translation.length*1000}
def download(base,folder):
 target=folder/'Downloads';fitset={}
 for path in sorted(target.glob('*.glb')):
  read(path);p=BOOK[int(path.name[:3])-1];r=roots()
  assert list(r)==[p.ident]
  obj=r[p.ident];limit=len(parts(obj));ctx.scene.frame_set(0)
  verts=0;tri=0
  for k,o in parts(obj).items():
   v,f=geo(o,True);assert np.isfinite(v).all()
   verts+=len(v);tri+=len(f)
  if 'edited-roll' in path.name:
   img=next(i for i in bpy.data.images if i.name.startswith('Print'))
   assert tuple(img.size)==(round(2048*p.W/p.L),2048)
  fitset[path.name]=dict(objects=limit,vertices=verts,triangles=tri)
 assert len(fitset)>=15
 res={p.ident:fit(p,target) for p in [BOOK[89],BOOK[99]]}
 return dict(downloads=fitset,refitted=res,catalogue=instantiate(base))
if __name__=='__main__':
 args=sys.argv[sys.argv.index('--')+1:]
 base=Path(args[0]);folder=Path(args[1])
 result=download(base,folder)
 print('Tested',len(result['downloads']),'actual saved GLBs',result['catalogue'],flush=True)
 (folder/'Assembly.json').write_text(json.dumps(result,indent=2))

