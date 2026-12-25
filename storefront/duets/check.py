"""Load duet files into Blender. Compare every surface and frame against the source motion files."""
from pathlib import Path
import sys,os,json,time,math,hashlib
import bpy
import numpy as np
from mathutils.kdtree import KDTree
sys.path.insert(0,str(Path(os.environ['D'])/'town-at-work'))
from exchange import snapshot,clean
base=Path(os.environ['TW'])/'Readback/Town-at-Work'
cases=Path(os.environ.get('PAIRED',Path(os.environ['DW'])/'tests'))
qa=Path(os.environ['QA'])
info=json.loads((qa/'Exports.json').read_text())
roles=json.loads((base/'Catalogue.json').read_text())['roles']
envelope=json.loads((qa/'Envelope.json').read_text())['actors']
def sha(file):return hashlib.sha256(file.read_bytes()).hexdigest()
def native(n,degree,x):
    role=roles[n-1]
    file=base/role['motion_file']
    assert sha(file)==envelope[n-1]['motion_sha256']
    bpy.ops.wm.open_mainfile(filepath=str(file),load_ui=False,use_scripts=False)
    ctx=bpy.context
    actor=ctx.scene.objects[role['code']]
    for r in ctx.scene.objects:
        if r.type=='ARMATURE' and r!=actor:
            for child in r.children:child.hide_viewport=True
            r.hide_viewport=True
    actor.location=(x,0,0)
    actor.rotation_euler.z=math.radians(degree)
    ctx.view_layer.update()
    frames=[]
    for f in range(1,98):
        ctx.scene.frame_set(f)
        frames.append(snapshot(actor))
    return frames
def nearest(a,b):
    k=KDTree(len(a))
    for i,p in enumerate(a):k.insert(p,i)
    k.balance()
    return np.fromiter((k.find(p)[1]for p in b),np.int32,len(b))
def sq(a,b):
    delta=a-b
    return float(np.max(np.einsum('ij,ij->i',delta,delta)))
def examine(row,source_frames=None,root=None):
    file=(root if root is not None else cases)/row['name'];assert sha(file)==row['sha256']
    x=row['stage']['mm']/2000
    source=source_frames if source_frames is not None else [native(row['left'],row['angle'],-x),native(row['right'],-row['angle'],x)]
    clean()
    assert 'FINISHED' in bpy.ops.import_scene.gltf(filepath=str(file),import_shading='NORMALS',bone_heuristic='BLENDER',disable_bone_shape=True)
    ctx=bpy.context
    ctx.view_layer.update()
    rigs=[o for o in ctx.scene.objects if o.type=='ARMATURE']
    rigs.sort(key=lambda r:r.matrix_world.translation.x)
    if os.environ.get('DEBUG_PAIR')=='1':
        for obj in rigs:
            print('ARM',obj.name,obj.parent,obj.location[:],obj.get('sourceCharacter'),len(obj.children),len(obj.data.bones),obj.animation_data.action if obj.animation_data else '-')
        print('ACTIONS',[(a.name,tuple(a.frame_range),[(s.identifier,str(s.target_id_type))for s in a.slots])for a in bpy.data.actions])
        print('SCENE',[(o.name,o.type)for o in ctx.scene.objects if o.parent is None])
    assert len(rigs)==2 and len(bpy.data.actions)==1
    action=bpy.data.actions[0]
    assert tuple(action.frame_range)==(0.,96.) and ctx.scene.render.fps==24
    for i,r in enumerate(rigs):
        role=roles[row['right' if i else 'left']-1]
        assert r.name==role['code']
        assert abs(r.matrix_world.translation.x-(-x if i==0 else x))<.0001
        assert len(r.data.bones)==57 and len(r.children)==10
        assert all(o.type=='MESH'and any(m.type=='ARMATURE'and m.object==r for m in o.modifiers)for o in r.children)
        assert r.animation_data and r.animation_data.action==action
        assert all(k.name.startswith('%03d / '%role['number'])for k in r.pose.bones)
    assert rigs[0].animation_data.action_slot!=rigs[1].animation_data.action_slot
    ix=[{},{}];samples=0;perFrame=[];gaps=[];clearances=[];worst=(0.,'-',0,0);hands=0.;seam=0.
    for frame in range(97):
        ctx.scene.frame_set(frame)
        value=0.;edges=[]
        for side,r in enumerate(rigs):
            actual=snapshot(r)
            canon=frame if source_frames is not None or side==0 or not row['delay'] else (frame-row['delay'])%96
            expected=source[side][canon]
            assert sorted(actual)==sorted(expected)and len(expected)==10
            limits=[]
            for layer,nativePts in expected.items():
                pts=actual[layer]
                assert np.isfinite(pts).all()
                if frame==0:ix[side][layer]=(nearest(pts,nativePts),nearest(nativePts,pts),pts.copy())
                forward,back,rest=ix[side][layer]
                err=1000*math.sqrt(max(sq(pts[forward],nativePts),sq(nativePts[back],pts)))
                if err>worst[0]:worst=(err,layer,side,frame)
                if layer in ('Right hand','Left hand'):hands=max(hands,err)
                if frame==96:seam=max(seam,1000*math.sqrt(sq(rest,pts)))
                value=max(value,err)
                samples+=len(pts)+len(nativePts)
                limits.append(float(pts[:,0].min() if side else pts[:,0].max()))
            clearance=float(actual['Shoes'][:,2].min()*1000)
            clearances.append(clearance)
            edges.append(min(limits)if side else max(limits))
        gaps.append(1000*(edges[1]-edges[0]))
        assert value<.1,(row['name'],worst)
        perFrame.append(round(value,7))
    assert min(gaps)+.1>=row['stage']['gap']>=120 and seam<.1,(row['name'],min(gaps),seam)
    assert max(map(abs,clearances))<.25,(row['name'],min(clearances),max(clearances))
    return dict(name=row['name'],sha256=sha(file),samples=samples,frames=97,worst_mm=worst[0],where=worst[1:],hands_mm=hands,seam_mm=seam,minimum_projected_gap_mm=min(gaps),ground_mm=[min(clearances),max(clearances)],per_frame_mm=perFrame)
def run():
    p=qa/'Blender'
    p.mkdir(parents=True,exist_ok=True)
    n=int(os.environ.get('DUET_LIMIT','66'))
    checks=[]
    start=time.monotonic()
    for i,row in enumerate(info['cases'][:n],1):
        report=p/('%02d.json'%i)
        if report.exists()and not os.environ.get('RECHECK'):
            result=json.loads(report.read_text())
            assert result['sha256']==row['sha256']==sha(cases/row['name'])
        else:
            result=examine(row)
            report.write_text(json.dumps(result,indent=1))
        checks.append(result)
        print('PASS',i,row['name'],round(result['worst_mm'],6),round(result['minimum_projected_gap_mm'],2),round(time.monotonic()-start,1),flush=True)
    if n==len(info['cases']):
        summary=dict(version=bpy.app.version_string,tested=len(checks),people=len({i for r in info['cases']for i in (r['left'],r['right'])}),frames=sum(r['frames']for r in checks),
            surface_comparisons=sum(r['samples']for r in checks),max_mm=max(r['worst_mm']for r in checks),max_hand_mm=max(r['hands_mm']for r in checks),closure_mm=max(r['seam_mm']for r in checks),minimum_projected_gap_mm=min(r['minimum_projected_gap_mm']for r in checks),ground_abs_mm=max(max(map(abs,r['ground_mm']))for r in checks))
        (qa/'Blender.json').write_text(json.dumps(summary,indent=1));print('VERIFIED',summary,flush=True)
if __name__=='__main__':run()

