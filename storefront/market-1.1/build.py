"""Rebuild all editable scenes and interchange files from original meshes."""
import csv,sys,shutil
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from checks import *

def save_glb(path,roots):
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
        if not m.node_tree or not m.get('md_pigment'):continue
        node=m.node_tree.nodes.get('Principled BSDF')
        for title in ('Base Color','Normal'):
            for link in list(node.inputs[title].links):
                m.node_tree.links.remove(link)
    options=dict(filepath=str(path),export_format='GLB',use_selection=True,
                 export_materials='EXPORT',export_apply=False,export_normals=True,
                 export_texcoords=False,export_extras=True,export_yup=True,
                 export_cameras=False,export_lights=False,export_animations=False,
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
        asset.asset_data.tags.new(CATEGORIES[PARTS[code][0]])
    print('Prepared collection previews:',len(assets),flush=True)

def camera_for(name):
    if name=='First-Sale':
        studio((0,.02,1.464),(1.951,-10.7,5.036),8.093,-.347,w=1650,h=1350)
    elif name=='Stocked-Hall':
        studio((4.5,6,1.862),(9.474,-14.31,9.181),18.092,-.347,w=1776,h=1408)
    elif name in BLOCKS:
        studio((13.5,13.5,.464),(28,-42,34),67.645,-.347,w=1920,h=1456)
    elif name=='Modules':
        studio((0,-24,1.114),(0,-22,65),57,-.347,w=2000,h=2110)
    elif name=='Market-Town':
        studio((33,33,1.142),(58,-91,82),128,-.347,w=2400,h=1856)
    else:
        eye={'Honey-Kiosk':(6,-14,7.33),'Tea-Lane':(9,-14,7.31),'Ferry-Landing':(4,-14,14),'Kiln-Yard':(6,-18,7.5)}[name]
        aim={'Honey-Kiosk':(1.5,1.5,1.5),'Tea-Lane':(1.5,3,1.51),'Ferry-Landing':(4.5,6,1.),'Kiln-Yard':(3,0,1.7)}[name]
        studio(aim,eye,17,-.347,w=1812,h=1438)
    # Let the orthographic frame include all eight corners of every visible bounds box.
    ctx.view_layer.update()
    s=ctx.scene
    cam=s.camera
    inv=cam.matrix_world.inverted()
    p=np.array([list(inv@obj.matrix_world@Vector(v)) for obj in s.objects if obj.type=='MESH' and obj.name!='Paper floor' for v in obj.bound_box])
    low,high=p.min(0),p.max(0)
    aspect=s.render.resolution_x/s.render.resolution_y
    cam.location+=cam.rotation_euler.to_matrix()@Vector(((low[0]+high[0])/2,(low[1]+high[1])/2,0))
    cam.data.ortho_scale=float(1.079*max(high[0]-low[0],(high[1]-low[1])*aspect))
    setup_view()

def inventory(name,roots,plan):
    t=Measured(roots)
    rows=[]
    for i,(o,p) in enumerate(zip(roots,plan)):
        code,x,y,a,z=p
        lo,hi=t.boxes[i]
        rows.append([i+1,code,CATEGORIES[PARTS[code][0]],*map(lambda v:round(v,5)+0.0,(x,y,z,a)),sum(len(f) for v,f in t.parts[i])])
    with (KIT/'Plans'/(name+'.csv')).open('w',newline='') as fp:
        csv.writer(fp).writerows([['ID','Module','Family','Blender X (m)','Blender Y (m)','Blender Z (m)','Yaw (deg)','Triangles']]+rows)
    return {'world_bounds_m':t.extents(),'parts':len(roots),'mesh_count':t.objcount,
            'stored_meshes':len(t.cache),'placed_triangles':t.count,'stored_triangles':t.unique,
            'placements':dict(Counter(r.code for r in plan))}

def editions(keys):
    for sub in ['Scenes','GLB','Plans','Add-on']:
        (KIT/sub).mkdir(exist_ok=True)
    for p in ('market_day.py','GPL-3.0-or-later.txt'):
        shutil.copy2(HERE/p,KIT/'Add-on'/p)
    shutil.copy2(HERE/'ART-LICENCE.txt',KIT/'ART-LICENCE.txt')
    for filename in ('Seller-check.md',):
        shutil.copy2(HERE/filename,CHECK/filename)
    report=CHECK/'Build.json'
    stats=json.loads(report.read_text()) if report.is_file() else {}
    stats.update(version='1.1.0',blender=bpy.app.version_string)
    for key in keys:
        print('Build',key,flush=True)
        if key=='Parts':
            clean()
            roots=create([rec(code) for code in PARTS],lighting=False)
            data=Measured(roots)
            index={}
            for i,(code,ob) in enumerate(zip(PARTS,roots)):
                group,_,_,desc,lot=PARTS[code]
                file=KIT/'GLB'/'Parts'/CATEGORIES[group]/(code+'.glb')
                save_glb(file,[ob])
                lo,hi=data.boxes[i]
                index[code]=dict(group=CATEGORIES[group],path=file.relative_to(KIT).as_posix(),
                              site=lot,description=desc,extent=(hi-lo).round(5).tolist(),
                              minimum=lo.round(5).tolist(),maximum=hi.round(5).tolist(),
                              triangles=sum(len(t) for v,t in data.parts[i]),bytes=file.stat().st_size,
                              layers=sorted(c['md_layer'] for c in ob.children))
            stats['library']=index
        else:
            clean()
            records=PLANS[key]()
            roots=create(records,library=key=='Modules')
            if key in BLOCKS:
                east_collection(roots,key)
            camera_for(key)
            if key=='Modules':
                preview_assets()
            stats[key]=inventory(key,roots,records)
            blend=KIT/'Scenes'/(key+'.blend')
            assert bpy.ops.wm.save_as_mainfile(filepath=str(blend),compress=True,relative_remap=False)=={'FINISHED'}
            stats[key]['blend_bytes']=blend.stat().st_size
            glb=KIT/'GLB'/(key+'.glb')
            save_glb(glb,roots)
            stats[key]['glb_bytes']=glb.stat().st_size
        report.write_text(json.dumps(stats,indent=2))
    print('Completed',keys,flush=True)

if __name__=='__main__':
    args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
    editions(args or [*PLANS,'Parts'])
