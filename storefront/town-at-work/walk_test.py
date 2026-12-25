"""Verify in-place gait by applying the matching linear travel, then measuring the feet."""
from pathlib import Path
import sys,os
sys.path.insert(0,str(Path(__file__).resolve().parent))
from walk import *
from motion_test import Actor,sha,joined
from itertools import combinations
def load(n):
    if n:
        roots=open_roles(n)
        for r in roots:r.location=(0,0,0);r.rotation_euler=(0,0,0)
        load_walks(roots)
    else:
        bpy.ops.wm.open_mainfile(filepath=str(WALKS))
        roots=sorted([r for r in ctx.scene.objects if r.type=='ARMATURE'],key=lambda o:o.name)
        assert len(bpy.data.actions)==100 and len(roots)==4
        assert all(a.use_fake_user and a.asset_data and a['tw_stride_m']>0 for a in bpy.data.actions)
        assert not list(bpy.utils.blend_paths(absolute=True,packed=False,local=True)) and not bpy.data.libraries
    ctx.scene.frame_set(1)
    return roots
def inspect_walk(n,full):
    roots=load(n)
    crew=[]
    pick=os.getenv('PICK','').split()
    for r in roots:
        if pick and str(r['tw_number']) not in pick:continue
        actor=Actor(r)
        actor.stage=True;actor.is_walk=True
        actor.plants={}
        crew.append(actor)
    start=time.monotonic()
    seed=set()
    samples=list(range(1,LENGTH+2))
    sequence={int(i) for i in os.getenv('FRAMES','').split()}
    for f in samples:
        ctx.scene.frame_set(f)
        mesh=full or f in sequence
        for a in crew:
            a.frame(f,mesh)
            stride_length=travel(a.p)
            # Flat contact lasts from phase 3/32 through 13/32 on each leg.
            # Evaluate that part after adding root travel and verify the heel,
            # the ball of the foot and each individual contact vertex.
            heading=a.r.rotation_euler.to_matrix()@Vector((0,-stride_length,0))
            for s,idx in a.bottom.items():
                phase=(f-1+(16 if s==-1 else 0))%32
                pts=a.v['Shoes'][idx]+np.array(heading)*((f-1)/32)
                key=(s,(f-1+(16 if s==-1 else 0))//32)
                if 3<=phase<=13:
                    if key not in a.plants:a.plants[key]=pts
                    err=np.linalg.norm(a.plants[key]-pts,axis=1)
                    a.measure('support_slip_mm',np.max(err)*1000,.16)
                    a.measure('flat_sole_mm',np.max(np.abs(pts[:,2]))*1000,.16)
            if f==33:
                drift=max(np.max(np.linalg.norm(a.v[k]-a.initial[k],axis=1))for k in a.v)
                a.measure('loop_error_mm',drift*1000,.01)
            for issue in a.trouble:
                if (a.n,issue) not in seed:
                    seed.add((a.n,issue))
                    print('FAIL',a.n,f,issue,a.ratings.get(issue,''),flush=True)
        if not n and mesh:
            for a,b in combinations(crew,2):
                if joined(a.bbox,b.bbox):
                    if any(joined(ta,tb) and a.tree(ka).overlap(b.tree(kb))for ka,ta in a.bx.items()for kb,tb in b.bx.items()):
                        a.fail('overlap '+b.p.code)
    results={a.r.name:a.result() for a in crew}
    out=CHECK/'Footsteps' if full else WORK/'logs'/os.getenv('RUN','walk-check')
    out.mkdir(parents=True,exist_ok=True)
    path=WALKS if not n else KIT/'Teams'/(team(n)+'.blend')
    data=dict(source=path.name,sha256=sha(path),walk_file_sha256=sha(WALKS),frames=len(samples),results=results)
    (out/(path.stem+'.json')).write_text(json.dumps(data,indent=1))
    print('Walked',n,len(crew),len(seed),'flags',round(time.monotonic()-start,2),'s',flush=True)
if __name__=='__main__':
    for n in (list(map(int,sys.argv[sys.argv.index('--')+1:]))or range(11)):inspect_walk(n,os.getenv('FULL')=='1')

