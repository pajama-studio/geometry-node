"""Turn measured travel into a reusable layout reference without changing the rig protocol."""
import math
from bookbind import *
def build():
 rows=json.loads((W/'compact.json').read_text())
 items=[];lift=[];catalogue=json.loads((DATA/'index.json').read_text())
 for r,q in zip(rows,catalogue):
  k=r['key']
  v=json.loads((W/'layout'/(k+'-runtime.json')).read_text())['variants']
  for tag,level in zip(('file','lite'),v):
   assert digest(DATA/r[tag])==level['sha256']
   assert level['frames']==round(24*r['duration'])+1
   assert abs(level['minimumY'])<1.e-6 and level['maxLineError']<1.e-6
  lo=[math.floor(min(a)*10000)/10000 for a in zip(*(x['worldMin']for x in v))]
  hi=[math.ceil(max(a)*10000)/10000 for a in zip(*(x['worldMax']for x in v))]
  r['sweep']=[lo,hi]
  r['occupied']=[round(y-x,4)for x,y in zip(lo,hi)]
  items.append(dict(id=r['id'],root=k,clip=r['clip'],keys=v[0]['frames'],rest=r['bounds'],sampledMin=lo,sampledMax=hi,sizeXYZ=r['occupied']))
  if k=='ScratchTree':
   for name,end,length,body in [('LoadLine','LoadSocket',1.024,'Shuttle'),('ReturnLine','WeightSocket',.356,'Counterweight')]:
    lift.append(dict(node=name,fromNode=name,toNode=end,loadNode=body,radius=.0118,restLength=length,mode='telescoping',localStart=[0,0,0],localEnd=[0,-length,0]))
   r['lines']=lift;r['ropeSpans']=q['ropeSpans']=2
   q['lineMap']='Guide/Lift-lines.json'
  elif r['lines']:q['lineMap']=r['interface']
 writefile(DATA/'Guide/Travel.json',json.dumps(dict(unit='m',up='+Y',front='+Z',rate=24,note='Bounds are relative to the installation origin. Each box includes the unposed prop and all 24 fps samples of the clip at both detail levels. Round outwards to 0.1 mm. Leave margin for between-key travel, manual poses and gameplay.',items=items),indent=2)+'\n')
 writefile(DATA/'Guide/Lift-lines.json',json.dumps(dict(id=1,root='ScratchTree',unit='m',up='+Y',front='+Z',note='Use each line origin as its stationary upper socket. Keep that transform available when replacing its geometry and keep CrownLine in place. The lower end follows the socket on the load.',ropes=lift),indent=2)+'\n')
 writefile(DATA/'index.json',json.dumps(catalogue,indent=2)+'\n')
 (W/'compact.json').write_text(json.dumps(rows,ensure_ascii=False))
 report=json.loads((W/'shelfcheck.json').read_text());source=DATA/'Rebuilt/Library'
 assert report['sha256']==digest(source/'Paw-Island.blend') and len(report['assets'])==100 and report['catalogs']==10
 (DATA/'Library').mkdir(exist_ok=True)
 for n in ['Paw-Island.blend','blender_assets.cats.txt']:shutil.copy2(source/n,DATA/'Library'/n)
 print('Staged',len(items),'swept bounds,',len(lift),'lift lines and',len(report['assets']),'asset collections')
if __name__=='__main__':build()
