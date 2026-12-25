"""Write the 400 individual modules, native preview library and ready-made locations."""
from pathlib import Path
import sys,shutil
sys.path.insert(0,str(Path(__file__).resolve().parent))
from editions import *

def save_glb(target,roots):
    ensure_parent(target)
    bpy.ops.object.select_all(action='DESELECT')
    for root in roots:
        root.select_set(True)
        for child in root.children:
            if child.type=='MESH':child.select_set(True)
    ctx.view_layer.objects.active=roots[0]
    # Keep the authored base swatch, alpha, metal and roughness. Procedural surface
    # nodes are preserved on disk in the native source before this export pass.
    for m in bpy.data.materials:
        if not m.node_tree or not m.get('ll_pigment'):continue
        node=m.node_tree.nodes.get('Principled BSDF')
        for title in ('Base Color','Normal'):
            for link in list(node.inputs[title].links):m.node_tree.links.remove(link)
    options=dict(filepath=str(target),export_format='GLB',use_selection=True,
        export_materials='EXPORT',export_apply=False,export_normals=True,export_texcoords=False,
        export_extras=True,export_yup=True,export_cameras=False,export_lights=False,
        export_animations=False,export_skins=False,export_morph=False,export_tangents=False,check_existing=False)
    assert bpy.ops.export_scene.gltf(**options)=={'FINISHED'}
    print('Wrote',target.name,target.stat().st_size,flush=True)

def save_previews():
    assets=[c for c in bpy.data.collections if c.asset_data]
    assert len(assets)==len(PARTS)
    tags={k:(title,uid) for k,title,uid in categories()}
    lib_file=ensure_parent(KIT/'Library'/'blender_assets.cats.txt')
    lines=['# Blender Asset Catalog Definition file for Lakeside Life','VERSION 1','']
    for title,uid in tags.values():lines.append(uid+':'+title+':'+title)
    lib_file.write_text('\n'.join(lines)+'\n')
    for a in assets:
        code=a.name[5:]
        icon=WORK/'icons'/(code+'.png')
        assert icon.is_file(),icon
        with bpy.context.temp_override(id=a):
            assert bpy.ops.ed.lib_id_load_custom_preview(filepath=str(icon))=={'FINISHED'}
        assert a.preview.image_size[0]>0,a.name
        a.asset_data.catalog_id=tags[PARTS[code].set][1]
        a.asset_data.tags.new(family(code))
    print('Loaded native thumbnails',len(assets),flush=True)

def mark_faces(t,i):
    blocks=[]
    for v,tri in t.parts[i]:
        p=np.unique((v*100000).round().astype(np.int32),axis=0)
        blocks.append(p)
    p=np.unique(np.concatenate(blocks,axis=0),axis=0)
    p-=p.min(axis=0)
    return hashlib.sha256(p.astype('<i4').tobytes()).hexdigest()

def write_items():
    clean()
    info=scene_index()
    chunks={}
    roots=create([rec(k) for k in PARTS],lighting=False)
    data=Measured(roots)
    assert not data.invalid,data.invalid
    for i,(code,root) in enumerate(zip(PARTS,roots)):
        row=PARTS[code]
        file=item(code)
        save_glb(file,[root])
        lo,hi=data.boxes[i]
        tri=sum(len(t) for v,t in data.parts[i])
        tags=sorted(c['ll_layer'] for c in root.children)
        chunks[code]=dict(group=row.set,category=row.kind,theme=family(code),
            path=file.relative_to(KIT).as_posix(),site=row.lot,anchor=alignment(code),description=row.note,
            extent=(hi-lo).round(5).tolist(),minimum=lo.round(5).tolist(),maximum=hi.round(5).tolist(),
            triangles=tri,bytes=file.stat().st_size,layers=tags,lights=row.lights,
            signature=mark_faces(data,i),materials=sorted(set(m.name[5:] for c in root.children for m in c.data.materials)))
    print('Built',len(chunks),'individual interchange files',flush=True)
    assert len(set(t['signature'] for t in chunks.values()))==len(chunks)==400
    info.update(library=chunks,blender=bpy.app.version_string)
    dump(info,'Items')
    table=ensure_parent(KIT/'Library'/'Index.csv')
    with table.open('w',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(['Module','Set','Category','Anchor','Site X (m)','Site Y (m)','Width (m)','Depth (m)','Height (m)',
            'Min X','Min Y','Min Z','Max X','Max Y','Max Z','Triangles','GLB bytes','GLB path from START','Description'])
        for code,loc in sorted(chunks.items(),key=lambda i:(SETS.index(i[1]['group']),i[1]['category'],i[0])):
            writer.writerow([code,loc['theme'],loc['category'],loc['anchor'],*(loc['site'] or ['','']),*loc['extent'],
                *loc['minimum'],*loc['maximum'],loc['triangles'],loc['bytes'],loc['path'],loc['description']])
    return info

def inventory(key,t,records):
    p=ensure_parent(path(key,'csv'))
    with p.open('w',newline='') as fp:
        wr=csv.writer(fp)
        wr.writerow(['ID','Module','Family','Blender X (m)','Blender Y (m)','Blender Z (m)','Yaw (deg)','Triangles'])
        for i,(code,x,y,a,z) in enumerate(records):
            wr.writerow([i+1,code,family(code),*[round(num,5)+0.0 for num in (x,y,z,a)],sum(len(f) for v,f in t.parts[i])])
    return dict(world_bounds_m=t.extents(),parts=len(records),mesh_count=t.objcount,stored_meshes=len(t.cache),
                placed_triangles=t.count,stored_triangles=t.unique,placements=dict(Counter(r.code for r in records)))

def stage(key,roots):
    if key==LIBRARY:
        eye=(.033,-.418,1.971)
        w,h=2100,1840
        paper='WarmPaper'
    elif key==HARBOUR:
        eye=(.311,-1.27,.944)
        w,h=2640,1880
        paper='WarmPaper'
    elif key in (MASTER,ALTERNATE,'Common'):
        eye=(.529,-1.167,1.168)
        w,h=2280,1920
        paper='Paper'
    else:
        eye={'Inn':(.796,-1.44,.799),'Mill':(.877,-1.296,.795),'Post':(.717,-1.496,.824),'Railway':(.626,-1.298,.821),
             'Glasshouse':(.823,-1.361,.686),'Tailor':(.726,-1.392,.78),'Photo':(.727,-1.274,.832),'Books':(.681,-1.341,.684)}[key]
        w,h=1866,1456
        paper='Paper'
    studio_for(roots,eye,w,h,1.085,paper)
    ctx.scene.name=caption(key)
    ctx.scene['ll_version']=VERS
    ctx.scene['ll_title']='Lakeside Life | '+caption(key)
    ctx.scene['ll_guide']='Open START.html in the unpacked Lakeside-Life folder.'
    ctx.scene['ll_publisher']='Pajama Miniatures'
    setup_view()
    if key==HARBOUR:
        from promenade import blue_hour
        blue_hour(roots)
def save_location(key,records,mod=None):
    clean()
    roots=create(records,library=key==LIBRARY,lighting=key!=LIBRARY)
    if mod:mod(roots,records,key)
    stage(key,roots)
    if key==LIBRARY:save_previews()
    t=Measured(roots)
    assert not t.invalid,t.invalid
    info=inventory(key,t,records)
    del t
    blend=ensure_parent(path(key,'blend'))
    assert bpy.ops.wm.save_as_mainfile(filepath=str(blend),compress=True,relative_remap=False)=={'FINISHED'}
    info['blend_bytes']=blend.stat().st_size
    glb=path(key,'glb')
    save_glb(glb,roots)
    info['glb_bytes']=glb.stat().st_size
    dump(info,'Build-'+key)
    print('Built',key,info['parts'],info['placed_triangles'],info['blend_bytes'],info['glb_bytes'],flush=True)
def main(keys):
    for key in keys or ['Parts',LIBRARY,HARBOUR,MASTER,*THEMES,'Common',ALTERNATE,'Join']:
        if key=='Parts':
            write_items()
        elif key==LIBRARY:
            save_location(key,gallery(get('Items')['library']))
        elif key=='Join':
            data=get('Items')
            data.update(scene_index())
            dump(data,'Items')
            data.update({k:get('Build-'+k) for k in KEYS})
            dump(data,'Build')
        else:
            from district import plans,direct
            save_location(key,plans(key),direct)
if __name__=='__main__':main(sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else [])
