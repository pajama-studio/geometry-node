"""Read-only acceptance at the shared street of two separately licensed town packs."""
import os,sys,hashlib,importlib.util
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from survey import *
source=KIT/'Add-on'/'lakeside_life.py'
spec=importlib.util.spec_from_file_location('ll_join_test',source)
tool=importlib.util.module_from_spec(spec)
sys.modules[spec.name]=tool
sys.dont_write_bytecode=True
spec.loader.exec_module(tool)
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def prepare_old(src,field,codes):
    with bpy.data.libraries.load(str(src),link=False) as (others,dst):
        dst.scenes=others.scenes
    ground=[];props=[]
    west=col('Reference lot')
    reference=max(dst.scenes,key=lambda obj:len(obj.objects))
    for ob in list(reference.objects):
        if not ob:continue
        if ob.get(field) or (ob.parent and ob.parent.get(field)):west.objects.link(ob)
        if ob.get(field) in codes:ground.append(ob)
        elif ob.get(field):props.append(ob)
    ctx.view_layer.update()
    dg=ctx.evaluated_depsgraph_get()
    mesh_cache={}
    for obj in ground:
        for layer in obj.children:
            if layer.type!='MESH' or not layer.modifiers:continue
            if layer.data not in mesh_cache:
                mesh_cache[layer.data]=bpy.data.meshes.new_from_object(layer.evaluated_get(dg),depsgraph=dg)
            data=layer.data
            layer.modifiers.clear()
            layer.data=mesh_cache[data]
    ctx.view_layer.update()
    return ground,props
def try_join(src,field,codes):
    checksum=digest(src)
    clean()
    west,props=prepare_old(src,field,codes)
    left=Measured(west)
    assert len(west)==169,len(west)
    cells={}
    traffic=set()
    def add(measured,field,name):
        for i,o in enumerate(measured.roots):
            lo,hi=measured.boxes[i]
            box=[*lo[:2],*hi[:2]]
            a,b,c,d=[round(q/3) for q in box]
            assert max(abs(k*3-q) for k,q in zip((a,b,c,d),box))<.0001
            for x in range(a,c):
                for y in range(b,d):
                    assert (x,y) not in cells,(x,y)
                    cells[x,y]=(name,i)
                    if o.get(field) in ('Road-3x6','Crossroads-6x6',ROAD,CROSS):traffic.add((x,y))
    add(left,field,'previous')
    assert len(cells)==225
    wm=ctx.window_manager
    wm.ll_library=str(path(LIBRARY,'blend'))
    wm.ll_code='LL1-R0'
    wm.ll_west=True
    ctx.scene.cursor.location=(39,0,0)
    assert bpy.ops.mesh.ll_town()=={'FINISHED'}
    east=ctx.active_object
    new=[o for o in east.children if o['ll_code'] in SURF]
    assert len(new)==156
    right=Measured(new)
    add(right,'ll_code','new')
    assert set(cells)=={(i,j) for i in range(-3,25) for j in range(-3,12)}
    assert len(traffic)==178 and connected(traffic)
    assert all((x,y) in traffic for x in (10,11) for y in range(-3,12))
    # Beyond the road, all earlier lot furniture must remain west of the LL structures.
    old_max=max((p.matrix_world@Vector(q)).x for o in props for p in o.children if p.type=='MESH' for q in p.bound_box)
    new_min=min((p.matrix_world@Vector(q)).x for o in east.children if o['ll_code'] not in SURF for p in o.children if p.type=='MESH' for q in p.bound_box)
    assert old_max<new_min
    roads=[];kerbs=[]
    for j in range(-3,12):
        for t in (.032,.121,.204,.334,.45,.504,.646,.739,.816,.898,.98):
            y=(j+t)*3
            a=left.tree(cells[11,j][1]).ray_cast((35.996,y,1),(0,0,-1),2)[0]
            b=right.tree(cells[12,j][1]).ray_cast((36.004,y,1),(0,0,-1),2)[0]
            assert a is not None and b is not None
            step=round(b.z-a.z,6)
            if j in (-3,-2,10,11):
                assert abs(step)<.024
                roads.append(step)
            else:
                assert .105<step<.155
                kerbs.append(step)
    assert digest(src)==checksum
    print('Verified',src.name,'+ new station district',len(cells),'cells,',len(traffic),'road cells',flush=True)
    return dict(old=src.name,sha256=checksum,source_unchanged=True,old_ground=len(west),new_ground=len(new),
        cells=len(cells),traffic_cells=len(traffic),joint_m=36,left_to_right_m=39,shared_street_m=[30,36],
        west_road_modules_omitted=13,dimensions_m=[84,45],samples=len(roads)+len(kerbs),road_step_m=[min(roads),max(roads)],
        kerb_step_m=[min(kerbs),max(kerbs)],separation_between_non_ground_parts_m=round(float(new_min-old_max),5))
if __name__=='__main__':
    refs={}
    if os.environ.get('Q_ORIGINAL'):refs['Quayside']=(Path(os.environ['Q_ORIGINAL'])/'Quayside-Block/Scenes/Block-A.blend','part_code',
        {'Road-3x6','Crossroads-6x6','Pavement-3x3','Kerb-corner-3x3','Yard-3x3'})
    if os.environ.get('M1'):refs['Market Day']=(Path(os.environ['M1'])/'Market-Day/Scenes/Hall-Square.blend','md_code',
        {ROAD,CROSS,WALK,TURN,'Market-stone-3x3'})
    tool.register()
    try:
        output={k:try_join(*v) for k,v in refs.items()}
        if output:dump(output,'Shared-street')
    finally:tool.unregister()
