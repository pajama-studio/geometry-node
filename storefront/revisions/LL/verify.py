"""Reopen each Blender file, verify the append library and reimport all GLBs."""
from pathlib import Path
import os,sys,struct,json,csv
sys.path.insert(0,str(Path(__file__).resolve().parent))
from editions import *

building=get('Items')
for name in KEYS:
    if (CHECK/('Build-'+name+'.json')).is_file():building[name]=get('Build-'+name)
def setup_for(name):
    if name==LIBRARY:return gallery(building['library'])
    from district import plans
    return plans(name)
def scene_key(file):
    return next(k for k in KEYS if path(k,'glb')==file)
def indexed(setup,local=False):
    obs=[o for o in ctx.scene.objects if o.get('ll_code')]
    roots=sorted(obs,key=lambda x:x.get('ll_id',0))
    assert len(roots)==len(setup),(len(roots),len(setup))
    errors=[]
    for i,(o,pose1) in enumerate(zip(roots,setup)):
        code,x,y,angle,z=pose1
        assert code==o['ll_code'],(i,code,o.name)
        assert o.type=='EMPTY' and not o.parent and any(c.type=='MESH' for c in o.children)
        correct=pose(x,y,z,radians(angle))
        errors.append(float(np.max(abs(np.array(correct)-np.array(o.matrix_world)))))
        assert o['ll_id']==(list(PARTS).index(code)+1 if local else i+1)
    assert max(errors)<.00002,max(errors)
    return roots,max(errors)

def inspect_grips(roots,is_glb=False):
    result={}
    for root in roots:
        code=root.get('ll_code')
        if code not in PEOPLE:continue
        layers={o.get('ll_layer'):o for o in root.children}
        assert set(layers)=={'Portrait','Work clothes','Sleeves','Carried goods','Left hand','Right hand'},layers
        result[code]={}
        for key in ('Left hand','Right hand'):
            o=layers[key]
            if not is_glb:
                assert set(o.vertex_groups.keys())=={'Index','Middle','Thumb','Little','Ring','Forearm','Palm','Nails'}
                assert all(len(v.groups)>0 for v in o.data.vertices)
            m=o.data
            assert any(mat.name.startswith('LL | Nail') for mat in m.materials)
            assert len(m.loop_triangles) in (3800,4312)
            result[code][key]=dict(triangles=len(m.loop_triangles),named_groups=len(o.vertex_groups))
    return result

def validate_scene(name):
    filepath=path(name,'blend')
    assert bpy.ops.wm.open_mainfile(filepath=str(filepath),load_ui=False,use_scripts=False)=={'FINISHED'}
    ctx.view_layer.update()
    assert not bpy.data.libraries and not bpy.data.texts
    assert not [i.filepath for i in bpy.data.images if i.source=='FILE' and i.filepath]
    assert not any(o.animation_data for o in ctx.scene.objects)
    assert ctx.scene.camera and ctx.scene.render.engine=='CYCLES'
    plan=setup_for(name)
    roots,err=indexed(plan)
    data=Measured(roots)
    stats=data.inspect(name==LIBRARY)
    stats['grip_layers']=inspect_grips(roots)
    stats.update(world_bounds=data.extents(),max_transform_delta=err,broken_references=0,bytes=filepath.stat().st_size)
    assert not stats['intersections'] and not stats['foot_offsets'] and not stats['zero_area_faces'],stats
    assert stats['stored_triangles']==building[name]['stored_triangles']
    assert stats['placed_triangles']==building[name]['placed_triangles']
    with path(name,'csv').open(newline='') as fp:
        rows=list(csv.reader(fp))[1:]
    assert len(rows)==len(roots)
    for row,r in zip(rows,plan):
        assert row[1]==r.code
        assert np.allclose([float(a) for a in row[3:7]],[r.x,r.y,r.z,r.yaw],atol=.00001)
    if name!=LIBRARY:
        from survey import inspect_location
        stats['physical_checks']=inspect_location(name,plan,data)
    if name==HARBOUR:
        from promenade import DAY,EVENING,VIEWS
        assert ctx.scene.name==DAY
        assert {s.name for s in bpy.data.scenes}=={DAY,EVENING}
        visible={o.as_pointer() for o in roots}
        scenes={}
        for label in (DAY,EVENING):
            sc=bpy.data.scenes[label]
            ctx.window.scene=sc
            ctx.view_layer.update()
            assert {o.as_pointer() for o in sc.objects if 'll_code' in o}==visible
            assert sc.camera.name==VIEWS[0] and set(o.name for o in sc.objects if o.type=='CAMERA')==set(VIEWS)
            s=[o for o in sc.objects if o.type=='LIGHT']
            extras=[o for o in s if o.name.startswith('Lantern glow')]
            assert bool(extras)==(label==EVENING)
            assert all(o.data.energy>0 for o in s)
            backdrop=[o for o in sc.objects if o.name.startswith('Paper floor')]
            assert len(backdrop)==1 and len(backdrop[0].data.polygons)>20 and backdrop[0].data.materials
            assert not any(o.animation_data for o in sc.objects)
            for key in VIEWS:
                sc.camera=sc.objects[key]
                assert sc.camera.data.clip_end>=500
            sc.camera=sc.objects[VIEWS[0]]
            scenes[label]={'lights':len(s),'extra_lantern_lights':len(extras),'model_roots':len(visible),'cameras':VIEWS}
        assert bpy.data.scenes[DAY].world!=bpy.data.scenes[EVENING].world
        ctx.window.scene=bpy.data.scenes[DAY]
        stats['linked_scenes']=scenes
        assert len(stats['grip_layers'])==24 and len(building[name]['placements'])==301
        assert stats['physical_checks']['routes']['connected']==13
        assert data.extents()==[[0.,0.,-.345],[45.,45.,12.079]]
    if name==LIBRARY:
        assets=[c for c in bpy.data.collections if c.asset_data]
        assert {c.name[5:] for c in assets}==set(PARTS)
        stats['append_collections']=len(assets)
        stats['asset_previews']=sum(1 for c in assets if c.preview and c.preview.image_size[0]>0)
        assert stats['asset_previews']==len(PARTS)
        uids={k:uid for k,title,uid in categories()}
        assert all(c.asset_data.catalog_id==uids[PARTS[c.name[5:]].set] for c in assets)
        assert len(set(c.asset_data.catalog_id for c in assets))==9
    # Check that a buyer opening the scene can see tinted glass in Cycles.
    stats['transparent_swatches']={}
    for ma in bpy.data.materials:
        if ma.name in ('LL | Pane','LL | Clear','LL | GreenGlass','LL | Flint','LL | SeaGlass','LL | LeafGlass','LL | RoofGlass','LL | PoolWater'):
            alpha=ma.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value
            assert 0.02<alpha<.7
            stats['transparent_swatches'][ma.name]=round(alpha,3)
    print('Reopened',name,stats['placed_triangles'],stats.get('grid'),flush=True)
    return stats

def validate_library():
    clean()
    with bpy.data.libraries.load(str(path(LIBRARY,'blend')),link=False,assets_only=True) as (src,dst):
        dst.collections=[c for c in src.collections if c.startswith('LL | ')]
    assert len(dst.collections)==len(PARTS)
    for g in dst.collections:
        ctx.scene.collection.children.link(g)
    ctx.view_layer.update()
    sources=[]
    for g in dst.collections:
        roots=[o for o in g.objects if o.type=='EMPTY']
        assert len(roots)==1 and roots[0]['ll_code']==g.name[5:]
        root=roots[0]
        assert root.location.length<.00001 and not root.parent
        assert len(root.children)==len(g.objects)-1
        sources.append(root)
    assert len(inspect_grips(sources))==len(PEOPLE)
    measured=Measured(sources)
    for i,root in enumerate(sources):
        code=root['ll_code']
        index=building['library'][code]
        assert np.allclose(measured.boxes[i],[index['minimum'],index['maximum']],atol=.00001)
    assert not any(o.library or (o.data and o.data.library) for o in ctx.scene.objects)
    assert not any(m.library for m in bpy.data.materials)
    assert not any(g.library for g in dst.collections)
    # Appending keeps a transient library entry in Blender's current session.
    # Verify persistence by saving the appended data into a fresh, independent file.
    temp=WORK/'Appended.blend'
    ctx.preferences.filepaths.save_version=0
    assert bpy.ops.wm.save_as_mainfile(filepath=str(temp),compress=True)=={'FINISHED'}
    assert bpy.ops.wm.open_mainfile(filepath=str(temp),load_ui=False,use_scripts=False)=={'FINISHED'}
    assert not bpy.data.libraries
    assert len([o for o in ctx.scene.objects if o.get('ll_code')])==len(PARTS)
    return dict(loaded_from_disk=len(sources),missing_roots=0,origins='All at (0, 0, 0)',external_libraries=0)

def check_glb(file):
    is_part=file.parent.name=='Parts'
    key=file.stem if is_part else scene_key(file)
    setup=[rec(key)] if is_part else setup_for(key)
    source=building['library'][key] if is_part else building[key]
    raw=file.read_bytes()
    magic,version,size,n,chunk=struct.unpack_from('<4sIII4s',raw,0)
    assert magic==b'glTF' and version==2 and size==len(raw) and chunk==b'JSON'
    j=json.loads(raw[20:20+n])
    assert not j.get('images') and not any('uri' in f for f in j['buffers'])
    assert not j.get('animations') and not j.get('cameras')
    glass={}
    for m in j['materials']:
        if m['name'] in ('LL | Clear','LL | Pane','LL | GreenGlass','LL | Flint','LL | SeaGlass','LL | LeafGlass','LL | RoofGlass','LL | PoolWater'):
            assert m.get('alphaMode')=='BLEND'
            a=m['pbrMetallicRoughness']['baseColorFactor'][3]
            assert 0<a<.64
            glass[m['name']]=round(a,3)
    meshes=j['meshes']
    triangles=[sum(j['accessors'][p['indices']]['count']//3 for p in m['primitives']) for m in meshes]
    nodes=[n for n in j['nodes'] if 'mesh' in n]
    triangle_total=sum(triangles[n['mesh']] for n in nodes)
    expected_triangles=source['triangles'] if is_part else source['placed_triangles']
    expected_bounds=[source['minimum'],source['maximum']] if is_part else source['world_bounds_m']
    assert triangle_total==expected_triangles,(file,triangle_total,expected_triangles)
    clean()
    assert bpy.ops.import_scene.gltf(filepath=str(file),merge_vertices=False,import_shading='NORMALS')=={'FINISHED'}
    ctx.view_layer.update()
    roots,error=indexed(setup,local=is_part)
    data=Measured(roots)
    assert data.count==expected_triangles,(key,data.count,expected_triangles)
    assert not data.invalid,data.invalid
    assert data.count==triangle_total and data.unique==sum(triangles)
    assert np.allclose(data.extents(),expected_bounds,atol=.00002),(file,data.extents(),expected_bounds)
    if not is_part:
        assert len(meshes)==building[key]['stored_meshes'],(key,len(meshes),building[key]['stored_meshes'])
    stats=dict(bytes=size,roots=len(roots),mesh_nodes=len(nodes),mesh_definitions=len(meshes),
               stored_triangles=sum(triangles),placed_triangles=triangle_total,external_resources=0,
               bounds_m=data.extents(),max_transform_delta=round(error,8),materials=len(j['materials']),
               glass=glass,extensions=j.get('extensionsUsed',[]))
    stats['grip_layers']=inspect_grips(roots,True)
    print('Imported',file.name,stats['roots'],stats['placed_triangles'],flush=True)
    return stats


def main(keys):
    result={'blender':bpy.app.version_string,'scenes':{},'glb':{}}
    for name in keys or KEYS+['Append','Parts']:
        if name=='Append':
            result['library']=validate_library()
        elif name=='Parts':
            for k in PARTS:
                file=item(k)
                result['glb'][file.relative_to(KIT).as_posix()]=check_glb(file)
        else:
            result['scenes'][name]=validate_scene(name)
            file=path(name,'glb')
            result['glb'][file.relative_to(KIT).as_posix()]=check_glb(file)
        print('Passed',name,len(result['glb']),'GLBs',flush=True)
    if not keys:
        assert len(result['glb'])==len(KEYS)+len(PARTS)
        dump(result,'Reopen-and-import')
    else:
        (WORK/('test-'+'-'.join(keys)+'.json')).write_text(json.dumps(result,indent=1))
if __name__=='__main__':main(sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else [])
