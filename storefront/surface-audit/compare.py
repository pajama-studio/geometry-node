"""Raw, unfiltered coverage, two obliques, four elevations, roof and underside."""
from report import *
import ctypes as ct, subprocess
subprocess.run(['clang','-O3','-shared','-fPIC','raster.c','-o',str(W/'raster.so')],check=True)
fn=ct.CDLL(str(W/'raster.so')).footprint
fn.argtypes=[ct.c_void_p,ct.c_void_p,ct.c_int,ct.c_void_p,ct.c_int]
fn.restype=None
def paint(p,N):
 v=np.ascontiguousarray(p,dtype='f4');ix=np.arange(len(v),dtype='u4');dst=np.zeros((N,N),dtype='u1')
 fn(v.ctypes.data,ix.ctypes.data,len(ix)//3,dst.ctypes.data,N)
 return dst
def pts(r):return np.fromfile(W/'meshes'/(r['id']+'.flat'),dtype='<f4').reshape(-1,10)[:,:9].reshape(-1,3)
def compare(a,b,N=768):
 ans=[]
 for angle,slope in [(0.,0.),(np.pi*.5,0.),(np.pi,0),(np.pi*1.5,0.),(.625,.41),(-.751,.75),(0,np.pi/2),(0,-np.pi/2)]:
  M=np.array([[np.cos(angle),0,np.sin(angle)],[-np.sin(slope)*np.sin(angle),np.cos(slope),np.sin(slope)*np.cos(angle)]]).T
  v=a@M;origin=(v.max(0)+v.min(0))*.5;scale=(N-16)/np.ptp(v,axis=0).max()
  im,alt=[paint((q-origin)*scale+N*.5,N)for q in (v,b@M)]
  ans.append([int(im.sum()),int(alt.sum()),int((im^alt).sum())])
 return ans
if __name__=='__main__':
 allrows=[]
 source={Path(r['source']).name:r for r in data('assets')if 'Lighthouses/' in r['source'] or 'Boardwalk-Shop.glb' in r['source']}
 for tag in sys.argv[1:]:
  for n in data(tag):
   o=source[Path(n['source']).name];a,b=pts(o),pts(n)
   bounds=[np.abs(ft(a,0)-ft(b,0)).max().item()for ft in (np.min,np.max)]
   masks=compare(a,b)
   row=dict(before=o['source'],after=n['source'],beforeSHA256=o['sha256'],afterSHA256=n['sha256'],removed=o['faces']-n['faces'],beforePairs=int(o['tot'][0,0]),afterPairs=int(n['tot'][0,0]),boundsDeltaMetres=bounds,coverage768=masks)
   if max(bounds) or sum(x[-1] for x in masks)>0:print('changes:',n['source'],bounds,[u[-1] for u in masks])
   allrows.append(row)
 p=QA/'Candidates'/'Comparison.json';p.write_text(json.dumps(allrows,indent=1)+'\n')
 print('Files, removed, same-surface pairs before, after, different pixels',len(allrows),sum(x['removed']for x in allrows),sum(x['beforePairs']for x in allrows),sum(x['afterPairs']for x in allrows),sum(u[-1]for x in allrows for u in x['coverage768']))
