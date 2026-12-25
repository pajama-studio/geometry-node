"""Projection-independent surface comparison after re-opening all three formats."""
from contact import *
from mathutils.kdtree import KDTree
from collections import defaultdict
TIMES=[(0,0),(0,32),(0,60),(0,94),(1,28),(2,9),(2,21),(3,14),(4,19),(4,29),(5,21),(6,14),(7,42),(8,39),(9,49),(10,36),(11,62)]
def compare(p,source=K,extras=True):
    ds={};ts=time.perf_counter();base=None
    for folder,ending in [('Blender','blend'),('GLB','glb'),('FBX','fbx')]:
      path=source/folder/(p.label+'.'+ending)
      root,obs=openfile(path)
      bones=sorted(b.name for b in root.data.bones)
      surfaces=sorted(o.name for o in obs)
      acts={a.name.split('|')[-1]:int(round(a.frame_range[1]-a.frame_range[0])) for a in bpy.data.actions}
      tex=[q for q in bpy.data.images if q.type=='IMAGE']
      assert acts=={n:d for n,d,l in CLIPS},(p.label,ending,acts)
      assert len(tex)==1 and tex[0].size[:]==(1024,1024) and tex[0].packed_file,(ending,[q.name for q in tex])
      assert len(bones)==46 and len(surfaces)==12
      if not ds:
        orig=(bones,surfaces);assert ctx.scene.camera and ctx.scene.render.fps==24
        if extras:cup_path(p,root,obs)
      else:assert (bones,surfaces)==orig,(ending,bones,surfaces)
      indices={}
      row=dict(samples=len(TIMES),joints=len(bones),actions=len(acts),parts=len(obs),animatedVertices=sum(len(o.data.vertices)for o in obs),embeddedAtlas=True)
      err=defaultdict(float);worst=0;sole=10000
      if base is None:base={}
      for k,t in TIMES:
       take=snapshot(root,obs,k,t)
       sole=min(sole,float(np.min(take['Torso'][:,2]))*1000)
       if ending=='blend':
        base[k,t]=take;continue
       native=base[k,t]
       for nm,pnts in take.items():
        ref=native[nm]
        if ending=='glb':
         if nm not in indices:
          tree=KDTree(len(ref))
          for j,v in enumerate(ref):tree.insert(v,j)
          tree.balance()
          indices[nm]=np.array([tree.find(v)[1] for v in pnts])
         ref=ref[indices[nm]]
        assert ref.shape==pnts.shape
        delta=np.linalg.norm(ref-pnts,axis=1)
        mm=float(delta.max()*1000)
        if mm>worst:worst=mm;row['at']=[nm,CLIPS[k][0],t]
        err[nm]=max(err[nm],mm)
      row.update(maxDriftMM=round(worst,6),minFloorMM=round(sole,6))
      if worst>.03:row['byMeshMM']={n:round(e,5)for n,e in err.items() if e>.001}
      ds[ending]=row
    put(W/'check'/('open-'+p.code+'.json'),ds)
    print(p.label,'ROUND TRIP',*(ds[a]['maxDriftMM'] for a in ['glb','fbx']),'sec',round(time.perf_counter()-ts,1),flush=True)
    if worst>.1:print('big',row)
    return ds
if __name__=='__main__':
 for n in sys.argv[sys.argv.index('--')+1:]:
    compare(profile(int(n)))

