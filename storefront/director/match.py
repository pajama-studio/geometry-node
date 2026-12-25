"""Seat the real control rigs, then compare with files downloaded from the extracted album."""
from pathlib import Path
import sys,os,json,hashlib,time
import bpy
from mathutils import Vector
import numpy as np
root=Path(os.environ['ARENA'])
suite=Path(os.environ['D'])
sw=Path(os.environ['SW'])
qa=Path(os.environ['SQA'])
envelope=Path(os.environ['QA'])
kit=Path(os.environ.get('DIRECTOR_LIBRARY',Path(os.environ['TW'])/'Readback/Town-at-Work'))
source=Path(os.environ.get('PLAYER',root/'Director'))/'town_duets.py'
sys.path[:0]=[str(source.parent),str(suite/'duets'),str(suite/'town-at-work')]
sys.dont_write_bytecode=True
import town_duets as app
from exchange import clean,snapshot
from rig_check import checkroot
from check import examine
browser=Path(os.environ['DW'])/'Album-downloads'
def digest(f):return hashlib.sha256(f.read_bytes()).hexdigest()
assert digest(source)==json.loads((qa/'Inputs.json').read_text())['addon_sha256']
proof=json.loads((envelope/'Album-interface.json').read_text())
assert proof['passed']and len(proof['models'])==66
original=json.loads((envelope/'Exports.json').read_text())['cases']
extra=json.loads((qa/'Stories/Exports.json').read_text())['cases']
assert len(extra)==50 and extra[:16]==original[:16]
records=original+extra[16:]
def path_for(i):
    return browser if i<66 else sw/'stories/tests'
def assess(i,row):
    clean()
    ctx=bpy.context
    s=ctx.scene
    first=[1,24,0,125,243,505,1200][i%7]
    if i==65:first=10000
    values=tuple(row[k]for k in ('left','right','delay','angle','extra'))
    text=app.cue(*values)
    assert app.parse(text)==values and app.spacing(values)==row['stage']['mm']
    if i<16 or i>=66:assert app.PRESETS[i if i<16 else i-50][1]==text
    before=[s.frame_current,s.frame_start,s.frame_end,s.render.fps,s.render.fps_base]
    root,arms,group=app.build(ctx,kit,values,first,False,False)
    assert before==[s.frame_current,s.frame_start,s.frame_end,s.render.fps,s.render.fps_base]
    assert len(s.objects)==23 and len(bpy.data.actions)==2 and not s.timeline_markers
    assert len(group.children)==2 and ctx.active_object==root and root['Cue code']==text
    assert len(root.children)==2 and len(set(o.animation_data.action for o in arms))==2
    assert all(r.parent==root and len(r.pose.bones)==68 and len(r.children)==10 for r in arms)
    assert all(not data.library_weak_reference for data in app.idblocks())
    # Blender keeps transient append history until reload. No placed data may be linked.
    assert all(block.library is None for block in app.idblocks())
    weights=[checkroot(a,False)for a in arms]
    tframe=[[],[]];seam=0;ground=0
    for f in range(97):
        s.frame_set(f+first)
        for side,r in enumerate(arms):
            raw=snapshot(r)
            assert len(raw)==10
            if f==96:
                for k,v in raw.items():
                    seam=max(seam,float(np.linalg.norm(v-tframe[side][0][k],axis=1).max())*1000)
            ground=max(ground,abs(float(raw['Shoes'][:,2].min())*1000))
            tframe[side].append(raw)
    assert seam<.1 and ground<.18,(seam,ground)
    assert digest(path_for(i)/row['name'])==row['sha256']
    if i<66:assert row['sha256']==proof['models'][i]['sha256']
    result=examine(row,tframe,path_for(i))
    return dict(code=text,first=first,sha256=digest(source),frame_loop_mm=seam,ground_mm=ground,rigs=weights,webgl=result)
def run():
    checks=[];start=time.monotonic()
    out=qa/'Tests';out.mkdir(exist_ok=True)
    who=set()
    for i,row in enumerate(records):
        f=out/('%02d.json'%(i+1))
        who.update((row['left'],row['right']))
        if f.is_file()and not os.environ.get('RECHECK'):
            result=json.loads(f.read_text());assert result['sha256']==digest(source) and result['webgl']['sha256']==digest(path_for(i)/row['name'])
        else:
            result=assess(i,row)
            f.write_text(json.dumps(result,indent=1))
        checks.append(result)
        print('PASS',i+1,result['first'],result['code'],round(result['webgl']['worst_mm'],6),round(time.monotonic()-start,1),flush=True)
    assert len(who)==100 and len(checks)==100
    output=dict(sha256=digest(source),browser_archive=proof['archive'],original_downloads=66,additional_assemblies=34,blender=bpy.app.version_string,people=len(who),examples=len(checks),
        duets_frames=sum(q['webgl']['frames']for q in checks),samples=sum(q['webgl']['samples']for q in checks),
        worst_mm=max(q['webgl']['worst_mm']for q in checks),hands_mm=max(q['webgl']['hands_mm']for q in checks),
        ground_mm=max(q['ground_mm']for q in checks),loop_mm=max(q['frame_loop_mm']for q in checks),
        timings=sorted(set(q['first']for q in checks)),min_separation_mm=min(q['webgl']['minimum_projected_gap_mm']for q in checks))
    (qa/'Director-match.json').write_text(json.dumps(output,indent=1))
    print('VERIFIED',output,flush=True)
if __name__=='__main__':run()

