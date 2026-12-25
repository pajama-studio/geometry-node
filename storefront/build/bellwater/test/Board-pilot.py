from pathlib import Path
import os,sys
sys.path.insert(0,os.environ['T'])
from proof_views import *
roots=with_studio('Modules')
truck=next(r for r in roots if r['bw_code']==LAUNCH)
for r in roots:
 for c in r.children:c.hide_render=r!=truck
target=truck.location+Vector((Fit(TRUCKS[LAUNCH]).mid-1.02,0,2.062))
ob=layer(truck,'Rescue dinghy')
m=ob.data
print('Matrix',ob.matrix_local)
a=[q for q in m.polygons if len(q.vertices) in (16,8) and abs(q.normal.x)>.97]
for q in a[:10]:
 print('CAP',m.materials[q.material_index].name,q.center[:],q.normal[:],len(q.vertices),[(round(m.vertices[i].co.x,5),round(m.vertices[i].co.y,4),round(m.vertices[i].co.z,4)) for i in q.vertices[:3]])
cap=[q for q in a if m.materials[q.material_index].name=='BW | Cut' and q.center.x<-.91]
print('Transom',len(cap),flush=True)
assert len(cap)==2
edge=min(cap,key=lambda q:q.center.x)
outer=[(m.vertices[i],m.vertices[i].co.x) for i in edge.vertices]
for name,x in [('base',0),('trim',-.005),('inset',.009)]:
 for v,ox in outer:v.co.x=ox+x
 m.update()
 ctx.view_layer.update()
 camera(target,(-5.4,-1.61,.73),1.334,706,558)
 render('Board-'+name,12,WORK/'pilots')
