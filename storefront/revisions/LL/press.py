"""Produce the shop, documentation and assembly views from the native delivery scenes."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from district import *
opts=set(sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else [])
preview='draft' in opts
folder=WORK/('draft' if preview else 'press')
folder.mkdir(exist_ok=True)
wanted=opts-{'draft','keep','cpu'}
def requested(*k):return not wanted or any(x in wanted for x in k)
def need(label):return 'keep' not in opts or not (folder/(label+'.png')).exists()
def shot(label,target=None,delta=None,span=0,w=2048,h=1536,s=24,lens=0,blur=0,exposure=0.0):
    if not need(label):return
    scene=ctx.scene
    cam=scene.camera
    if target is not None:camera(target,delta,span,w,h,lens or None)
    else:w,h=scene.render.resolution_x,scene.render.resolution_y
    if preview:
        factor=min(1,850/w,690/h)
        w,h=round(w*factor),round(h*factor)
    cam.data.dof.use_dof=bool(blur)
    if blur:
        cam.data.dof.focus_distance=Vector(delta).length
        cam.data.dof.aperture_fstop=blur
        cam.data.dof.aperture_blades=9
    scene.view_settings.exposure=exposure
    render(label,6 if preview else s,folder,w,h)
def load(k):
    bpy.ops.wm.open_mainfile(filepath=str(path(k,'blend')),load_ui=False,use_scripts=False)
    ctx.view_layer.update()
    return [o for o in ctx.scene.objects if 'll_code' in o]
def cut(roof=False,upper=False):
    for g in bpy.data.collections:
        if g.name.endswith(' | Roof'):g.hide_render=roof
        if g.name.endswith(' | Upper level'):g.hide_render=upper
def frame(label,obs,eye,w=1800,h=1560,gap=1.072,s=23):
    shot(label,*framing(bounds_of(obs),eye,w/h,gap),w,h,s)
def window(label,aim,eye,span,w=1900,h=1425,s=26,blur=0,exposure=.035):
    # Orthographic detail with the supplied physical width.
    shot(label,aim,Vector(eye).normalized()*max(1.38*span,8.),span,w,h,s,blur=blur,exposure=exposure)
def close(label,aim,vector,w=2100,h=1575,s=31,lens=64,blur=2.9,exposure=.035):
    shot(label,aim,vector,0,w,h,s,lens,blur,exposure)
def front(k):
    obs=load(k)
    shot('Set-'+k)
def rear(k):
    obs=load(k)
    eye={'Railway':(-.441,1.661,.837),'Photo':(-.774,1.492,.693),'Books':(-.71,1.272,.736),
        'Mill':(.793,1.39,.846),'Glasshouse':(-.826,1.388,.663),'Common':(-.671,1.294,1.036)}.get(k,(-.847,1.632,.817))
    frame('Rear-'+k,obs,eye,1728,1344,1.063,17)

INSIDE={
 'Railway':((6.,3.066,1.337),(.114,-.471,1.641),15.26,2120,1376),
 'Post':((4.511,4.369,1.337),(-.126,-.524,1.898),12.709,1810,1680),
 'Books':((3.01,4.548,1.53),(.094,-.533,1.818),9.551,1664,1872),
 'Glasshouse':((6.028,4.59,1.236),(.171,-.597,1.988),16.171,2100,1670),
 'Mill':((5.853,4.366,1.504),(.203,-.705,2.416),16.421,2048,1728),
 'Photo':((4.5,4.503,1.865),(-.159,-.562,1.993),12.972,1888,1768),
 'Tailor':((4.597,3.048,1.321),(-.177,-.49,1.659),11.865,2048,1536),
 'Inn':((6.042,4.536,1.513),(.174,-.844,2.516),15.053,2144,1792),
 'Common':((13.5,13.552,1.054),(.448,-1.099,.864),12.345,2100,1670)}
def inside(k):
    obs=load(k)
    cut(True,True)
    window('Inside-'+k,*INSIDE[k],s=25)
    if k=='Inn':
        cut(True,False)
        props=list(INSIDE['Inn'])
        props[0]=(6.08,4.497,5.254)
        window('Guest-rooms',*props,s=25)
def top(k):
    obs=load(k)
    frame('Map-'+k,obs,(0,0,1),2048 if k==MASTER else 1272,2048 if k==MASTER else 1272,1.021,17)
def district_map(k):
    # A crop of the nine individual road-ring scenes. These are also reproducible
    # by entering one two-character district in the included planner.
    clean()
    obs=create(block(k))
    studio((13.5,13.5,0),(0,0,67),45,base=-.346,w=1320,h=1320)
    shot('District-'+k,s=16)

if __name__=='__main__':
    for k in DISTRICTS:
        for tag,routine,prefix in (('sets',front,'Set-'),('rear',rear,'Rear-'),('rooms',inside,'Inside-'),('plots',district_map,'District-')):
            if requested(tag,prefix+k) and (need(prefix+k) or (tag=='rooms' and k=='Inn' and need('Guest-rooms'))):routine(k)
    for k in (MASTER,ALTERNATE):
        if requested('maps','Map-'+k) and need('Map-'+k):top(k)
        if requested('towns','Overview-'+k) and need('Overview-'+k):
            obs=load(k)
            frame('Overview-'+k,obs,(.431,-1.176,1.365),2940 if k==MASTER else 2376,2430 if k==MASTER else 1964,1.052,27)
