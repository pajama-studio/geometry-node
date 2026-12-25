"""Resolve frontages against the complete planned circulation before cutting ground."""
from plan import *
def align(a):
 others=[]
 for pass_index in range(12):
  fixes=conflicts(a)
  if not fixes:break
  ids=list(dict.fromkeys(k for m in fixes for k in m if type(k)==int))
  for id in ids:
   lot=next(l for l in a['lots'] if l['id']==id);idx=lot['index'];route=Route(a['roads'][idx]['ps'],False)
   l=lot.copy();o=lot['rot'];rr=lot['delta']
   nearby=[rectangle(q) for q in a['lots'] if q!=lot and xylen(lot['loc'],q['loc'])<32]
   roads=[(x,y,t['width']/2+.137) for t in a['roads']+a['links'] for x,y,z in t['ps'] if hypot(l['loc'][0]-x,l['loc'][1]-y)<28]
   u,v,t=xf(sub(l['anchor'],l['loc']),frame(-o))
   offs=xylen(l['lane'],l['loc'])
   def score(A):
    err=sum(max(0,.609-sep(rectangle(A),q))**2 for q in nearby)
    return err+sum(12.5 for x,y,m in roads if inside(x,y,A,m))
   best=score(lot)*140;fixed=None
   if best==0:continue
   for dt in [0,-1.5,1.5,-3,3,-4.5,4.5,-6,6,-8,8]:
    station=l['station']+dt
    if not 3<station<route.length-3:continue
    lane=route.locate(station);f=route.tangent(station,3)
    for dr in [rr,0,-.12,.12,-.31,.31,-.51,.51]:
     rot=f+dr
     for off in [0,-1,1,-2.5,2.5,-4,4,5.5,7,-6]:
      cost=dt**2+off**2*.567+abs(dr-rr)*3
      if cost>=best:continue
      pos=plus(lane,xf((0,offs+off,0),frame(f)))
      p=dict(l,loc=pos,rot=rot,anchor=plus(pos,xf((u,v,t),frame(rot))),delta=dr,lane=lane,station=station)
      cost+=score(p)*140
      if cost<best:best=cost;fixed=p
   if fixed:lot.update(fixed)
 return a
if __name__=='__main__':
 a=align(plan(catalog(),json.loads((W/'design.json').read_text())))
 print('conflicts:',conflicts(a))
 for p in a['lots']:
  p['trunk']=tuple(p['loc'])
 (W/'settled.json').write_text(json.dumps(a))
