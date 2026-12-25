"""Trace landing pads, vessel envelopes, tower entrances and route support against the delivered two-dimensional surface."""
from life import *
def report(a):
 terrain=Surface()
 out=[];worst=[-1.,1.]
 for lot in a['lots']:
  if lot['ocean']:continue
  p,q,lev=lot['loc'];w=lot['w'];d=lot['d'];s=sin(lot['rot']);c=cos(lot['rot'])
  gaps=[]
  for j in range(12):
   v=d*(j/11-.5)
   for k in range(12):
    u=w*(k/11-.5)
    gaps.append(lev-terrain.height(p+c*u-s*v,q+s*u+c*v))
  if min(gaps)<-.003 or max(gaps)>.877:out.append([lot['id'],round(min(gaps),2),round(max(gaps),2)])
  worst[0]=max(worst[0],max(gaps));worst[1]=min(worst[1],min(gaps))
 print('Pad underlay +min, max depth',worst[::-1], 'bad',len(out),out[:12])
 lanes=[]
 for m in a['roads']+a['links']+a['aprons']:
  if m.get('ocean'):continue
  gap=[];ps=m['ps'];ps=[tuple(lerp(u,v,j/3) for u,v in zip(t,u2)) for t,u2 in zip(ps,ps[1:]) for j in range(3)]+[ps[-1]]
  for j,p in enumerate(ps):
   s=ps[max(0,j-1)];t=ps[min(j+1,len(ps)-1)];az=atan2(t[1]-s[1],t[0]-s[0])
   for z in (-.498,-.375,-.25,-.125,0,.125,.25,.375,.498):
    x,y,v=plus(p,xy(m['width']*z,az));gap.append(v+z*m['width']*m.get('slope',0)*j/(len(ps)-1)-terrain.height(x,y))
  if min(gap)<-.002 or max(gap)>(1.111 if m.get('stair') else 1.263):lanes.append([m['name'],round(min(gap),2),round(max(gap),2)])
 print('Path bedding',len(lanes),lanes[:11])
 boats=[];h=[]
 for i,x,y,r in moorings():
  b=vessel(i);v=[plus((x,y,0),xf(p,frame(r))) for k,layer in b.layers.items() for p in layer.v if k=='Hull']
  gap=min(p[2]-terrain.height(*p[:2]) for p in v)
  boats.append([b.name,round(x,1),round(y,1),round(gap,2)])
  mn,mx=b.bounds();box=rect((x,y,0),mx[0]-mn[0],mx[1]-mn[1],r)
  h.append([b.name,box])
 print('Hull clearance',boats)
 collision=[(i,'Pier '+str(q['id'])) for i,(n,box) in enumerate(h) for q in a['lots'][:10] if sep(box,rectangle(q))<.08]+[(i,j) for i,(n,box) in enumerate(h) for j,(t,f) in enumerate(h[:i]) if sep(box,f)<.098]
 print('Vessel proximity',collision)
 return dict(land_pads=sum(not l['ocean'] for l in a['lots']),pad_rays=144,pad_distance=worst[::-1],pad_issues=out,lane_issues=lanes,vessels=boats,vessel_issues=collision)
if __name__=='__main__':
 a=json.loads((W/'map.json').read_text())
 (W/'earth.json').write_text(json.dumps(report(a),indent=1))
