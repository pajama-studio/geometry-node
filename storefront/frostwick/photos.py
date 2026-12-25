from pathlib import Path
import os,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from opened import *
args=sys.argv[sys.argv.index('--')+1:]
folder=WORK/'press';folder.mkdir(exist_ok=True)
def shot(name,key,t=None,d=None,span=0,w=1376,h=1070,f=1,roof=False):
    if args and name[:2] not in args:return
    path=folder/(name+'.png')
    if path.exists():return
    native(key,False)
    if t:camera(t,d,span,w,h)
    ctx.scene.frame_set(f)
    if roof:
        for o in ctx.scene.objects:
            if o.get('fw_layer')=='Roof' or o.type=='LIGHT' and o.parent:o.hide_render=True
    ctx.view_layer.update()
    if name[:2] not in ('01','03'):
        side=1032 if name[:2] in ('04','05','08','09','07','02','10') else 856
        h=round(side*h/w);w=side
        ctx.scene.cycles.max_bounces=5
        ctx.scene.cycles.diffuse_bounces=2
    render(name,9 if name[:2] in ('01','03') else 5,folder,w,h)
    (folder/(name+'.json')).write_text(json.dumps(dict(source=key,scene_sha=sha(path_for(key)),frame=f,hide_roofs=roof,target=t,view=d,span=span,width=w,height=h,render_sha=sha(path))))
a,b=BLOCKS
shot('01-Frostwick',a,(13.44,10.523,2.38),(4.23,-17.6,6.947),10.69,1260,1000,25)
shot('02-Carousel','Birdsong',(0,0,1.91),(3,-12,3.884),6.064,1160,1160,18)
shot('03-Toyworks',a,(13.522,12.236,2.971),(1.86,-24,9.872),18.75,1632,918,31)
shot('04-Carol',a)
shot('05-Lantern',b)
shot('06-Birdsong','Birdsong',f=25)
shot('07-Makers','Paint-Bench')
shot('08-Kit','Library',(11.5,9.29,1.8),(1.61,-18,54),49.2)
shot('09-Interior',a,(13.531,18.103,1.47),(2.21,-6.01,17.482),11.587,1360,1040,31,True)
shot('10-Rear',a,(13.5,13.46,2.463),(-15,29,14.333),37.23,1392,1032)
shot('11-Truck','Paint-Bench',(.511,-.342,1.041),(-4.989,-7.497,3.038),1.435,1200,942)
shot('12-Paint','Paint-Bench',(-1.133,-.374,.951),(.618,-7.426,2.769),1.188,1200,942)
shot('13-Workshop',a,(13.52,16.03,4.143),(3.324,-13.52,4.221),13.087,1336,1072)
shot('14-Boxes',a,(16.031,13.379,.541),(.302,-2.835,4.924),2.756,1192,900)
for i,(count,tone,canopy) in enumerate([(4,'SCARLET',True),(8,'SPRUCE',True),(6,'MIDNIGHT',False)]):
    n=str(15+i)+'-Preset'
    if args and n[:2] not in args:continue
    clean();register()
    bpy.ops.mesh.frostwick_carousel(count=str(count),preset=tone,cap=canopy,motion=False)
    studio((0,0,1.787),(4,-14,4.6),7.128)
    render(n,7,folder,1024,789)
    unregister()
if 'clip' in args:
    folder=WORK/'motion'
    folder.mkdir(exist_ok=True)
    native('Birdsong',False)
    camera((0,0,1.823),(4,-14,4.7),7.375,640,480)
    ctx.scene.cycles.max_bounces=4
    ctx.scene.cycles.diffuse_bounces=2
    ctx.scene.render.use_persistent_data=True
    for n in range(64):
        if (folder/('%03d.png'%n)).is_file():continue
        ctx.scene.frame_set(1+3*n)
        render('%03d'%n,4,folder,640,480)

