"""Rebuild all editable scenes and interchange files from original meshes."""
import csv,sys,shutil
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from measure import *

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
        if not m.node_tree or not m.get('wh_pigment'):continue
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
    print('Prepared collection previews:',len(assets),flush=True)

def camera_for(name):
    if name=='First-Ring':
        studio((.04,0,.751),(1.27,-8.2,4.61),7.734,-.347,'Paper',1700,1350)
    elif name=='Open-Bay':
        studio((4.53,4.08,2.231),(4.658,-11.075,6.137),13.398,-.347,'Paper',1872,1486)
    elif name=='Fleet':
        studio((1.027,0,.51),(3,-11,7.2),9.612,-.001,'Paper',1680,1280)
    elif name in BLOCKS:
        studio((13.5,13.5,.38),(27,-47,41),66.3,-.347,'Paper',1920,1456)
    elif name=='Modules':
        studio((17.55,13.7,.481),(1.136,-42,67),42.5,-.347,'Paper',1800,1440)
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
    ctx.view_layer.update()
    setup_view()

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


def split_layers(roots):
    # Keep root-parent relationships while exposing two visibility toggles.
    groups={}
    for o in roots:
        if o['wh_code'] not in (*HOUSES,SHED):continue
        for c in o.children:
            layer=c.get('wh_layer','')
            group=('84 | Roofs and pendants' if layer.startswith('Roof · ') or c.type=='LIGHT' else
                '85 | Furniture' if layer.startswith('Room · ') else None)
            if group:
                if group not in groups:groups[group]=col(group)
                for u in list(c.users_collection):u.objects.unlink(c)
                groups[group].objects.link(c)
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
                  layers=sorted(c['wh_layer'] for c in ob.children))
    return index
def write_web():
    base=WORK/'web'
    base.mkdir(exist_ok=True)
    details={}
    swatches={}
    for paint,(name,rgb,accent) in PAINTS.items():
        trim=PALETTE[accent]
        swatches[paint]={'name':name,'rgb':rgb,'trim':trim,'enamel':list(tint(rgb))+[1],'stripe':list(tint(trim))+[1]}
    for k in MODELS:
        s=Spec.preset(k)
        opt=Fit(s)
        details[k]=dict(title=opt.name,description=MODELS[k][-1]+'.',preset=asdict(s),loads={m:NAMES[m] for m in LOADS[k]},
                        wheelbase=opt.front,rear=opt.R,front=opt.F)
        for load in LOADS[k]:
            clean()
            o=create_cycle(replace(s,load=load,stand=True,bell=True,fenders=True),col('01 | Wheelhouse'))
            ctx.view_layer.update()
            save_glb(base/(k+'-'+load+'.glb'),[o])
    (base/'Setup.json').write_text(json.dumps(dict(models=details,colours=swatches),indent=2))
def editions(keys):
    for sub in ['Scenes','GLB','Plans','Add-on']:
        (KIT/sub).mkdir(exist_ok=True)
    for p in ('wheelhouse.py','GPL-3.0-or-later.txt'):
        shutil.copy2(HERE/p,KIT/'Add-on'/p)
    report=CHECK/'Build.json'
    stats=json.loads(report.read_text()) if report.is_file() else {}
    stats.update(version='1.0.0',blender=bpy.app.version_string)
    for key in keys:
        print('Build',key,flush=True)
        if key=='Parts':
            stats['library']=library()
        elif key=='Web':
            write_web()
        else:
            clean()
            records=PLANS[key]()
            roots=batch(records,library=key=='Modules')
            if key in BLOCKS:
                east_collection(roots)
            split_layers(roots)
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
    editions(args or ['First-Ring','Open-Bay','Fleet','Web','Test-Loop','Hire-Row','Parts','Modules'])
