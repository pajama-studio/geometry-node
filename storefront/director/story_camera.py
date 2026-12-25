"""Choose two-shot views for the remaining 68 performers, preserving sight lines on the original takes."""
from pathlib import Path
import bpy,sys,os,json,time,math,hashlib
from mathutils import Matrix,Vector
sys.path.insert(0,str(Path(__file__).resolve().parent))
from camera_check import gather,cast
work=Path(os.environ['SQA'])/'Stories'
base=Path(os.environ['TW'])/'Readback/Town-at-Work'
roster=json.loads((base/'Catalogue.json').read_text())['roles']
stories=json.loads((work/'Exports.json').read_text())['cases'][16:]
plan={s[k]:(i,s['angle']*(1 if k=='left'else -1)) for i,s in enumerate(stories,17)for k in ('left','right')}
def measure():
    t=time.monotonic()
    lens=Vector((0,-9,1.42)).normalized()
    seq={};report={}
    for g in range(10):
        test=[n for n in plan if (n-1)//10==g]
        file=base/roster[test[0]-1]['motion_file']
        bpy.ops.wm.open_mainfile(filepath=str(file),use_scripts=False,load_ui=False)
        s=bpy.context.scene
        items=[];views={}
        for n in test:
            arm=s.objects[roster[n-1]['code']]
            assert arm['tw_number']==n and arm.animation_data
            arm.location=(0,0,0);arm.rotation_euler=(0,0,0)
            items.append(gather(arm))
            views[n]={a:Matrix.Rotation(math.radians(a-plan[n][1]),3,'Z')@lens for a in range(-42,43,3)}
            seq[n]={a:[] for a in views[n]}
        bpy.context.view_layer.update()
        for f in range(1,97):
            for n,item in zip(test,items):cast(s,[item],f,views[n],seq[n])
        print('ACTORS',g+1,len(seq),round(time.monotonic()-t,1),flush=True)
    chosen={}
    for i,take in enumerate(stories,17):
        a,b=take['left'],take['right']
        def score(angle):
            v=seq[a][angle]+seq[b][angle]
            return dict(eye=sum(k<2 for row in v for k in row['centres']),mouth=sum(k==2 for row in v for k in row['centres']),other=sum(row['support']for row in v),frames=len(v))
        metrics={v:score(v)for v in views[n]}
        def cost(v):
            q=metrics[v]
            return q['eye']*2000+q['mouth']*300+q['other']*50+abs(v)+max(0,abs(v)+take['angle']-58)*10
        good=min(metrics,key=cost)
        report[i]=dict(title=take['title'],actors=[a,b],yaw=good,metrics=metrics,hits=seq[a][good]+seq[b][good])
        chosen[i]=good
        if good or metrics[good]['frames']:print('CAMERA',i,a,b,good,metrics[good],flush=True)
    (work/'Yaw.json').write_text(json.dumps(chosen,indent=1))
    (work/'Candidates.json').write_text(json.dumps(report,indent=1))
measure()

