"""Check the same painted eye and mouth locations through the solo reel's actual orthographic direction."""
from pathlib import Path
import bpy,sys,os,json,time,math,hashlib
from mathutils import Vector, Matrix
sys.path.insert(0,str(Path(__file__).resolve().parent))
from camera_check import gather,cast
work=Path(os.environ['TW'])/'reel'
base=Path(os.environ['TW'])/'Readback/Town-at-Work'
source=Path(os.environ['D'])/'repair/cast_reel.py'
monitor=source.read_text()
roster=json.loads((base/'Catalogue.json').read_text())['roles']
review=Path(os.environ['SQA'])
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def measure(ids=None):
    t=time.monotonic();read=[];selected=sorted(ids or range(1,101))
    lens=Vector((0,-9.85,1.90)).normalized()
    assert 'height=1.90'in monitor and 'delta=Vector((0,-9.85,height))'in monitor
    special={1:-9,6:-9,11:4,12:5,13:44,21:11,37:46,38:-4,47:11,84:12,86:16,97:0}
    assert ('angle='+str(special).replace(' ','')+'.get')in monitor
    for grp in range(10):
        test=[n for n in selected if (n-1)//10==grp]
        if not test:continue
        p=base/roster[test[0]-1]['motion_file']
        bpy.ops.wm.open_mainfile(filepath=str(p),load_ui=False,use_scripts=False)
        s=bpy.context.scene;bpy.context.view_layer.update()
        items=[];angles={}
        for n in test:
            arm=s.objects[roster[n-1]['code']]
            assert arm['tw_number']==n and arm.animation_data
            arm.location=(0,0,0);arm.rotation_euler=(0,0,0)
            angles[n]=special.get(n,(arm.get('tw_main_hand',0) or 0)*8)
            items.append(gather(arm))
        bpy.context.view_layer.update()
        results={n:{a:[]for a in (range(-60,61,2)if ids else [angles[n]])}for n in test}
        for f in range(1,97):
            s.frame_set(f)
            for n,item in zip(test,items):
                views={a:Matrix.Rotation(math.radians(-a),3,'Z')@lens for a in results[n]}
                cast(s,[item],f,views,results[n])
        for n in test:
            values=results[n]
            scores={a:{'eye':sum(index<2 for frame in v for index in frame['centres']),
                       'mouth':sum(index==2 for frame in v for index in frame['centres']),
                       'peripheral':sum(frame['support']for frame in v),'frames':len({frame['f']for frame in v})}
                    for a,v in values.items()}
            key=min(scores,key=lambda a:scores[a]['eye']*100+scores[a]['mouth']*40+scores[a]['peripheral']+abs(a-angles[n]))
            read.append(dict(n=n,role=roster[n-1]['job'],input=sha(p),saved_angle=angles[n],summary=scores,candidate=key,events=values.get(angles[n],[])))
            if len(values)>1 or any(values.values()):print('WATCH',n,angles[n],scores.get(angles[n]),key,flush=True)
        print('CHECKED',grp+1,len(read),round(time.monotonic()-t,1),flush=True)
    path=review/('Cast-alternates.json' if ids else 'Cast-camera.json')
    path.write_text(json.dumps(dict(camera_script=sha(source),items=read),indent=1))
measure([int(i)for i in os.environ['PIN'].split(',')] if os.environ.get('PIN')else None)
