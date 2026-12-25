"""Validate the placement table, route controls and geometry against the direct download."""
from plan import *
from collections import Counter,defaultdict
import numpy as np,csv
def route_distance(ps,p):
 a=np.asarray(ps)[:-1];d=np.diff(np.asarray(ps),axis=0);u=np.asarray(p)
 k=np.clip(((u-a)[:,:2]*d[:,:2]).sum(1)/((d[:,:2]**2).sum(1)),0,1)
 z=a+k[:,None]*d-u
 i=np.argmin((z[:,:2]**2).sum(1))
 return float(np.linalg.norm(z[i,:2])),float(abs(z[i,2]))
def run(root):
 plan=json.loads((W/'map.json').read_text());rs=plan['roads'];links=plan['links'];lots=plan['lots']
 issues=conflicts(plan);assert not issues,issues
 assert len(rs)==11 and len(links)==20 and len(lots)==179
 rects=[rectangle(p) for p in lots]
 margin=min((sep(x,y),lots[i]['id'],lots[j]['id']) for i,x in enumerate(rects) for j,y in enumerate(rects[:i]))
 assert margin[0]>.383
 graph=defaultdict(set);joints=[]
 for edge in links:
  match=[]
  for k in (0,-1):
   candidates=[i for i,r in enumerate(rs) if min(math.dist(edge['ps'][k],p) for p in r['ps'])<1e-8]
   assert len(candidates)==1,(edge['name'],candidates)
   match.append(candidates[0])
  a,b=match
  graph[a].add(b);graph[b].add(a)
  joints.append([edge['name'],rs[a]['name'],rs[b]['name'],bool(edge.get('stair'))])
 reached={0}
 for i in range(len(rs)):reached|=set().union(*(graph[j] for j in list(reached)))
 assert len(reached)==len(rs)
 paved={int(r['name'].split()[-1]):r for r in plan['aprons']}
 curbs=[]
 for l in lots:
  route=(rs+links)[l['index']];loc=l['loc'];idx=l['id']
  if l['ocean']:
   assert idx not in paved
   end=l['lane']
  else:
   a=paved[idx]
   assert inside(*a['ps'][0][:2],l)
   end=a['ps'][-1]
  gap,z=route_distance(route['ps'],end)
  curbs.append((idx,route['width']/2-gap,z))
 assert len(curbs)==179 and len(paved)==169
 print('Least path embed',min(curbs,key=lambda q:q[1]),'max centerline elevation residual',max(curbs,key=lambda q:q[2]))
 assert min(q[1] for q in curbs)>0
 positions=list(csv.DictReader((root/'Placements.csv').open()));assert len(positions)==100
 survey={int(p['Code']):p for p in positions}
 delta=[];heights=[];angular=[]
 for lot in lots:
  if lot['id']>100:continue
  row=survey[lot['id']]
  assert row['Street']==lot['street'] and row['District']==lot['district']
  assert (root/row['File']).is_file()
  for k,c in enumerate('XYZ'):delta.append(abs(lot['anchor'][k]-float(row[f'Blender root {c} (m)'])))
  angular.append(abs(lot['rot']*180/pi-float(row['Rotation about Z (degrees)'])))
  heights.append(lot['loc'][2])
 assert max(delta)<1e-6 and max(angular)<1e-6
 m=json.loads((W/'atlas-index.json').read_text())['catalog']
 assert len(m)==150
 assert all(s['street']==survey[s['id']]['Street'] for s in m[:100])
 report=dict(lots=len(lots),conflicts=issues,minimum_separating_axis_gap_m=margin[0],closest_plot_ids=margin[1:],streets=len(rs),links=len(links),stairs=sum(s[3] for s in joints),connected_roads=len(reached),ends_on_primary_samples=2*len(joints),joins=joints,land_aprons=len(paved),pier_gates=len(lots)-len(paved),min_street_embed_m=min(q[1] for q in curbs),max_curb_centre_height_residual_m=max(q[2] for q in curbs),districts=dict(Counter(p['district'] for p in lots if p['id']<=100)),elevation_m=[min(heights),max(heights)],elevation_span_m=max(heights)-min(heights),csv_anchor_rounding_error_m=max(delta),csv_heading_rounding_error_deg=max(angular),families=dict(Counter(s['family'] for s in m[:100])),note='Planimetric centreline and pad geometry checks. The model has no traversal or physics simulation.')
 print({k:v for k,v in report.items() if k not in ('joins','note','families','districts')})
 (W/'topography.json').write_text(json.dumps(report,indent=2)+'\n')
if __name__=='__main__':run(Path(sys.argv[1]) if len(sys.argv)>1 else K)

