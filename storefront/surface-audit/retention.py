"""Reprojection test from the close mesh to each distant counterpart."""
from report import *
import ctypes as ct
fn=ct.CDLL(str(W/'raster.so')).footprint
fn.argtypes=[ct.c_void_p,ct.c_void_p,ct.c_int,ct.c_void_p,ct.c_int];fn.restype=None
def image(xy,N):
 v=np.ascontiguousarray(xy,dtype='f4');ix=np.arange(len(v),dtype='u4');dst=np.zeros((N,N),dtype='u1')
 fn(v.ctypes.data,ix.ctypes.data,len(ix)//3,dst.ctypes.data,N)
 return dst
def mesh(r):return np.fromfile(W/'meshes'/(r['id']+'.flat'),dtype='<f4').reshape(-1,10)[:,:9].reshape(-1,3)
def proof(N):
 db=[{(e['source'],e['level']):e for e in data(t)}for t in ['game','candidate']]
 rows=[]
 for f,l in db[0]:
  if l!='Far':continue
  meshes=[mesh(d[f,z]) for d in db for z in ['Near','Far']]
  views=[]
  for a,b in [(0.,0.),(np.pi*.5,0.),(np.pi,0),(np.pi*1.5,0.),(.625,.41),(-.751,.75),(0,np.pi/2),(0,-np.pi/2)]:
   m=np.array([[np.cos(a),0,np.sin(a)],[-np.sin(b)*np.sin(a),np.cos(b),np.sin(b)*np.cos(a)]]).T.astype('f4')
   v=meshes[0]@m;ctr=(v.max(0)+v.min(0))*.5;s=(N-10)/np.ptp(v,axis=0).max()
   ims=[image((q@m-ctr)*s+N*.5,N)for q in meshes]
   def iou(a,b):return int((a&b).sum()),int((a|b).sum())
   views.append([*iou(*ims[:2]),*iou(*ims[2:]),*iou(ims[0],ims[3])])
  a=np.array(views).sum(0).reshape(3,2)
  old,new,vs=a[:,0]/np.maximum(a[:,1],1)
  rows.append(dict(source=f,key=db[0][f,l]['aliases'][0],raw=old,new=new,newFarOriginalNear=vs,delta=new-old,views=views))
  if len(rows)%50==0:print(len(rows),flush=True)
 (W/'retention.json').write_text(json.dumps(rows))
 print('avg',np.mean([r['raw']for r in rows]),np.mean([r['new']for r in rows]))
 print('worst',sorted((r['delta'],r['key'])for r in rows)[:6])
if __name__=='__main__':proof(352)
