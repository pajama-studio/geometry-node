from limits import *
from collections import Counter
def trial(i):
 p=profile(i);r,obs=openfile(K/'Blender'/(p.label+'.blend'));ob=next(o for o in obs if o.name=='Tail')
 src=np.array([q.co[:]for q in ob.data.vertices],dtype='f').reshape(46,16,3)
 cen=src.mean(1)
 switch(r,5,22)
 for v in [.17,.12,.09,.065,.045,.03]:
   pts=src+(src-cen[:,None,:])*np.clip((np.arange(len(cen))[:,None,None]-1)/7.,0,1)*v
   ob.data.vertices.foreach_set('co',pts.astype('f').ravel());ob.data.update()
   dg=ctx.evaluated_depsgraph_get()
   vs=deformed(ob,dg);hits=detect(ob,vs.tolist())
   if not hits:
     print(i,p.build,'pass',v,flush=True);break
   ids=Counter(j//16 for pair in hits for a in pair for j in ob.data.loop_triangles[a].vertices)
   print(i,p.build,v,len(hits),min(ids),max(ids),ids.most_common(2))
for q in sorted((W/'check').glob('limits-*.json')):
 d=json.loads(q.read_text())
 if d['crossings']:trial(int(d['id']))
