"""Fresh, script-disabled open of all native projects and clean import of every exchange model."""
from pathlib import Path
import bpy,sys,os,time,hashlib,json,struct
import numpy as np
folder=Path(os.environ.get('TRIAL',os.environ['ARENA']))
qa=Path(os.environ['SQA'])
archive=qa/'Archive.json'
previous=Path(os.environ['TX'])
ctx=bpy.context
def data(f):return json.loads(f.read_text())
def digest(f):return hashlib.sha256(f.read_bytes()).hexdigest()
check=data(qa/'Extended.json')
old=data(qa/'Baseline.json')
assert len(check)==602 and len(old)==532 and set(check)>set(old)
assert {key for key in old if check[key]!=old[key] and not key.startswith('Duets/')}=={'Town-at-Work/Walk-Cycles.blend','Town-at-Work/SHA256SUMS.txt'}
if 'TRIAL'in os.environ:
    full=data(archive)
    manifest={s.split('  ',1)[1]:s.split('  ',1)[0] for s in (folder/'SHA256SUMS.txt').read_text().splitlines()}
    assert len(manifest)==full['manifest_entries']and all(manifest[a]==v for a,v in check.items())
def local():
    assert not bpy.data.libraries
    assert not [f for f in bpy.utils.blend_paths(absolute=False,packed=False,local=True)if f]
    assert not [s for s in bpy.data.sounds if s.filepath]
    assert not [x for x in bpy.data.images if x.source=='FILE' and x.filepath]
    assert not [x for x in bpy.data.texts if x.use_module]
    assert all(not x.library for x in bpy.data.objects)
    for text in bpy.data.texts:
        assert '/Users/'not in text.as_string()
    for obj in bpy.data.objects:
        assert obj.type!='MESH' or all(m and not m.library for m in obj.data.materials)
def validate(scene):
    graph=ctx.evaluated_depsgraph_get()
    meshes=0;count=0;tri=0
    for o in scene.objects:
        if o.type!='MESH':continue
        ev=o.evaluated_get(graph);me=ev.data
        assert len(me.vertices)>2 and len(me.polygons)>0
        co=np.empty(len(me.vertices)*3,np.float32)
        me.vertices.foreach_get('co',co)
        assert np.isfinite(co).all()and np.isfinite(np.asarray(ev.matrix_world)).all()
        meshes+=1;count+=len(me.vertices);tri+=len(me.loop_triangles)
    return meshes,count,tri
def native():
    base=data(previous/'Verification/Unpacked-scenes.json')['scenes']
    d=data(Path(os.environ['QA'])/'Native.json')
    matched={}
    for file in sorted(folder.rglob('*.blend')):
        rel=str(file.relative_to(folder))
        print('OPEN',rel,flush=True)
        assert digest(file)==check[rel]
        assert 'FINISHED'in bpy.ops.wm.open_mainfile(filepath=str(file),load_ui=False,use_scripts=False)
        ctx.view_layer.update();local()
        doc=dict(sha256=check[rel],scenes=[],actions=len(bpy.data.actions),local=True)
        if rel.startswith('Town-at-Work/'):
            test=base[rel.split('/',1)[1]]
            assert len(bpy.data.scenes)==1 and len(bpy.data.actions)==test['actions']
            assert len([o for o in ctx.scene.objects if o.type=='ARMATURE'])==test['characters']
            assert len([o for o in ctx.scene.objects if o.type=='MESH'])==test['mesh_objects']
            assert test['sha256']==old[rel]
            if file.name=='Walk-Cycles.blend':
                controls=data(qa/'Foot-controls.json')
                assert check[rel]==controls['output'] and controls['input']==test['sha256']
                assert all(item.use_fake_user and item.asset_data and 1<=item['tw_number']<=100 for item in bpy.data.actions)
            else:assert test['sha256']==check[rel]
        elif file.name=='Duets.blend':
            assert len(bpy.data.scenes)==16 and len(bpy.data.actions)==32
            assert {s.name for s in bpy.data.scenes}=={row['scene']for row in d['scenes']}
            assert check[rel]==d['sha256']
        elif file.name=='Rehearsals.blend':
            story=data(qa/'Stories/Native.json')
            assert len(bpy.data.scenes)==34 and len(bpy.data.actions)==68 and len(bpy.data.armatures)==68
            assert digest(file)==story['sha256'] and {s.name for s in bpy.data.scenes}=={r['scene']for r in story['scenes']}
        elif file.name=='One-More-Turn.blend':
            assert len(bpy.data.scenes)==2 and len(bpy.data.armatures)==3
            assert len({s.camera.name for s in bpy.data.scenes})>=1
        else:raise ValueError(file)
        for s in bpy.data.scenes:
            ctx.window.scene=s;ctx.view_layer.update()
            rigs=[o for o in s.objects if o.type=='ARMATURE']
            assert s.camera is not None and s.render.fps==24
            if file.name in ('Duets.blend','Rehearsals.blend'):
                assert len(rigs)==2 and len(s.timeline_markers)==2 and s.frame_end==96
            if file.name=='One-More-Turn.blend':
                assert len(rigs)==3 and len([r for r in rigs if len(r.pose.bones)==25])==1 and s.frame_end==216
            for r in rigs:
                if len(r.pose.bones)==25:continue
                assert len(r.data.bones)==68 and sum(b.use_deform for b in r.data.bones)==57
                assert len(r.children)==10 and len({o['tw_layer']for o in r.children})==10
                assert all(o.type=='MESH'and any(m.type=='ARMATURE' and m.object==r for m in o.modifiers)for o in r.children)
            frames={s.frame_start,s.frame_end,(s.frame_start+s.frame_end)//2}
            frames.update(m.frame for m in s.timeline_markers if s.frame_start<=m.frame<=s.frame_end)
            poses=set();cameras=set()
            for f in sorted(frames):
                s.frame_set(f);ctx.view_layer.update()
                assert s.camera and s.camera.name in s.objects
                cameras.add(s.camera.name)
                meshes,count,tri=validate(s)
                poses.add(hashlib.sha256(b''.join(np.array(b.matrix,dtype='f').tobytes()for r in rigs for b in r.pose.bones)).hexdigest())
            has_action=any(r.animation_data and r.animation_data.action for r in rigs)
            if has_action:assert len(poses)>1,s.name
            if s.name=='02 | One More Turn':assert len(cameras)==5,cameras
            doc['scenes'].append(dict(name=s.name,rigs=len(rigs),keyed=has_action,shots=len(cameras),render=s.render.engine,frames=sorted(frames),meshes=meshes,vertices=count,triangles=tri))
        matched[rel]=doc
    assert len(matched)==26 and sum(len(q['scenes'])for q in matched.values())==75
    return matched
def gltf():
    files={}
    verified=data(qa/'Independent.json')['files']
    for i,path in enumerate(sorted(folder.rglob('*.glb')),1):
        rel=str(path.relative_to(folder))
        print('IMPORT',i,rel,flush=True)
        expect=verified[rel]
        assert expect['sha256']==check[rel]==digest(path)
        bpy.ops.wm.read_factory_settings(use_empty=True)
        s=ctx.scene;s.render.fps=24;s.render.fps_base=1.
        assert 'FINISHED'in bpy.ops.import_scene.gltf(filepath=str(path),import_shading='NORMALS',bone_heuristic='BLENDER',disable_bone_shape=True)
        ctx.view_layer.update();local()
        rigs=[o for o in s.objects if o.type=='ARMATURE']
        joints=sorted(len(o.data.bones)for o in rigs)
        motions=len(bpy.data.actions)
        assert joints==sorted(expect['joints'])
        assert motions==expect['animations'],(path.name,motions,expect['animations'])
        if motions:
            assert any(o.animation_data and o.animation_data.action for o in s.objects)
            lengths=sorted(int(round(x.frame_range[1]-x.frame_range[0]))for x in bpy.data.actions)
            if rel.startswith('Town-at-Work/'):assert lengths==[32,96]
            elif rel.startswith('Duets/'):assert lengths==[96]
            else:assert lengths==[216]
        for f in ([0,16,62] if motions else [0]):
            s.frame_set(f);ctx.view_layer.update()
            meshes,verts,faces=validate(s)
            assert faces==expect['faces'],(path,faces,expect['faces'])
        files[rel]=dict(sha256=check[rel],joints=joints,actions=motions,meshes=meshes,triangles=faces,vertices=verts)
    assert len(files)==256 and sum(item['actions']for item in files.values())==255
    return files
report=dict(blender=bpy.app.version_string,script_loading=False,extracted='TRIAL'in os.environ,sources=native(),interchange=gltf())
if report['extracted']:report['archive']=full['sha256']
(qa/('Blender-extracted.json'if report['extracted']else 'Blender.json')).write_text(json.dumps(report,indent=1))
print('REOPENED',len(report['sources']),len(report['interchange']),flush=True)
