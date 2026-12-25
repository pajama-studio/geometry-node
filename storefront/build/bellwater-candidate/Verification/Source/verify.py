"""Verify delivery files, including unzipped native scenes, appends and round trips."""
from pathlib import Path
import sys,os,struct,csv
sys.path.insert(0,str(Path(__file__).resolve().parent))
from contacts import *
from shells import Audit,sha,localdata,rawdata
from join import ground_metrics
ROOT=Path(os.environ.get('BW_TEST_KIT',str(KIT)))
build=json.loads((CHECK/'Build.json').read_text())
def indexed(plan,part=False):
    found=[o for o in ctx.scene.objects if o.get('bw_code')]
    roots=sorted(found,key=lambda o:o.get('bw_id',0))
    assert len(roots)==len(plan),(len(roots),len(plan))
    worst=0
    for i,(o,p) in enumerate(zip(roots,plan)):
        assert o['bw_code']==p.code,(i,p.code,o.name)
        assert o.get('bw_origin')==metadata(p.code).snap
        assert o.type=='EMPTY' and not o.parent and any(c.type=='MESH' for c in o.children)
        mat=pose(p.x,p.y,p.z,radians(p.yaw))
        worst=max(worst,float(np.abs(np.array(mat)-np.array(o.matrix_world)).max()))
        assert o['bw_id']==(list(PARTS).index(p.code)+1 if part else i+1)
        if p.code in TRUCKS:assert Spec.decode(o['bw_spec'])==TRUCKS[p.code]
        layers={c.get('bw_layer') for c in o.children if c.type=='MESH'}
        assert layers==set(build['library'][p.code]['layers']),(p.code,layers)
    assert worst<.00002,worst
    return roots,worst
def actor_layers(roots,glb=False):
    evidence={}
    for root in roots:
        who=root['bw_code']
        if who not in ACTORS:continue
        record=evidence[who]={}
        for hand in ('Right hand','Left hand'):
            ob=next(c for c in root.children if c.get('bw_layer')==hand)
            mesh=ob.data
            if not glb:
                assert set(ob.vertex_groups.keys())=={'Forearm','Thumb','Index','Middle','Ring','Little','Palm','Nails'}
                assert all(v.groups for v in mesh.vertices)
            assert any(m.name.startswith('BW | Nail') for m in mesh.materials) and len(mesh.loop_triangles) in (3800,4312)
            record[hand]={'triangles':len(mesh.loop_triangles),'named_groups':len(ob.vertex_groups)}
    return evidence
def street_check(roots):
    ground=[o for o in roots if o['bw_code'] in SURFACES]
    measured,cells,roads=ground_metrics(ground,'bw_code',SURFACES,-3,12)
    assert len(ground)==169 and len(cells)==225 and len(roads)==104
    assert {k for k,o in enumerate(ground,1) if o.get('bw_code') in (ROAD,CROSS) and measured.boxes[k-1][1][0]<-2.99}==set(WEST_EDGE)
    tree=measured.pick(range(len(ground)))
    walk=set(cells)-roads-{(i,j) for i in range(9) for j in range(9)}
    assert len(walk)==40
    issues=[];pairs=Counter();worst=Counter()
    for x,y in cells:
        for u,v in [(1,0),(0,1)]:
            nb=x+u,y+v
            if nb not in cells or cells[x,y]==cells[nb]:continue
            is_road=((x,y) in roads,nb in roads)
            cat='Road' if all(is_road) else 'Kerb' if any(is_road) else 'Walk'
            first,second=ground[cells[x,y]],ground[cells[nb]]
            ramps=any(o['bw_code']==CUT for o in (first,second))
            if ramps:cat='Ramp'
            for along in (.027,.155,.3,.498,.632,.876,.952):
                center=Vector((3*(x+u+v*along),3*(y+v+u*along),.067))
                delta=Vector((u*.004,v*.004,0))
                a,d=[tree.ray_cast(center+delta*sign,(0,0,-1),.4)[0] for sign in (-1,1)]
                if not a or not d:issues.append((x,y,nb,'open'));continue
                # Side kerbs are deliberate steps at road and ramp sides.
                jump=abs(a.z-d.z)
                if cat=='Road' and jump>.026:issues.append((x,y,nb,cat,jump))
                if cat=='Walk' and jump>.011:issues.append((x,y,nb,cat,jump))
                if cat=='Kerb' and not .096<jump<.16:issues.append((x,y,nb,cat,jump))
                if cat=='Ramp' and jump>.15:issues.append((x,y,nb,cat,jump))
                pairs[cat]+=1;worst[cat]=max(worst[cat],round(1000*jump,5))
    assert not issues,(len(issues),issues[:5])
    ramps=[]
    for o in ground:
        if o['bw_code']!=CUT:continue
        for x in (.325,1.5,2.721):
            route=[o.matrix_world@Vector((x,y,.09)) for y in np.arange(-.097,3.126,.012)]
            zz=[tree.ray_cast(p,(0,0,-1),.38)[0].z for p in route]
            assert -.14<zz[0]<-.106 and -.005<zz[-1]<.044
            ramps.append(round(float(max(abs(np.diff(zz))))*1000,6))
    assert ramps and max(ramps)<10.,max(ramps)
    return dict(surface_modules=len(ground),cells=len(cells),road_cells=len(roads),walk_cells=len(walk),seam_pairs=pairs,
        max_step_mm=worst,ramp_path_max_step_mm=ramps,uncovered=0,double_coverage=0)
def validate(name,glb=False,part=False):
    filename=(ROOT/build['library'][name]['path'] if part else ROOT/('GLB' if glb else 'Scenes')/(name+('.glb' if glb else '.blend')))
    plan=[rec(name)] if part else PLANS[name]()
    if glb:
        clean()
        assert bpy.ops.import_scene.gltf(filepath=str(filename),merge_vertices=False,import_shading='NORMALS')=={'FINISHED'}
        ctx.view_layer.update()
        assert not any(o.type in ('CAMERA','LIGHT') for o in ctx.scene.objects)
    else:
        native(name)
        assert ctx.scene.camera and ctx.scene.render.engine=='CYCLES'
    assert not bpy.data.libraries and not bpy.data.texts and not any(o.animation_data for o in ctx.scene.objects)
    assert not any(i.source=='FILE' and i.filepath for i in bpy.data.images)
    roots,error=indexed(plan,part)
    m=Measured(roots)
    assert not m.invalid,m.invalid
    ref=build['library'][name] if part else build[name]
    desired=[ref['minimum'],ref['maximum']] if part else ref['world_bounds_m']
    assert np.allclose(m.extents(),desired,atol=.00002,rtol=0.),(name,m.extents(),desired)
    assert m.count==(ref['triangles'] if part else ref['placed_triangles'])
    if not glb:assert m.unique==ref['stored_triangles']
    stats=dict(sha256=sha(filename),bounds=m.extents(),roots=len(roots),triangles=m.count,unique_triangles=m.unique,
      bytes=filename.stat().st_size,stored_meshes=len(m.cache),mesh_placements=m.objcount,max_matrix_delta=error,
      actor_shells=actor_layers(roots,glb),contacts_mm=interaction(roots,glb) if name in ("First-Out","Last-Turn",*BLOCKS) else {},external_files=0,invalid_faces=0)
    if not part:
        stats['overlap']=overlap(m,plan)
        if name in ('Last-Turn','First-Out',*BLOCKS):
            r=stats['supports']=support(m,plan)
            assert not r['issues'] and r['worst_contact_mm']<.04 and r['highest_patch_mm']<4.28
        if name in BLOCKS:
            walk=stats['movement']=plan_clearance(m,plan)
            assert walk['all_sides'] and not walk['failures'] and not walk['court_misses'],walk
            stats['streets']=street_check(roots)
    if not glb:
        with (ROOT/'Plans'/(name+'.csv')).open(newline='') as fp:
            rows=list(csv.reader(fp))[1:]
        assert len(rows)==len(roots)
        for i,(row,p) in enumerate(zip(rows,plan)):
            assert row[1]==p.code and int(row[0])==i+1
            assert np.allclose([float(a) for a in row[3:7]],[p.x,p.y,p.z,p.yaw],atol=.00001)
            assert int(row[7])==sum(len(t) for v,t in m.parts[i])
        if any(p.code in HOUSES for p in plan):
            for group in ('84 | Roofs and pendants','85 | Furniture'):
                assert len(bpy.data.collections[group].objects)>0
        if name in BLOCKS:
            assert EAST not in ctx.scene.collection.children
            assert sum(bool(o.get('bw_code')) for o in bpy.data.collections[EAST].objects)==len(plan)-len(WEST_EDGE)
        if name=='Modules':
            assets=[c for c in bpy.data.collections if c.asset_data]
            assert {c.name[5:] for c in assets}==set(PARTS)
            assert all(c.asset_data.description==PARTS[c.name[5:]].description for c in assets)
            stats['thumbnails']=sum(1 for c in assets if c.preview and c.preview.image_size[0]>0)
            assert stats['thumbnails']==len(PARTS)
        s=ctx.scene
        view=s.camera.matrix_world.inverted()
        xlim=.5*s.camera.data.ortho_scale
        ylim=xlim*s.render.resolution_y/s.render.resolution_x
        mat=np.array(view)
        clips=np.concatenate([v@mat[:3,:3].T+mat[:3,3] for rows in m.parts.values() for v,t in rows])
        assert np.max(abs(clips[:,0]))<xlim and np.max(abs(clips[:,1]))<ylim
        assert -clips[:,2].max()>s.camera.data.clip_start and -clips[:,2].min()<s.camera.data.clip_end
        stats['camera_margin']=round(1-max(float(np.max(abs(clips[:,0]))/xlim),float(np.max(abs(clips[:,1]))/ylim)),5)
    glass={}
    for ma in bpy.data.materials:
        if ma.name in ('BW | Pane','BW | Clear','BW | GreenGlass'):
            alpha=ma.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value
            assert .02<alpha<.7,(ma.name,alpha)
            glass[ma.name]=round(alpha,3)
    if any(p.code in HOUSES or p.code in TRUCKS for p in plan):assert 'BW | Pane' in glass
    stats['glass_alpha']=glass
    print('VERIFIED',name,'GLB' if glb else 'Native',len(roots),m.count,flush=True)
    return stats

def validate_library():
    clean()
    with bpy.data.libraries.load(str(ROOT/'Scenes'/'Modules.blend'),link=False,assets_only=True) as (src,dst):
        dst.collections=[c for c in src.collections if c.startswith('BW | ')]
    assert len(dst.collections)==len(PARTS)
    for g in dst.collections:
        ctx.scene.collection.children.link(g)
    ctx.view_layer.update()
    sources=[]
    for g in dst.collections:
        roots=[o for o in g.objects if o.type=='EMPTY']
        assert len(roots)==1 and roots[0]['bw_code']==g.name[5:]
        root=roots[0]
        assert root.location.length<.00001 and not root.parent
        assert len(root.children)==len(g.objects)-1
        sources.append(root)
    assert len(actor_layers(sources))==2
    measured=Measured(sources)
    for i,root in enumerate(sources):
        code=root['bw_code']
        index=build['library'][code]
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
    assert len([o for o in ctx.scene.objects if o.get('bw_code')])==len(PARTS)
    return dict(loaded_from_disk=len(sources),missing_roots=0,origins='All at (0, 0, 0)',external_libraries=0)


def main():
    result={'blender':bpy.app.version_string,'source':'Extracted buyer archive' if ROOT!=KIT else 'Unpacked build','native':{},'glb':{}}
    for key in PLANS:
        result['native'][key]=validate(key)
    result['library']=validate_library()
    for key in PLANS:result['glb'][key]=validate(key,True)
    for key in PARTS:result['glb'][key]=validate(key,True,True)
    (CHECK/'Reopened.json').write_text(json.dumps(result,indent=1))
    print('CHECKED',len(result['native']),len(result['glb']),flush=True)
if __name__=='__main__':main()
