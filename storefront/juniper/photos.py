from pathlib import Path
import sys,os
sys.path.insert(0,str(Path(__file__).parent))
from layout import *
from hashlib import sha256
arg=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
small='proof' in arg
folder=STAGE if small else WORK/'press'
folder.mkdir(exist_ok=True)
views={}
def shot(key,name,pt=None,delta=None,span=None,w=1840,h=1280,frame=1,hide=False):
    if arg and name not in arg and 'all' not in arg:return
    f=KIT/'Scenes'/(key+'.blend')
    bpy.ops.wm.open_mainfile(filepath=str(f),load_ui=False,use_scripts=False)
    if pt:camera(pt,delta,span,w,h)
    if name[:2] in ['01','02','03','12','13','21']:
        for ob in ctx.scene.objects:
            if ob.parent and ob.parent.get('jl_code') in ['Postbox','Semaphore','Bollard','Border']+(['Shade-tree','Park-bench','Street-lamp'] if name[:2]=='13' else []):ob.hide_render=True
    if hide:
        for ob in ctx.scene.objects:
            if ob.get('jl_layer')=='Roof' or ob.type=='LIGHT' and ob.parent:ob.hide_render=True
    ctx.scene.frame_set(frame)
    ctx.view_layer.update()
    s=ctx.scene;w=s.render.resolution_x;h=s.render.resolution_y
    if small:h=round(h*810/w);w=810
    render(name,5 if small else 18,folder,w,h)
    views[name]=dict(source=key,blend_sha=sha256(f.read_bytes()).hexdigest(),frame=frame,roof_hidden=hide,
        target=pt,delta=delta,span=span,w=w,h=h,png=sha256((folder/(name+'.png')).read_bytes()).hexdigest())
k='Morning-Milk'
shot(k,'01-Itch',(13.738,3.69,1.656),(6.43,-11.84,4.77),7.832,1260,1000,460)
shot(k,'02-Square',(13.71,3.58,1.498),(4.41,-9.41,3.992),6.571,1480,1480,460)
shot(k,'03-Wide',(12.07,4.251,1.731),(5.262,-14.93,5.87),13.187,2208,1242,462)
shot(k,'04-Morning')
shot('Evening-Post','05-Evening')
shot('Platform-One','06-Halt')
shot('Last-Bell','07-Crew')
shot('Library','08-Library')
shot(k,'09-Courtyard',(13.5,13.51,1.091),(3,-8,35),34.08,1800,1550,88,True)
shot(k,'10-Tickets',(12.893,8.386,.82),(-2.3,-5,10.65),10.487,1712,1402,103,True)
shot(k,'11-Platform',(13.812,5.13,1.515),(2.83,-15.54,3.967),10.37,1920,1222,99)
shot(k,'12-Pine',(16.72,3.112,1.237),(5.047,-7.128,3.3),4.926,1710,1260,4)
shot(k,'13-Departure',(22.35,5.105,1.184),(10.652,-7.542,6.43),11.67,1700,1136,56)
shot(k,'14-Rear',(13.5,13.5,2.87),(-21,29,14.372),36.58,1840,1340,221)
shot(k,'15-Clock',(13.508,9.00,5.322),(5,-9,3.01),6.752,1600,1240)
shot('Last-Bell','16-Lantern',(-.752,-.421,.886),(-2.822,-7.922,2.408),1.221,1500,1260)
shot('Last-Bell','17-Sheet',(.636,-.365,.91),(2.27,-7.92,3.751),1.399,1500,1260)
shot('Last-Bell','18-Reverse',(0,0,.84),(-3,10,2.41),4.435,1560,1280)
shot(k,'19-Straight',(13.501,13.5,.18),(0,0,44),50.013,1560,1560)
shot('Evening-Post','20-Plan',(13.501,13.5,.18),(0,0,44),50.013,1560,1560)
shot(k,'21-Guard',(14.46,4.883,1.304),(3.151,-9.833,3.469),3.861,1440,1220,68)
for i,stock in enumerate(['MILK','POST','FAIR']):
    name=str(22+i)+'-'+stock
    if arg and name not in arg and 'all' not in arg:continue
    clean()
    register()
    try:assert bpy.ops.mesh.juniper_train(rake=stock,long=4,high=1,radius='6',frames=480)=={'FINISHED'}
    finally:unregister()
    ctx.scene.frame_set(34)
    studio((12.344,.227,1.066),(2.475,-11.39,3.338),13.492,-.004,'WarmPaper',1770,669)
    render(name,5 if small else 16,folder,810 if small else 1770,307 if small else 669)
    views[name]=dict(generated=True,parameters=[stock,4,1,6,480],frame=34,png=sha256((folder/(name+'.png')).read_bytes()).hexdigest())
if not small:
    out=CHECK/'Gallery.json'
    d=json.loads(out.read_text()) if out.exists() else {}
    out.write_text(json.dumps({**d,**views},indent=2))

