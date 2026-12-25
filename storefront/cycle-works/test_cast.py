import os,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from actors import *
from shells import *
from hands import zone

def place():
    clean()
    roots={}
    for code,fun,loc,ang in scene_spec():
        b=fun(Builder())
        root=put(col(code),code,None,loc)
        root.rotation_euler.z=ang
        root['wh_code']=code
        roots[code]=root
        put_layers(root.users_collection[0],root,code,anchored(b,code))
        if code in ACTORS:hand_groups(root)
    ctx.view_layer.update()
    return roots

def surfaces(root,force_world=True):
    for o in root.children:
        if o.type=='MESH':yield o['wh_layer'],o.data,o.matrix_world if force_world else o.matrix_local
def summary(roots):
    scene={}
    for key,root in roots.items():
        print('MODEL',key,flush=True)
        g=Audit(surfaces(root),False)
        print('geometry',len(g.pts),len(g.fs),g.bounds)
        scene[key]=g
        if g.human:
            for n,m in g.hits:
                if {n,m}=={'Footwear','Trousers'} or {n,m}=={'Face','Hair and headwear'}:continue
                print(' touch',n,m,len(g.hits[n,m]))
                if {n,m}=={'Face','Sleeves'}:print('   TX',*(g.desc(v) for v in g.hits[n,m][0]))
    for j,(k,g) in enumerate(scene.items()):
        for h,u in list(scene.items())[j+1:]:
            hits=g.collisions(u)
            if hits:print(k,h,'overlap',Counter((a[0],b[0]) for a,b in hits))
    return scene

def hand_distance(roots):
    for name,layer,other,what,mp in [
       ('Mae','Right hand','Service-Bell','Bell','Seal'),('Mae','Right hand','Service-Bell','Handlebar',None),
       ('Mae','Left hand','Mae','Face',None),('Mae','Left hand','Mae','Hair and headwear',None),
       ('Otis','Right hand','Socket-ratchet','Handle',None),('Otis','Left hand','Service-Bell','Rear guard',None),
       ('Otis','Left hand','Service-Bell','Rear wheel',None)]:
        o=next(o for o in roots[name].children if o.get('wh_layer')==layer)
        obj=next(o for o in roots[other].children if o.get('wh_layer')==what)
        me=obj.data
        st=tree([obj.matrix_world@v.co for v in me.vertices],[tuple(t.vertices) for t in me.loop_triangles if not mp or me.materials[t.material_index].name.endswith(' '+mp)])
        print(name,layer,what,flush=True)
        for group in o.vertex_groups:
            if group.name in ('Nails','Forearm'):continue
            pts=[o.matrix_world@v.co for v in o.data.vertices if group.index in [g.group for g in v.groups]]
            distances=[]
            for p in pts:
                q,n,_,d=st.find_nearest(p)
                sign=1 if n.dot(p-q)>0 else -1
                distances.append((sign*d,at(p),at(q)))
            d,p,q=min(distances,key=lambda row:abs(row[0]))
            if d<.09:print(group.name,round(1000*d,3),p,q,"min",round(1000*min(distances)[0],3))

def pilot(roots):
    v=(.517,.038,.776)
    studio(v,(2.1,-6,2.1),3.53,-.0001,'Paper',1280,885)
    ctx.view_layer.update()
    render('People-1',10)
    camera(v,(-2.44,5,2.3),3.612,1176,805)
    render('People-2',9)
    for k,t,d,span in [('Press',(.938,.271,1.40),(.7,-1.56,1.5),.606),('Ear',(1.229,.628,1.434),(1.66,-2.16,.48),.794),
          ('Grip',(-.168,-.198,.559),(.07,-3,-.36),.658),('Rest',(-.138,0,.927),(-.28,2.,1.1),.689),
          ('Otis',(-.535,-.311,.739),(4.35,-2.93,1.19),1.877)]:
        camera(t,d,span,930,771);render('Test-'+k,10)
if __name__=='__main__':
    roots=place()
    summary(roots)
    hand_distance(roots)
    if sys.argv[-1]!='quick':pilot(roots)

