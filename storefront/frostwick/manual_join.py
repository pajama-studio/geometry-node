"""Check the manual placement instructions using the archived GLBs, including both west-side variations."""
from pathlib import Path
import sys,os,re,json
sys.path.insert(0,str(Path(__file__).resolve().parent))
from join import *
ROOT=Path(os.environ.get('BW_TEST_KIT',str(KIT)))
def import_file(path):
    before=set(ctx.scene.objects)
    assert bpy.ops.import_scene.gltf(filepath=str(path),merge_vertices=False,import_shading='NORMALS')=={'FINISHED'}
    ctx.view_layer.update()
    return [o for o in ctx.scene.objects if not o.parent and o not in before]
def evaluate(pack,west_key,east_key,negative=False):
    clean()
    env,_,property_name,ground_codes=SOURCES[pack]
    west_file=Path(os.environ[env])/'GLB'/(west_key+'.glb')
    east_file=ROOT/'GLB'/(east_key+'.glb')
    orig=sha(west_file),sha(east_file)
    prior=import_file(west_file)
    for o in prior:
        if property_name not in o:o[property_name]=re.sub(r'\.[0-9]+$','',o.name)
    old=[o for o in prior if o[property_name] in ground_codes]
    assert len(old)==169
    new=import_file(east_file)
    removed=[o for o in new if o['fw_id'] in WEST_EDGE]
    assert len(removed)==13 and Counter(o['fw_code'] for o in removed)=={ROAD:11,CROSS:2}
    keep=[o for o in new if o not in removed]
    move_group=put(col('New district'),'Frostwick offset',None,(39,0,0))
    for o in keep:o.parent=move_group
    if negative:
        duplicate=removed.pop()
        duplicate.location.x+=39
        keep.append(duplicate)
    for o in removed:
        for c in o.children:bpy.data.objects.remove(c,do_unlink=True)
        bpy.data.objects.remove(o,do_unlink=True)
    ctx.view_layer.update()
    incoming=[o for o in keep if o['fw_code'] in SURFACES]
    try:t,cells,street=ground_metrics(old+incoming,property_name,ground_codes,-3,25)
    except AssertionError:
        if negative:return 'Rejected a duplicated west road tile.'
        raise
    assert not negative,'A duplicated west road tile was accepted'
    assert len(cells)==420 and len(street)==178 and len(incoming)==156
    left=t.pick(range(len(old)))
    right=t.pick(range(len(old),len(old)+len(incoming)))
    gaps=[];steps=[]
    for row in range(-3,12):
        for j in range(25):
            y=(row+(j+.374)/25)*3.
            u=left.ray_cast((35.997,y,.6),(0,0,-1),1.2)[0]
            v=right.ray_cast((36.003,y,.6),(0,0,-1),1.2)[0]
            assert u and v,(pack,west_key,east_key,y)
            dz=round(v.z-u.z,6)
            if row in (-3,-2,10,11):
                assert abs(dz)<.025,(pack,west_key,east_key,y,dz)
                gaps.append(dz)
            else:
                assert .105<dz<.155,(pack,west_key,east_key,y,dz)
                steps.append(dz)
    assert orig==(sha(west_file),sha(east_file))
    print('MANUAL',pack,west_key,east_key,len(street),max(map(abs,gaps)),min(steps),max(steps),flush=True)
    return dict(source=pack,west=west_key,east=east_key,west_file_sha256=orig[0],east_file_sha256=orig[1],old_tiles=len(old),new_tiles=len(incoming),
                removed_ids=list(WEST_EDGE),area_cells=len(cells),connected_road_cells=len(street),
                seam_samples=len(steps)+len(gaps),max_road_step_mm=round(1000*max(map(abs,gaps)),5),
                kerb_step_mm=[round(min(steps)*1000,4),round(max(steps)*1000,4)],inputs_unchanged=True)
if __name__=='__main__':
    west={'Wheelhouse':['Test-Loop','Hire-Row'],'Quayside':['Block-A','Block-B'],'Market-Day':['Hall-Square','Open-Street']}
    west['Bellwater']=['Roll-Call','Through-Shift']
    west["Juniper-Line"]=["Morning-Milk","Evening-Post"]
    result=dict(negative=evaluate('Wheelhouse','Test-Loop','Carol-Square',True),
          tests=[evaluate(k,x,y) for k,prior in reversed(list(west.items())) for x in prior for y in BLOCKS])
    (CHECK/'Manual-GLB-streets.json').write_text(json.dumps(result,indent=2)+'\n')

