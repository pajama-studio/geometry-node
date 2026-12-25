"""Rebuild all editable scenes and interchange files from original meshes."""
import csv,sys,shutil
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from town_lab import *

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
        if not m.node_tree or not m.get('bw_pigment'):continue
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
        if o['bw_code'] not in HOUSES:continue
        for c in o.children:
            layer=c.get('bw_layer','')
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
                  layers=sorted(c['bw_layer'] for c in ob.children))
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
        code=opt.name.replace(' ','-')
        details[k]=dict(title=opt.name,description=PARTS[code].description,preset=asdict(s),type=BODIES[s.body],sizes={})
        for axle,length in BASES.items():
            clean()
            preset=replace(s,base=axle,beacon=True,bullbar=True)
            o=create_vehicle(preset,col('01 | Bellwater'))
            ctx.view_layer.update()
            save_glb(base/(k+'-'+axle+'.glb'),[o])
            c=Fit(preset)
            details[k]['sizes'][axle]=dict(wb=length,front=c.front,back=c.back,width=c.width,
                height=c.height,bare=Fit(replace(preset,beacon=False)).height,nose=Fit(replace(preset,bullbar=False)).front)
    (base/'Setup.json').write_text(json.dumps(dict(models=details,colours=swatches,spacings=BASES),indent=2))
def editions(keys):
    for sub in ['Scenes','GLB','Plans','Add-on']:
        (KIT/sub).mkdir(exist_ok=True)
    for p in ('bellwater.py','GPL-3.0-or-later.txt'):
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
            fit_cam(roots,key,1920,1456) if key in BLOCKS else fit_cam(roots,key,1800,1440)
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
    editions(args or ['Last-Turn','First-Out','Fleet','Web','Roll-Call','Through-Shift','Parts','Modules'])
