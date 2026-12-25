"""Use the same public placement code to cast, save and reopen a full set of new recipes."""
import os,sys,math,time,json,hashlib
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from motion_test import *
from town_at_work import cast,load_performance
from match_test import diff
from dress_rehearsal import failures
from directory import entries
def choices(n):
    p=entries[n-1]
    peers=[x.id+1 for x in entries if x.fit==p.fit]
    select=(peers.index(n)+9)%len(peers)
    return (n,(n+31)%100+1,(n+46)%100+1,(n+26)%100+1,(n+53)%100+1,peers[select])
def test(numbers):
    out={}
    try:
        clean()
        cast(ctx,KIT,1,tool=11)
        raise AssertionError('Rejected incompatible loads')
    except ValueError:pass
    adjustments={}
    for t in numbers:
        clean()
        roots=[]
        for n in range(10*t-9,t*10+1):
            recs=choices(n)
            opts=list(recs)
            p=entries[n-1]
            ctx.scene.cursor.location=((n%10)*1.71,0,0)
            r=cast(ctx,KIT,*opts)
            assert tuple(map(int,r['tw_recipe'].split('/')))==tuple(opts)
            assert r.name==p.code
            roots.append(r)
        work=WORK/'remix'
        work.mkdir(exist_ok=True)
        path=work/(team(t)+'.blend')
        assert not any(o.library for o in ctx.scene.objects)
        bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=True)
        bpy.ops.wm.open_mainfile(filepath=str(path))
        assert not bpy.data.libraries
        actors=sorted([r for r in ctx.scene.objects if r.type=='ARMATURE'],key=lambda x:x.name)
        assert len(actors)==10
        for r in actors:
            n=r['tw_number'];p=entries[n-1];seq=choices(n)
            checks=checkroot(r,False)
            before=snapshot(r)
            bucket=inspect(r,True)
            rootdata=monitor(r,p,True)
            results=failures(rootdata)
            checks['recipe']=seq
            checks['grip']=bucket['grip']
            checks['rest']=results
            cover=entries[seq[1]-1]
            dyes1=entries[seq[4]-1]
            for o in r.children:
                labels=[m['tw_key']for m in o.data.materials]
                if o['tw_layer'] in ('Neck','Face','Left hand','Right hand'):assert 'Tone'+str(cover.tone)in labels,(p,labels)
                if o['tw_layer']=='Trousers':assert dyes[dyes1.palette][3]in labels,(p,labels)
                if o['tw_layer']=='Shoes':assert dyes[dyes1.palette][4]in labels,(p,labels,dyes[dyes1.palette])
            # Use active IK controls to measure feet and wrists. FK edits
            # leave the unengaged IK goals at their starting positions.
            ready(r,p)
            variation=replace(cards[n],hips=(28,5,54),torso=(3,1,-5),eyes=(3,0,6),cargo=(0,-7,23,0,0,0),gesture=(4,4,1,5,2),step=(0,0,0,0))
            act(r,variation)
            checks['moved_mm']=diff(before,snapshot(r))['max_mm']
            checks['trial']=failures(monitor(r,p,True))
            if results or checks['trial']:print('ISSUE',n,seq,str(results)[:116],str(checks['trial'])[:122],flush=True)
            pose_reset(ctx,r)
            checks['return_mm']=diff(before,snapshot(r))['max_mm']
            assert checks['moved_mm']>5 and checks['return_mm']<.01
            out[p.code]=checks
        print('RECAST',t,len(out),flush=True)
        (CHECK/'Mixed-cast.json').write_text(json.dumps(dict(plugin_sha256=sha(KIT/'Add-on/town_at_work.py'),results=out),indent=1))
    return out
if __name__=='__main__':test(list(map(int,sys.argv[sys.argv.index('--')+1:]))or range(1,11))

