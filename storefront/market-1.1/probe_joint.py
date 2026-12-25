from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from checks import *
clean()
data=Measured(create([rec('Gable-end'),rec('Pitched-roof')]))
for i in range(2):
    v,t=data.parts[i][0]
    d=v[:,2]-2.74-np.minimum(v[:,0],3-v[:,0])*.6
    sl=np.where(d>.00001 if not i else d<-.00001)[0]
    print(i,d.min(),d.max(),len(sl))
    for j in sl[:22]:print(j,v[j].round(6),round(d[j],5))
    other=data.inward(i).overlap(data.inward(1-i))
    print('hit bounds',v[t[[j for j,k in other]]].min((0,1)),v[t[[j for j,k in other]]].max((0,1)))
    print(sorted({data.roots[i].children[0].data.loop_triangles[j].polygon_index for j,k in other})[:30])
