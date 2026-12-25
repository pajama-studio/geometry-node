"""New shots directly from the released Blender file. Never write into the buyer file."""
import sys,os,math,time
from pathlib import Path
base=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/'block'))
from views import bpy,ctx,eye,gpu,Vector
P=Path(os.environ['LAUNCH'])/'Quayside'/'Studio'
P.mkdir(exist_ok=True,parents=True)
def open_scene(n):
    bpy.ops.wm.open_mainfile(filepath=str(Path(os.environ['BLOCK'])/'Quayside-Block'/'Scenes'/f'{n}.blend'),load_ui=False,use_scripts=False)
    s=ctx.scene
    gpu(s)
    s.render.use_persistent_data=True
    s.render.image_settings.file_format='PNG'
    s.render.image_settings.color_mode='RGB'
    s.render.resolution_percentage=100
    return s
def shoot(s,name,target,delta,scale,width,height,samples):
    t=time.time()
    eye(s.camera,target,delta,scale)
    s.render.resolution_x=width
    s.render.resolution_y=height
    s.cycles.samples=samples
    s.render.filepath=str(P/(name+'.png'))
    bpy.ops.render.render(write_still=True)
    print('DONE',name,round(time.time()-t,2),flush=True)
def light(s,mode):
    if mode=='dusk':
        s.world.node_tree.nodes['Background'].inputs[0].default_value=(.34,.58,1.0,1)
        s.world.node_tree.nodes['Background'].inputs[1].default_value=.228
        s.view_settings.exposure=.55
        for lamp in s.objects:
            if lamp.type!='LIGHT':continue
            if lamp.data.type=='SUN':
                lamp.data.energy=1.89
                lamp.data.color=(1,.533,.252)
                lamp.rotation_euler=(-Vector((-1,.02,.53))).to_track_quat('-Z','Y').to_euler()
            if lamp.data.type=='AREA':
                lamp.data.energy*=.405
                lamp.data.color=(.37,.65,1)
            if lamp.data.type=='POINT':lamp.data.energy*=1.74
    elif mode=='blue':
        s.world.node_tree.nodes['Background'].inputs[0].default_value=(.25,.49,1,1)
        s.world.node_tree.nodes['Background'].inputs[1].default_value=.128
        s.view_settings.exposure=.745
        for lamp in s.objects:
            if lamp.type!='LIGHT':continue
            if lamp.data.type=='SUN':
                lamp.data.energy=.49
                lamp.data.color=(.66,.79,1)
            if lamp.data.type=='AREA':
                lamp.data.energy*=.245
                lamp.data.color=(.41,.61,1)
            if lamp.data.type=='POINT':lamp.data.energy*=2.32
def run():
    presets=[
        ('Front', (3.96,3.44,3.34),(-13,-20,10.5),18.35,1260,1000),
        ('Lane', (4.39,4.08,3.06),(-14,-20,14.61),23.62,1260,1000),
        ('Close', (3.,3.,3.36),(-16,-19,9.62),12.05,1260,1000),
        ('Village', (11.9,10.5,1.37),(-20,-29,21),40.72,1260,1000),
        ('Wide', (6.57,4.17,3.22),(-14,-20,10.6),28.77,2352,1008),
        ('Social', (5.47,4.03,3.31),(-14,-20,10.6),24.17,1680,882),
        ('Bird', (12.4,11.94,1.77),(-25,-34,31.23),47.388,1260,1000),
        ('Portrait', (3.145,2.89,3.18),(-16,-18,7.76),11.3,960,1200),
        ('Vista', (6.25,5.1,3.16),(-14,-20,14.51),22.16,1680,930)
    ]
    for mode in os.environ.get('LIGHT','sun dusk blue').split():
        s=open_scene('Block-A')
        light(s,mode)
        for key,t,d,a,w,h in presets:
            if os.environ.get('SHOT') and key not in os.environ['SHOT'].split():continue
            if os.environ.get('PROOF'):
                h=round(h*585/w);w=585
                key='proof-'+key
                count=6
            else:count=int(os.environ.get('N','26'))
            shoot(s,key+'-'+mode,t,d,a,w,h,count)
if __name__=='__main__':run()
