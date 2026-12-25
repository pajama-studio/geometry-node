"""Fit only the in-between handles of the foot controls. Leave every authored key exactly in place."""
from pathlib import Path
import bpy,sys,os,json,time,hashlib,math
import numpy as np
from mathutils import Vector
sys.path.insert(0,str(Path(os.environ['D'])/'town-at-work'))
from walk import footfall,floor_patch,entries,side,ctx,KIT,team,WALKS,load_walks,travel,assign
qa=Path(os.environ['SQA'])
baseline=json.loads((qa/'Baseline.json').read_text())
here=Path(os.environ['SW'])/'feet'
here.mkdir(exist_ok=True)
target=here/'Walk-Cycles.blend'
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def bag(a):return a.layers[0].strips[0].channelbags[0].fcurves
assert KIT==Path(os.environ['TW'])/'Readback/Town-at-Work'
assert sha(WALKS)==baseline['Town-at-Work/Walk-Cycles.blend']
def actors(g,from_path=None):
    path=KIT/'Motions'/(team(g)+'.blend')
    assert sha(path)==baseline['Town-at-Work/Motions/'+path.name]
    bpy.ops.wm.open_mainfile(filepath=str(path),use_scripts=False,load_ui=False)
    cast=sorted([o for o in ctx.scene.objects if o.type=='ARMATURE'],key=lambda a:a.name)
    assert len(cast)==10
    for r in cast:
        r.location=(0,0,0);r.rotation_euler=(0,0,0)
    ctx.scene.frame_set(1);ctx.view_layer.update()
    if from_path:
        with bpy.data.libraries.load(str(from_path),link=False)as (src,dest):
            dest.actions=[next(n for n in src.actions if n.startswith('%03d | '%r['tw_number']))for r in cast]
        for r,a in zip(cast,dest.actions):assign(r,a)
        ctx.scene.frame_set(1);ctx.view_layer.update()
    return cast
def samples(r):
    p=entries[r['tw_number']-1]
    soles=floor_patch(r)
    output={}
    for s in [-1,1]:
        name='Foot.IK'+side(s)
        b=r.pose.bones[name].bone
        inv=b.matrix_local.to_3x3().inverted()
        align=b.matrix_local.to_quaternion();origin=b.head_local
        def obtain(t):
            phase=((t/32)+(.5 if s==-1 else 0.))%1
            pos,rot=footfall(p,soles[s],s,phase)
            q=align.inverted()@rot@align
            if q.w<0:q.negate()
            return (*tuple(inv@(pos-origin)),*tuple(q))
        # Interpolate exact physical values at thirds. The interior Bezier
        # ordinates are the solution of a two-by-two Bernstein system.
        x=np.asarray([obtain(i/3)for i in range(97)])
        a,d=x[:-1:3],x[3::3]
        u,v=27*x[1::3]-8*a-d,27*x[2::3]-a-8*d
        b,c=(2*u-v)/18,(2*v-u)/18
        for field,series in [('location',range(3)),('rotation_quaternion',range(3,7))]:
            key='pose.bones["'+name+'"].'+field
            output[key]=[dict(keys=x[::3,j].tolist(),out=b[:,j].tolist(),into=c[:,j].tolist())for j in series]
    return output
def gather():
    result={}
    for g in range(1,11):
        for r in actors(g):result[str(r['tw_number'])]=samples(r)
        print('PLANS',len(result),flush=True)
    (here/'feet.json').write_text(json.dumps(result,separators=(',',':')))
def signature(a,mode='all'):
    return hashlib.sha256(json.dumps([(f.data_path,f.array_index,[(tuple(k.co),k.interpolation,
        None if mode=='fixed'and 'Foot.IK.'in f.data_path else (k.handle_left_type,k.handle_right_type,tuple(k.handle_left),tuple(k.handle_right))) for k in f.keyframe_points])for f in bag(a)],separators=(',',':')).encode()).hexdigest()
def fit():
    info=json.loads((here/'feet.json').read_text())
    assert len(info)==100
    bpy.ops.wm.open_mainfile(filepath=str(WALKS),load_ui=True,use_scripts=False)
    saved={};count=0;total=0
    for a in sorted(bpy.data.actions,key=lambda q:q.name):
        n=str(a['tw_number']);row=info[n]
        assert n not in saved
        lock=signature(a,'fixed')
        before=signature(a)
        changed=[]
        for fc in bag(a):
            total+=len(fc.keyframe_points)
            if fc.data_path not in row:continue
            fit=row[fc.data_path][fc.array_index]
            assert len(fc.keyframe_points)==33
            for i,k in enumerate(fc.keyframe_points):
                assert k.interpolation=='BEZIER' and k.co.x==i+1
                assert abs(k.co.y-fit['keys'][i])<2e-6,(n,fc.data_path,i,k.co.y,fit['keys'][i])
            for i,k in enumerate(fc.keyframe_points):
                k.handle_left_type=k.handle_right_type='FREE'
                k.handle_left=(i+1-1/3,fit['into'][(i-1)%32])
                k.handle_right=(i+1+1/3,fit['out'][i%32])
            fc.update()
            count+=1
            changed.append([fc.data_path,fc.array_index])
        assert signature(a,'fixed')==lock and signature(a)!=before
        assert len(changed)>=8
        saved[n]=dict(name=a.name,curves=changed,original=before,updated=signature(a),protected=lock)
    assert len(saved)==100
    # Save only the buyer's portable layout. A fresh factory layout keeps
    # a private home directory even if that area is not visibly open.
    for screen in bpy.data.screens:
        for area in screen.areas:
            for space in area.spaces:
                if space.type=='FILE_BROWSER' and space.params:
                    space.params.directory=b'//'+b' '*1020
                    space.params.directory=b'//'
    ctx.preferences.filepaths.save_version=0
    assert 'FINISHED'in bpy.ops.wm.save_as_mainfile(filepath=str(target),compress=True,copy=True,relative_remap=False)
    bpy.ops.wm.open_mainfile(filepath=str(target),load_ui=False,use_scripts=False)
    assert len(bpy.data.actions)==100 and not bpy.data.libraries
    for a in bpy.data.actions:
        rec=saved[str(a['tw_number'])]
        assert signature(a)==rec['updated'] and signature(a,'fixed')==rec['protected']
        assert a.asset_data and a.use_fake_user and a.name==rec['name']
    checks=dict(input=sha(WALKS),output=sha(target),controls=count,preserved_keys=total,actors=len(saved),source=sha(Path(__file__)),blender=bpy.app.version_string,details=saved)
    (qa/'Foot-controls.json').write_text(json.dumps(checks,indent=1))
    print('EDITED',count,'CURVES PRESERVED',total,'KEYS',checks['output'],flush=True)
if __name__=='__main__':
    for key in sys.argv[sys.argv.index('--')+1:]:{'plan':gather,'fit':fit}[key]()

