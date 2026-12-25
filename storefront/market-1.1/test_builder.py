"""Exercise the add-on from the delivery in fresh scenes and verify the contact planes."""
from pathlib import Path
import os,sys,json,importlib.util
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parent))
from checks import *

source=KIT/'Add-on'/'market_day.py'
spec=importlib.util.spec_from_file_location('market_kit_copy',source)
mod=importlib.util.module_from_spec(spec)
sys.modules[spec.name]=mod
spec.loader.exec_module(mod)
lib=KIT/'Scenes'/'Modules.blend'
result={'blender':bpy.app.version_string}
def configure():
    clean()
    ctx.window_manager.market_day_library=str(lib)
    assert mod.module_file(ctx)==lib.resolve()
def detect_roots():
    return [o for o in ctx.scene.objects if o.get('md_code')]
def verify_booth(roots,count,roof):
    measured=Measured(roots)
    scan=measured.inspect()
    assert not scan['intersections'] and not scan['zero_area_faces'],scan
    by_key=defaultdict(list)
    for i,o in enumerate(roots):by_key[o['md_code']].append(i)
    assert len(by_key['Timber-floor'])==count
    assert len(by_key['End-cap'])==max(0,count-1)*2
    assert len(by_key['Gable-end'])==(2 if roof else 0)
    slabs=measured.pick(by_key['Timber-floor'])
    cover=measured.pick(by_key['Pitched-roof' if roof else 'Flat-roof'])
    panels=measured.pick([i for k in ('Display-window','Service-hatch','Side-door','Close-panel','Open-bay','End-cap') for i in by_key[k]])
    probes=0
    # Check the top and bottom surfaces by casting along both sides of each joint.
    for j in range(count):
        for y in (.006,.469,1.493,2.511,2.994):
            for x in (.031,.301,.677,1.323,1.531,2.111,2.531,2.928):
                foot=slabs.ray_cast((x,3*j+y,.6),(0,0,-1),.7)[0]
                top=cover.ray_cast((x,3*j+y,4.231),(0,0,-1),2.)[0]
                assert foot and abs(foot.z-.16)<.002 and top and 2.85<=top.z<=3.87,(x,y,foot,top)
                probes+=2
        for y in (.023,.101,.134,2.862,2.918,2.984):
            for z in (.21,1.15,2.633):
                for x,d in ((-.103,1),(3.103,-1)):
                    h=panels.ray_cast((x,j*3+y,z),(d,0,0),.34)[0]
                    assert h,(x,y,z)
                    probes+=1
    # At a straight join both mitres are filled. Probe outwards from the interior.
    for j in range(1,count):
        for d in (-.109,-.038,0,.038,.109):
            for z in (.621,1.111,2.119):
                for x,u in ((.498,-1),(2.502,1)):
                    h=panels.ray_cast((x,j*3+d,z),(u,0,0),.662)[0]
                    assert h and abs(h.x-(.16 if u<0 else 2.84))<.0002,(x,d,z,h)
                    probes+=1
    return dict(placed=len(roots),joint_and_surface_rays=probes,crossings=0,missing_rays=0,placed_triangles=scan['placed_triangles'])

def kiosk_tests():
    configure()
    cases=[]
    # Use the actual button operations at all 6 lengths and both roof settings.
    for count in range(1,7):
        for roof in (False,True):
            for front in ('Open-bay','Display-window','Service-hatch'):
                for extra in (True,False):
                    settings=dict(bays=count,pitched=roof,front=front,awning=extra,sign=extra)
                    assert bpy.ops.mesh.market_day_kiosk(**settings)=={'FINISHED'}
                    parent=ctx.active_object
                    roots=detect_roots()
                    assert parent['md_placements']==len(roots) and all(r.parent==parent for r in roots)
                    report=verify_booth(roots,count,roof)
                    cases.append({**settings,**report})
                    bpy.data.batch_remove(ids=list(ctx.scene.objects))
            print('Kiosks passed so far',len(cases),flush=True)
    # Confirm both included examples reproduce the public recipe, including orientation.
    for plan,settings in [('Honey-Kiosk',{}),('Tea-Lane',dict(bays=2,pitched=True,front='Open-bay',sign=True))]:
        native=sorted((r.code,r.x,r.y,r.z,r.yaw) for r in PLANS[plan]() if r.code in BOOTH)
        assert sorted(mod.kiosk_recipe(**settings))==native,plan
    return cases

def compare_placement(rows,offset):
    root=ctx.active_object
    assert root and root.get('md_layout')
    assert (root.location-Vector(offset)).length<.00005
    pieces=sorted((o for o in ctx.scene.objects if o.parent==root),key=lambda x:x['md_piece'])
    assert len(pieces)==len(rows)==root['md_placements']
    for o,(code,x,y,z,a) in zip(pieces,rows):
        expected=Matrix.Translation(offset)@pose(x,y,z,radians(a))
        assert o.get('md_code')==code and np.abs(np.array(o.matrix_world)-np.array(expected)).max()<.00003
    return pieces

def place_block(code,target,turn=0,people=True):
    ctx.scene.cursor.location=target
    full_rows=mod.read_district(lib,code,turn,people)
    kept,skip=mod.join_plan(ctx,full_rows,Vector(target))
    assert bpy.ops.mesh.market_day_district(plan=code,turns=str(turn),people=people)=={'FINISHED'}
    parts=compare_placement(kept,target)
    if not people:assert not any(o['md_code'] in PEOPLE for o in parts)
    assert ctx.active_object['shared_road_pieces']==skip
    return dict(plan=code,offset=target,rotation=turn*90,figures=people,placed=len(parts),reused_road_pieces=skip)

def layout_tests():
    configure()
    order=[('Canal-Market',(0,0,0),1),('Open-Street',(39,0,0),2),('Hall-Square',(39,39,0),3),('Honey-Gardens',(0,39,0),0)]
    runs=[]
    for i,(code,origin,rotation) in enumerate(order):
        test=place_block(code,origin,rotation,i<3)
        assert test['reused_road_pieces']==[0,13,13,25][i],test
        runs.append(test)
        print('Adjacent plan',test,flush=True)
    before=len(ctx.scene.objects)
    try:
        mod.join_plan(ctx,mod.read_district(lib,'Canal-Market'),Vector((0,0,0)))
    except ValueError as e:
        assert 'Occupied' in str(e)
    else:raise AssertionError('Double stacking not detected')
    assert before==len(ctx.scene.objects)
    path=WORK/'Alternative-Town.blend'
    assert bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=True,relative_remap=False)=={'FINISHED'}
    assert bpy.ops.wm.open_mainfile(filepath=str(path),load_ui=False,use_scripts=False)=={'FINISHED'}
    assert not bpy.data.libraries and not bpy.data.texts
    roots=detect_roots()
    measured=Measured(roots)
    proof=measured.inspect()
    assert not proof['intersections'] and not proof['zero_area_faces'] and not proof['foot_offsets'],proof
    coverage=measured.grid('Market-Town')
    assert coverage['junctions']==9 and coverage['road_cells']==300 and coverage['cells']==784
    result['alternate_town']=dict(runs=runs,geometry=proof,grid=coverage,reopened=True,external_libraries=0,duplicate_block_rejected=True)
    print('Alternative town',len(roots),'placements',flush=True)
    path.unlink()
    configure()
    result['full_scene']=place_block('Market-Town',(4.75,-2.1,1.5))
    assert len(detect_roots())==len(PLANS['Market-Town']())
    assert len({o.data for o in ctx.scene.objects if o.type=='MESH'})==json.loads((CHECK/'Build.json').read_text())['Market-Town']['stored_meshes']
    print('Town operator passed',flush=True)

def library_tests():
    scenes=[]
    for file in ('First-Sale','Modules'):
        assert bpy.ops.wm.open_mainfile(filepath=str(KIT/'Scenes'/(file+'.blend')),load_ui=False,use_scripts=False)=={'FINISHED'}
        ctx.window_manager.market_day_library=''
        assert mod.module_file(ctx)==lib
        ctx.scene.cursor.location=(19.876,-12.645,.731)
        assert bpy.ops.mesh.market_day_kiosk(bays=3,pitched=True,front='Open-bay',awning=True,sign=True)=={'FINISHED'}
        parts=compare_placement(mod.kiosk_recipe(3,True,'Open-bay',True,True),ctx.scene.cursor.location)
        scenes.append(dict(scene=file,detected_by_folder=True,placed=len(parts),cursor_respected=True))
    result['relative_lookup']=scenes

clean()
mod.register()
result['kiosks']=kiosk_tests()
layout_tests()
library_tests()
mod.unregister()
assert not hasattr(bpy.types,'MARKETDAY_PT_builder') and not hasattr(bpy.types.WindowManager,'market_day_library')
(CHECK/'Builder-tests.json').write_text(json.dumps(result,indent=2))
print('Verified',len(result['kiosks']),'kiosks, one alternate layout, whole-town import and sibling library lookup.',flush=True)
