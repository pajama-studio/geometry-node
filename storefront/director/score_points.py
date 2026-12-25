"""Pin movement sounds to shoe contact and to the actual location of both marked gestures."""
import sys,os,json,hashlib,bpy,numpy as np
from pathlib import Path
sys.path.insert(0,str(Path(os.environ['D'])/'town-at-work'))
from exchange import snapshot
root=Path(os.environ['ARENA'])
src=root/'Duets/Duets.blend';qa=Path(os.environ['SQA'])
meta=json.loads((Path(os.environ['QA'])/'Native.json').read_text())
assert hashlib.sha256(src.read_bytes()).hexdigest()==meta['sha256']
bpy.ops.wm.open_mainfile(filepath=str(src),use_scripts=False,load_ui=False)
ctx=bpy.context
out=[]
def samples(arm,cue):
    base=next(m.data for m in arm.children if m.get('tw_layer')=='Shoes')
    v=np.asarray([v.co[:] for v in base.vertices])
    sides={k:np.flatnonzero((v[:,2]<.00011)&(v[:,0]*i>0))for i,k in [(-1,'R'),(1,'L')]}
    assert all(len(x)>5 for x in sides.values())
    soles={k:[]for k in sides};positions=[];head=[]
    for f in range(1,98):
        s.frame_set(f)
        data=snapshot(arm)
        positions.append(np.mean(data['Equipment'],axis=0));head.append(np.mean(data['Face'],axis=0))
        for k,ids in sides.items():
            sole=data['Shoes'][ids]
            soles[k].append(np.array([sole[:,2].min(),sole[:,2].max(),sole[:,0].mean(),sole[:,1].mean()]))
    steps=[];height=[]
    for k,points in soles.items():
        coords=np.asarray(points)*1000.
        assert np.max(abs(coords[0]-coords[96]))<.04
        height.append([round(float(v),3)for v in coords[cue-1,:2]])
        coords=np.tile(coords[:96],(3,1))
        lift=coords[:,0]
        for p in np.nonzero((lift[96:192]<.18)&(lift[95:191]>=.18))[0]+96:
            q=p-1
            while q>0 and lift[q-1]>=.18:q-=1
            if p-q<2 or max(lift[q:p])<1:continue
            steps.append({'side':k,'lift':int(q)%96+1,'peak':(int(q)+int(np.argmax(lift[q:p])))%96+1,'land':int(p)%96+1,
                          'max_mm':round(float(np.max(lift[q:p])),2),'travel_mm':round(float(np.linalg.norm(coords[p,2:]-coords[q,2:])),2)})
    def stats(points):
        moves=np.linalg.norm(np.diff(points,axis=0),axis=1)*1000.
        peaks=[i+2 for i in range(1,95) if moves[i]>=moves[i-1] and moves[i]>moves[i+1] and moves[i]>=moves.max()*.35]
        return {'peak_speed_frame':int(np.argmax(moves))+2,'peaks':peaks,'max_mm_per_frame':float(moves.max())}
    return {'name':arm.name,'steps':steps,'soles_at_cue_mm':height,'tool':stats(positions),'head':stats(head)}
for i,row in enumerate(meta['scenes'],1):
    s=ctx.window.scene=bpy.data.scenes[row['scene']];ctx.view_layer.update()
    arms=sorted([x for x in s.objects if x.type=='ARMATURE'],key=lambda r:r.location.x)
    cues=[row['actor_a_frame'],row['actor_b_frame']]
    assert sorted(cues)==sorted(m.frame for m in s.timeline_markers)
    actors=[]
    for arm,cue in zip(arms,cues):
        info=samples(arm,cue);info['cue']=cue;actors.append(info)
        print(i,info['name'],cue,'foot',[(j['lift'],j['peak'],j['land'],j['max_mm'])for j in info['steps']],'tool',info['tool']['peaks'],'head',info['head']['peaks'],flush=True)
    out.append(dict(index=i,name=s.name,actors=actors))
(qa/'Score-points.json').write_text(json.dumps({'source':meta['sha256'],'fps':24,'scenes':out},indent=1,default=int))
