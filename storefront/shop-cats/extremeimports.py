"""Check re-imported edits. Compare actual mug trajectory, paw and face clearances."""
from spotcheck import *
from roundtrip import TIMES
from mathutils.bvhtree import BVHTree
def run(ix):
 p=profile(ix);rows={};plan=json.loads((W/'cup'/(p.code+'.json')).read_text())
 for typ in ['Max','Min']:
    path=W/'extremes'/(p.label+'-'+typ+'.glb')
    r,obs=openfile(path)
    assert len(obs)==12 and len(r.data.bones)==46
    tex=[im for im in bpy.data.images if im.type=='IMAGE']
    assert len(tex)==1 and tex[0].packed_file
    row=rows[typ]=dict(clips=len(bpy.data.actions),missingConnections=[],crossings={},frames=0)
    obj={x.name:x for x in obs};s=ctx.scene
    links=[('Head',j) for j in ['Muzzle','Eye.L','Eye.R','Whiskers','Ear.L','Ear.R','Torso']]+[('Collar','Tag'),('Torso','Tail')]
    if typ=='Max':
      assert row['clips']==1
      cup=s.objects['Tea-mug'];assert cup.animation_data.action==r.animation_data.action
      off=int(round(r.animation_data.action.frame_range[0]))
      checkpoints=[(0,t/2.)for t in range(265)]
      seeds={0,13,35,47,56,67,92,110,132}
      diff=0.;height=1.;nearest=1000
    else:
      assert row['clips']==12
      checkpoints=TIMES
    contacts=defaultdict(list)
    for k,t in checkpoints:
     if typ=='Max':s.frame_set(off+int(t),subframe=t%1)
     else:select_move(r,k,int(t))
     g=ctx.evaluated_depsgraph_get();b={}
     def bvh(n):
       if n not in b:b[n]=BVHTree.FromObject(obj[n],g,deform=True)
       return b[n]
     if typ=='Min' or t in seeds:
      for a,c in links:
        if not bvh(a).overlap(bvh(c)):row['missingConnections'].append([k,t,a,c])
     if typ=='Max':
       loc=cup.matrix_world.translation
       yy=(1-t%1)*plan['y'][int(t)]+(t%1)*plan['y'][min(132,int(t)+1)]
       diff=max(diff,float(abs(loc.x-plan['x'])),float(abs(loc.y-yy)),abs(loc.z))
       # Use the actual re-imported mug mesh. Intersect only triangles in its swept span.
       cv=deformed(cup,g)
       m=np.array(cup.matrix_world)
       cv=cv@m[:3,:3].T+m[:3,3];height=min(height,float(cv[:,2].min()))
       bot=cv.min(0);top=cv.max(0)
       if row['frames']==0:
         fs=[q.vertices[:]for q in cup.data.loop_triangles]
         tri={n:np.array([q.vertices[:]for q in obj[n].data.loop_triangles])for n in ('Torso','Head','Muzzle','Whiskers','Tag','Bib')}
       mug=BVHTree.FromPolygons(cv.tolist(),fs,all_triangles=True)
       for name,arr in tri.items():
          vs=deformed(obj[name],g)
          if np.min(vs[:,2])>top[2]+.015:continue
          mm=np.all((vs>bot-.015)&(vs<top+.015),axis=1)
          if not mm.any():continue
          small=arr[mm[arr].any(1)];ids,index=np.unique(small,return_inverse=True)
          candidate=BVHTree.FromPolygons(vs[ids].tolist(),index.reshape(-1,3).tolist(),all_triangles=True)
          if mug.overlap(candidate):contacts[name].append(t)
          if name=='Torso' and t in (22,24,30,32,36,80,83,85,87,91,94):
             nearest=min(nearest,min(mug.find_nearest(pt)[3]*1000 for pt in vs[mm]))
     row['frames']+=1
    row['crossings']=dict(contacts)
    if typ=='Max':row.update(worstPathMM=round(float(diff)*1000,7),lowestMugMM=round(height*1000,6),closestPawVertexMM=round(nearest,5))
 put(W/'check'/('export-'+p.code+'.json'),rows)
 print('STRESS',p.code,len(rows['Max']['crossings']),len(rows['Max']['missingConnections']),len(rows['Min']['missingConnections']),rows['Max']['closestPawVertexMM'],flush=True)
if __name__=='__main__':
 for arg in sys.argv[sys.argv.index('--')+1:]:run(int(arg))
