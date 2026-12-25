"""Exercise the thickest editor plume in every key interval on the native cage. 
The GLB vertex order is recorded separately by masks.py.
"""
from audit import *
def check(i):
 p=profile(i)
 r,obs=openfile(K/'Blender'/(p.label+'.blend'))
 ob=next(o for o in obs if o.name=='Tail')
 src=np.array([q.co[:]for q in ob.data.vertices],dtype='f').reshape(46,16,3)
 cen=np.array(json.loads((W/'edit'/p.code/'details.json').read_text())['centres'])[:,[0,2,1]]
 cen[:,1]*=-1
 assert np.max(abs(cen-src.mean(1)))<1e-6
 idx=np.arange(len(cen))[:,None,None]
 u=np.clip((abs(idx-26.5)-2.5)/9,0,1) if p.build=='Cobby' else 1
 pts=src+(src-cen[:,None,:])*np.clip((idx-1)/7.,0,1)*.17*u*u*(3-2*u)
 ob.data.vertices.foreach_set('co',pts.astype('f').ravel());ob.data.update()
 count=0;bad=[];loe=1
 for k,(name,d,live) in enumerate(CLIPS):
  switch(r,k)
  for t in range(d+1):
   ctx.scene.frame_set(t+1);dg=ctx.evaluated_depsgraph_get()
   vs=deformed(ob,dg)
   loe=min(loe,float(vs[:,2].min()))
   if mesh_cross(ob,dg) and detect(ob,vs.tolist()):bad.append((k,t))
   count+=1
 f=dict(id=p.code,samples=count,plume=17,lowestMM=round(loe*1000,6),crossings=bad)
 put(W/'check'/('limits-'+p.code+'.json'),f)
 print(p.code,count,'lowest',f['lowestMM'],'issues',len(bad),flush=True)
if __name__=='__main__':
 for q in sys.argv[sys.argv.index('--')+1:]:check(int(q))
