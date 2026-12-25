"""Camera list for the guide, shop and QC. All frames come from the shipped meshes."""
from pathlib import Path
import os,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from checks import *
argv=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
small='draft' in argv
folder=WORK/('draft' if small else 'press')
folder.mkdir(exist_ok=True)
want=set(argv)-{'draft','continue'}
def draw(tag,*keys):
    return not want or tag in want or any(k in want for k in keys)
def shot(label,aim=None,delta=None,span=0,w=1840,h=1340,samples=22,lens=0,blur=0):
    if 'continue' in argv and (folder/(label+'.png')).exists():return
    s=ctx.scene
    cam=s.camera
    if aim:
        camera(aim,delta,span,w,h,lens or None)
    if small:
        f=min(1,820/w,690/h)
        w=int(w*f)
        h=int(h*f)
    s.render.resolution_x=w
    s.render.resolution_y=h
    cam.data.dof.use_dof=bool(blur)
    if blur:
        cam.data.dof.focus_distance=Vector(delta).length
        cam.data.dof.aperture_fstop=blur
        cam.data.dof.aperture_blades=8
    render(label,7 if small else samples,folder)

def load_scene(name):
    bpy.ops.wm.open_mainfile(filepath=str(KIT/'Scenes'/(name+'.blend')),load_ui=False,use_scripts=False)
    ctx.view_layer.update()

def collection_scene(parts,aim,delta,span,base=-.002,paper='Paper',lightsize=None):
    clean()
    roots=create(parts)
    studio(aim,delta,span,base,paper,lightsize=lightsize)
    return roots

if draw('intro'):
    load_scene('First-Sale')
    shot('first',w=1804,h=1476,samples=23)
    shot('cover',(.012,-.292,1.144),(-1.219,-7.66,2.833),4.863,1260,1000,32)
    shot('exchange',(-.012,-.506,1.136),(.829,-7.982,2.382),3.488,1800,1430,32)
    shot('square',(-.043,-.445,1.187),(-.94,-6.321,2.377),3.444,1536,1536,26)
if draw('options'):
    load_scene('Hall-Square')
    shot('front',(9.614,2.873,1.014),(2.433,-7.922,2.633),4.472,1260,1000,40,63,1.68)
    shot('square-at-market',(9.821,2.671,1.042),(-2.468,-7.978,2.713),4.28,1500,1500,28,67,1.93)
    shot('stall-at-hall',(9.714,2.785,1.18),(-2.573,-8.55,2.71),5.25,1800,1210,28,61,2.33)
    shot('frontage',(13.5,6.663,2.868),(4.05,-15.36,6.703),20.46,1880,1370,24)
    shot('focus',(12.319,4.314,2.359),(-4.72,-13.668,4.716),14.37,1940,1290,26,37.8,4.65)
    shot('canopy',(13.554,10.13,1.563),(-.13,-5.627,.471),4.958,1760,1320,28,21,5.8)
    load_scene('Open-Street')
    shot('promenade',(13.108,11.203,1.069),(-.473,6.12,5.003),14.96,1780,1330,26,23,5.4)
    shot('dairy',(3,2.78,1.899),(-6.224,-10.471,5.41),10.35,1570,1280,21)
if draw('blocks'):
    for name in ('Hall-Square','Open-Street'):
        load_scene(name)
        shot(name,w=2200,h=1610,samples=24)
        shot(name+'-plan',(13.5,13.5,.01),(0,0,84),47.046,1300,1300,14)
        shot(name+'-back',(13.5,13.5,.62),(-30.1,39.2,26.31),67.974,1500,1060,15)
if draw('hall'):
    load_scene('Stocked-Hall')
    shot('hall',w=1740,h=1400,samples=22)
    shot('aisle',(4.5,5.005,1.711),(.002,-8.408,.694),5.67,1650,1240,30,24)
    for o in list(ctx.scene.objects):
        if o.get('md_layer')=='Roof':o.hide_render=True
    shot('hall-open',(4.5,6,1.611),(11.022,-13.877,20.034),19.101,1670,1360,20)

if draw('library'):
    load_scene('Modules')
    shot('modules',w=2092,h=1772,samples=21)
    for k in TENTS:
        collection_scene([rec(k)],(0,-.104,1.183),(2.517,-7.823,2.975),4.055)
        shot(k,w=1024,h=802,samples=22)
    collection_scene([rec(ADA,-2.146,0,22),rec(THEO,-.711,0,-12),
                      rec(VIO,.751,0,12),rec(TOM,2.179,0,-18)],(.027,-.022,.949),(.203,-6.72,1.914),5.884,paper='WarmPaper')
    shot('people',w=1854,h=850,samples=28)
    shot('people-back',(.027,-.022,.949),(.104,6.72,1.914),5.884,1500,695,16)
    display_records=[rec(CART,-2.58,1.131,-18),rec(PRESS,-.851,1.343,9),rec(CASK,.468,1.599),
        rec(HAND,2.318,1.097,-13),rec(STOOL,.543,.73),rec(CAN,1.184,1.091),
        rec(BOARD,3.621,.779,-18),rec(SCALE,1.477,-.221),rec(BASKET,2.338,-.201),
        rec(BUCKET,3.253,-.146),rec(APPLE,-3.012,-.229),rec(PEARS,-2.179,-.229),
        rec(CARROTS,-1.354,-.229),rec(CRATE,-.53,-.229),rec(WHEEL,.311,-.238),
        rec(BOTTLE,.872,-.248),rec(SINGLE,-1.821,-.914),rec(SINGLE_PEAR,-1.418,-.91),
        rec(CARROT,-.987,-.896),rec(LOAF,-.442,-.863),rec(BUNCH,.424,-.895)]
    collection_scene(display_records,(.215,.617,.986),(.613,-8.811,5.074),8.004,paper='WarmPaper')
    shot('wares',w=1920,h=1000,samples=24)
    collection_scene([rec(APPLE,-.42,.47,-7),rec(CRATE,-.978,.016,9),rec(CARROTS,-.286,-.186,3),
                      rec(SCALE,.388,-.143,-10),rec(BUCKET,.866,.355,0),rec(PEARS,.244,.455,9),
                      rec(SINGLE,.83,-.302),rec(SINGLE_PEAR,.967,-.281),rec(LOAF,-.781,-.616,-7)],
                     (-.108,-.037,.245),(1.231,-4.312,2.697),2.98,paper='WarmPaper')
    shot('fruit',w=1640,h=1016,samples=25)
if draw('shops'):
    for k in SHOP:
        roots=collection_scene([rec(k)],(3,3,2.348),(7.204,-12.779,7.39),10.098)
        shot(k+'-front',w=932,h=868,samples=19)
        shot(k+'-back',(3,3,2.348),(-8.79,12.372,7.814),10.227,932,868,18)
        for ob in roots[0].children:
            if ob.get('md_layer') in ('Roof','Gables','Trusses'):ob.hide_render=True
        shot(k+'-inside',(3,3,1.32),(5.15,-7.6,27.48) if k in (CIDER,OVEN) else (-5.692,7.054,27.41),9.757,932,868,19)
    roots=collection_scene([rec(CIDER)],(2.285,3.077,1.531),(1.056,-2.311,.713),3.889)
    shot('press-inside',(2.442,3.135,1.352),(1.021,-2.353,.537),4.39,1408,1016,26,19)
    roots=collection_scene([rec(DAIRY)],(3.674,1.631,1.251),(-1.172,2.629,.534),3.883)
    shot('cheese-inside',(3.674,1.631,1.251),(-1.172,2.629,.628),4.49,1408,1016,24,29)

if draw('hero'):
    load_scene('Hall-Square')
    shot('catch',(9.551,2.699,1.113),(-1.533,-8.38,3.439),4.73,1260,1000,36,66,2.07)
    shot('together',(9.55,2.691,1.124),(.882,-8.923,3.137),4.83,1260,1000,32,72,2.07)
    shot('busy',(9.482,2.911,1.11),(-3.593,-9.619,3.193),5.48,1260,1000,32,71,1.686)

if draw('porter'):
    load_scene('Hall-Square')
    shot('porter',(14.467,8.276,1.116),(1.131,-3.726,.978),3.932,1468,1190,26,34,2.21)
