"""Offline fit envelopes for every selectable response, including the two detail levels."""
from anatomy import *
def up(f,k):
 x,y,z,w=f['rotation']
 theta=math.atan2(math.sqrt(x*x+y*y+z*z),abs(w))
 assert w>=0 and theta<pi/2
 a=math.sin(theta*k)/math.sin(theta)if theta>1.e-8 else k
 return {**f,'rotation':(x*a,y*a,z*a,math.cos(theta*k))}
def compute():
 _,st,fn=coords(10);out,job=paths(10);v=out/'Verification'
 m=json.loads((v/'Index.json').read_text());result={}
 for i,g,story in st:
  all_sizes=[]
  for level in [0,1]:
   src=fn(i,story,level);file=m['items'][i-1]['files'][str(level)]
   data=(job/file['path']).read_bytes();doc=json.loads(data[20:20+int.from_bytes(data[12:16],'little')])
   assert {n['name']for n in doc['nodes']if n.get('extras',{}).get('wind')=='flutter'}==src.flexible
   sample=src.sample
   ticks=[]
   for amount in range(10,101,10)if src.flexible else [100]:
    src.sample=lambda t:{k:up(f,amount/100)if k in src.flexible else f for k,f in sample(t).items()}
    for j in range(49):
     pts=np.concatenate(list(transform(src,j/48).values()))
     assert np.isfinite(pts).all()and abs(pts[:,2].min())<.000009,(i,j)
     ticks.append([pts.min(axis=0),pts.max(axis=0)])
   lo,hi=np.min(np.array(ticks)[:,0],axis=0),np.max(np.array(ticks)[:,1],axis=0)
   limits=[[lo[0],lo[2],-hi[1]],[hi[0],hi[2],-lo[1]]]
   all_sizes.append(np.array(limits))
   result[f'{i:03}-{level}']=dict(bounds=limits,coordinates='glTF',channels=len(src.flexible),samples=len(ticks),source=file['sha256'])
  print('row',i,len(ticks),np.round(np.max(np.array(all_sizes)[:,1],axis=0),3),flush=True)
 dump(v/'Wind-limits.json',result)
if __name__=='__main__':compute()

