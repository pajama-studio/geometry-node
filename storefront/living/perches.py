"""Compare foot pads near the horizontal plane with the actual available flower, pond or log."""
from anatomy import *
def check():
 n=6;v,job=paths(n);d,st,make=coords(n);doc=v/'Verification'
 report=[];data=json.loads((doc/'Examples.json').read_text())
 for idx,case in enumerate(data):
  for j,slot in enumerate(case['slots']):
   i=slot['id'];b=make(i,st[i-1][2],slot['level']);a=slot['rotate'];s=slot['size']
   ca,sa=cos(a),sin(a)
   inset=1.;floor=100;feet=0
   for t in range(49):
    sample=transform(b,t/48)
    xyz=np.concatenate(list(sample.values()))*s
    floor=min(floor,float(xyz[:,2].min()))
    q=xyz[xyz[:,2]<.0016]
    if not q.size:continue
    feet+=1
    x=q[:,0]*ca-q[:,1]*sa
    y=q[:,0]*sa+q[:,1]*ca
    if idx==0:
     edge=[.192,.21,.177,.213,.205,.224][j]*.926
     room=edge-np.hypot(x,y).max()
    elif idx==1:
     edge=[.279,.32,.301,1.,1.,.267][j]-.008
     room=edge-np.hypot(x,y).max()
     if j==3 or j==4:
      room=min((.858-abs(y-slot['offset'][2])).min(),(1.172-abs(x+slot['offset'][0])).min())
    elif idx==2:room=min(((.271 if j<3 else .2555)-.008-abs(y)).min(),((1.067 if j<3 else 1.137)-.008-abs(x+slot['offset'][0])).min())
    else:room=.316-np.hypot(x,y).max()
    inset=min(inset,float(room))
   print(case['name'],i,feet,round(floor,6),round(inset,5),flush=True)
   report.append(dict(stage=case['name'],id=i,keysWithContact=feet,floorM=floor,insetM=inset if feet else None))
 dump(doc/'Perches.json',report)
 assert not any((r['insetM']or 0)<-.00001 or r['floorM']<-.0001 for r in report)
if __name__=='__main__':check()
