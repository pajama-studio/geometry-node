from acting import *
from defects import *
def deformed(ob,graph=None):
    graph=graph or ctx.evaluated_depsgraph_get()
    ev=ob.evaluated_get(graph);me=ev.data
    vs=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',vs)
    return vs.reshape(-1,3)
def perform(p,root,k,f,rests=None):
    pose(root,frame(p,k,f),rests)
def check(p,root,k,f,obs,rests):
    perform(p,root,k,f,rests);vs=deformed(obs[0])
    bad=detect(obs[0],vs.tolist())
    part=deformed(obs[1]);bt=detect(obs[1],part.tolist())
    print(k,f,'body/tail cross',len(bad),len(bt),'min',round(vs[:,2].min()*100,4),round(part[:,2].min()*100,3),[(round(x*100,1),round(y*100,1),round(z*100,1)) for x,y,z in [vs[obs[0].data.loop_triangles[a].vertices[0]]for a,b in bad[::max(1,len(bad)//3)]][:3]],flush=True)
if __name__=='__main__':
    args=sys.argv[sys.argv.index('--')+1:]
    p=profile(int(args[0]));s=fresh();obs=cat_objects(p);root=bind(p,obs);fitted(p,root,obs);rests=FKbind(root)
    lights(color='e5d8bf')
    for shot in args[2:]:
     k,f=map(int,shot.split('-'))
     check(p,root,k,f,obs,rests)
     for letter,angle in [('a',(.927,-1,.19)),('b',(1,-.056,.104)),('c',(0,-1,.09)),('d',(-.654,1,.16)),('e',(-1,-.53,.27))]:
      if letter in args[1]:
       cam((0,-.021,.241*p.h),angle,.836 if letter!='c' else .635,502,398 if letter!='c' else 491)
       photo(W/'study'/f'act-{p.code}-{k:02d}-{f:03d}{letter}.png',6)
