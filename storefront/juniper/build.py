"""Rebuild all editable scenes and interchange files from original meshes."""
import csv,sys,shutil
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from layout import *

def save_glb(path,roots,animate=False):
    # Mesh sharing survives because there are no live modifiers to bake.
    path.parent.mkdir(exist_ok=True,parents=True)
    bpy.ops.object.select_all(action='DESELECT')
    for o in roots:
        o.select_set(True)
        for c in o.children:
            if c.type=='MESH':
                c.select_set(True)
    ctx.view_layer.objects.active=roots[0]
    for m in bpy.data.materials:
        if not m.node_tree or not m.get('jl_pigment'):continue
        node=m.node_tree.nodes.get('Principled BSDF')
        for title in ('Base Color','Normal'):
            for link in list(node.inputs[title].links):
                m.node_tree.links.remove(link)
    options=dict(filepath=str(path),export_format='GLB',use_selection=True,
                 export_materials='EXPORT',export_apply=False,export_normals=True,
                 export_texcoords=False,export_extras=True,export_yup=True,
                 export_cameras=False,export_lights=False,export_animations=animate,export_animation_mode='SCENE',export_frame_range=True,export_force_sampling=True,export_anim_slide_to_zero=True,
                 export_skins=False,export_morph=False,export_tangents=False,
                 check_existing=False)
    assert bpy.ops.export_scene.gltf(**options)=={'FINISHED'}
    print('Wrote',path.name,path.stat().st_size,flush=True)

def preview_assets():
    assets=[c for c in bpy.data.collections if c.asset_data]
    assert len(assets)==len(PARTS)
    for asset in assets:
        code=asset.name[5:]
        icon=WORK/'icons'/(code+'.png')
        assert icon.is_file(),icon
        with bpy.context.temp_override(id=asset):
            assert bpy.ops.ed.lib_id_load_custom_preview(filepath=str(icon))=={'FINISHED'}
        assert asset.preview.image_size[0]>0,asset.name
    print('Prepared collection previews:',len(assets),flush=True)

def inventory(name,roots,plan):
    t=Measured(roots)
    rows=[]
    for i,(o,p) in enumerate(zip(roots,plan)):
        code,x,y,a,z=p
        lo,hi=t.boxes[i]
        rows.append([i+1,code,FAMILIES[metadata(code).group],*map(lambda v:round(v,8)+0.0,(x,y,z,a)),sum(len(f) for v,f in t.parts[i])])
    with (KIT/'Plans'/(name+'.csv')).open('w',newline='') as fp:
        csv.writer(fp).writerows([['ID','Module','Family','Blender X (m)','Blender Y (m)','Blender Z (m)','Yaw (deg)','Triangles']]+rows)
    return {'world_bounds_m':t.extents(),'parts':len(roots),'mesh_count':t.objcount,
            'stored_meshes':len(t.cache),'placed_triangles':t.count,'stored_triangles':t.unique,
            'placements':dict(Counter(r.code for r in plan))}


def library():
    clean()
    roots=batch([rec(code) for code in PARTS],lighting=False)
    data=Measured(roots)
    index={}
    for i,(code,ob) in enumerate(zip(PARTS,roots)):
        meta=PARTS[code]
        family=FAMILIES[meta.group]
        file=KIT/'GLB'/'Parts'/family/(code+'.glb')
        save_glb(file,[ob])
        lo,hi=data.boxes[i]
        index[code]=dict(group=family,path=file.relative_to(KIT).as_posix(),origin=meta.snap,
                  site=meta.site,description=meta.description,extent=(hi-lo).round(6).tolist(),
                  minimum=lo.round(6).tolist(),maximum=hi.round(6).tolist(),
                  triangles=sum(len(t) for v,t in data.parts[i]),bytes=file.stat().st_size,
                  layers=sorted(c['jl_layer'] for c in ob.children))
    return index

def icons():
    dest=WORK/'icons';dest.mkdir(exist_ok=True)
    for key in PARTS:
        if (dest/(key+'.png')).is_file():continue
        clean()
        roots=batch([rec(key)],lighting=False)
        d=Measured(roots);lo,hi=d.boxes[0];center=(lo+hi)*.5
        delta=Vector((.391,-1,.351)) if key not in SURFACES+('Bend-6','Bend-9','Straight','Crossing','Platform') else Vector((.31,-.75,1.237))
        mat=np.array(delta.to_track_quat('Z','Y').to_matrix())
        p=np.vstack([v for v,t in d.parts[0]])@mat
        a,z=p.min(axis=0),p.max(axis=0)
        center=mat@((a+z)*.5)
        span=max((z-a)[:2])*1.18
        studio(center,delta.normalized()*max(3,span*1.51),span,lo[2]-.003,'WarmPaper',368,368)
        render(key,6,folder=dest)
def run(keys):
    check=CHECK/'Build.json'
    for f in ['juniper_line.py','GPL-3.0-or-later.txt']:shutil.copyfile(HERE/f,KIT/'Add-on'/f)
    for key in keys:
        stats=json.loads(check.read_text()) if check.is_file() else {}
        stats.update(blender=bpy.app.version_string,version='1.0.0')
        if key=='Icons':icons();continue
        if key=='Parts':
            stats['library']=library()
        else:
            clean()
            plan,roots=prep(key)
            if key=='Library':preview_assets()
            stats[key]=inventory(key,roots,plan)
            blend=KIT/'Scenes'/(key+'.blend')
            ctx.scene.render.filepath='//Render/'+key
            ctx.scene['Read me']='Open START.html in the extracted Juniper-Line folder. Camera view, metric units. Hide Roofs to look inside.'
            ctx.scene.render.fps=24
            assert bpy.ops.wm.save_as_mainfile(filepath=str(blend),compress=True,relative_remap=False)=={'FINISHED'}
            stats[key]['blend_bytes']=blend.stat().st_size
            if key in BLOCKS:
                ctx.scene.frame_end+=1
            glb=KIT/'GLB'/(key+'.glb')
            save_glb(glb,roots,key in BLOCKS)
            stats[key]['glb_bytes']=glb.stat().st_size
        check.write_text(json.dumps(stats,indent=2))
if __name__=='__main__':
    keys=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
    run(keys or ['Icons','Parts',*PLANS])

