from proof import *
import acting
original=acting.spread
def show(p,o,raw,vs,extent):
 indices=[]
 def desc(i):return {o.vertex_groups[q.group].name:round(q.weight,4)for q in o.data.vertices[i].groups}
 ords=[desc(j) for j in range(len(vs))]
 original(p,o,raw,vs,extent)
 pose(o.parent,frame(p,5,0))
 co=deformed(o)*100
 hits=detect(o,co.tolist())
 keys=list(dict.fromkeys(a for f,b in hits for a in o.data.loop_triangles[b].vertices))
 for i in keys[::max(1,len(keys)//6)][:5]:print('data',i,raw[i].round(1),vs[i].round(1),co[i].round(1),ords[i],desc(i))
acting.spread=show
p=profile(4);fresh();obs=make_cat(p);r=bind(p,obs);fitted(p,r,obs)
