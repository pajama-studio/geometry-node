"""Shop Cats, one day. Separate production for stills, using the released actors and motion.
Dimensions on set are centimetres. Blender geometry is in metres. No paid cat is modified on disk.
"""
from scenes import *
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
import random
ST=W/'stories'
for folder in ('qa','casts','drafts','posters','reel','originals','check'):(ST/folder).mkdir(exist_ok=True,parents=True)
cm=lambda xyz: V3(xyz)*.01
def scaled(o,scale):
    o.scale=(scale,)*3 if type(scale) in (float,int) else scale
    return o
def data_world(o):
    dep=ctx.evaluated_depsgraph_get()
    matrix=np.array(o.evaluated_get(dep).matrix_world)
    return (deformed(o,dep)@matrix[:3,:3].T+matrix[:3,3])*100.
def tcpt(x,y,a):
    return lambda u,v:(x+u*cos(radians(a))-v*sin(radians(a)),y+u*sin(radians(a))+v*cos(radians(a)))
def smooth_keys(o,name,values):
    for t,v in values:
        setattr(o,name,v)
        o.keyframe_insert(data_path=name,frame=t+1)
def unlit(o,tone,power):
    mat=bpy.data.materials.new(o.name+' luminance');mat.use_nodes=True;nt=mat.node_tree
    lamp=nt.nodes.new('ShaderNodeEmission');lamp.inputs['Color'].default_value=(*rgb(tone),1.)
    lamp.inputs['Strength'].default_value=power
    nt.links.new(lamp.outputs[0],nt.nodes.get('Material Output').inputs[0]);o.data.materials[0]=mat
    return o
def glass(o,tone='c2e0ee',weight=.25,rough=.091,ior=1.43,transparent=False):
    m=bpy.data.materials.new(o.name+' window');m.use_nodes=True;nt=m.node_tree
    m.use_backface_culling=False
    p=nt.nodes.get('Principled BSDF')
    p.inputs['Base Color'].default_value=(*rgb(tone),1.)
    p.inputs['Roughness'].default_value=rough
    p.inputs['Transmission Weight'].default_value=1.
    p.inputs['IOR'].default_value=ior
    b=nt.nodes.new('ShaderNodeBsdfTransparent')
    a=nt.nodes.new('ShaderNodeMixShader')
    nt.links.new(b.outputs[0],a.inputs[1]);nt.links.new(p.outputs[0],a.inputs[2])
    a.inputs[0].default_value=weight
    if transparent:
        p.inputs['Transmission Weight'].default_value=.0
        p.inputs['Base Color'].default_value=(.025,.03,.03,1)
        b.inputs[0].default_value=(.99,.995,1,1)
        p.inputs['Specular IOR Level'].default_value=.73
    nt.links.new(a.outputs[0],nt.nodes.get('Material Output').inputs[0]);o.data.materials[0]=m
    return o
def split_part(g,names,copy=False):
    other=Model(g.name+' / '+names[0])
    if not copy: keep=Model(g.name)
    for nm,a,b,f,k in g.pieces:
        h=other if nm in names else (None if copy else keep)
        if not h:continue
        d=len(h.v);m=len(h.f)
        for j in range(a,b):h.add(g.v[j],tone=g.tone[j])
        h.f.extend([tuple(q-a+d for q in fc)for fc in g.f[f:k]])
        h.pieces.append((nm,d,len(h.v),m,len(h.f)))
    if not copy:g.__dict__.update(keep.__dict__)
    return other
class Studio:
    def __init__(self,label,duration,daylight=.36,sky='d7e6ff',exposure=.0):
        s=fresh();self.s=s;s.name=label;s.render.fps=24
        s.frame_start=1;s.frame_end=duration+1;s.render.film_transparent=False
        s.render.image_settings.color_mode='RGB';s.render.image_settings.color_depth='8'
        s.cycles.max_bounces=7;s.cycles.diffuse_bounces=3;s.cycles.glossy_bounces=4;s.cycles.transparent_max_bounces=14
        s.cycles.transmission_bounces=8;s.cycles.sample_clamp_indirect=3.
        s.cycles.use_adaptive_sampling=True;s.cycles.adaptive_threshold=.024
        s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=exposure
        self.cats={};self.props=[];self.keys=[];self.shots=[];self.targets=[]
        self.fg=col('21   ·   Action props')
        self.stage=col('31   ·   Set')
        self.world=col('32   ·   Background')
        self.pract=col('41   ·   Available light')
        self.lens=col('51   ·   Coverage')
        w=bpy.data.worlds.new('Sky');w.use_nodes=True;s.world=w;b=w.node_tree.nodes['Background']
        b.inputs[0].default_value=(*rgb(sky),1);b.inputs[1].default_value=daylight
    def play(self,i,k,x,y,z=0,yaw=0,at=0,speed=1,offset=0):
        # Append native data and key times only. Skinning and motion are those in the released ZIP.
        p=profile(i)
        with bpy.data.libraries.load(str(K/'Blender'/(p.label+'.blend')),link=False) as (src,dst):
            dst.collections=[p.label];dst.actions=[CLIPS[k][0]]
        orig=dst.collections[0];self.s.collection.children.link(orig)
        root=next(o for o in orig.all_objects if o.type=='ARMATURE')
        action=dst.actions[0]
        ad=assign(root,action)
        for tr in ad.nla_tracks:tr.mute=True
        if at!=0 or speed!=1 or offset:
            for fc in action.layers[0].strips[0].channelbags[0].fcurves:
                for kp in fc.keyframe_points:kp.co.x=(kp.co.x-1-offset)/speed+at+1
                fc.update()
        root.location=cm((x,y,z));root.rotation_euler.z=radians(yaw)
        root['Performance']=CLIPS[k][0];root['Cast number']=i;root['At']=at;root['Rate']=speed;root['Offset']=offset
        obs={}
        for o in orig.all_objects:
            if o.type=='MESH':
                key=o.get('Part',o.name.split('.0')[0]);obs[key]=o;o['Cast']=p.label
        self.cats[p.label]=(root,obs);self.s.frame_set(1)
        return root,obs
    def object(self,key,x=0,y=0,z=0,a=0,size=1,layer=None,exclude=(),paint=None):
        c=layer or self.fg
        g=asset(key)
        if exclude:split_part(g,exclude)
        if paint:g.tone=[paint.get(t,t) for t in g.tone]
        o=scaled(g.item(c,(x,y,z),a,ASSETS[key][1]),size)
        self.props.append(o);o['Source prop']=key
        return o
    def light(self,name,position,target,power,width,tone='ffdfba',height=0,kind='AREA',beam=60):
        la=bpy.data.lights.new(name,kind);la.energy=power;la.color=rgb(tone)
        if kind=='AREA':
            la.shape='DISK' if not height else 'RECTANGLE';la.size=width*.01
            if height:la.size_y=height*.01
        if kind=='SUN':la.angle=radians(width)
        if kind in ['SPOT','POINT']:la.shadow_soft_size=width*.01
        if kind=='SPOT':la.spot_size=radians(beam);la.spot_blend=.57
        o=new(self.pract,name,la);o.location=cm(position)
        o.rotation_euler=(cm(target)-o.location).to_track_quat('-Z','Y').to_euler()
        return o
    def shot(self,name,at,towards,span,ratio=1.6,lens=70,aperture=5.6,focus=None,t=0,must=None,group='master'):
        o=new(self.lens,name,bpy.data.cameras.new(name));dt=o.data
        v=V3(towards).normalized();dt.type='PERSP';dt.lens=lens;dt.sensor_width=36
        dt.clip_start=.004;dt.clip_end=80.;dt.sensor_fit='HORIZONTAL'
        o.location=cm(at)+v*(span*lens/3600.)
        o.rotation_euler=(-v).to_track_quat('-Z','Y').to_euler()
        dt.dof.use_dof=bool(aperture)
        if aperture:
            dt.dof.aperture_fstop=aperture;dt.dof.aperture_blades=9
            dt.dof.focus_distance=max(.03,v.dot(o.location-cm(focus or at)))
        o['Aspect']=ratio;o['Frame']=t+1;o['targets']=must or '';o['Section']=group
        self.shots.append(o);self.s.camera=self.shots[0];return o
    def mark(self,**marks):
        for name,t in marks.items():self.s.timeline_markers.new(name.replace('_',' '),frame=t+1)
    def line(self,name,brick,pos,size,r=.37,rot=None,dest=None,rough=.62):
        g=Model(name);g.cube(name,brick,(0,0,0),size,r,rot)
        return g.item(dest or self.stage,pos,rough=rough)
    def practical(self,name,pos,hue,power,radius):
        g=Model(name);g.pod(name,hue,(0,0,0),(radius,)*3,seg=12,bands=8)
        o=unlit(g.item(self.pract,pos),hue,power);o.visible_shadow=False
        return o
    def done(self):
        self.s.frame_set(self.shots[0]['Frame'])
        self.s.camera=self.shots[0]
        self.s.render.resolution_x=1920;self.s.render.resolution_y=round(1920/self.shots[0]['Aspect'])
        self.s.render.filepath='//Images/'+self.s.name+'.png'
        self.s.cycles.samples=48;self.s.cycles.device='CPU'
        for mat in bpy.data.materials:
            if mat.users==0:bpy.data.materials.remove(mat)
        for a in list(bpy.data.actions):
            if a.users<=int(a.use_fake_user):bpy.data.actions.remove(a)
        fixcolors()
        return self
def bookwall(st,x0=-140,y=75,z=0,n=3,tint='32635d',grain='9a5832',seed=4):
    rng=random.Random(seed);g=Model('Narrow bookcase')
    for j in range(n+1):
        h=z+j*37.5
        g.cube('Shelf',grain,(x0+146,y,h),(292,28,3),.32,q=2)
        g.cube('Lip','cf935e',(x0+146,y-13.57,h+.46),(292.4,2.2,.74),.22,q=2)
        if j==n:break
        x=x0+1
        while x<x0+287:
            a=rng.uniform(3.22,6.9);b=rng.uniform(18.,31.);c=rng.choice(['9a3e34','db9942','f8ce7c','3b6060','237979','ad5538','f1d69d','50566e','7b6b57','476b82','3a4f5f'])
            yy=y-rng.uniform(-.83,1.44)
            g.cube('Binding',c,(x+a*.5,yy,h+b*.5+1.52),(a,21,b),.47,q=2)
            if rng.random()<.85:
                for z1 in [b-2.2,b-3.14,3.2]:
                    g.cube('Gilt','e8b770',(x+a*.5,yy-10.5,h+1.54+z1),(a-.8,.098,.3),.04,q=1)
            if rng.random()<.63:
                g.cube('Label','eee3c0',(x+a*.5,yy-10.59,h+1.51+b*.6),(a*.71,.22,4),.065,q=1)
            x+=a+rng.uniform(.041,.415)
    g.cube('Back',tint,(x0+146,y+15,z+n*18.75),(292,2.52,n*37.5),.23,q=1)
    return g.item(st.world)
def muntins(st,pos,width,height,angle=0,colour='ffebc7',step=13):
    g=Model('Shutters at dawn')
    for i in range(int(height/step)+1):
        g.cube('Blade',colour,(0,0,i*step-height/2),(width,2.94,2.2),.28,aim(x=-9),q=2)
    for i in [-1,1]:g.cube('Ribbon',colour,(width*.353*i,0,0),(2.07,2.61,height+1.42),.3,q=2)
    return g.item(st.world,pos,angle)
def alarm(st,position,angle,hr=5.,minute=56.,colour='c34932'):
    g=Model('Twin bell clock')
    c='314649';d='f3ca76'
    for side in [-1,1]:
        g.cord('Foot',c,[(side*4.99,0,.02),(side*3.31,0,4.77)],.616,(0,1,0))
        g.pod('Rubber',c,(side*4.99,0,.31),(.958,1.38,.31))
        g.cord('Stem',d,[(side*3.93,0,14.34),(side*6.37,0,18.74)],.26,(0,1,0))
        g.lathe('Bell',colour,(side*5.41,0,16.94),[(-.76,3.57),(-.33,3.74),(.32,3.62),(1.25,3.17),(1.79,2.4),(2.27,.98),(2.28,.5)],aim(y=side*29),seg=36)
        g.pod('Nut',d,(side*6.52,0,18.98),(.54,.52,.56))
    g.lathe('Case',colour,(0,0,9.3),[(-2.95,6.86),(-2.73,7.55),(-2.42,7.79),(2.22,7.79),(2.58,7.64),(2.74,7.29),(2.74,6.97),(2.56,6.81)],aim(x=90),seg=72)
    g.lathe('Face',milk,(0,0,9.3),[(2.62,6.85),(2.73,6.85)],aim(x=90),seg=72)
    g.loop('Bezel',d,(0,-2.742,9.3),6.853,.171,aim(x=90))
    for i in range(60):
        r=6.08 if i%5==0 else 6.35;a=-i*6
        g.cube('Hour' if i%5==0 else 'Minute',c,(r*sin(-radians(a)),-2.755,9.3+r*cos(radians(a))),(.37 if i%5==0 else .105,.091,1.13 if i%5==0 else .33),.045,aim(y=-a),q=1)
    for a,r,b,y,colr in [((hr+minute/60.)*30,3.8,.556,-2.878,c),(minute*6,5.41,.362,-3.024,c),(112,5.8,.126,-3.18,clay)]:
        g.cube('Hand',colr,((r/2-.44)*sin(radians(a)),y,9.3+(r/2-.44)*cos(radians(a))),(b,.244,r+.88),.094,aim(y=a))
    g.pod('Pivot',d,(0,-3.35,9.3),(.505,.325,.505))
    g.cord('Clapper',d,[(0,0,16.6),(0,0,18.61)],.188)
    g.cube('Hammer',c,(0,0,18.66),(2.86,.885,1.27),.38)
    g.cord('Handle',d,[(4.3*cos(a),0,17.05+3.64*sin(a))for a in np.linspace(.17,pi-.17,23)],.215,(0,1,0))
    return g.item(st.fg,position,angle,.37)
def litlamp(st,x,y,z,a,size=1.,power=1.75):
    tr=tcpt(x,y,a)
    o=st.object('Reading-lamp',x,y,z,a,size,exclude=['Bulb'])
    X,Y=tr(0,-13.33*size);Z=z+27.05*size
    light=Model('Lamp light');light.pod('Bulb','fff2de',(0,0,0),(3.65,3.65,4.55))
    lamp=scaled(light.item(st.fg,(X,Y,Z)),size)
    unlit(lamp,'ffcd89',4.22);lamp.visible_shadow=False
    st.light('Reading by lamplight',(X,Y,Z-4*size),(X,Y,0),power,3.66*size,'ffce89',kind='POINT')
    return o
def surface(st,name='Walnut boards',tone=('c48a53','b67a47','c78651','bc7844'),y=-77,z=0,width=16,count=13,angle=0,l=372,seed=4):
    g=Model(name);r=random.Random(seed)
    for i in range(count):
        g.cube('Plank',r.choice(tone),(0,y+i*width,-1.33),(l,width-.043,2.66),.092,q=2)
    return g.item(st.stage,(0,0,z),angle)

