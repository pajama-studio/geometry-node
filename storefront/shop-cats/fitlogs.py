from foldstudy import *
p=profile(int(sys.argv[-1]));fresh();obs=cat_objects(p);root=bind(p,obs);fitted(p,root,obs)
rests=FKbind(root);pose(root,fold_frame(p,5,0,None),rests);o=obs[0];vs=deformed(o)*100
from collections import Counter
me=o.data;raw=np.array([v.co[:]for v in me.vertices])*100
normals=np.array([q.normal[:]for q in o.evaluated_get(ctx.evaluated_depsgraph_get()).data.vertices])
mask=(raw[:,1]>2)&(raw[:,0]>1)&(raw[:,2]>1)&(vs[:,2]<13)
es=np.array([e.vertices[:]for e in me.edges])
score=np.linalg.norm(normals[es[:,0]]-normals[es[:,1]],axis=1)
rank=np.argsort(-(score*mask[es[:,0]]*mask[es[:,1]]))
for ei in rank[:5]:
  a,b=es[ei];print(round(score[ei],3),'edge',a,b,'raw',raw[a].round(2),raw[b].round(2),'final',vs[a].round(2),vs[b].round(2),'normal',normals[a].round(2),normals[b].round(2))
print('outer by z')
for z in np.arange(4,19,.65):
 for y in (8,13,18):
    ids=np.where((raw[:,2]>z-.4)&(raw[:,2]<z+.4)&(abs(raw[:,1]-y)<1.1)&(raw[:,0]>3))[0]
    if len(ids)==0:continue
    i=ids[np.argmax(raw[ids,0])]
    weight={o.vertex_groups[w.group].name:round(w.weight,2)for w in me.vertices[i].groups}
    print('cut',y,i,raw[i].round(1),vs[i].round(1),weight)

