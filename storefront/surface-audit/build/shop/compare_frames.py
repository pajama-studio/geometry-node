"""Measure matched real renders, with no reprojection or frame alignment."""
from craft import *
from PIL import Image
import numpy as np
def structural_similarity(a,b,data_range=255,channel_axis=2):
 # Local SSIM, population covariance, 7x7 windows. Average the RGB channels.
 assert channel_axis==2 and a.shape==b.shape
 def box(v):
  h=np.pad(v.astype(np.float64),((1,0),(1,0))).cumsum(axis=0).cumsum(axis=1)
  return (h[7:,7:]-h[:-7,7:]-h[7:,:-7]+h[:-7,:-7])/49
 c1=(.01*data_range)**2;c2=(.03*data_range)**2;scores=[]
 for j in range(3):
  x,y=a[:,:,j].astype(np.float64),b[:,:,j].astype(np.float64)
  m,n=box(x),box(y)
  sx,sy,xy=box(x*x)-m*m,box(y*y)-n*n,box(x*y)-m*n
  scores.append(np.mean((2*m*n+c1)*(2*xy+c2)/((m*m+n*n+c1)*(sx+sy+c2))))
 return np.mean(scores)

def metrics():
 base=R/'Checks/Matches'
 results={}
 for k in ['Set','Surf','Shop','Library']:
  a,b=[np.asarray(Image.open(base/(k+'-'+n+'.png')).convert('RGB')) for n in ('Blender','Import')]
  score=structural_similarity(a,b,data_range=255,channel_axis=2)
  delta=abs(a.astype('float32')-b)
  r={'width':a.shape[1],'height':a.shape[0],'SSIM':float(score),'mean_abs_rgb_255':float(delta.mean()),'p99_abs_rgb_255':float(np.quantile(delta,.99))}
  results[k]=r
  print(k,r,flush=True)
 (R/'Checks/Render-metrics.json').write_text(json.dumps(results,indent=2))
 for name,r in results.items():
  assert r['SSIM']>.955 and r['mean_abs_rgb_255']<4.,(name,r)
if __name__=='__main__':metrics()
