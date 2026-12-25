"""Verify every native paired scene against the actual separate GLB beside it."""
from pathlib import Path
import json,sys,os,time
sys.path.insert(0,str(Path(__file__).resolve().parent))
from native import *
from check import examine
from rig_check import checkroot
from studio import render
from mathutils import Matrix
work=Path(os.environ['DW'])
report=json.loads((qa/'Native.json').read_text())
def read(i):
    assert digest(dest)==report['sha256']
    bpy.ops.wm.open_mainfile(filepath=str(dest),load_ui=False,use_scripts=False)
    assert len(bpy.data.scenes)==len(scenes) and not bpy.data.libraries
    assert not any(block.library_weak_reference for g in (bpy.data.materials,bpy.data.meshes,bpy.data.armatures,bpy.data.collections) for block in g)
    assert len(bpy.data.actions)==2*len(scenes) and len(bpy.data.armatures)==2*len(scenes)
    assert not any(z.source=='FILE' and z.filepath for z in bpy.data.images)
    assert len(bpy.data.texts)==1 and bpy.data.texts[0].name=='START HERE'
    s=bpy.data.scenes[report['scenes'][i-1]['scene']]
    ctx.window.scene=s
    ctx.view_layer.update()
    return s
def reopen(i,row):
    s=read(i)
    record=report['scenes'][i-1]
    assert s.render.fps==24 and s.frame_start==1 and s.frame_end==96
    assert not s.animation_data or not list(s.animation_data.drivers)
    assert len(s.timeline_markers)==2 and {m.frame for m in s.timeline_markers}=={record['actor_a_frame'],record['actor_b_frame']}
    rigs=[s.objects[roles[row[key]-1]['code']] for key in ('left','right')]
    assert len([o for o in s.objects if o.type=='ARMATURE'])==2
    assert len([o for o in s.objects if o.type=='MESH'])==21
    assert s.render.filepath.startswith('//Render/')and s.camera
    cam=np.asarray(s.camera.matrix_world.inverted())
    span=s.camera.data.ortho_scale
    half=np.array([span*.5,span*.5*float(s.render.resolution_y)/s.render.resolution_x])
    assert half[0]>half[1]>.8
    s.frame_set(1)
    states=[checkroot(r,False)for r in rigs]
    frames=[[],[]]
    margin=1;ground=[];gaps=[]
    first=[{}for r in rigs]
    seam=0.
    for f in range(1,98):
        s.frame_set(f)
        xs=[]
        for side,r in enumerate(rigs):
            ps=snapshot(r)
            assert len(ps)==10 and len(r.pose.bones)==68
            if f==1:first[side]=ps
            if f==97:
                for k,v in ps.items():
                    seam=max(seam,float(np.linalg.norm(first[side][k]-v,axis=1).max())*1000)
            frames[side].append(ps)
            pts=np.concatenate(list(ps.values()))
            uv=pts@cam[:2,:3].T+cam[:2,3]
            margin=min(margin,float((1.-np.max(np.abs(uv)/half))*.5))
            xs.append(float(pts[:,0].min()if side else pts[:,0].max()))
            ground.append(float(ps['Shoes'][:,2].min())*1000)
        gaps.append((xs[1]-xs[0])*1000)
    assert margin>.045 and seam<.04 and min(gaps)>119.9 and max(map(abs,ground))<.15,(i,margin,seam,min(gaps),max(map(abs,ground)))
    glb=examine(row,frames,dest.parent)
    return dict(scene=savedName(i),camera_clear_fraction=margin,ground_mm=[min(ground),max(ground)],seam_mm=seam,
                clearance_mm=min(gaps),native=states,imported=glb)
def savedName(i):return report['scenes'][i-1]['scene']
def verify():
    prefix='Readback' if 'DUET_NATIVE'in os.environ else 'Direct'
    folder=qa/prefix
    folder.mkdir(exist_ok=True)
    checks=[];start=time.monotonic()
    for i,row in enumerate(scenes,1):
        test=folder/('%02d.json'%i)
        if test.exists()and not os.environ.get('RECHECK'):
            r=json.loads(test.read_text())
            assert r['source']==digest(dest)==report['sha256']and r['imported']['sha256']==digest(dest.parent/row['name'])
        else:
            r=reopen(i,row)
            r['source']=digest(dest)
            test.write_text(json.dumps(r,indent=1))
        checks.append(r)
        print('PASS',i,r['scene'],round(r['imported']['worst_mm'],6),round(r['clearance_mm'],2),round(time.monotonic()-start,1),flush=True)
    summary=dict(source=digest(dest),blender=bpy.app.version_string,scenes=len(checks),actors=len(checks)*2,duet_frames=sum(r['imported']['frames']for r in checks),
        surface_comparisons=sum(r['imported']['samples']for r in checks),max_mm=max(r['imported']['worst_mm']for r in checks),
        hands_mm=max(r['imported']['hands_mm']for r in checks),loop_mm=max(r['seam_mm']for r in checks),
        ground_mm=max(max(map(abs,r['ground_mm']))for r in checks),minimum_horizontal_gap_mm=min(r['clearance_mm'] for r in checks),
        min_image_border=min(r['camera_clear_fraction']for r in checks),max_influences=max(a['max_influences']for r in checks for a in r['native']))
    (qa/(prefix+'.json')).write_text(json.dumps(summary,indent=1))
    print('VERIFIED',summary,flush=True)
def pictures():
    d=work/'previews'
    d.mkdir(exist_ok=True)
    print('PICTURES',digest(dest),flush=True)
    for i,record in enumerate(report['scenes'],1):
        s=read(i)
        f=round(record['actor_a_frame']*.37+record['actor_b_frame']*.63)
        s.frame_set(f)
        key='Duet-%02d'%(i+start_index)
        pic=d/(key+'.png')
        log=d/(key+'.json')
        if pic.exists()and log.exists():
            rec=json.loads(log.read_text())
            if rec['source']==digest(dest)and rec['sha256']==digest(pic)and rec['frame']==f:continue
        render(key,12,d,1280,896)
        log.write_text(json.dumps(dict(frame=f,source=digest(dest),sha256=digest(pic),scene=s.name),indent=1))
if __name__=='__main__':
    if 'pictures'in sys.argv:pictures()
    else:verify()

