"""Blender reopening, rig support and shape tests. Run against the extracted archive."""
from export import *
from shells import validate
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree
import numpy as np
from collections import Counter
from mathutils import Quaternion
def read(f):
 clean()
 if f.suffix=='.blend':assert 'FINISHED' in bpy.ops.wm.open_mainfile(filepath=str(f),load_ui=False,use_scripts=False)
 else:assert 'FINISHED' in bpy.ops.import_scene.gltf(filepath=str(f),import_shading='NORMALS',merge_vertices=False)
 ctx.view_layer.update()
 assert not bpy.data.libraries and not bpy.data.texts
def roots():
 return {o.get('Number'):o for o in ctx.scene.objects if o.type=='EMPTY' and o.get('Number')}
def parts(root):
 return {o.get('Part'):o for o in root.children if o.type=='MESH'}
def geo(o,world=False):
 m=o.data
 v=np.empty(len(m.vertices)*3,'f');m.vertices.foreach_get('co',v)
 mat=np.array(o.matrix_world if world else o.matrix_local)
 v=(v.reshape(-1,3)@mat[:3,:3].T+mat[:3,3])*1000
 t=np.empty(len(m.loop_triangles)*3,np.int32);m.loop_triangles.foreach_get('vertices',t)
 return v,t.reshape(-1,3)
def bounds_error(v,w):
 # A bidirectional nearest-vertex test. Include edges split by glTF material and normal seams.
 tree=KDTree(len(w))
 for j,p in enumerate(w):tree.insert(p,j)
 tree.balance()
 return max(tree.find(p)[2] for p in v)
def clearance(q,x,y,r,w):
 # Lower bound for the full rotating tyre: distance from triangle bounding
 # boxes to a solid cylinder containing every vertex at every spin angle.
 lo=q.min(axis=1);hi=q.max(axis=1)
 xx=np.maximum(np.maximum(lo[:,0]-x-w,x-w-hi[:,0]),0)
 yy=np.maximum(np.maximum(lo[:,1]-y,y-hi[:,1]),0)
 zz=np.maximum(np.maximum(lo[:,2]-r,r-hi[:,2]),0)
 rr=np.maximum(0,np.hypot(yy,zz)-r)
 return float(np.min(np.hypot(rr,xx)))
def on_ground(v,f,centre):
 tree=BVHTree.FromPolygons(v.tolist(),f.tolist(),all_triangles=True)
 cx,cy,cz=centre
 points=[tree.ray_cast((cx+dx,cy,-1.3),(0,0,1),2.6)[0] for dx in (-1.53,0,1.53)]
 if any(pt is None for pt in points):return False,999
 delta=max(abs(float(pt[2])) for pt in points)
 return delta<.001,delta
def setupcheck(p,root,native,against,broken=False):
 objs=parts(root);assert len(objs)==len(root.children)
 measured={};h=board(p)
 assert set(objs)==set(h.layers)
 assert all(float(abs(t-1))<.00001 for t in root.scale)
 assert len({o.data for k,o in objs.items() if 'wheel' in k})==1
 nv={};reference=[];closest=1e5;floor=0;maxdist=0
 for key,obj in objs.items():
  v,f=geo(obj);nv[key]=(v,f)
  assert np.isfinite(v).all() and len(f)==h.layers[key].triangles(),(p.ident,key,len(f),h.layers[key].triangles())
  if key in ('Deck','Guards','Drive housings','Bindings'):reference.append(v[f])
  w=h.layers[key].v
  dist=max(bounds_error(v,w),bounds_error(w,v));maxdist=max(maxdist,dist)
  assert dist<.001,(p.ident,key,dist)
 shape=np.concatenate(reference)
 for k,o in objs.items():
  if 'wheel' not in k:continue
  v,f=nv[k];xyz=h.axes[k];x,y,r=xyz
  assert np.max(abs(np.array(o.location)*1000-np.array(xyz)))<.001,(p.ident,k,'origin')
  assert abs(float(v[:,2].min()))<.001 and abs(v[:,2].max()-2*r)<.001
  assert max(abs(np.hypot(v[:,1]-y,v[:,2]-r)))-r<.001
  gap=clearance(shape,x,y,r,p.breadth*.5)
  assert gap>.1,(p.ident,k,gap)
  ok,delta=on_ground(v,f,xyz);assert ok,(p.ident,k,'no support',delta)
  floor=max(floor,delta);closest=min(closest,gap)
  if broken:
   assert not on_ground(v+[0,0,5],f,xyz)[0]
   assert clearance(shape-[0,0,39],x,y,r,p.breadth*.5)==0
 color=objs['Deck'].data
 assert color.uv_layers.active
 uv=color.uv_layers.active.data;decks=nv['Deck'][0]
 uvd=0;spots=0
 for face in color.polygons:
  mat=color.materials[face.material_index].name
  if mat not in ('BW | '+p.gripmat,'BW | '+p.deckmat):continue
  sign=-1 if 'Print' in mat else 1
  for i in face.loop_indices:
   x,y,_=decks[color.loops[i].vertex_index];u,v=uv[i].uv
   uvd=max(uvd,abs(u-.5-sign*x/p.W),abs(v-.5-y/p.L));spots+=1
 assert uvd<.00001 and spots>1100,(p.ident,uvd,spots)
 # Ensure each image is present and readable, with the exact encoded source colours.
 for key,folder in ((p.gripmat,'tops'),(p.deckmat,'prints')):
  mat=bpy.data.materials['BW | '+key]
  tex=next(node.image for node in mat.node_tree.nodes if node.type=='TEX_IMAGE')
  assert tex.size[0]>=320 and tex.packed_file is not None
  assert tex.packed_file.data==(W/folder/(p.slug+'.png')).read_bytes(),(p.ident,key,'different packed print')
 measured.update(id=p.ident,pieces=len(objs),triangles=h.ntri(),clearance_mm=closest,support_mm=floor,max_vertex_error_mm=maxdist,uv_error=uvd)
 if native:
  audit=validate(p,sorted(objs.items()))
  measured['surface']=audit
  if audit['unconnected'] or audit['wrong_volume'] or audit['self_crossings'] or audit['flat'] or audit['nonmanifold'] or audit['collisions']:
   raise AssertionError(('INTERFACE',p.ident,audit['groups'],audit['self_crossings'],audit['nonmanifold'],list(audit['unconnected'].values())[:2]))
 if against:
  assert measured['triangles']==against['triangles'] and abs(measured['clearance_mm']-against['clearance_mm'])<.002
 return measured
def testlibrary(base,folder,subset=[]):
 path=base/'Blender/Boardwalk-100.blend';read(path)
 found=roots()
 assert len(found)==100 and len(bpy.data.collections)>=100
 assert len([c for c in bpy.data.collections if c.asset_data])==100
 assert len(bpy.data.images)==200,(len(bpy.data.images),[im.name for im in bpy.data.images][:6])
 res={}
 for p in BOOK:
  root=found[p.ident];c=bpy.data.collections[p.slug]
  assert c.asset_data.catalog_id==cat_id('Boards/'+p.use)
  assert c.preview and min(c.preview.image_size)>=110
  assert (root.location-Vector(c.instance_offset)).length<1e-6
  if subset and p.n not in subset:continue
  res[p.ident]=setupcheck(p,root,True,None,p.n==1)
  print('Native',p.ident,len(c.objects),res[p.ident]['clearance_mm'],flush=True)
 (folder/'Native.json').write_text(json.dumps(res,indent=1))
 return res
def testglbs(base,folder,res,subset=[]):
 rows={}
 for p in BOOK:
  if subset and p.n not in subset:continue
  path=base/'Boards'/(p.slug+'.glb');read(path)
  found=roots()
  assert len(found)==1
  root=found[p.ident];assert root.location.length<1e-5
  r=setupcheck(p,root,False,res.get(p.ident));rows[p.ident]=r
  print('Reimport',p.ident,len(root.children),r['clearance_mm'],flush=True)
 (folder/'GLBs.json').write_text(json.dumps(rows,indent=1))
 return rows
if __name__=='__main__':
 args=sys.argv[sys.argv.index('--')+1:]
 base=Path(args[0]);folder=Path(args[1]);folder.mkdir(parents=True,exist_ok=True)
 subset=[int(j) for j in args[2:] if j.isdigit()]
 res={} if 'glbonly' in args else testlibrary(base,folder,subset)
 if 'nativeonly' not in args:testglbs(base,folder,res,subset)

