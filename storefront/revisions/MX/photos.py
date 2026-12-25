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

def framed(label,eye,w=1800,h=1428,margin=1.069,samples=21):
    # Frame the placed mesh points, not a floor, lamp or camera in the active scene.
    roots=[o for o in ctx.scene.objects if o.get('md_code')]
    measured=Measured(roots)
    delta=Vector(eye)
    basis=np.array((-delta).to_track_quat('-Z','Y').to_matrix())
    low=np.array([1e10]*3); high=-low
    for group in measured.parts.values():
        for vertices,tri in group:
            cloud=vertices@basis
            low=np.minimum(low,cloud.min(0))
            high=np.maximum(high,cloud.max(0))
    mid=(low+high)*.5@basis.T
    width,height,depth=high-low
    span=float(max(width,height*w/h)*margin)
    shot(label,mid.tolist(),delta.normalized()*span*1.374,span,w,h,samples=samples)

if draw('stories'):
    load_scene('Honey-Kiosk')
    shot('honey-cover',(1.471,-.811,1.21),(-1.348,-7.028,2.346),4.931,1260,1000,36,61,2.51)
    shot('honey-deal',(1.862,-1.365,1.141),(.791,-5.876,1.941),3.482,1780,1304,29,64,3.37)
    shot('honey-hands',(1.876,-1.308,1.046),(-.38,-3.221,1.358),1.875,1536,1174,28,67,4.23)
    shot('honey-scene',(.995,-.424,1.361),(4.215,-12.941,4.604),7.33,1700,1184,26,64,3.66)
    load_scene('Tea-Lane')
    shot('barista',(1.37,-1.766,1.12),(1.021,-5.999,1.826),3.068,1552,1190,29,68,2.301)
    load_scene('Kiln-Yard')
    shot('potter',(3.207,-1.601,1.142),(-2.145,-5.611,1.694),4.12,1558,1200,30,57,3.173)
    load_scene('Ferry-Landing')
    shot('quay',(6.67,4.263,1.082),(-3.416,-6.269,2.083),4.891,1716,1224,30,52,2.681)
    shot('quay-morning',(5.629,4.967,.799),(-2.754,-10.152,5.067),7.18,1742,1300,27,48,3.16)
    load_scene('Hall-Square')
    shot('catch',(9.551,2.699,1.113),(-1.533,-8.38,3.439),4.73,1260,1000,36,66,2.07)
    shot('square-at-market',(9.821,2.671,1.042),(-2.468,-7.978,2.713),4.28,1500,1500,28,67,1.93)
    shot('market-lane',(12.319,4.314,2.359),(-4.72,-13.668,4.716),14.37,1940,1290,26,37.8,4.65)
    load_scene('Honey-Gardens')
    shot('gardens-street',(12.313,10.318,1.743),(5.17,-11.226,4.243),14.12,1768,1303,26,37,4.517)
    load_scene('Canal-Market')
    shot('canal-view',(12.234,11.811,1.548),(-4.644,-13.575,7.572),17.404,1792,1210,27,34,3.157)

if draw('street'):
    load_scene('Hall-Square')
    shot('porter',(14.465,7.925,1.003),(-.613,-4.397,1.092),3.932,1468,1190,26,45,2.28)
    load_scene('Market-Town')
    shot('town-close',(13.571,8.579,2.145),(-7.378,-20.618,11.992),24.72,1260,1000,34,34,2.2)
    shot('town-boulevard',(33.389,28.632,1.688),(-16.414,-23.313,18.793),24.22,2160,1384,31,31,2.83)
    shot('canal-cover',(50.818,11.694,1.225),(-5.934,-13.467,7.418),15.642,1260,1000,34,31,2.6)
    shot('market-cover',(10.319,3.146,1.876),(3.593,-11.172,3.921),9.85,1260,1000,36,39,2.1)
    shot('bakery',(26.716,24.446,1.832),(7.541,13.632,4.042),10.428,1792,1230,27,39,2.685)
    shot('pear-street',(10.604,1.632,1.604),(3.24,-9.06,2.514),8.46,1816,1176,28,38,2.216)
    shot('open-stalls',(51.572,52.069,1.102),(.327,-6.064,2.328),9.63,1756,1348,28,24,3.4)
    shot('morning-town',(24.166,23.185,2.565),(23.213,-31.172,26.239),40.61,1966,1356,27,36.85,2.496)

if draw('small'):
    for name,eye in [('First-Sale',(.218,-1.321,.667)),('Honey-Kiosk',(.496,-1.147,.661)),
        ('Tea-Lane',(.82,-1.313,.68)),('Ferry-Landing',(.34,-1.28,1.33)),('Kiln-Yard',(.431,-1.356,.546))]:
        load_scene(name)
        framed(name,eye)
    load_scene('Stocked-Hall')
    framed('Stocked-Hall',(.867,-1.339,.91))
    shot('aisle',(4.5,5.005,1.711),(.002,-8.408,.694),5.67,1650,1240,30,24)
    for ob in ctx.scene.objects:
        if ob.get('md_layer')=='Roof':ob.hide_render=True
    shot('hall-open',(4.5,6,1.611),(11.022,-13.877,20.034),19.101,1670,1360,20)

if draw('blocks'):
    for name in BLOCKS:
        load_scene(name)
        framed(name,(.636,-1.121,.974),2052,1596,1.063,24)
        shot(name+'-plan',(13.5,13.5,.01),(0,0,84),47.046,1350,1350,17)
    load_scene('Market-Town')
    framed('Market-Town',(.624,-1.102,.914),2800,2096,1.049,28)
    framed('town-itch',(.648,-1.085,1.151),1260,1000,1.043,26)
    framed('town-back',(-1.,.719,1.328),2236,1734,1.061,22)
    shot('town-plan',(33,33,0.),(0,0,110),87.42,2180,2180,21)

if draw('library'):
    load_scene('Modules')
    framed('modules',(.011,-1.22,4.398),2214,2400,1.043,18)
    for k in TENTS:
        collection_scene([rec(k)],(0,-.104,1.183),(2.517,-7.823,2.975),4.055)
        shot(k,w=994,h=776,samples=20)
    for i,group in enumerate([PEOPLE[:4],PEOPLE[4:]]):
        items=[rec(code,(j-1.5)*1.594,0,(18,-9,16,-13)[j]) for j,code in enumerate(group)]
        collection_scene(items,(.0,-.078,.927),(.113,-6.63,1.744),6.421,paper='WarmPaper')
        shot('people-'+str(i),w=1812,h=801,samples=25)
        shot('people-rear-'+str(i),(.0,-.038,.954),(.047,6.43,1.91),6.427,1812,801,18)
    animal_group=[rec(code,x,y,a) for code,x,y,a in [
        ('Tabby',-.414,-.192,14),('Sheepdog',.117,.382,-18),('Pigeon',-.93,-.137,46),('Gull',1.354,.401,-27),
        ('Mallard',.79,-.19,-59),('Duckling',.433,-.337,-24),('Rabbit',-1.388,.322,41),('Hen',-.789,.518,17)]]
    collection_scene(animal_group,(0,0,.355),(.078,-5,1.806),3.964,paper='WarmPaper')
    framed('animals',(.091,-1.324,.526),1800,827,1.125,25)
    collection_scene([rec('Box-van',-.983,1.278,-24),rec('Ice-cream-cart',1.962,.872,-17),
      rec('Bread-trike',1.896,-1.036,12),rec('Delivery-bike',-.603,-1.227,-14),rec('Parcel-stack',-1.862,-1.301),
      rec('Tow-trolley',-2.532,-.471,31),rec('Postal-satchel',-1.692,-.58,25)],
       (.043,0,1.056),(1.913,-9.43,4.421),7.349,paper='WarmPaper')
    framed('delivery',(.273,-1.264,.568),1804,1144,1.106,22)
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

if draw('assembly'):
    import market_day as plugin
    clean()
    plugin.register()
    def library_file():
        ctx.window_manager.market_day_library=str(KIT/'Scenes'/'Modules.blend')
    # Build from the real supplied library. The camera and lights are photographic aids.
    for count,roof,front,title in [(1,False,'Service-hatch','hatch'),(2,True,'Open-bay','cafe'),(4,True,'Display-window','arcade')]:
        clean()
        library_file()
        assert bpy.ops.mesh.market_day_kiosk(bays=count,pitched=roof,front=front,awning=True,sign=count>1)=={'FINISHED'}
        kit=ctx.active_object
        studio((1.5,1.5*count,1.54),(7,-10,7),8+count,-.002,'WarmPaper')
        framed('shell-'+title,(1.193,-1.268,.786),1376,1124,1.128,22)
        if count==1:
            gaps={'Timber-floor':(0,0,0),'Flat-roof':(0,0,2.191),'Service-hatch':(0,-1.515,0),
                 'Canvas-shade':(0,-2.137,.923),'Side-door':(0,1.5,0),'Display-window':(1.47,0,0),'Close-panel':(-1.47,0,0)}
            for o in kit.children:
                o.location+=Vector(gaps[o['md_code']])
            ctx.view_layer.update()
            framed('hatch-parts',(.715,-1.128,1.082),1700,1420,1.097,24)
    clean()
    library_file()
    for j,(count,front) in enumerate(((1,'Service-hatch'),(2,'Open-bay'),(4,'Display-window'))):
        ctx.scene.cursor.location=(j*5.7,0,0)
        assert bpy.ops.mesh.market_day_kiosk(bays=count,pitched=count>1,front=front,sign=count>1)=={'FINISHED'}
    studio((7,4.34,1.538),(14,-20,11),22,-.002,'WarmPaper')
    framed('shells',(.671,-1.247,.761),1992,1368,1.107,26)
    clean()
    library_file()
    assert bpy.ops.mesh.market_day_town(code='C1-S2-G0-H3')=={'FINISHED'}
    studio((33,33,1.12),(58,-91,82),128,-.347)
    framed('new-town',(.624,-1.102,.914),2158,1620,1.049,22)
    shot('new-plan',(33,33,0.),(0,0,110),87.42,1776,1776,20)
    plugin.unregister()

if draw('inside'):
    for key,target,eye,mm in [
        (COFFEE,(2.906,3.767,1.147),(-1.56,-2.357,.946),25),
        (POTS,(2.548,3.787,1.121),(1.571,-2.513,.948),23),
        (TEA,(2.374,3.408,1.103),(1.73,-2.549,.723),24),
        (HONEY,(2.542,3.83,1.223),(.785,-1.952,.736),20),
        (FISH,(2.912,3.731,1.132),(1.542,-2.047,.711),25),
        (BLOOM,(3.153,3.649,1.325),(-2.117,-2.056,.583),22),
        (OVEN,(2.228,3.978,1.297),(2.245,-2.047,.671),23)]:
        if 'retake' in argv and key not in (OVEN,HONEY):continue
        roots=collection_scene([rec(key)],target,eye,4.446)
        shot(key+'-room',target,eye,4.33,1430,1034,29,mm)
