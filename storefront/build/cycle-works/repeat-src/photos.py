"""Frame the editable delivery. No concepts, illustrations or external pictures."""
from pathlib import Path
import sys,os,re,hashlib
sys.path.insert(0,str(Path(__file__).resolve().parent))
from contacts import *
from icons import fit
SOURCE=Path(os.environ.get('WH_TEST_KIT',str(KIT)))
DEST=WORK/os.environ.get('WH_PHOTO_TARGET','renders')
DEST.mkdir(exist_ok=True,parents=True)
FACTOR=float(os.environ.get('WH_PROXY','1.0'))
ALLOW=re.compile(os.environ.get('WH_CHOOSE','.*'))
REPEAT=os.environ.get('WH_REPEAT','0')=='1'
def shot(key,target=None,delta=None,span=None,w=1540,h=1130,samples=19):
    if not ALLOW.fullmatch(key) or ((DEST/(key+'.png')).is_file() and not REPEAT):return
    if target is not None:camera(target,delta,span,w,h)
    width,height=(int(round(z*FACTOR)) for z in (w,h))
    render(key,samples if FACTOR==1 else 7,DEST,width,height)
    if FACTOR==1:
        scene=ctx.scene
        raw=DEST/(key+'.png')
        source=Path(bpy.data.filepath) if bpy.data.filepath else HERE/'wheelhouse.py'
        digest=lambda file:hashlib.sha256(file.read_bytes()).hexdigest()
        file=DEST/'Proof.json'
        log=json.loads(file.read_text()) if file.is_file() else {}
        log[key]=dict(source=source.name,source_sha256=digest(source),camera_script_sha256=digest(Path(__file__)),
            output_sha256=digest(raw),resolution=[width,height],samples=samples,device=scene.cycles.device,
            ortho_scale=scene.camera.data.ortho_scale,view=list(scene.camera.location),euler=list(scene.camera.rotation_euler),
            visible_meshes=sum(1 for p in scene.objects if p.type=='MESH' and not p.hide_render and p.name!='Paper floor'))
        file.write_text(json.dumps(log,indent=1))
def visible(roots,fn):
    for ob in roots:
        for c in ob.children:
            c.hide_render=not fn(ob,c)
def surround(roots,eye,aspect=1.33,extra=1.124):
    cloud=np.concatenate([pos for parts in Measured(roots).parts.values() for pos,tri in parts])
    delta=Vector(eye)
    rot=np.array((-delta).to_track_quat('-Z','Y').to_matrix())
    view=cloud@rot
    centre=((view.min(0)+view.max(0))*.5)@rot.T
    ext=view.max(0)-view.min(0)
    span=float(max(ext[0],ext[1]*aspect if aspect>=1 else ext[1])*extra)
    return centre,delta.normalized()*max(span*1.421,4),span

def feature():
    r=load_native('Test-Loop',SOURCE)
    visible(r,lambda o,c:o['wh_code'] not in ('Floor-pump','Open-sign','Hoop-bench','Route-post','Flower-tub'))
    shot('Bell-front',(11.644,19.43,.824),(.49,-6.074,2.218),3.874,1260,1000,34)
    shot('Title-square',(11.621,19.43,.797),(1.036,-6.094,1.923),3.713,1470,1470,34)
    shot('Bell-wide',(11.79,19.447,.984),(.879,-6.056,2.133),4.972,2208,1242,31)
    visible(r,lambda o,c:True)
    shot('Front-desk',(11.796,19.478,.931),(1.232,-5.761,1.906),4.458,1260,1000,31)
    shot('Bell-test',(11.747,19.467,.825),(1.658,-5.341,1.97),3.602,1260,1000,31)
    shot('Half-turn',(11.732,19.499,.868),(-.981,-5.591,2.154),4.476,1260,1000,31)
    shot('Work-square',(11.799,19.48,.896),(1.405,-5.673,1.969),3.893,1460,1460,26)
    def clear(kinds):
        visible(r,lambda o,c:o['wh_code'] not in kinds)
    clear(('Shade-tree',CLUB,LAB))
    shot('Workshop-front',(13.55,20.407,2.33),(9.2,-18.62,10.582),15.838,1920,1260,21)
    shot('Hero-square',(13.433,19.143,1.394),(8.582,-17.214,9.932),13.629,1540,1540,21)
    shot('Warm-light',(11.907,19.398,.862),(.798,-5.341,1.81),4.484,2100,1182,28)
    shot('Gate',(13.485,12.953,1.219),(11.658,-17.844,7.947),11.386,1540,1054,21)
    clear(('Shade-tree',LAB,HIRE,'Route-post'))
    shot('Tea-stop',(22.971,14.452,3.301),(-13.75,-6.892,6.112),13.074,1512,1134)
    clear(('Shade-tree',LAB,CLUB,SHED))
    shot('Hire-desk',(3.499,12.124,1.919),(12.118,-6.68,5.988),10.259,1512,1134)
    clear(('Shade-tree',HIRE,CLUB,'Loop-gate','Route-post',WORKS))
    shot('Paint-shop',(11.991,3.932,2.148),(-6.657,13.704,5.97),11.059,1512,1134)
def places():
    r=load_native('Open-Bay',SOURCE)
    shot('Open-Bay',w=1872,h=1486,samples=26)
    shot('Open-Bay-street',(4.538,2.726,2.633),(-2.149,-14.34,4.38),12.528,1830,1210,24)
    visible(r,lambda o,c:not c.get('wh_layer','').startswith('Roof · ') and c.type!='LIGHT')
    shot('Open-Bay-room',*surround(r,(2.196,-6.299,12.614),1.21,1.048),1650,1364,21)
    for key in BLOCKS:
        r=load_native(key,SOURCE)
        shot('Campus-'+key,w=2176,h=1650,samples=22)
        shot('Map-'+key,(13.5,13.5,.2),(0,0,63),47.392,1840,1840,17)
        shot('Return-'+key,(13.5,13.5,.62),(-36,46,44),67.16,1680,1280,15)
        if key=='Hire-Row':
            visible(r,lambda o,c:o['wh_code'] not in ('Shade-tree',WORKS,'Route-post'))
            shot('Racks',(17.989,8.646,1.242),(-14.882,-5.962,6.668),11.646,1690,1128,21)
            shot('Kerb',(13.588,-.686,.258),(2.536,-4.817,3.019),6.98,1280,948,17)
    r=load_native('Fleet',SOURCE)
    shot('Fleet',w=1932,h=1472,samples=21)
    shot('Day-Bell-tow',(.0,-1.801,.547),(1.378,-4.763,1.886),4.949,1680,1050,19)
    shot('Trailer',(-1.529,-1.813,.416),(-.881,-2.317,1.472),1.642,1260,940,19)
    r=load_native('First-Ring',SOURCE)
    shot('First-Ring',w=1768,h=1404,samples=21)
    visible(r,lambda o,c:o['wh_id']<5 or 12<=o['wh_id']<=20)
    shot('Worktable',(.211,1.761,.933),(1.831,-4.566,2.819),3.56,1600,1080,21)
    shot('Bench-wear',(-.349,1.452,.971),(-.838,-1.568,1.02),1.121,1320,976,20)
    visible(r,lambda o,c:True)
    shot('Front-bench',(.036,-.224,.92),(.758,-5.41,1.82),4.711,1260,1000,30)
    shot('Square-bench',(.018,-.219,.856),(.758,-5.41,1.82),4.594,1512,1512,28)
    shot('Bench-wide',(.0,-.248,.912),(.991,-6.,2.412),5.976,2016,1134,28)
    visible(r,lambda o,c:o['wh_id'] in (*range(1,12),*range(12,21),22,24,26))
    shot('Bell-portrait',(.013,-.269,.864),(.895,-5.24,1.603),4.081,1260,1000,34)
    r=load_native('Modules',SOURCE)
    shot('Gallery',w=1940,h=1552,samples=17)

def cast():
    r=load_native('First-Ring',SOURCE)
    group=r[4:11]
    v=Vector((-.289,-.411,.024))
    visible(r,lambda ob,c:ob in group or ob.get('wh_code')==SQUARE)
    for i,d in enumerate(((1.08,-5.881,2.231),(-2.44,5,2.3),(6,.961,2.735),(-6,.684,2.58),(0,0,6))):
        shot('Service-'+str(i+1),*surround(group,d,1.424,1.103),1640,1152,22)
    for k,t,d,span in [('Press',(.938,.271,1.40),(.7,-1.56,1.5),.606),('Ear',(1.229,.628,1.434),(1.66,-2.16,.48),.794),
        ('Grip',(-.168,-.198,.559),(.07,-3,-.36),.658),('Rest',(-.138,0,.927),(-.28,2.,1.1),.689),
        ('Knees',(-.553,-.319,.429),(1.734,-1.863,.833),1.391),
        ('Hips',(-.932,-.355,.499),(-1.254,-1.71,.385),1.082),
        ('Thumb',(-.162,-.217,.543),(-.143,-.791,.451),.598),
        ('Ear-back',(1.222,.642,1.45),(.684,.641,.311),.632),
        ('Otis-sole',(-.42,-.338,.114),(.471,-.694,.226),.922),
        ('Mae-sole',(1.063,.703,.112),(.336,.89,.326),.853),
        ('Bell-eye',(.99,.532,1.429),(-.36,-1.51,.211),1.172),
        ('Clamp',(.262,.029,1.062),(.631,1.202,.587),.744),
        ('Seatwear',(.257,-.06,1.108),(.572,-.761,.247),.721),
        ('Rail-scuffs',(.539,-.024,.741),(.142,-1.719,.317),.608),
        ('Axle-under',(-.187,-.205,.536),(-.074,-.731,-.243),.661),
        ('Axle',(0,-.063,.623),(.361,-1.256,.596),.91)]:
        if k in ('Otis-sole','Mae-sole'):d=Vector(d)*2.731
        shot('Detail-'+k,v+Vector(t),d,span,1240,1024,22)
    visible(r,lambda ob,c:ob['wh_code'] in (OTIS,SEATCODE,SQUARE,'Repair-mat'))
    shot('Detail-Cross',v+Vector((-.944,-.311,.842)),(-1.7,.813,.46),1.26,1240,1024,21)
    for j,code in enumerate(ACTORS):
        who=next(o for o in group if o['wh_code']==code)
        visible(r,lambda ob,c:ob==who or ob['wh_code'] in (SQUARE,'Repair-mat') or (j and ob['wh_code']==SEATCODE))
        for n,d in enumerate(((.125,-3.,.687),(-.162,3.,.487),(3.,-.421,.698),(-3.,.751,.62))):
            axis=Matrix.Rotation(YAWS[j],3,'Z')@Vector(d)
            shot('Figure-'+code+'-'+str(1+n),*surround([who],axis,1.,1.101),1060,1060,17)

def houses():
    r=load_native('Modules',SOURCE)
    for k in [*HOUSES,SHED]:
        ob=next(o for o in r if o['wh_code']==k)
        visible(r,lambda o,c:o==ob)
        bpy.data.objects['Paper floor'].location.z=-.0004
        for label,delta in [('Street',(4.53,-8,4.471)),('Back',(-6,8,5.8)),('Left',(-6,-.918,1.825)),('Top',(0,0,9))]:
            shot(k+'-'+label,*surround([ob],delta,1.275,1.114),1352,1060,19)
        if k==SHED:continue
        h=HOUSES[k]
        visible(r,lambda o,c:o==ob and not c.get('wh_layer','').startswith('Roof') and c.type!='LIGHT')
        shot(k+'-Open',*surround([ob],(-2.02,-3.152,9),1.275,1.067),1452,1138,21)
        shot(k+'-Room',ob.location+Vector((h.w/2,h.d*.51,1.474)),(-.022,-1.817,4.982),h.w*1.207 if h.w>6 else 8.364,1416,1134,23)
        visible(r,lambda o,c:o==ob)
        shot(k+'-Entry',ob.location+Vector((h.w/2,1.097,1.361)),(.001,-2.131,.361),h.doors+1.515,1240,992,22)
def frames():
    r=load_native('Fleet',SOURCE)
    for key in BIKES:
        ob=next(o for o in r if o['wh_code']==key)
        visible(r,lambda o,c:o==ob)
        for label,eye in [('Drive',(.316,-4.101,.81)),('Brake',(-.454,4.373,.846)),('Top',(0,0,5))]:
            shot(key+'-'+label,*surround([ob],eye,1.596,1.098),1336,837,18)
        if key in (DECK,PORTER):
            shot(key+'-Hero',*surround([ob],(1.76,-4.3,2.021),1.64,1.099),1896,1156,28)
    ob=next(o for o in r if o['wh_code']==DECK)
    visible(r,lambda o,c:o==ob)
    groups={'Rear wheel':(-.496,0,0),'Front wheel':(.494,0,0),'Rear guard':(-.507,0,.391),'Front guard':(.517,0,.39),
        'Cargo box':(.123,0,.889),'Cargo deck':(.047,0,.411),'Saddle':(-.47,0,.51),'Steerer':(0,0,0),
        'Handlebar':(-.216,0,.537),'Bell':(-.216,0,.731),'Lamp':(.521,0,.377),'Brake lines':(-.216,0,.537),
        'Drive':(0,-.405,-.232),'Crankset':(.579,-.46,-.384),'Centre stand':(-.27,0,-.446)}
    for c in ob.children:
        if c['wh_layer'] in groups:c.location+=Vector(groups[c['wh_layer']])
    ctx.view_layer.update()
    bpy.data.objects['Paper floor'].location.z=-.484
    shot('Breakdown',*surround([ob],(.978,-4.98,1.078),1.429,1.138),1800,1260,24)
def parameters():
    clean()
    studio((.543,0,.579),(.536,-3.245,.889),2.521,-.0003,'Paper',1440,895,lightsize=3.484)
    for idx,kw in enumerate([dict(load='NONE',paint='TIDE',reach=-.048,post=-.06,rise=-.05,rubber=.94,bell=False,fenders=False),
            {},dict(load='BAGS',paint='PLUM',reach=.08,rise=.072,post=.067,rubber=1.05)]):
        s=replace(Spec.preset('BELL'),**kw)
        o=create_cycle(s,col(str(idx)))
        ctx.view_layer.update()
        shot('Refit-'+str(idx+1),w=1440,h=895,samples=22)
        for c in o.children:c.hide_render=True
    for idx,(trim,paint) in enumerate([('FLAT','INK'),('BOX','PERSIMMON'),('LIDS','PEA')]):
        s=replace(Spec.preset('DECK'),load=trim,paint=paint)
        o=create_cycle(s,col('Haul '+str(idx)))
        ctx.view_layer.update()
        shot('Haul-'+str(idx+1),(.96,0,.559),(1.514,-4.263,1.902),3.02,1440,895,22)
        for c in o.children:c.hide_render=True
if __name__=='__main__':
    for step in (sys.argv[sys.argv.index('--')+1:] or ['feature','places','cast','houses','frames','parameters']):
        print('Starting',step,flush=True);globals()[step]()

