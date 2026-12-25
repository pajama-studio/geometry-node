"""Exercise each drop-in collection in isolation, including its independently stowed action."""
import bpy,sys,json,hashlib
from pathlib import Path
from mathutils import Vector
from publish_local import *
from reopen import V
from itertools import combinations
ctx=bpy.context
def validate(archive,out):
 folder=archive/'Library'
 f=folder/'Paw-Island.blend'
 cat={s.split(':')[0]:s.split(':')[1]for s in (folder/'blender_assets.cats.txt').read_text().splitlines()if ':'in s}
 assert len(cat)==10
 bpy.ops.wm.open_mainfile(filepath=str(f),load_ui=False,use_scripts=False)
 assert not bpy.data.libraries and not bpy.data.texts
 assert len(ctx.scene.objects)==100 and len(bpy.data.actions)==100
 assert all(im.filepath.startswith('//')and im.packed_file for im in bpy.data.images if im.source=='FILE')
 photos={};catalogues={};boxes={};notes=sorted(q.name for q in ctx.scene.objects)
 for o in ctx.scene.objects:
  assert o.instance_type=='COLLECTION'
  c=o.instance_collection
  n=int(c.name[:3]);r=ROWS[n-1];k=r['key']
  assert c.asset_data and c.asset_data.author=='Pajama Miniatures'
  assert c.name==f"{n:03d} "+r['titleEn']
  assert cat[c.asset_data.catalog_id]==f"{r['series']:02d} "+r['group']
  assert c.preview.image_size[0]>100 and c.preview.image_size[1]>100
  photos[n]=hashlib.sha256(np.array(c.preview.image_pixels,dtype=np.int64).tobytes()).hexdigest()
  catalogues[n]=c.name
  assert o.location.z==0 and c.objects[k]['Saved action'].name==r['clip']
  vs=[o.matrix_world@(ob.matrix_world@Vector(co))for ob in c.objects if ob.type=='MESH'for co in ob.bound_box]
  # Rotated local bounding boxes are more conservative than the actual vertices.
  boxes[n]=np.array([np.min(vs,axis=0),np.max(vs,axis=0)])
 assert len(set(photos.values()))==100
 assert len(boxes)==100
 space=min(np.max(np.maximum(a[0,:2]-b[1,:2],b[0,:2]-a[1,:2]))for a,b in combinations(boxes.values(),2))
 print('OVERVIEW GAP',space,flush=True)
 assert space>=.745
 checks=[]
 for i,r in enumerate(ROWS):
  n=i+1;k=r['key']
  bpy.ops.wm.read_factory_settings(use_empty=True)
  with bpy.data.libraries.load(str(f),link=False,assets_only=True)as (library,data):
   assert len(library.collections)==100
   data.collections=[catalogues[n]]
  collection=data.collections[0]
  ctx.scene.collection.children.link(collection)
  ctx.view_layer.update()
  assert not any(o.library for o in collection.objects)
  assert all(im.packed_file and im.packed_file.size for im in bpy.data.images if im.source=='FILE')
  b=KITS[k]().center()
  owner=collection.objects[k]
  assert owner.location.length<1e-7 and len(collection.objects)==len(b.nodes)
  assert not owner.animation_data or not owner.animation_data.action
  assert len(bpy.data.actions)==1 and owner['Saved action']==bpy.data.actions[r['clip']]
  get=lambda node:collection.objects[k+' / '+node if node!=k else k]
  tri=0
  for name,m in b.layers.items():
   o=get(name)
   tri+=sum(len(p.vertices)-2 for p in o.data.polygons)
   vertices=np.empty(len(m.v)*3,'float32')
   o.data.vertices.foreach_get('co',vertices)
   assert np.max(abs(vertices.reshape(-1,3)-m.v))<1.e-6
   for mat,tone in zip(o.data.materials,dict.fromkeys(m.codes)):
    assert np.max(abs(np.array(mat.diffuse_color[:3])-rgb(tone)))<1.e-6,(k,mat.name,tone)
  assert tri==b.ntri()
  sliders,rules=defs(k)
  manual=[{a:y[p]for a,y in sliders.items()}for p in ['rest','min','max']]
  peak=0
  def compare(user):
   errors=[]
   for name,goal in matrices(b,user).items():
    ob=get(name)
    if ob.animation_data:
     assert all(d.driver.is_valid and d.driver.is_simple_expression for d in ob.animation_data.drivers)
    err=np.max(abs(V@np.array(ob.matrix_world)@V.T-goal));errors.append(err)
   return float(max(errors))
  for vals in manual:
   for nm,val in vals.items():owner[nm]=float(val)
   owner.update_tag();ctx.view_layer.update()
   peak=max(peak,compare(vals))
  assert peak<2e-6,(k,peak)
  owner.animation_data_create();owner.animation_data.action=owner['Saved action']
  if not owner.animation_data.action_slot:owner.animation_data.action_slot=owner.animation_data.action.slots[0]
  count=round(timing(k)*24)
  for term in [0,.187,.375,.511,.672,.836,1.]:
   j=round(count*term)
   ctx.scene.frame_set(j+1);ctx.view_layer.update()
   vals=example(k,j/count)
   assert max(abs(owner[a]-v)for a,v in vals.items())<2e-6
   peak=max(peak,compare(vals))
  assert peak<.00021,(k,peak)
  checks.append(dict(id=n,key=k,assetName=catalogues[n],embeddedPreview=photos[n],poses=10,triangles=tri,maxDeviation=peak))
  if n%10==0:print('APPENDED',n,flush=True)
 out.parent.mkdir(parents=True,exist_ok=True)
 out.write_text(json.dumps(dict(sha256=digest(f),catalogs=len(cat),minimumSeparationM=float(space),assets=checks),indent=2)+'\n')
if __name__=='__main__':
 root,report=sys.argv[sys.argv.index('--')+1:]
 validate(Path(root).resolve(),Path(report).resolve())
