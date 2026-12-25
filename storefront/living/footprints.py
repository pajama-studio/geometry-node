"""Sample authored vertices at every key. Keep the swept placement notes current."""
from anatomy import *
from prep import *
from itertools import combinations
def sweep(n,only=None):
 out,job=paths(n);d,st,fn=coords(n)
 doc=out/'Verification';m=json.loads((doc/'Index.json').read_text())
 sizes={};allkeys={}
 if only:allkeys=json.loads((doc/'Footprints.json').read_text())['models']
 for i,g,story in st:
  for level in range(d['levels']):
   if only and i not in only:
    record=allkeys[f'{i:03}-{level}'];meta=m['items'][i-1]['files'][str(level)]
    meta['bounds']=record['rest'];meta['sweep']=record['swept'];sizes[i,level]=np.asarray(record['swept'])
    continue
   b=fn(i,story,level)
   intervals=[]
   for t in np.linspace(0.,1.,max(48,b.steps)+1):
    verts=transform(b,t)
    mn=np.min([a.min(axis=0)for a in verts.values()],axis=0)
    mx=np.max([a.max(axis=0)for a in verts.values()],axis=0)
    intervals.append(np.asarray([[mn[0],mn[2],-mx[1]],[mx[0],mx[2],-mn[1]]]))
   ext=np.asarray([np.min([a[0]for a in intervals],axis=0),np.max([a[1]for a in intervals],axis=0)])
   sizes[i,level]=ext
   meta=m['items'][i-1]['files'][str(level)]
   meta['bounds']=intervals[0].tolist();meta['sweep']=ext.tolist()
   allkeys[f'{i:03}-{level}']=dict(rest=meta['bounds'],swept=meta['sweep'],samples=len(intervals),highFloor=float(max(x[0,1]for x in intervals)))
   if ext[0,1]<-.001 or ext[0,1]>.003:print('FLOOR',i,level,round(ext[0,1],4),round(allkeys[f'{i:03}-{level}']['highFloor'],4))
 examples=json.loads((doc/'Examples.json').read_text());checks=[]
 for ex in examples:
  boxes=[];pairs=[]
  for slot in ex['slots']:
   id=slot['id']
   if not isinstance(id,int):continue
   a=slot.get('rotate',0)
   ca,sa=math.cos(a),math.sin(a)
   axes=np.array([[ca,0,sa],[0,1,0],[-sa,0,ca]])
   lo,hi=sizes[id,slot.get('level',0)]*slot.get('size',1.)
   ctr=axes@(.5*(lo+hi))+np.array(slot['offset']);radius=abs(axes)@(.5*(hi-lo))
   boxes.append((id,ctr-radius,ctr+radius))
  for (i,a,b),(j,c,d) in combinations(boxes,2):
   depth=np.minimum(b,d)-np.maximum(a,c)
   if min(depth)>.00001:pairs.append([i,j,np.around(depth,4).tolist()])
  print(ex['name'],pairs[:10]);checks.append(dict(example=ex['name'],boxes=[[id,l.tolist(),u.tolist()] for id,l,u in boxes],positiveIntersections=pairs))
 dump(doc/'Footprints.json',dict(models=allkeys,assemblies=checks))
 dump(doc/'Index.json',m)
if __name__=='__main__':sweep(int(sys.argv[1]),parse(sys.argv[2])if len(sys.argv)>2 else None)

