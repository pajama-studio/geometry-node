"""Review actual browser exports and all five re-imported performances."""
from scenes import *
from portraits import paper
from roundtrip import TIMES
from mathutils.kdtree import KDTree

def pts(o,graph):
    p=deformed(o,graph);m=np.array(o.matrix_world)
    return p@m[:3,:3].T+m[:3,3]
def snap():
    graph=ctx.evaluated_depsgraph_get()
    widgets={b.custom_shape for r in ctx.scene.objects if r.type=='ARMATURE' for b in r.pose.bones if b.custom_shape}
    return {q.name:pts(q,graph) for q in ctx.scene.objects if q.type=='MESH' and q not in widgets}
def viewall(base):
    r,obs=openfile(base)
    print('ACTOR',r.name,[o.name for o in obs],[(a.name,len(a.slots),tuple(a.frame_range))for a in bpy.data.actions],[(o.name,o.animation_data.action.name if o.animation_data and o.animation_data.action else '-') for o in ctx.scene.objects if o.animation_data])
    print('SCENES',sorted(snap()))
    print('CUE',[(q.name,list(q.location))for q in ctx.scene.objects if q.name in ['Tea-mug','Long-play']])
def take(name):
    samples=set([0,*MARKS[name]])
    cache={};ids={};worst=0.;per={};row={}
    root,obs=openfile(K/'Scenes'/(name+'.blend'))
    frames=ctx.scene.frame_end
    samples|=set(range(0,frames,6))|{frames-1}
    if name=='Double-Take':samples|=set(range(frames))
    for j in sorted(samples):
      ctx.scene.frame_set(j+1);cache[j]=snap()
    r,obs=openfile(K/'Scenes'/(name+'.glb'))
    act=r.animation_data.action
    assert act and len(bpy.data.actions)==1
    start,stop=act.frame_range
    assert round(stop-start)+1==frames,(start,stop,frames)
    for j in sorted(samples):
     ctx.scene.frame_set(int(round(start))+j);take=snap()
     assert set(take)==set(cache[j]),(take.keys(),cache[j].keys())
     for nm,cloud in take.items():
      ref=cache[j][nm]
      if nm not in ids:
       tree=KDTree(len(ref))
       for idx,v in enumerate(ref):tree.insert(v,idx)
       tree.balance();ids[nm]=np.array([tree.find(v)[1]for v in cloud])
      err=float(np.linalg.norm(ref[ids[nm]]-cloud,axis=1).max())*1000
      if err>worst:worst=err;row['at']=[nm,j]
      per[nm]=max(err,per.get(nm,0))
    row.update(name=name,parts=len(ids),poses=len(samples),frames=frames,maxMM=round(worst,6),errorMM={k:round(v,6) for k,v in per.items()})
    put(W/'check'/('takes-'+name+'.json'),row)
    print('TAKE',name,row['frames'],worst,row.get('at'),flush=True)
    assert worst<.035, row
def browser():
    actor=W/'observed'/'001-Pip-Studio.glb'
    scene=W/'observed'/'001-Pip-Double-Take.glb'
    orig=K/'GLB'/'001-Pip.glb'
    cache={};base={}
    r,obs=openfile(orig)
    for k,t in TIMES:
        base[k,t]=snapshot(r,obs,k,t)
    row={};plan=json.loads((W/'cup'/'001.json').read_text())
    for typ,path in [('actor',actor),('cup',scene)]:
     r,obs=openfile(path);bones=len(r.data.bones)
     assert bones==46
     assert len(bpy.data.actions)==(12 if typ=='actor' else 1)
     assert len(obs)==12
     tested=0;worst=0;cupmax=0
     for k,t in TIMES:
        if typ=='cup' and k:continue
        vs=snapshot(r,obs,k,t)
        if typ=='actor':cache[k,t]=vs
        for key in vs:
            if typ=='actor' and key not in ('Torso','Bib','Collar','Tag'):continue
            reference=(cache if typ=='cup' else base)[k,t]
            err=np.linalg.norm(vs[key]-reference[key],axis=1).max()
            worst=max(worst,float(err)*1000)
        tested+=1
     if typ=='cup':
       ob=ctx.scene.objects['Tea-mug'];start=round(r.animation_data.action.frame_range[0])
       for t,v in enumerate(plan['y']):
         ctx.scene.frame_set(start+t)
         pos=np.array(ob.matrix_world.translation)
         cupmax=max(cupmax,float(np.linalg.norm(pos-np.array([plan['x'],v,0])))*1000)
     assert worst<.01 and cupmax<.001,(worst,cupmax)
     row[typ]=dict(file=path.name,joints=bones,poses=tested,actions=len(bpy.data.actions),unchangedOrMatchedMM=round(worst,7),cupPathErrorMM=round(cupmax,7)if typ=='cup'else None)
     print(typ,row[typ],flush=True)
     lights(False);paper()
     for k,t in [(0,36),(0,56),(5,31),(9,45)]:
       if typ=='cup' and k:continue
       select_move(r,k,t)
       cam((.01,-.045,.231),(1.06,-1,.46),.942,935,756)
       photo(W/'study'/f'browser-{typ}-{k}-{t}.png',14)
    put(W/'check'/'browser.json',row)
if __name__=='__main__':
 opt=sys.argv[sys.argv.index('--')+1:]
 if 'test' in opt:
   for path in [W/'observed'/'001-Pip-Double-Take.glb',K/'Scenes'/'Double-Take.glb',K/'Scenes'/'Side-A.glb']:viewall(path)
 if 'scenes' in opt:
    for nm in STAGES:take(nm)
 if 'browser' in opt:browser()
