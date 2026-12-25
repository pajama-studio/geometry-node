"""Photographs for Shop Cats. The original actors are read from the retail models."""
from story_stage import *
def bellset(st,ob,tr):
    x,y=tr(7.35,-30.16)
    key='Counter-bell';g=asset(key);button=split_part(g,['Button'])
    scale=(1.01,1.01,.90)
    base=scaled(g.item(st.fg,(x,y,0),rough=.285),scale)
    btn=scaled(button.item(st.fg,(x,y,0),rough=.315),scale)
    base['Source prop']=btn['Source prop']=key
    # Evaluate the real paw over the cap. Contract the spring under the pad.
    z0=8.08*scale[2]
    coords=[];trace=[]
    samples=[(x+q*r*cos(a),y+q*r*sin(a),z0-d)for q,d in [(0.,0.),(.64,0.),(.88,.022),(1.02,.15),(1.03,.35)]for a in np.linspace(0,tau,32,endpoint=False) for r in [scale[0]]]
    faces=[q.vertices[:] for q in ob.data.loop_triangles]
    for t in range(st.s.frame_end):
        st.s.frame_set(t+1)
        if 75<=t<=99:
            vs=data_world(ob)
            bv=BVHTree.FromPolygons(vs.tolist(),faces,all_triangles=True)
            delta=.0
            for u,v,h in samples:
                d=bv.ray_cast((u,v,-.51),(0,0,1),11.2)
                if d[0] is not None:delta=min(delta,d[0].z-h-.009)
        else:delta=0.
        coords.append(delta*.01);trace.append(round(delta*10,4))
    keyed(btn,'location',coords,2)
    print('CAP',[(i,v) for i,v in enumerate(trace) if v],flush=True)
    put(ST/'qa'/'Pip-bell-mm.json',trace)
def breakfast():
    st=Studio('Breakfast',99,.157,'8dbbff',-.39)
    pip,obs=st.play(1,0,-13,3,0,-25)
    friend,other=st.play(20,10,31,5.8,0,-34,at=7,speed=1.12)
    bellset(st,obs['Torso'],tcpt(-13,3,-25))
    st.object('Kibble-bowl',11.75,-26.61,0,-14,1.16,exclude=['Biscuit'])
    alarm(st,(-46,-15.4,0),10,5,56)
    st.object('Bread-counter',0,4,-88,0,(1.46,1,1),paint={elm:'995438'})
    for q in [base for base in st.fg.objects if 'Counter-bell'==base.name]:
        m=q.data.materials[0].copy();q.data.materials[0]=m;m.node_tree.nodes.get('Principled BSDF').inputs['Metallic'].default_value=.67
    g=Model('Glazed kitchen tiles');rr=random.Random(31)
    for j in range(14):
        for i in range(-11,11):
            x=16*(i-.5*(j%2));z=-16+j*8.
            g.cube('Glaze',rr.choice(['365361','436271','436271','416374','3e5d6c']),(x,73.88,z),(15.97,1.66,7.95),.161,q=2)
    g.cube('Grout','b8bfaf',(0,74.77,40),(355,1.6,120),.3,q=1)
    g.cube('Shelf',oak,(0,65,57),(275,16,2),.19,q=2)
    g.cube('Brass edge',brass,(0,56.98,57.37),(274,.27,.54),.084,q=2)
    g.item(st.world,rough=.37)
    for x in [-92,-66,-46,-21,8,39,61,88]:
        st.object('Tea-mug',x,64,58,-12+int(x)%29,1,st.world,paint={pool:'c13e28'} if x%3 else {})
    for key,x,y,a,r in [('Sprig',71,27,34,1.37)]:
        st.object(key,x,y,0,a,r,st.stage)
    st.light('First light',(-98,-44,73),(2,-6,16),24,49,'99cfff',82)
    st.light('Skylight',(31,-97,49),(0,-16,21),10,48,'fff1db',82)
    st.light('Dawn',(61,43,65),(-7,-21,32),37,23,'ffba66',47)
    st.light('Night light',(-18,46,42),(-26,70,12),1.28,49,'ff9e47',4)
    st.light('Passthrough',(29,50,42),(29,71,19),.41,41,'ffb552',4)
    st.shot('Breakfast',(-6,-12,22.4),(-.098,-1,.281),116.5,1.55,74,4.5,(-5,-23,18),91)
    st.shot('Wake-up',(-7,-12,22.4),(.055,-1,.227),115,1.51,75,4.6,(-7,-22,23),54)
    st.shot('Table-for-two',(-7,-12,23.8),(-.239,-1,.385),118,1.48,71,4.5,(-4,-20,19),91)
    st.shot('Wait',(-28,-22,22.7),(.225,-1,.119),57,1.08,75,4.6,(-24,-26,19),56,group='detail')
    st.shot('Ding',(-22,-23,12),(1.094,-1,.13),42,1.7,82,4.8,(-20,-24,10),92,group='detail')
    st.mark(Before_six=0,Is_anyone_up=54,Desk_bell=91,Order_up=99)
    return st.done()

from story_window import window
from story_atlas import reading
from story_dawn import dawn
from story_parcel import parcel
from story_press import play
from story_laundry import laundry
TAKES={'Breakfast':breakfast,'Sunbeam':dawn,'Window':window,'Parcel':parcel,'Play':play,'Reading':reading,'Laundry':laundry}
def loadshoot(key):
    fresh();bpy.ops.wm.open_mainfile(filepath=str(ST/'casts'/(key+'.blend')),load_ui=False,use_scripts=False)
    ctx.view_layer.update()
    return ctx.scene
def run(key,options,frames=None):
    if 'load' in options:s=loadshoot(key)
    else:
        st=TAKES[key]();s=st.s
        if 'save' in options:save(ST/'casts'/(key+'.blend'))
    final='final' in options
    if 'still' in options or final or 'proof' in options:
        for c in sorted([o for o in s.objects if o.type=='CAMERA'],key=lambda c:c.name):
            if frames and c.name not in frames:continue
            s.camera=c;s.frame_set(c['Frame'])
            w=2880 if final else 1112 if 'proof' in options else 784
            h=round(w/c['Aspect'])
            s.render.resolution_x=w;s.render.resolution_y=h
            f=ST/('posters' if final else 'drafts')/(key+'-'+c.name+'.png')
            photo(f,58 if final else 17 if 'proof' in options else 8)
    if 'reel' in options:
        c=bpy.data.objects[key];s.camera=c
        w=1280 if 'large' in options else 896
        s.render.resolution_x=w;s.render.resolution_y=round(w/c['Aspect'])
        s.render.use_persistent_data=True
        folder=ST/'reel'/key;folder.mkdir(exist_ok=True,parents=True)
        for t in (map(int,frames) if frames else range(0,s.frame_end)):
            if (folder/f'{t:04d}.png').exists() and 'force' not in options:continue
            s.frame_set(t+1);photo(folder/f'{t:04d}.png',16 if 'large' in options else 10)
if __name__=='__main__':
    args=sys.argv[sys.argv.index('--')+1:];options=args[0].split('+')
    for key in (args[1].split(',') if args[1]!='all' else TAKES):
        run(key,options,args[2:])
