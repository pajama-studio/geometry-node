"""Private deformation regression. Compare both directions on the original and reimported skins.
Each native vertex is mapped to an imported vertex and each imported vertex to a native vertex.
Use the same correspondences across the whole motion. If a coincident point splits, resolve it
by nearest corner on the current frame. All coordinates in the test are world-space metres.
"""
from pathlib import Path
import sys,os,json,time,zipfile,hashlib
sys.path.insert(0,str(Path(os.environ['D'])/'town-at-work'))
from bank import *
from exchange import snapshot,import_model
from mathutils.kdtree import KDTree
from collections import Counter
import numpy as np
dest=Path(os.environ['TV'])/'Review'/'Surface-test'
dest.mkdir(parents=True,exist_ok=True)
expected='833d1208014f09ff0d9a90b5387c2f75d954739c52fb2393b52e1ffaf5e38e91'
zipfile_path=Path(os.environ['TX'])/'Town-at-Work-v1.0.0.zip'
assert hashlib.sha256(zipfile_path.read_bytes()).hexdigest()==expected
assert KIT.resolve()==(Path(os.environ['TW'])/'Readback'/'Town-at-Work').resolve()
checks={}
def same(path):
    id='Town-at-Work/'+str(path.relative_to(KIT))
    digest=sha(path)
    with zipfile.ZipFile(zipfile_path)as z:assert hashlib.sha256(z.read(id)).hexdigest()==digest
    checks[id]=digest
    return digest
same(WALKS)
def nearest(ref,points):
    tree=KDTree(len(ref))
    for i,v in enumerate(ref):tree.insert(v,i)
    tree.balance()
    return np.fromiter((tree.find(x)[1] for x in points),np.int32,len(points))
def direction(points,reference,index):
    dr=points-reference[index]
    squared=np.einsum('ij,ij->i',dr,dr)
    bad=np.where(squared>1.e-8)[0]
    if bad.size:
        # Duplicate vertices with different neighbouring surfaces can move apart.
        fit=nearest(reference,points[bad])
        dr=points[bad]-reference[fit]
        squared[bad]=np.einsum('ij,ij->i',dr,dr)
    return float(np.sqrt(squared.max())*1000),len(bad)
def sample(n,walking=False):
    same(KIT/'Motions'/(team(n)+'.blend'))
    roots=read_clip(n)
    for root in roots:
        root.location=(0,0,0)
        root.rotation_euler=(0,0,0)
    ctx.view_layer.update()
    if walking:load_walks(roots)
    bank={r.name:dict(n=r['tw_number'],label='Walk' if walking else cards[r['tw_number']].title,frames=[])for r in roots}
    for f in range(1,34 if walking else 98):
        ctx.scene.frame_set(f)
        for r in roots:
            bank[r.name]['frames'].append(snapshot(r))
    return bank
def check_actor(code,row):
    file=KIT/'Characters'/(code+'.glb')
    digest=same(file)
    r=import_model(file)
    assert len(r.data.bones)==57 and len(r.children)==10 and len(bpy.data.actions)==2
    assert all(o.type=='MESH'and any(m.type=='ARMATURE'and m.object==r for m in o.modifiers)for o in r.children)
    r.animation_data.action=None
    for t in r.animation_data.nla_tracks:t.mute=True
    for pb in r.pose.bones:pb.matrix_basis=Matrix.Identity(4)
    a=next(a for a in bpy.data.actions if a.name.endswith(row['label']))
    r.animation_data.action=a
    r.animation_data.action_slot=a.slots[0]
    ctx.view_layer.update()
    assert ctx.scene.render.fps==24 and int(a.frame_range[1]-a.frame_range[0])+1==len(row['frames'])
    sites={};checks_count=0;maps={};matched=0
    values=[]
    for fr,saved in enumerate(row['frames']):
        ctx.scene.frame_set(fr)
        current=snapshot(r)
        assert saved.keys()==current.keys() and len(saved)==10
        worst=0
        for k,x in saved.items():
            y=current[k]
            assert np.all(np.isfinite(y)) and np.all(np.isfinite(x))
            if fr==0:
                maps[k]=(nearest(y,x),nearest(x,y))
                sites[k]={'native':len(x),'glb':len(y),'forward_mm':0.,'reverse_mm':0.,'worst_mm':0.,'frame':1}
            assert len(x)==sites[k]['native'] and len(y)==sites[k]['glb']
            left,right=maps[k]
            f,a=direction(x,y,left);b,c=direction(y,x,right)
            by=sites[k]
            by['forward_mm']=max(f,by['forward_mm']);by['reverse_mm']=max(b,by['reverse_mm'])
            if max(f,b)>by['worst_mm']:by['worst_mm']=max(f,b);by['frame']=fr+1
            worst=max(f,b,worst);checks_count+=len(x)+len(y);matched+=a+c
            assert max(f,b)<.1,(code,fr,k,f,b)
        values.append(round(worst,8))
    return dict(sha256=digest,name=row['label'],frames=len(values),samples=checks_count,changed_matches=int(matched),max_mm=max(values),frames_mm=values,layers=sites)
def run_group(n,walking):
    start=time.monotonic()
    path=dest/(('W' if walking else 'M')+'-%02d.json'%n)
    if path.exists() and not os.getenv('REDO'):
        old=json.loads(path.read_text())
        if old.get('script')==sha(Path(__file__))and old.get('archive')==expected and len(old['cast'])==10:return
    cases=sample(n,walking)
    report={'archive':expected,'script':sha(Path(__file__)),'team':n,'walk':walking,'cast':{}}
    for label,row in cases.items():
        entry=check_actor(label,row)
        print('SKIN',label,walking,entry['frames'],entry['max_mm'],entry['changed_matches'],flush=True)
        report['cast'][label]=entry
    assert len(report['cast'])==10
    path.write_text(json.dumps(report,indent=1))
    print('VERIFIED',path.name,round(time.monotonic()-start,2),'s',flush=True)
def rollup():
    entries=[];layers=Counter();worst={'max_mm':0}
    for file in sorted(dest.glob('?-??.json')):
        run=json.loads(file.read_text())
        assert run['archive']==expected and run['script']==sha(Path(__file__))
        for code,profile in run['cast'].items():
            entries.append(profile)
            for k,data in profile['layers'].items():
                layers[k]=max(layers[k],data['worst_mm'])
                if data['worst_mm']>worst['max_mm']:worst={'who':code,'performance':profile['name'],'layer':k,'max_mm':data['worst_mm'],'native_frame':data['frame']}
    report=dict(archive=expected,clips=len(entries),frames=sum(q['frames'] for q in entries),points_in_both_directions=sum(q['samples']for q in entries),coincident_point_refits=sum(q['changed_matches']for q in entries),max_mm_by_layer=layers,worst=worst)
    assert report['clips']==200 and report['frames']==13000 and len(layers)==10
    (dest/'Summary.json').write_text(json.dumps(report,indent=2))
    print('ROLLUP',report,flush=True)
for val in sys.argv[sys.argv.index('--')+1:]:
    if val=='report':rollup()
    else:
        for i in range(1,11) if val=='all' else [int(val)]:
            for is_walk in [False,True]:run_group(i,is_walk)

