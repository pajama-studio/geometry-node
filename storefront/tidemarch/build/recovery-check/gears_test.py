from form import *
import numpy as np
def gearprofile(n,r):
 return [(cos((k+a)*TAU/n)*l,sin((k+a)*TAU/n)*l) for k in range(n) for a,l in [(-.303,r*(1-1.65/n)),(-.181,r),(.181,r),(.303,r*(1-1.65/n))]]
def audit(space,small=1.047,large=2.01):
 t=np.linspace(0,TAU/16,361)
 def xy(n,r,a):
  pts=np.array(gearprofile(n,r))
  x,y=pts.T
  c=np.cos(a[:,None]);s=np.sin(a[:,None])
  return np.stack([c*x-s*y,s*x+c*y],axis=-1)
 a=xy(16,large,t);b=xy(8,small,pi/8-2*t)+[space,0]
 def gap(a,b):
  d=np.roll(b,-1,axis=1)-b
  v=a[:,:,None]-b[:,None]
  k=np.clip((v*d[:,None]).sum(axis=-1)/(d*d).sum(axis=-1)[:,None],0,1)
  return np.linalg.norm(v-k[:,:,:,None]*d[:,None],axis=-1).min(axis=(1,2))
 g=np.minimum(gap(a,b),gap(b,a))
 print(round(space,4),round(float(g.min()),6),round(float(g.max()),6))
if __name__=='__main__':
 for i in [2.868,2.875,2.88,2.889,2.921,2.96]:audit(i)
