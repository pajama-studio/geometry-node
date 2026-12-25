"""Sample face landmarks from the actual duet cameras, accounting for thin handles with long edges."""
from pathlib import Path
import sys,os,json,hashlib,bpy
import numpy as np
from mathutils.bvhtree import BVHTree
from mathutils import Vector
sys.path.insert(0,str(Path(os.environ['D'])/'duets'))
from sight import faceinfo,axes,snapshot
root=Path(os.environ['ARENA'])
sheet=os.getenv('STORY_SHEET')=='1'
src=Path(os.environ['DUET_NATIVE'])if sheet else root/'Duets/Duets.blend'
qa=Path(os.environ['QA'] if sheet else os.environ['SQA'])
meta=json.loads((Path(os.environ['QA'])/'Native.json').read_text())
assert hashlib.sha256(src.read_bytes()).hexdigest()==meta['sha256']
ctx=bpy.context
def gather(actor):
    masks=faceinfo(actor)
    props={m['tw_layer']:[tuple(t.vertices)for t in m.data.loop_triangles] for m in actor.children if m.get('tw_layer')in ('Right hand','Left hand','Equipment')}
    assert len(props)==3
    return actor,masks,props
def cast(s,items,f,views,history):
    s.frame_set(f)
    for arm,masks,props in items:
        data=snapshot(arm)
        centers=np.stack([data['Face'][k].mean(axis=0)for k in masks])
        samples=list(centers)
        for k in masks[:2]:
            v=data['Face'][k];c=v.mean(axis=0)
            samples.extend([c*.35+x*.65 for x in v[::max(1,len(v)//9)][:9]])
        for key,tri in props.items():
            mesh=BVHTree.FromPolygons(data[key],tri,all_triangles=True)
            for angle,normal in views.items():
                hits=[i for i,p in enumerate(samples)if mesh.ray_cast(p,normal,3.)[0]is not None]
                if not hits:continue
                history[angle].append(dict(f=f,actor=arm.name,prop=key,centres=[i for i in hits if i<3],support=sum(i>2 for i in hits)))
def inspect_scene(idx):
    rec=meta['scenes'][idx-1]
    s=ctx.window.scene=bpy.data.scenes[rec['scene']];ctx.view_layer.update()
    saved=rec['yaw'];normal=(s.camera.matrix_world.to_3x3()@Vector((0,0,1))).normalized()
    items=[gather(r)for r in s.objects if r.type=='ARMATURE']
    views={saved:normal}
    if os.getenv('OPTIONS')=='1':
        views={a:Vector(axes(a,9)[2])for a in range(-42,43,3)}
        views[saved]=normal
    h={a:[]for a in views}
    for frame in range(1,97):cast(s,items,frame,views,h)
    stats={a:dict(centres=sum(len(x['centres'])for x in q),other_rays=sum(x['support']for x in q),frames=len(set(x['f']for x in q)))for a,q in h.items()}
    print(idx,saved,stats[saved],sorted(stats,key=lambda t:1000*stats[t]['centres']+stats[t]['other_rays']+abs(t-saved))[:4],flush=True)
    return dict(scene=s.name,yaw=saved,measure=stats,events=h[saved])
if __name__=='__main__':
    bpy.ops.wm.open_mainfile(filepath=str(src),use_scripts=False,load_ui=False)
    list_=os.getenv('PIN')
    cases=[int(i)for i in list_.split(',')]if list_ else list(range(1,len(meta['scenes'])+1))
    file='Alternate-rays.json'if list_ else 'Camera-rays.json'
    (qa/file).write_text(json.dumps(dict(source=meta['sha256'],camera_rays='eyes and mouth against same-actor hands and equipment',scenes=[inspect_scene(i)for i in cases]),indent=1))
