"""Measure silhouette agreement and leaf cover from four consistent views."""
from binary import *
import ctypes as ct
from scipy.ndimage import maximum_filter,binary_closing,binary_fill_holes
import sys
fn=ct.CDLL(str(W/'mask.so')).footprint
fn.argtypes=[ct.c_void_p,ct.c_void_p,ct.c_int,ct.c_void_p,ct.c_int]
fn.restype=None
def paint(v,t,N):
 x=np.ascontiguousarray(v,dtype='f4');indices=np.ascontiguousarray(t,dtype='u2');dst=np.zeros((N,N),dtype='u1')
 fn(x.ctypes.data,indices.ctypes.data,len(indices),dst.ctypes.data,N)
 return dst
def compare(jobs,N=176):
 main=jobs[-1][0].astype('f8');results=[]
 for angle,slope in [(0.,0.),(np.pi*.5,0.),(.625,.41),(-.751,.75)]:
  M=np.array([[np.cos(angle),0,np.sin(angle)],[-np.sin(slope)*np.sin(angle),np.cos(slope),np.sin(slope)*np.cos(angle)]]).T
  q=main@M;origin=(q.max(0)+q.min(0))*.5;scale=(N-16)/np.ptp(q,axis=0).max()
  masks=[paint((x@M-origin)*scale+N*.5,tri,N) for x,tri in jobs]
  full=masks[-1]
  def outline(m):
   return binary_fill_holes(maximum_filter(m,size=5)>0)
  boundary=outline(full)
  tests=[]
  for im in masks[:-1]:
   m=outline(im)
   tests.append({'outline':round((m&boundary).sum()/(m|boundary).sum(),5),'pixels':round((im&full).sum()/(im|full).sum(),5),'cover':round(im.sum()/full.sum(),5)})
  results.append(tests)
 return results
def measure(k,game=False):
 jobs=[]
 for t in (0,1,2):
  st,doc=decode(destination(k,t))
  jobs.append((st['POSITION'],st['INDICES']))
 if game:
  from travel import multi
  pts,indx=multi(I/'Trees'/(code(k)+'.glb'))
  jobs=[(pts['POSITION'],v) for v in indx]+jobs[-1:]
 return compare(jobs)
if __name__=='__main__':
 for g in range(1+int('game' in sys.argv)):
  report={code(k):measure(k,bool(g)) for k in range(1,101)}
  label='game' if g else 'library'
  write(W/('masks-'+label+'.json'),report)
  for level in range(3 if g else 2):
   for metric in ['outline','pixels','cover']:
    vals=sorted((row[level][metric],k) for k,q in report.items() for row in q)
    print(label,level,metric,round(np.mean([p for p,_ in vals]),4),vals[:4])
