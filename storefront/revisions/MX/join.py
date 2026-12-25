"""Read-only cross-pack check. Requires the separately owned Quayside release."""
from pathlib import Path
import os,sys,hashlib
sys.path.insert(0,str(Path(__file__).resolve().parent))
from checks import *

old=Path(os.environ['Q_ORIGINAL'])/'Scenes'/'Block-A.blend'
sources={k:k for k in ['Road-3x6','Crossroads-6x6','Pavement-3x3','Kerb-corner-3x3','Yard-3x3']}
digest=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
first=digest(old)
def join(name,show=False):
    newfile=KIT/'Scenes'/(name+'.blend')
    checksum=digest(newfile)
    bpy.ops.wm.open_mainfile(filepath=str(newfile),load_ui=False,use_scripts=False)
    roots=sorted([o for o in ctx.scene.objects if o.get('md_code')],key=lambda o:o['md_id'])
    east=[]
    omit=[]
    for o in roots:
        if o.get('md_code') in (CROSS,ROAD):
            right=max((c.matrix_world@Vector(v)).x for c in o.children for v in c.bound_box)
            if right<-2.98:
                omit.append(dict(id=o['md_id'],code=o['md_code'],origin=[round(x,5) for x in o.location]))
                for c in list(o.children):bpy.data.objects.remove(c,do_unlink=True)
                bpy.data.objects.remove(o,do_unlink=True)
                continue
            east.append(o)
        elif o['md_code'] in SURFACES:east.append(o)
        o.location.x+=39.
    assert len(omit)==13
    with bpy.data.libraries.load(str(old),link=False) as (src,dst):
        dst.objects=src.objects
    west=[]
    col1=col('Quayside | Read only in source')
    for o in dst.objects:
        if o is None:continue
        if o.get('part_code') or (o.parent and o.parent.get('part_code')):
            col1.objects.link(o)
        if o.get('part_code') in sources:
            west.append(o)
    ctx.view_layer.update()
    assert len(west)==169 and len(east)==(155 if name=='Canal-Market' else 156),(len(west),len(east))
    # Read evaluated 001 surface meshes, including any edge easing on its parts.
    dg=ctx.evaluated_depsgraph_get()
    temp={}
    for o in west:
        for c in o.children:
            if c.type!='MESH' or not c.modifiers:continue
            if c.data not in temp:
                temp[c.data]=bpy.data.meshes.new_from_object(c.evaluated_get(dg),depsgraph=dg)
            source=c.data
            c.modifiers.clear()
            c.data=temp[source]
    ctx.view_layer.update()
    ground=west+east
    measured=Measured(ground)
    cells={}
    roads=set()
    for i,(lo,hi) in measured.boxes.items():
        x1,y1,x2,y2=[round(x/3) for x in (*lo[:2],*hi[:2])]
        assert np.allclose([x1*3,y1*3,x2*3,y2*3],[*lo[:2],*hi[:2]],atol=.0001)
        for x in range(x1,x2):
            for y in range(y1,y2):
                assert (x,y) not in cells
                cells[x,y]=i
                root=ground[i]
                if root.get('part_code') in ('Road-3x6','Crossroads-6x6') or root.get('md_code') in (ROAD,CROSS):
                    roads.add((x,y))
    assert set(cells)=={(x,y) for x in range(-3,25) for y in range(-3,12)}
    assert len(roads)==178 and all((x,y) in roads for x in (10,11) for y in range(-3,12))
    t1=measured.pick(range(len(west)))
    t2=measured.pick(range(len(west),len(ground)))
    crossing=[]
    curb=[]
    for j in range(-3,12):
        for frac in (.032,.121,.204,.334,.45,.504,.646,.739,.816,.898,.98):
            y=(j+frac)*3
            a=t1.ray_cast((35.996,y,1),(0,0,-1),2)[0]
            d=t2.ray_cast((36.004,y,1),(0,0,-1),2)[0]
            assert a and d,(name,y,a,d)
            jump=round(d.z-a.z,6)
            if j in (-3,-2,10,11):
                assert abs(jump)<.025,(name,j,jump)
                crossing.append(jump)
            else:
                assert .105<jump<.155,(name,j,jump)
                curb.append(jump)
    report=dict(east_scene=name,west_scene='Quayside / Block-A',sha256_west=first,
                translation_m=[39,0,0],removed_from_east=omit,cells=len(cells),road_cells=len(roads),
                road_modules_left='Keep the Quayside street in place',shared_street_m=[30,36],
                seam_x_m=36,combined_size_m=[84,45],
                sample_pairs=len(crossing)+len(curb),missing_samples=0,
                road_to_road_difference_m=[min(crossing),max(crossing)],
                road_to_kerb_step_m=[min(curb),max(curb)],shared_cells=30,
                comparison='Two complete scenes were opened in memory. No 001 model files are redistributed.')
    print(name,'Joined',len(cells),'cells. Curb range',min(curb),max(curb),'crossing',min(crossing),max(crossing),flush=True)
    if show:
        camera((33,13.5,.221),(17,-72,60),100,2010,1120)
        render('Shared-street',15,CHECK)
        camera((33,1.102,.602),(6,-20,19),23,1344,982)
        render('Street-joint',14,CHECK)
    assert checksum==digest(newfile) and first==digest(old)
    return report

stats=[join(k,k=='Hall-Square') for k in BLOCKS]
(CHECK/'Shared-street.json').write_text(json.dumps(stats,indent=2))
