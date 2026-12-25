"""Build one asset-browser library using the same geometry as the 100 individual files."""
import sys,uuid,math,json
from pathlib import Path
import bpy
from mathutils import Vector
if not bpy.app.background or '--'not in sys.argv:
 raise SystemExit('Use the background Blender command in README.md.')
sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from make_blend import make_source,studio,ctx
from make_props import ROWS,DEST
def library():
 out=DEST/'Library'
 blend=out/'Paw-Island.blend';cats=out/'blender_assets.cats.txt'
 if out.is_symlink()or DEST.is_symlink()or any(p.is_symlink()for p in (blend,cats)):
  raise SystemExit('Use a standard folder to rebuild the library.')
 if (blend.exists()or cats.exists())and '--replace'not in sys.argv:
  raise SystemExit('The rebuilt library already exists. Use --replace to refresh it.')
 out.mkdir(parents=True,exist_ok=True)
 studio('Asset library');scene=ctx.scene
 groups={};entries=[];maxframe=1
 xy=[[0.]*10,[0.]*10]
 for r in ROWS:
  i=r['id']-1;name=r['key'];g=r['series']
  if g not in groups:
   groups[g]=(str(uuid.uuid5(uuid.NAMESPACE_URL,'pajama-miniatures/paw-island/'+str(g))),f"{g:02d} {r['group']}")
  owner,action=make_source(r,library=True)
  maxframe=max(maxframe,scene.frame_end)
  ref=owner.users_collection[0]
  refs=[o for o in ref.objects if o.type=='MESH']
  verts=[o.matrix_world@Vector(v) for o in refs for v in o.bound_box]
  center=[]
  for k,j in enumerate([i%10,i//10]):
   lo=min(v[k]for v in verts);hi=max(v[k]for v in verts)
   xy[k][j]=max(xy[k][j],hi-lo)
   center.append((hi+lo)*.5)
  owner['Saved action']=action
  ref.name=f"{i+1:03d} "+r['titleEn']
  ref.asset_mark()
  meta=ref.asset_data;meta.author='Pajama Miniatures'
  meta.catalog_id=groups[g][0]
  meta.description=r['actionEn']+'  /  '+r['clip']
  for tag in ['Cat','Motion',name,r['group']]:meta.tags.new(tag)
  thumb=HERE.parent/'Guide'/'Thumbnails'/f'{i+1:03d}.jpg'
  assert thumb.is_file()
  with ctx.temp_override(id=ref):
   assert bpy.ops.ed.lib_id_load_custom_preview(filepath=str(thumb))=={'FINISHED'}
  assert ref.preview.image_size[0]>=100
  scene.collection.children.unlink(ref)
  entries.append((ref,center))
 # Scene objects are display instances. The source collections retain origin and scale.
 scene.frame_end=maxframe
 aisle=bpy.data.collections.new('Paw Island / Overview')
 scene.collection.children.link(aisle)
 centers=[]
 for spans in xy:
  width=sum(spans)+.75*9
  centers.append([sum(spans[:k])+.75*k+sz*.5-width/2 for k,sz in enumerate(spans)])
 for i,(ref,center)in enumerate(entries):
  visible=bpy.data.objects.new('Stand / '+ref.name,None)
  visible.empty_display_type='PLAIN_AXES';visible.empty_display_size=.08
  visible.instance_type='COLLECTION';visible.instance_collection=ref
  visible.location=(centers[0][i%10]-center[0],centers[1][i//10]-center[1],0.)
  aisle.objects.link(visible)
 ctx.view_layer.update()
 ctx.view_layer.objects.active=aisle.objects[0]
 for screen in bpy.data.screens:
  for area in screen.areas:
   for sp in area.spaces:
    if sp.type=='VIEW_3D':
     rig=sp.region_3d;rig.view_perspective='ORTHO';rig.view_location=(0,0,.4)
     rig.view_distance=max(sum(x)for x in xy)*1.47+6
     rig.view_rotation=Vector((0,4,-8.6)).to_track_quat('-Z','Y')
     sp.overlay.show_extras=False;sp.overlay.show_relationship_lines=False;sp.overlay.show_floor=False
     sp.overlay.show_axis_x=False;sp.overlay.show_axis_y=False
     sp.shading.type='SOLID';sp.shading.color_type='MATERIAL'
     sp.shading.show_cavity=True;sp.shading.cavity_type='BOTH'
    if sp.type=='FILE_BROWSER'and sp.params:
     try:sp.params.directory=b'//'
     except Exception:pass
 cats.write_text('# Paw Island asset catalogues\nVERSION 1\n\n'+'\n'.join(uid+':'+name+':'+name for uid,name in groups.values())+'\n',encoding='utf-8')
 bpy.ops.wm.save_as_mainfile(filepath=str(blend),compress=True)
 print('CATALOGUE',len(entries),'COLLECTIONS',len(groups),'THEMES',blend.stat().st_size,'BYTES')
if __name__=='__main__':library()
