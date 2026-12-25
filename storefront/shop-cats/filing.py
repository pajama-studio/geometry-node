"""Native cat files and named animation transfers, one cat per file."""
from book import *
from normalize import normalize
from pathlib import Path
import time,struct,hashlib
BLENDER='Blender'
GLB='GLB'
FBX='FBX'
def focus(selection):
    active(selection[0])
    for o in selection:o.select_set(True)
def save(path,focus_obj=None,center=(0,.011,.232),view=(.83,-1,.262),distance=1.092):
    path.parent.mkdir(exist_ok=True,parents=True)
    if focus_obj:active(focus_obj)
    for scr in bpy.data.screens:
     for a in scr.areas:
      for v in a.spaces:
       if v.type=='FILE_BROWSER' and v.params:
        v.params.directory=b'//'+b' '*1018;v.params.directory=b'//'
       elif v.type=='VIEW_3D':
        v.clip_start=.001;v.clip_end=342
        v.overlay.show_relationship_lines=False;v.overlay.show_extras=False
        v.overlay.show_floor=False;v.overlay.show_axis_x=False;v.overlay.show_axis_y=False
        v.overlay.show_cursor=False;v.overlay.show_outline_selected=False
        v.shading.type='SOLID';v.shading.color_type='TEXTURE';v.shading.show_cavity=True;v.shading.cavity_type='WORLD'
        if path.parent.name=='Scenes':
         v.shading.type='MATERIAL';v.shading.use_scene_lights=True;v.shading.use_scene_world=False
        if path.parent.name=='Props':v.shading.color_type='VERTEX'
        v.shading.cavity_ridge_factor=.54;v.shading.cavity_valley_factor=1.42
        v.region_3d.view_rotation=(-V3(view)).to_track_quat('-Z','Y')
        v.region_3d.view_distance=distance;v.region_3d.view_location=center;v.region_3d.view_perspective='ORTHO'
    s=ctx.scene;s.render.filepath='//Pictures/'+path.stem+'.png'
    s.cycles.device='CPU';s.cycles.samples=32
    if focus_obj:focus_obj.select_set(False)
    bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=True,relative_remap=False,copy=True)
def export_glb(path,objects,mode='ACTIONS'):
    path.parent.mkdir(parents=True,exist_ok=True)
    opts=dict(filepath=str(path),check_existing=False,export_format='GLB',use_selection=True,export_yup=True,
         export_cameras=False,export_lights=False,export_texcoords=True,export_normals=True,export_attributes=False,
         export_copyright='Pajama Miniatures | Shop Cats',export_extras=True,export_skins=True,export_morph=False,export_apply=False,
         export_image_format='AUTO',export_tangents=False,export_leaf_bone=False,export_vertex_color='MATERIAL',export_animations=bool(mode))
    if mode:
     opts.update(export_animation_mode=mode,export_anim_slide_to_zero=True,export_force_sampling=True,
        export_optimize_animation_size=True,export_rest_position_armature=True,export_reset_pose_bones=True,export_anim_single_armature=True)
     if mode=='SCENE':
       opts.update(export_anim_scene_split_object=False,export_frame_range=True)
    focus(objects)
    assert bpy.ops.export_scene.gltf(**opts)=={'FINISHED'}
    normalize(path)
def export_fbx(path,objects,animation=True):
    from io_scene_fbx import export_fbx_bin
    path.parent.mkdir(parents=True,exist_ok=True)
    focus(objects)
    # The packed image has a local basename. Avoid leaking a builder directory in
    # the redundant 'absolute' property found in native binary FBX exports.
    old=export_fbx_bin._gen_vid_path
    export_fbx_bin._gen_vid_path=lambda im,scene:(im.name,im.name)
    try:
     assert bpy.ops.export_scene.fbx(filepath=str(path),check_existing=False,use_selection=True,object_types={'MESH','ARMATURE','EMPTY'},
        apply_unit_scale=True,apply_scale_options='FBX_SCALE_UNITS',axis_forward='-Z',axis_up='Y',primary_bone_axis='Y',secondary_bone_axis='X',
        add_leaf_bones=False,use_armature_deform_only=False,use_mesh_modifiers=False,mesh_smooth_type='FACE',
        bake_anim=animation,bake_anim_use_all_actions=animation,bake_anim_use_nla_strips=False,bake_anim_simplify_factor=.003,
        embed_textures=True,path_mode='COPY',use_custom_props=False,use_metadata=False)=={'FINISHED'}
    finally:export_fbx_bin._gen_vid_path=old
    raw=path.read_bytes();assert b'/Users/' not in raw and b'\\Users\\' not in raw
    if animation:assert b'\x89PNG' in raw
def glb_header(path):
    data=path.read_bytes();n=struct.unpack_from('<I',data,12)[0];return json.loads(data[20:20+n])
def shot(p,ts,root,objs,out,no_media=False):
    target=(0,.013,.234*p.h)
    s=ctx.scene;s.name=p.name+' | Shop Cats'
    s.render.resolution_x=1344;s.render.resolution_y=1080
    switch(root,1)
    if no_media:return
    support=lights(False,target=target,span=.918,angle=(.66,-1,.234),w=1344,h=1080)
    for item in support.objects:item.hide_select=True
    save(out/BLENDER/(p.label+'.blend'),root,center=target)
def filecat(p,out=K,repaint=False,shots=True):
    paths=[out/folder/(p.label+'.'+suffix) for folder,suffix in ((BLENDER,'blend'),(GLB,'glb'),(FBX,'fbx'))]
    ts=time.perf_counter();root,objs=make(p,repaint=repaint)
    seq=[root]+objs
    shot(p,ts,root,objs,out)
    print('Saved original',time.perf_counter()-ts,flush=True)
    export_glb(paths[1],seq)
    meta=glb_header(paths[1])
    names=[a['name'] for a in meta['animations']]
    assert set(names)==set(FRAMESETS),names
    assert len(meta['skins'])==1 and len(meta['images'])==1
    print('Saved glb',time.perf_counter()-ts,names,flush=True)
    switch(root,1);export_fbx(paths[2],seq)
    row=measure(p)
    row.update(files={file.suffix[1:]:file.relative_to(out).as_posix() for file in paths},bytes=[f.stat().st_size for f in paths],joints=len(root.data.bones),
       tris=sum(len(o.data.loop_triangles) for o in objs),vertices=sum(len(o.data.vertices) for o in objs),
       seatFitCM=p.drop,tailCurl=p.curl,seconds=round(time.perf_counter()-ts,2))
    put(W/'meta'/(p.code+'.json'),row);print('CAT',p.label,row['seconds'],row['bytes'],flush=True)
    if shots:
     switch(root,1,0)
     cam((0,.027,.242*p.h),(.685*p.turn,-1,.241),.897*p.L,565,520)
     photo(W/'thumbs'/(p.code+'.png'),10)
    return row
if __name__=='__main__':
 args=sys.argv[sys.argv.index('--')+1:]
 output=W/'pilot' if args[0]=='pilot' else K
 if args[0]=='range':ids=range(int(args[1]),int(args[2])+1)
 else:ids=map(int,args[1:])
 for i in ids:filecat(profile(i),out=output,repaint=True,shots=False)
