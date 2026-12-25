"""Validate every trial GLB from the supplied offline binary writer in stock Blender."""
import sys,struct,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from verify import *
from survey import tiles
folder=WORK/'Exports'
trials=json.loads((folder/'Samples.json').read_text())
def inspect(name,d):
    f=folder/(name+'.glb')
    p=d['stats']
    with f.open('rb') as fp:
        head,version,length,jlen,kind=struct.unpack('<4sIII4s',fp.read(20))
        assert head==b'glTF' and version==2 and length==f.stat().st_size==d['bytes'] and kind==b'JSON'
        doc=json.loads(fp.read(jlen))
        length,ident=struct.unpack('<I4s',fp.read(8))
        assert ident==b'BIN\x00' and length==doc['buffers'][0]['byteLength'] and fp.tell()+length==d['bytes']
        assert len(doc['scenes'][0]['nodes'])==p['placed']
        assert len(doc['meshes'])==p['meshes']
        assert len(doc['buffers'])==1 and not doc['buffers'][0].get('uri')
        assert not any(k in doc for k in ('images','textures','animations','cameras','skins'))
        assert {r['mesh'] for r in doc['nodes'] if 'mesh' in r}==set(range(len(doc['meshes'])))
        for v in doc['bufferViews']:
            assert v['byteOffset']%4==0 and 0<v['byteOffset']+v['byteLength']<=length
    clean()
    assert bpy.ops.import_scene.gltf(filepath=str(f),merge_vertices=False,import_shading='NORMALS')=={'FINISHED'}
    ctx.view_layer.update()
    plan=[rec(r['key'],r['x'],r['y'],r['deg'],r['z']) for r in d['rows']]
    roots,err=indexed(plan)
    data=Measured(roots)
    assert data.count==p['triangles'] and data.unique==p['unique'] and len(data.cache)==p['meshes']
    assert not data.invalid,data.invalid
    assert all(r['area']==o.get('ll_zone') and r['plot']==o.get('ll_plot') for r,o in zip(d['rows'],roots))
    if name in ('Primary','Alternate','Download-Town'):
        expected=building[{'Download-Town':'Lakeside-Town','Primary':'Lakeside-Town','Alternate':'Weekend-by-Rail'}[name]]
        assert data.count==expected['placed_triangles'] and np.allclose(data.extents(),expected['world_bounds_m'],atol=.00002)
    if name=='Darkroom':assert not any(o.parent and o.parent.get('ll_code')=='Darkroom-Booth' and o.get('ll_layer')=='Roof' for o in ctx.scene.objects)
    if name in ('Lobby','Download-Lobby'):
        assert not any(o.get('ll_layer') in ('Roof','Upper floor') for o in ctx.scene.objects)
        assert not any(o['ll_code']=='Quilted-Double' for o in roots)
    out=dict(source=d.get('source','runtime'),quaternion_delta=d.get('deviation',0),kind=d['kind'],recipe=d['name'],options=d['opts'],parts=len(roots),max_pose_error=err,mesh_count=len(data.cache),
        triangles=data.count,stored=data.unique,bytes=f.stat().st_size,figures=len(inspect_grips(roots,True)))
    if selected:=d['opts'].get('lift',0):
        recipe=get('Recipes')['rooms'][d['name']]
        assert len(recipe)==len(roots)
        upper_goods=0
        for i,(root,original) in enumerate(zip(roots,recipe)):
            second=d['name']=='Lakeside-Inn' and original[4]>=3.7129
            upper_goods+=int(second)
            assert abs(root.location.z-(original[4]+(selected if second else 0)))<.00001
            for child in root.children:
                description=child['ll_layer']
                shift=0.
                if i==0:
                    if description in ('Gables','Roof','Trusses','Ceiling lights'):shift=selected
                    if d['name']=='Lakeside-Inn':
                        if description=='Upper floor':shift=selected
                        if description=='Roof':shift=selected*2
                assert (child.location-Vector((0,0,shift))).length<.00001,(name,child.name,shift,child.location)
        assert upper_goods>0 if d['name']=='Lakeside-Inn' else upper_goods==0
        out['vertical_assembly']=dict(gap_m=selected,upper_props=upper_goods,roof_m=selected*(1+(d['name']=='Lakeside-Inn')))
    if d['kind']=='town':out['ground']=tiles(name,plan,data)[0]
    print('Verified browser export',name,len(roots),'units',data.count,'triangles',flush=True)
    return out
if __name__=='__main__':
    result={}
    for name,params in trials['samples'].items():result[name]=inspect(name,params)
    dump(dict(validated=len(result),blender=bpy.app.version_string,joins=trials['pairs'],
          level_settings=trials['liftTests'],rejected_levels=trials['rejectedLifts'],negative_codes=trials['invalid'],trays=trials['trays'],tray_pairs=trials['trayPairs'],invalid_trays=trials['invalidTrays'],exports=result),'Offline-exports')
