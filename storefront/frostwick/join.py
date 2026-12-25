"""Read-only joins with previous releases. No other pack is built into Frostwick."""
import sys,os
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from measure import *
from shells import sha
SOURCES={
'Wheelhouse':('F','Test-Loop','wh_code',(ROAD,CROSS,WALK,TURN,SQUARE,'Kerb-ramp-3x3',LAWN)),
'Quayside':('Q','Block-A','part_code',('Road-3x6','Crossroads-6x6','Pavement-3x3','Kerb-corner-3x3','Yard-3x3')),
'Market-Day':('A','Hall-Square','md_code',('Street-3x6','Junction-6x6','Sidewalk-3x3','Kerb-turn-3x3','Market-stone-3x3')),
}
SOURCES['Bellwater']=('BELL','Roll-Call','bw_code',(*SURFACES[:5],CUT,LAWN,PAD))
SOURCES["Juniper-Line"]=("JUN","Morning-Milk","jl_code",(*SURFACES[:5],CUT,LAWN,PAD))
os.environ.setdefault("JUN",str(BASE.parent/"011-Juniper-Line/Juniper-Line"))
for key,sub in [('Q','Quayside-Block/Quayside-Block'),('A','002-Market-Day-v1.1.0/Market-Day'),('F','006-Cycle-Works/Wheelhouse'),('BELL','007-Bellwater/Bellwater')]:
    os.environ.setdefault(key,str(BASE.parent/sub))
def ground_metrics(ground,code,tiles,grid_start,grid_end):
    measured=Measured(ground)
    cells={}
    roads=set()
    for i,(lo,hi) in measured.boxes.items():
        x1,y1,x2,y2=[round(x/3) for x in (*lo[:2],*hi[:2])]
        assert np.allclose([x1*3,y1*3,x2*3,y2*3],[*lo[:2],*hi[:2]],atol=.0001,rtol=0.)
        for x in range(x1,x2):
            for y in range(y1,y2):
                assert (x,y) not in cells
                cells[x,y]=i
                root=ground[i]
                if root.get(code) in tiles[:2] or root.get('fw_code') in (ROAD,CROSS):roads.add((x,y))
    assert set(cells)=={(x,y) for x in range(grid_start,grid_end) for y in range(-3,12)}
    assert all((x,y) in roads for x in (10,11) for y in range(-3,12))
    # Every road cell must reach every corner without crossing the sidewalk.
    adj={min(roads)}
    q=deque(adj)
    while q:
        x,y=q.popleft()
        for v in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
            if v not in adj and v in roads:adj.add(v);q.append(v)
    assert adj==roads
    return measured,cells,roads
def test(pack,name,root,show):
    env,scene,code,tiles=SOURCES[pack]
    origin=Path(os.environ[env])/'Scenes'/(scene+'.blend')
    path=root/'Scenes'/(name+'.blend')
    snapshot=sha(origin),sha(path)
    assert bpy.ops.wm.open_mainfile(filepath=str(origin),load_ui=False,use_scripts=False)=={'FINISHED'}
    ctx.preferences.filepaths.save_version=0
    directory=str(path)+'/Collection/'
    assert bpy.ops.wm.append(directory=directory,filepath=directory+EAST,filename=EAST,link=False,autoselect=False)=={'FINISHED'}
    ctx.view_layer.update()
    joined=[o for o in ctx.scene.objects if o.get('fw_code')]
    plan=PLANS[name]()
    ids=set(range(1,len(plan)+1))-set(WEST_EDGE)
    assert {o['fw_id'] for o in joined}==ids and len(joined)==len(ids)
    for o in joined:
        p=plan[o['fw_id']-1]
        assert o['fw_code']==p.code and not o.library
        delta=o.location-Vector((p.x+39,p.y,p.z))
        assert delta.length<.00002 and ((o.matrix_world.to_3x3()@Vector((1,0,0))).normalized()-Vector((cos(radians(p.yaw)),sin(radians(p.yaw)),0))).length<.00002
        assert all(not c.library and not c.data.library for c in o.children)
    assert not any(o.type=='CAMERA' for o in bpy.data.collections[EAST].objects)
    west=[o for o in ctx.scene.objects if o.get(code) in tiles]
    east=[o for o in joined if o.get('fw_code') in SURFACES]
    assert len(west)==169 and len(east)==156,(len(west),len(east))
    physical=Measured(joined)
    highest=20.
    for k,groups in physical.parts.items():
        for v,t in groups:
            low=v[v[:,0]<35.9999]
            if len(low):
                assert joined[k]['fw_code']=='Shade-tree'
                highest=min(highest,float(np.min(low[:,2])))
    assert highest>2.45,highest
    temp=WORK/'test'/('Proof-'+pack+'-'+name+'.blend')
    count=len(ctx.scene.objects)
    temp.parent.mkdir(exist_ok=True)
    assert bpy.ops.wm.save_as_mainfile(filepath=str(temp),compress=True)=={'FINISHED'}
    assert bpy.ops.wm.open_mainfile(filepath=str(temp),load_ui=False,use_scripts=False)=={'FINISHED'}
    assert not bpy.data.libraries and len(ctx.scene.objects)==count
    assert len([o for o in ctx.scene.objects if o.get(code)])>169
    assert len([o for o in ctx.scene.objects if o.get('fw_code')])==len(ids)
    west=[o for o in ctx.scene.objects if o.get(code) in tiles]
    east=[o for o in ctx.scene.objects if o.get('fw_code') in SURFACES]
    assert len(west)==169 and len(east)==156
    # Evaluate the optional edge modifiers of the first release in this temporary copy.
    dg=ctx.evaluated_depsgraph_get()
    baked={}
    for o in west:
        for c in o.children:
            if c.type!='MESH' or not c.modifiers:continue
            if c.data not in baked:baked[c.data]=bpy.data.meshes.new_from_object(c.evaluated_get(dg),depsgraph=dg)
            source=c.data
            c.modifiers.clear();c.data=baked[source]
    ctx.view_layer.update()
    measured,cells,roads=ground_metrics(west+east,code,tiles,-3,25)
    assert len(roads)==178 and len(cells)==420
    t1=measured.pick(range(len(west)))
    t2=measured.pick(range(len(west),len(west)+len(east)))
    crossing=[];curb=[]
    for j in range(-3,12):
        for frac in (.032,.121,.204,.334,.45,.504,.646,.739,.816,.898,.98):
            y=(j+frac)*3
            a=t1.ray_cast((35.996,y,1),(0,0,-1),2)[0]
            d=t2.ray_cast((36.004,y,1),(0,0,-1),2)[0]
            assert a and d,(name,y,a,d)
            jump=round(d.z-a.z,6)
            if j in (-3,-2,10,11):
                assert abs(jump)<.025,(name,j,jump);crossing.append(jump)
            else:
                assert .105<jump<.155,(name,j,jump);curb.append(jump)
    picture={}
    if show:
        # Keep the far corners of BOTH blocks visible, with one lens across all four joins.
        cam=camera((33,13.5,.55),(9.8,-38,56),105.6,1760,963)
        ctx.view_layer.update()
        inv=cam.matrix_world.inverted()
        cloud=[inv@(c.matrix_world@Vector(corner)) for ob in ctx.scene.objects if ob.get(code) or ob.get('fw_code')
              for c in ob.children if c.type=='MESH' for corner in c.bound_box]
        span=cam.data.ortho_scale
        margin=1.-2.*max(max(abs(v.x),abs(v.y)*1760/963) for v in cloud)/span
        assert margin>.03,margin
        pic='Join-'+pack+'-'+name
        render(pic,12,WORK/'checks')
        picture=dict(projection_margin=margin,ortho_scale=span,sha256=sha(WORK/'checks'/(pic+'.png')),
                     script_sha256=sha(Path(__file__)))
    assert snapshot==(sha(origin),sha(path))
    print('JOIN',pack,name,len(cells),len(roads),max(map(abs,crossing)),min(curb),max(curb),'clear',highest,flush=True)
    return dict(west=pack+' / '+scene,east=name,proof=picture,west_sha256=snapshot[0],east_sha256=snapshot[1],unchanged=True,shared_collection=EAST,
        offset_x_m=39,omitted_ids=list(WEST_EDGE),west_tiles=len(west),east_tiles=len(east),imported_roots=len(ids),verified_reopen=True,
        cells=len(cells),connected_road_cells=len(roads),shared_road_cells=30,shared_street_x_m=[30,36],combined_extent_m=[84,45],
        seam_x_m=36,sampled_pairs=len(crossing)+len(curb),missing=0,crossing_step_m=[min(crossing),max(crossing)],
        kerb_step_m=[min(curb),max(curb)],lowest_branch_over_shared_road_m=round(highest,4) if highest<20 else None)
if __name__=='__main__':
    target=Path(os.environ.get('BW_TEST_KIT',str(KIT)))
    args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
    results=[test(pack,n,target,'render' in args and 'updated' not in pack) for pack in SOURCES if not set(SOURCES).intersection(args) or pack in args for n in BLOCKS]
    (CHECK/'Shared-streets.json').write_text(json.dumps(results,indent=2))

