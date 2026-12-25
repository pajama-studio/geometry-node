from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from form_review import *
roots=load_native('Modules',ROOT)
g=next(r for r in roots if r['wh_code']=='Loop-end')
for c in g.children:
 print('RIM',c['wh_layer'],[tuple(round(z,8) for z in v.co) for v in c.data.vertices if v.co.x>5.998][:20])
m=Measured(batch([at_site('Loop-end',0,0),at_site('Loop-end',6,0,180)]))
for i in (0,1):
 print('MAT',m.roots[i].matrix_world)
 for a,t in m.parts[i]:
  print('JOIN',i,a[abs(a[:,0]-6)<.0001][:8].round(9).tolist())
 for y in (2.048,1.268,6.952,7.732):
  ray=lambda x:m.tree(i).ray_cast((6+x,y,.045),(0,0,-1),.1)[0]
  print('RAY',i,y,[ray(delta) is not None for delta in (-.00001,-.000001,-.0000005,0,.0000005,.000001,.00001)])

