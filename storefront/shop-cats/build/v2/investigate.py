from defects import *
p=profile(int(sys.argv[-1]));fresh();g=cat_body(p);o=install(g,col('Test'),p)
bads=detect(o);ts=o.data.loop_triangles
def xyz(i):return tuple(round(a,2) for a in g.v[i])
from collections import Counter
print('N',len(g.v),'bad',len(bads))
print(Counter((round(abs(x)),round(y/4),round(z))for x,y,z in (xyz(ts[a].vertices[0]) for a,b in bads)).most_common(40))
sel=[(a,b) for a,b in bads if xyz(ts[a].vertices[0])[0]>0][::13]
for a,b in sel:
 print(a,b,[(i,xyz(i))for i in ts[a].vertices],[(i,xyz(i))for i in ts[b].vertices])

