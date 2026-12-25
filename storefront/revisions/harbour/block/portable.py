import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from compose import *
from parts import portable
import hashlib,struct,numpy as np
from check import data
GLB=D/'glb'
GLB.mkdir(exist_ok=True)
meta={}

def stats(items):
    low=np.ones(3)*1.e5
    high=-low
    tris=count=0
    geometry={}
    for ob in items:
        if ob.type!='MESH':continue
        v,fs=data(ob,geometry)
        assert np.isfinite(v).all() and len(fs)>0 and ob.data.materials[:]
        low=np.minimum(low,v.min(0))
        high=np.maximum(high,v.max(0))
        tris+=len(fs)
        count+=1
    return dict(meshes=count,triangles=tris,bounds=[low.round(5).tolist(),high.round(5).tolist()],
                size=(high-low).round(5).tolist())

def export(name,roots):
    path=GLB/(name+'.glb')
    bpy.ops.object.select_all(action='DESELECT')
    obs=[c for ob in roots for c in [ob,*ob.children] if c.type in ('EMPTY','MESH')]
    for o in obs:o.select_set(True)
    ctx.view_layer.objects.active=roots[0]
    ctx.view_layer.update()
    baseline=stats(obs)
    assert 'FINISHED' in bpy.ops.export_scene.gltf(filepath=str(path),export_format='GLB',use_selection=True,
          export_apply=False,export_texcoords=False,export_lights=False,export_cameras=False,export_animations=False,
          export_materials='EXPORT',export_yup=True,export_extras=False)
    raw=path.read_bytes()
    magic,version,size,jlen,kind=struct.unpack('<4s4I',raw[:20])
    assert magic==b'glTF' and version==2 and len(raw)==size and kind==0x4e4f534a
    contents=json.loads(raw[20:20+jlen])
    assert not any('uri' in buf for buf in contents['buffers'])
    assert not contents.get('images') and not contents.get('cameras')
    assert all('material' in p for m in contents['meshes'] for p in m['primitives'])
    if name in HOUSES+['Modules','Block-A','Block-B']:
        sheets=[m for m in contents['materials'] if m['name'] in ('Quay / Crown','Quay / Pane')]
        assert sheets and all(m.get('alphaMode')=='BLEND' and 0<m['pbrMetallicRoughness']['baseColorFactor'][3]<.3 for m in sheets),sheets
    meta[name]=dict(baseline,sha256=hashlib.sha256(raw).hexdigest(),bytes=size,
                    unique_meshes=len(contents['meshes']),materials=len(contents['materials']),components=len(roots))
    print('WROTE',name,size,baseline,flush=True)

def run():
    for name in ['Block-A','Block-B',*HOUSES,'Modules']:
        bpy.ops.wm.open_mainfile(filepath=str(D/(name+'.blend')))
        ctx.view_layer.update()
        assert not bpy.data.libraries and not any(im.filepath and im.source=='FILE' for im in bpy.data.images)
        roots=[o for o in ctx.scene.objects if o.get('part_code')]
        if name in HOUSES:
            assert len(roots)==1 and roots[0].location.length<.0001
            assert 'Roof' in [ob.get('layer') for ob in roots[0].children]
            if name==BOAT:assert 'Interior fittings' in [ob.get('layer') for ob in roots[0].children]
        portable()
        for m in bpy.data.materials:
            if m.get('thin_glass'):
                nt=m.node_tree
                nt.links.new(nt.nodes['Principled BSDF'].outputs[0],nt.nodes['Material Output'].inputs[0])
        export(name,roots)
        if name=='Modules':
            assert len(roots)==len(ALL)
            for r in roots:
                key=r['part_code']
                if key in HOUSES:continue
                r.matrix_world=Matrix.Identity(4)
                ctx.view_layer.update()
                export(key,[r])
    (D/'exports.json').write_text(json.dumps(meta,indent=2))

def verify():
    reports={}
    for name,info in json.loads((D/'exports.json').read_text()).items():
        bpy.ops.wm.read_factory_settings(use_empty=True)
        path=GLB/(name+'.glb')
        assert 'FINISHED' in bpy.ops.import_scene.gltf(filepath=str(path))
        ctx.view_layer.update()
        obs=list(ctx.scene.objects)
        got=stats(obs)
        print("LOADED",name,got,flush=True)
        assert got['triangles']==info['triangles'] and got['meshes']==info['meshes']
        assert np.max(np.abs(np.array(got['bounds'])-info['bounds']))<.0001
        parents=[o for o in obs if o.type=='EMPTY' and not o.parent]
        assert len(parents)==info['components'],(name,len(parents))
        if name in ALL:assert parents[0].location.length<.0001
        else:
            # Compare every module's transform after glTF Y-up conversion and back.
            cfg=json.loads((D/(name+'.json')).read_text())
            wanted=Counter((code,tuple(round(x,3) for x in xyz),round(cos(radians(angle)),4),
                            round(sin(radians(angle)),4)) for _,code,xyz,angle in cfg)
            actual=Counter()
            for o in parents:
                code=next(a for a in ALL if o.name.startswith(a))
                v=o.matrix_world.to_3x3() @ Vector((1,0,0))
                actual[(code,tuple(round(x,3) for x in o.location),round(v.x,4),round(v.y,4))]+=1
            assert actual==wanted,(name,actual-wanted,wanted-actual)
        reports[name]=dict(got,verified_roots=len(parents))
    assert len(reports)==len(ALL)+3
    (D/'reimport.json').write_text(json.dumps(reports,indent=2))
    print('REIMPORT PASSED',len(reports),flush=True)

if __name__=='__main__':
    from collections import Counter
    if not os.getenv('VERIFY_ONLY'):run()
    verify()

