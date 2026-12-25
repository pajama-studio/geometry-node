# SPDX-License-Identifier: GPL-3.0-or-later
"""Evaluate the actual blend, including held tools and each interpolated frame."""
from pathlib import Path
import sys,os,json
sys.path.insert(0,str(Path(__file__).resolve().parent))
from play import *
from motion_test import Actor, box, bounds, joined, BVHTree, sha
import numpy as np
from itertools import combinations
def actors(s):
    actors=[]
    for rig in sorted((o for o in s.objects if o.get('tw_number')and o.type=='ARMATURE'),key=lambda o:o['tw_number']):
        item=Actor(rig);item.card=storycard(item.n);item.stage=True
        actors.append(item)
    return actors
def read_mesh(o):
    ev=o.evaluated_get(ctx.evaluated_depsgraph_get())
    me=ev.data;v=np.empty(len(me.vertices)*3,dtype=np.float32);me.vertices.foreach_get('co',v)
    W=np.array(ev.matrix_world)
    return v.reshape((-1,3))@W[:3,:3].T+W[:3,3]
def run():
    source=Path(os.environ.get('SOURCE',BLEND))
    bpy.ops.wm.open_mainfile(filepath=str(source),load_ui=False,use_scripts=False)
    s=ctx.scene
    assert s.frame_start==1 and s.frame_end==DUR and s.render.fps==24 and s.render.fps_base==1
    assert not bpy.data.libraries and not list(bpy.utils.blend_paths(absolute=True,packed=False,local=True))
    s.frame_set(1)
    stats=actors(s)
    assert [a.n for a in stats]==[59,66]
    first=set()
    gap=int(os.getenv('GAP','1'))
    allframes=sorted({1,DUR+1,40,45,60,122,125,144,169,*range(1,DUR+1,gap)})
    camera=s.camera;matrix=np.array(camera.matrix_world.inverted());axis=matrix[:2,:3].T/np.array([camera.data.ortho_scale,camera.data.ortho_scale*9/16])
    shift=matrix[:2,3]/np.array([camera.data.ortho_scale,camera.data.ortho_scale*9/16])
    for f in allframes:
        s.frame_set(f)
        for a in stats:
            a.frame(f)
            if f==DUR+1:
                a.measure('loop_delta_mm',max(np.max(np.linalg.norm(a.v[k]-a.initial[k],axis=1))for k in a.v)*1000,.009)
            offset=max(float(abs(v@axis+shift).max())for v in a.v.values())
            a.measure('framing_halfwidths',offset,.474)
            for label in a.trouble:
                if (a.n,label)not in first:
                    first.add((a.n,label));print('ISSUE',f,a.n,label,flush=True)
        for a,b in combinations(stats,2):
            if joined(a.bbox,b.bbox):
                if any(joined(va,vb) and a.tree(k).overlap(b.tree(l)) for k,va in a.bx.items()for l,vb in b.bx.items()):a.fail('actor collision')
        if f%24==0:print('Motion',f,flush=True)
    results={a.r.name:a.result()for a in stats}
    print('REPORT',len(allframes),[a.result()['flags']for a in stats],flush=True)
    for item in results.values():print('MEASURED',item['job'],item['mm'],flush=True)
    out=OUTPUT/'Verification' if len(allframes)==DUR+1 else WORKING/'log'
    doc=dict(sha256=sha(source),software=bpy.app.version_string,duration_frames=DUR,tested=allframes,actors=results)
    (out/'Performances.json').write_text(json.dumps(doc,indent=2))
    assert not any(a.trouble for a in stats)
if __name__=='__main__':run()
