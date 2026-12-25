"""Add sub-frame tests between every pair of keys sampled for the original public release."""
import os,sys,json,hashlib,time
from pathlib import Path
import numpy as np
import bpy
from mathutils import Vector
sys.path.insert(0,str(Path(os.environ['D'])/'town-at-work'))
from motion_test import Actor,team,KIT,ctx,sha
from walk import travel,load_walks,WALKS,assign
qa=Path(os.environ['SQA'])
base=json.loads((qa/'Baseline.json').read_text())
assert KIT==Path(os.environ['TW'])/'Readback/Town-at-Work'
assert sha(WALKS)==base['Town-at-Work/Walk-Cycles.blend']
original=qa/'Subframes'
original.mkdir(exist_ok=True)
updated=os.getenv('FIT_FEET')=='1'
directory=qa/'Rechecked'if updated else original
directory.mkdir(exist_ok=True)
reworked=Path(os.environ['SW'])/'feet/Walk-Cycles.blend'
if updated:
    assert sha(reworked)==json.loads((qa/'Foot-controls.json').read_text())['output']
def audit(group,walking):
    start=time.monotonic()
    path=KIT/'Motions'/(team(group)+'.blend')
    assert sha(path)==base['Town-at-Work/Motions/'+path.name]
    bpy.ops.wm.open_mainfile(filepath=str(path),use_scripts=False,load_ui=False)
    cast=sorted([o for o in ctx.scene.objects if o.type=='ARMATURE'],key=lambda a:a.name)
    assert len(cast)==10
    for r in cast:
        r.location=(0,0,0);r.rotation_euler=(0,0,0)
    if walking and updated:
        with bpy.data.libraries.load(str(reworked),link=False)as (src,dest):
            dest.actions=[next(n for n in src.actions if n.startswith('%03d | '%r['tw_number']))for r in cast]
        for r,a in zip(cast,dest.actions):assign(r,a)
    elif walking:load_walks(cast)
    ctx.scene.frame_set(1);ctx.view_layer.update()
    items=[]
    for r in cast:
        actor=Actor(r);actor.stage=walking;actor.is_walk=walking
        actor.plants={};actor.frame(1,False)
        items.append(actor)
    for i in range(32 if walking else 96):
        f=i+1.5
        ctx.scene.frame_set(i+1,subframe=.5)
        for a in items:
            a.frame(f,True)
            if walking:
                shift=Vector((0,-travel(a.p),0))
                for side,indices in a.bottom.items():
                    t=f-1+(16 if side==-1 else 0)
                    phase=t%32
                    if not 3<=phase<=13:continue
                    key=(side,int(t//32))
                    sole=a.v['Shoes'][indices]+np.array(shift)*((f-1)/32)
                    if key not in a.plants:a.plants[key]=sole
                    error=np.linalg.norm(a.plants[key]-sole,axis=1)
                    a.measure('travel_corrected_slip_mm',np.max(error)*1000,.16)
                    a.measure('flat_sole_mm',np.max(np.abs(sole[:,2]))*1000,.16)
        if i%16==15:print('SUBFRAME',group,walking,f,round(time.monotonic()-start,1),flush=True)
    output=[a.result()for a in items]
    trouble={a['id']:a['flags'] for a in output if a['flags']}
    part=dict(group=group,walking=walking,source=sha(path),walk_file=sha(reworked if updated else WALKS)if walking else None,actors=output,
             between_frames=sum(a['frames'] for a in output),flags=trouble)
    (directory/('%02d-%s.json'%(group,'walk'if walking else 'work'))).write_text(json.dumps(part,indent=1))
    print('SUBFRAME FILE',group,walking,part['between_frames'],'issues',str(trouble)[:340],flush=True)
def combine():
    rows=sorted([*original.glob('*-work.json'),*directory.glob('*-walk.json')])
    assert len(rows)==20
    files=[json.loads(p.read_text())for p in rows]
    assert len({(t['group'],t['walking'])for t in files})==20
    examples=[a for t in files for a in t['actors']]
    assert len(examples)==200 and len({a['id']for a in examples})==100
    issues=[(a['id'],a['action'],a['flags'])for a in examples if a['flags']]
    total=sum(t['between_frames']for t in files)
    peaks={}
    for a in examples:
        for k,v in a['mm'].items():
            if k not in peaks or peaks[k]['value_mm']<v:peaks[k]=dict(value_mm=v,actor=a['id'],action=a['action'])
    proof=dict(sampling='Halfway between successive 24 Hz native poses, including the closing interval. Flags refer to the preceding integer frame.',
        samples=total,walking=sum(t['between_frames']for t in files if t['walking']),actors=100,clips=len(examples),issues=issues,largest=peaks,
        min_contact_zones=min(n for a in examples for n in a['minimum_support_zones'].values()),hands_per_clip=sum(len(a['minimum_support_zones'])for a in examples),
        blender=bpy.app.version_string,hashes={p.name:sha(p)for p in rows})
    assert total==12800 and proof['walking']==3200
    proof['updated_walks']=updated
    proof['file_groups']={'work':original.name,'walk':directory.name}
    for t in files:
        if t['walking']:assert t['walk_file']==sha(reworked if updated else WALKS)
    (qa/('Subframes.json' if updated else 'Subframes-original.json')).write_text(json.dumps(proof,indent=1))
    print('SUBFRAMES',total,'issues',len(issues),'minzones',proof['min_contact_zones'],flush=True)
    assert proof['min_contact_zones']>=2
    if updated:assert not issues
    else:assert issues and all(set(item[2])<={'ground_delta_mm','flat_sole_mm','travel_corrected_slip_mm'} and 'Walk -'in item[1] for item in issues)
for token in sys.argv[sys.argv.index('--')+1:]:
    if token=='report':combine()
    else:
        for n in range(1,11)if token=='all'else [int(token)]:
            for w in ([True] if updated else [True,False]):audit(n,w)

