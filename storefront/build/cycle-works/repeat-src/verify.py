"""Verify delivery files, including unzipped native scenes, appends and round trips."""
from pathlib import Path
import sys,os,struct,csv
sys.path.insert(0,str(Path(__file__).resolve().parent))
from contacts import *
from shells import Audit,sha,localdata,rawdata
from join import ground_metrics
ROOT=Path(os.environ.get('WH_TEST_KIT',str(KIT)))
build=json.loads((CHECK/'Build.json').read_text())
def indexed(plan,part=False):
    found=[o for o in ctx.scene.objects if o.get('wh_code')]
    roots=sorted(found,key=lambda o:o.get('wh_id',0))
    assert len(roots)==len(plan),(len(roots),len(plan))
    worst=0
    for i,(o,p) in enumerate(zip(roots,plan)):
        assert o['wh_code']==p.code,(i,p.code,o.name)
        assert o.get('wh_origin')==metadata(p.code).snap
        assert o.type=='EMPTY' and not o.parent and any(c.type=='MESH' for c in o.children)
        mat=pose(p.x,p.y,p.z,radians(p.yaw))
        worst=max(worst,float(np.abs(np.array(mat)-np.array(o.matrix_world)).max()))
        assert o['wh_id']==(list(PARTS).index(p.code)+1 if part else i+1)
        if p.code in BIKES:assert Spec.decode(o['wh_spec'])==BIKES[p.code]
        elif p.code==SERVICE:assert not o.get('wh_spec')
        if p.code!=SERVICE:
            layers={c.get('wh_layer') for c in o.children if c.type=='MESH'}
            assert layers==set(build['library'][p.code]['layers']),(p.code,layers)
    assert worst<.00002,worst
    return roots,worst
def actor_layers(roots,glb=False):
    evidence={}
    for root in roots:
        who=root['wh_code']
        if who not in ACTORS:continue
        record=evidence[who]={}
        for hand in ('Right hand','Left hand'):
            ob=next(c for c in root.children if c.get('wh_layer')==hand)
            mesh=ob.data
            if not glb:
                assert set(ob.vertex_groups.keys())=={'Forearm','Thumb','Index','Middle','Ring','Little','Palm','Nails'}
                assert all(v.groups for v in mesh.vertices)
            assert any(m.name.startswith('WH | Nail') for m in mesh.materials) and len(mesh.loop_triangles) in (3800,4312)
            record[hand]={'triangles':len(mesh.loop_triangles),'named_groups':len(ob.vertex_groups)}
    return evidence
def palm_fit(roots,glb=False):
    objs={o['wh_code']:o for o in roots}
    if SERVICE not in objs:return {}
    def layer(k,n):return next(o for o in objs[k].children if o.get('wh_layer')==n)
    def gather(o,tag=None):
        m=o.data
        vs=[o.matrix_world@v.co for v in m.vertices]
        ts=[tuple(t.vertices) for t in m.loop_triangles if not tag or m.materials[t.material_index].name.startswith('WH | '+tag)]
        assert ts
        return BVHTree.FromPolygons(vs,ts,all_triangles=True)
    data={}
    for actor,hand,other,layername,swatch,test in [
        (MAE,'Right hand',SERVICE,'Bell','Seal',['Index']),
        (MAE,'Left hand',MAE,'Face',None,['Palm']),
        (OTIS,'Left hand',SERVICE,'Rear guard',None,['Palm']),
        (OTIS,'Right hand',RATCHET,'Handle',None,['Thumb','Index','Middle','Ring','Little'])]:
        o=layer(actor,hand);target=gather(layer(other,layername),swatch)
        values={}
        for key in (['Whole hand'] if glb else test):
            vs=[o.matrix_world@v.co for v in o.data.vertices
                if glb or o.vertex_groups[key].index in (g.group for g in v.groups)]
            gap=min(target.find_nearest(p)[3] for p in vs)
            assert gap<.00022,(actor,hand,key,layername,gap)
            values[key]=round(gap*1000,5)
        data[actor+' '+hand+' to '+layername]=values
    for hand,other,exclude,limit in [
       (layer(OTIS,'Left hand'),SERVICE,'Rear wheel',.028),
       (layer(MAE,'Left hand'),MAE,'Hair and headwear',.005),
       (layer(MAE,'Right hand'),SERVICE,'Handlebar',.007)]:
        target=gather(layer(other,exclude))
        d=min(target.find_nearest(hand.matrix_world@v.co)[3] for v in hand.data.vertices)
        assert d>limit,(hand.name,exclude,d)
        assert not gather(hand).overlap(target)
        data[hand.parent['wh_code']+' '+hand['wh_layer']+' clearance to '+exclude]=round(d*1000,5)
    seat=layer(SEATCODE,'Seat')
    cloth=layer(OTIS,'Trousers')
    # Measure the loaded underside from below and the padded seat from above.
    ts=gather(seat);tc=gather(cloth)
    gaps=[]
    for u,v in ((0,0),(.08,0),(-.08,0),(0,.08),(0,-.08),(.07,.07),(-.07,.07),(.07,-.07),(-.07,-.07)):
        p=seat.matrix_world@Vector((u,v,.45504))
        a=ts.ray_cast(p+Vector((0,0,.1)),(0,0,-1),.25)[0]
        b=tc.ray_cast(p-Vector((0,0,.1)),(0,0,1),.25)[0]
        assert a is not None and b is not None
        gaps.append(round(1000*(b.z-a.z),5))
    assert min(gaps)>-.2 and min(gaps)<.5 and sum(g<1 for g in gaps)>=4,gaps
    data['seat_sample_clearance_mm']=gaps
    return data
def overlap(m,plan):
    allowed={
       ('Repair-mat',STAND),('Repair-mat',SEATCODE),('Repair-mat',MAE),('Repair-mat',OTIS),
       (SERVICE,STAND),(SERVICE,RATCHET),(SERVICE,MAE),(SERVICE,OTIS),(SEATCODE,OTIS),(RATCHET,OTIS),
       ('Truing-jig','Service-wheel'),('Loop-pair','Finish-line'),('Loop-pair','Bike-stencil'),('Cycle-lane','Bike-stencil'),
       (BELL,'Delivery-trailer'),('Delivery-trailer','Keeper'),
       *(('Beech-bench',k) for k in ('Tool-board','Bench-vice','Truing-jig','Puncture-tin','Chain-oil','Tube-pack','Pliers'))}
    rows=list(conflicts(m,plan))
    for i,p,j,q,box,n in rows:assert (p,q) in allowed,(i,p,j,q,n)
    if SERVICE in (i.code for i in plan):
        need={(SERVICE,STAND),(SERVICE,RATCHET),(SERVICE,MAE),(SERVICE,OTIS),(RATCHET,OTIS)}
        assert need.issubset({(r[1],r[3]) for r in rows})
    return dict(intentional=rows,unexplained=0)
def street_check(roots):
    ground=[o for o in roots if o['wh_code'] in SURFACES]
    measured,cells,roads=ground_metrics(ground,'wh_code',SURFACES,-3,12)
    assert len(ground)==169 and len(cells)==225 and len(roads)==104
    assert {k for k,o in enumerate(ground,1) if o.get('wh_code') in (ROAD,CROSS) and measured.boxes[k-1][1][0]<-2.99}==set(WEST_EDGE)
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
            ramps=any(o['wh_code']==CUT for o in (first,second))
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
    if any(o['wh_code']==CUT for o in ground):
        for sign in (-1,1):
            for x in (13.1,13.9):
                ys=np.arange(-3.08,.122,.02) if sign<0 else np.arange(26.883,30.08,.02)
                zs=[tree.ray_cast((x,y,.12),(0,0,-1),.46)[0].z for y in ys]
                ramps.append(round(float(max(abs(np.diff(zs))))*1000,5))
        assert max(ramps)<12.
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
        load_native(name,ROOT)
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
      actor_shells=actor_layers(roots,glb),contacts_mm=palm_fit(roots,glb),external_files=0,invalid_faces=0)
    if not part:
        stats['overlap']=overlap(m,plan)
        stats.update(plans(name,m,plan))
        if stats.get('supports'):
            s=stats['supports']
            assert not s['issues'] and s['worst_contact_mm']<.04 and s['highest_patch_mm']<1,(name,s['issues'],s['worst_contact_mm'],s['highest_patch_mm'])
        if name in BLOCKS:
            walk=stats['movement']
            assert walk['all_sides'] and not walk['failures'] and not walk['lane_misses'],walk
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
            assert sum(bool(o.get('wh_code')) for o in bpy.data.collections[EAST].objects)==len(plan)-len(WEST_EDGE)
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
        if ma.name in ('WH | Pane','WH | Clear','WH | GreenGlass'):
            alpha=ma.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value
            assert .02<alpha<.7,(ma.name,alpha)
            glass[ma.name]=round(alpha,3)
    if any(p.code in HOUSES for p in plan):assert 'WH | Pane' in glass
    stats['glass_alpha']=glass
    print('VERIFIED',name,'GLB' if glb else 'Native',len(roots),m.count,flush=True)
    return stats

def validate_library():
    clean()
    with bpy.data.libraries.load(str(ROOT/'Scenes'/'Modules.blend'),link=False,assets_only=True) as (src,dst):
        dst.collections=[c for c in src.collections if c.startswith('WH | ')]
    assert len(dst.collections)==len(PARTS)
    for g in dst.collections:
        ctx.scene.collection.children.link(g)
    ctx.view_layer.update()
    sources=[]
    for g in dst.collections:
        roots=[o for o in g.objects if o.type=='EMPTY']
        assert len(roots)==1 and roots[0]['wh_code']==g.name[5:]
        root=roots[0]
        assert root.location.length<.00001 and not root.parent
        assert len(root.children)==len(g.objects)-1
        sources.append(root)
    assert len(actor_layers(sources))==2
    measured=Measured(sources)
    for i,root in enumerate(sources):
        code=root['wh_code']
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
    assert len([o for o in ctx.scene.objects if o.get('wh_code')])==len(PARTS)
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
