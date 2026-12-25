"""Reconstruct the exact decoded mobile positions on the matching source corner inventory."""
from clearance import *
def unpacked():
 scene=create()
 for kit in scene:
  for name,m in kit.layers.items():
   source=defaultdict(list)
   for face,code in zip(m.f,m.codes):
    for n in range(2,len(face)):
     source['Bronze' if code in METAL else 'Timber'].extend([face[0],face[n-1],face[n]])
   vs=np.asarray(m.v)
   out=np.full(vs.shape,np.nan)
   for key,order in source.items():
    pts=np.fromfile(W/('decoded-'+name+'-'+key+'.bin'),'<f8').reshape(-1,3)[:,[0,2,1]]
    pts[:,1]*=-1
    need(len(pts)==len(order),[key,name])
    out[order]=pts
    need(np.max(np.linalg.norm(vs[order]-pts,axis=1))<.00006,(name,key))
   for key,order in source.items():
    pts=np.fromfile(W/('decoded-'+name+'-'+key+'.bin'),'<f8').reshape(-1,3)[:,[0,2,1]]
    pts[:,1]*=-1
    need(np.max(np.abs(out[order]-pts))<.0000002,(name,'split seam'))
   need(np.isfinite(out).all(),name)
   m.v=[tuple(v)for v in out]
 return scene
if __name__=='__main__':
 a,b=unpacked()
 pose_tests((a,b),'packed-motion')
 out=dict(fit=occupant(a,b),paw=swing(a,b),openings=passage(a,b))
 need(not out['fit']['eyesAndEarTips']['blocked'],'occluded')
 need(all(x['obstructed']==0 for x in out['openings'].values()),'passage')
 write('packed-clearance',out)
