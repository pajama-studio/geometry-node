"""Read animated character GLBs back into a clean scene. Compare skin transforms
at all sampled times and surface positions at seven key points per performance."""
import sys,os,time,hashlib,math,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bank import *
from exchange import import_model,snapshot,skin_delta,measure

def relative_pose(r):
    rw=r.matrix_world
    inv=rw.inverted()
    return {b.name:rw@b.matrix@b.bone.matrix_local.inverted()@inv for b in r.pose.bones if b.bone.use_deform}
def sample_group(n,pick,walking=False):
    roots=read_clip(n)
    roots=[r for r in roots if not pick or str(r['tw_number']) in pick]
    for r in roots:
        r.location=(0,0,0);r.rotation_euler=(0,0,0)
    ctx.view_layer.update()
    if walking:load_walks(roots)
    ready={}
    for r in roots:
        n=r['tw_number'];card=cards[n]
        frames=sorted({1,17,peak(card)-4,peak(card),peak(card)+6,80,97})
        if len(frames)<7:frames.append(67)
        if walking:frames=[1,6,11,17,21,28,33]
        pts={b.name:[r.matrix_world@q for q in [b.head_local,b.tail_local]] for b in r.data.bones if b.use_deform}
        ready[r.name]=dict(id=n,frames=frames,targets=pts,surfaces={},joints={},name='Walk' if walking else card.title)
    for f in range(1,34 if walking else 98):
        ctx.scene.frame_set(f)
        for r in roots:
            case=ready[r.name]
            if f in case['frames']:case['surfaces'][f]=snapshot(r)
            case['joints'][f]=relative_pose(r)
    return ready
def verify_animated(cases,directory,walking=False):
    scores={}
    for code,case in cases.items():
        item=directory/(code+'.glb')
        r=import_model(item)
        assert len(r.data.bones)==57 and len(r.children)==10 and len(bpy.data.actions)==2
        assert all(o.type=='MESH' and any(m.type=='ARMATURE'and m.object==r for m in o.modifiers)for o in r.children)
        a=next(o for o in bpy.data.actions if o.name.endswith(case['name']))
        r.animation_data.action=None
        for t in r.animation_data.nla_tracks:t.mute=True
        for pb in r.pose.bones:pb.matrix_basis=Matrix.Identity(4)
        r.animation_data.action=a
        r.animation_data.action_slot=a.slots[0]
        ctx.view_layer.update()
        fps=ctx.scene.render.fps/ctx.scene.render.fps_base
        assert abs((a.frame_range[1]-a.frame_range[0])/fps-(32/24 if walking else 4))<.0001
        assert not list(bpy.utils.blend_paths(absolute=True,packed=False,local=True))
        stats={}
        worst=0;when=0;which=''
        for f in range(1,34 if walking else 98):
            ctx.scene.frame_set(f-1)
            result=relative_pose(r)
            identical=case['joints'][f]
            assert result.keys()==identical.keys()
            for b,m in result.items():
                mat=identical[b]
                for pt in case['targets'][b]:
                    diff=(m@pt-mat@pt).length
                    if diff>worst:worst=diff;when=f;which=b
            if f in case['surfaces']:
                now=snapshot(r)
                gap=measure(case['surfaces'][f],now)
                stats[f]=dict(worst_layer=max(gap,key=gap.get),max_mm=max(gap.values())*1000)
        maxmesh=max(v['max_mm']for v in stats.values())
        print('BAKE-TEST',code,round(worst*1000,5),'mm',when,which,round(maxmesh,6),'surface',flush=True)
        scores[code]=dict(sha256=sha(item),fps=fps,animation=a.name,seconds=32/24 if walking else 4,frames=33 if walking else 97,bones=len(r.data.bones),layers=len(r.children),
           joint_mm=worst*1000,joint_frame=when,joint=which,surface_mm=maxmesh,measurements=stats)
    return scores
def run(n):
    select=os.getenv('PICK','').split()
    case=sample_group(n,select)
    location=WORK/'try' if os.getenv('TRIAL') else KIT/'Characters'
    data=verify_animated(case,location)
    steps=verify_animated(sample_group(n,select,True),location,True)
    folder=WORK/'try' if os.getenv('TRIAL') else CHECK/'Animated-import'
    folder.mkdir(exist_ok=True,parents=True)
    src=KIT/'Motions'/(team(n)+'.blend')
    (folder/('read-'+team(n)+'.json')).write_text(json.dumps(dict(source=src.name,sha256=sha(src),walks_sha256=sha(WALKS),results=data,walking=steps),indent=1))
    if not os.getenv('TRIAL'):
        for name,row in [*data.items(),*steps.items()]:assert row['joint_mm']<.15 and row['surface_mm']<.15,(name,row)
if __name__=='__main__':
    for n in list(map(int,sys.argv[sys.argv.index('--')+1:]))or range(1,11):run(n)

