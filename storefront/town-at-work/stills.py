"""Release portraits, small groups and action frames, all rendered from the supplied models."""
import sys,os,math,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from timeline import *
from town_at_work import freeze_pose,cast,load_performance
from walk import *
from bpy_extras.object_utils import world_to_camera_view
PICTURES=WORK/'photographs'
PICTURES.mkdir(exist_ok=True)
PALETTE.update(MarketPaper='D1D7C5',JettyPaper='A6B6B4',LimePaper='C5CDB2',FlourPaper='F5DFBC')
def isolate(roots,show):
    for r in roots:
        for ob in r.children:ob.hide_render=r not in show
def moments(n):
    roots=read_clip(n)
    for r in roots:
        p=entries[r['tw_number']-1]
        c=cards[p.id+1]
        ctx.scene.frame_set(peak(c))
        freeze_pose(ctx,r)
    for k in range(2):
        group=roots[k*5:k*5+5]
        isolate(roots,group)
        for i,r in enumerate(group):
            r.location=((i-2)*1.45,0,0);r.rotation_euler.z=0
        ctx.view_layer.update()
        # Centre each posed silhouette inside its own column, including everything carried.
        for i,r in enumerate(group):
            verts=np.concatenate(list(snapshot(r).values()))
            l,h=verts[:,0].min(),verts[:,0].max()
            centre=(l+h)/2
            assert h-l<1.43,(r.name,l,h)
            r.location.x+=(i-2)*1.45-centre
            print('MARGINS',r['tw_number'],round((1.45-(h-l))*.5,4),flush=True)
        ctx.view_layer.update()
        for view in ['front','back'] if os.getenv('BACK') else ['front']:
            rear=view=='back'
            lens=camera((0,-.086,.936),(0,8.9 if rear else -8.9,1.58),7.25,2600,855)
            ctx.view_layer.update()
            low,high=10,-10
            for r in group:
                corners=[]
                for layer,verts in snapshot(r).items():
                    lo,hi=verts.min(axis=0),verts.max(axis=0)
                    for index in range(8):
                        v=Vector([pair[1] if (index&(1<<j)) else pair[0] for j,pair in enumerate(zip(lo,hi))])
                        corners.append(world_to_camera_view(ctx.scene,lens,v))
                low=min(low,min(pt.y for pt in corners))
                high=max(high,max(pt.y for pt in corners))
            if high>.971 or low<.02:
                lens.location.z+=(high+low-1)*.5*7.25*855/2600
            print('ANGLE',n,k,view,round(low,3),round(high,3),flush=True)
            render('pose-%02d-%d-%s'%(n,k,view),11 if not rear else 6,PICTURES)
def shoot(caption,aim,delta,span,width=2000,height=1300,samples=24):
    camera(aim,delta,span,width,height)
    render(caption,samples,PICTURES)

def story():
    bpy.ops.wm.open_mainfile(filepath=str(KIT/'Duck-Crossing.blend'))
    ctx.scene.frame_set(72)
    shoot('Towpath',(0,-.39,.85),(.15,-8.39,2.74),5.49,2304,1296,27)
    shoot('Quick-step',(-.774,-.31,.931),(-2.64,-7.15,1.32),3.147,2000,1536,32)
    ctx.scene.frame_set(128)
    shoot('Junior',(1.056,-1.02,.313),(1.23,-6.57,1.34),2.512,1920,900,26)
    clean()
    newposer(21,44,(0,0,0),12)
    studio((.009,-.258,1.369),(0,-7.85,1.89),1.151,-.0004,'MarketPaper',1664,1664,5.8)
    render('The-flower',30,PICTURES)
def cover():
    bpy.ops.wm.open_mainfile(filepath=str(KIT/'Duck-Crossing.blend'))
    ctx.scene.frame_set(75)
    # Keep the same model geometry. A close view makes the hands and expression legible.
    for x in ctx.scene.objects:
        if x.name=='Paper floor':x.data.materials[0]=pigment('MarketPaper')
    shoot('Quay-wide',(0,-.269,1.084),(.02,-8,2.094),5.563,2200,1238,24)
    shoot('Quay-crop',(-.08,-.19,1.223),(1.34,-8.29,1.859),4.457,2000,1588,23)
    shoot('Quay-square',(-.573,-.281,1.14),(1.59,-8.6,1.838),3.462,1710,1710,24)
def newposer(n,f=1,pos=(0,0,0),az=0,kind='MOMENT',recipe=()):
    ctx.scene.cursor.location=pos
    r=cast(ctx,KIT,n,*recipe)
    r.rotation_euler.z=radians(az)
    if kind!='WORK':
        load_performance(ctx,r,KIT,kind,True)
        ctx.scene.frame_set(f)
        freeze_pose(ctx,r)
    return r
def makeup():
    clean()
    mix=[(11,3,13,2,4,28),(1,54,29,17,92,73),(21,18,38,19,15,100),(6,66,74,68,44,96)]
    bases=[];extras=[]
    for i,(n,*recipe) in enumerate(mix):
        for records,choices in [(bases,[]),(extras,recipe)]:
            r=newposer(n,1,((i-1.5)*1.153,0,0),[16,-7,-8,-12][i],'WORK',choices)
            records.append(r)
    studio((0,-.13,.97),(0,-7.32,1.69),4.72,-.0005,'Parchment',2192,1096,6.35)
    for key,show in [('Base',bases),('Custom',extras)]:
        isolate(bases+extras,show)
        render(key,22,PICTURES)
def editorial():
    clean()
    lineup=[(42,30,-1.78,.18,19),(21,44,-.687,-.181,10),(48,28,.292,.165,-12),(6,31,1.553,-.013,-14)]
    for n,f,x,y,az in lineup:
        newposer(n,f,(x,y,0),az)
    studio((-.054,-.08,1.057),(0,-8.64,1.821),5.34,-.0004,'MarketPaper',2200,1238,6.44)
    render('At-theatre',27,PICTURES)
def walkers():
    clean()
    for i,(n,f)in enumerate([(15,6),(32,16),(6,22),(11,30)]):
        newposer(n,f,((i-1.5)*1.318,0,0),57,'WALK')
    studio((.081,-.12,.920),(0,-8.72,1.167),5.49,-.0004,'Parchment',2390,1050,6.7)
    render('On-foot',22,PICTURES)
    clean()
    for i,f in enumerate([1,6,11,17,22,28]):
        newposer(11,f,((i-2.5)*1.192,0,0),86,'WALK')
    studio((.153,-.06,.969),(0,-8.72,.623),7.249,-.0004,'Parchment',2840,920,9.19)
    render('Baker-steps',19,PICTURES)
def act_strip():
    clean()
    for j,f in enumerate([1,19,37,58,78]):
        newposer(11,f,((j-2)*1.186,0,0),-11)
    studio((0,-.104,.958),(0,-7.641,1.361),5.961,-.0004,'Parchment',2615,1070,7.29)
    render('Save-the-crust',21,PICTURES)
    clean()
    for j,f in enumerate([1,30,58]):
        newposer(48,f,((j-1)*1.33,0,0),-7)
    studio((0,-.26,1.36),(0,-7.12,1.8),4.025,-.0004,'LimePaper',2244,837,5.05)
    render('The-puppet',23,PICTURES)
def capture(args):
    for arg in args:
        if arg.isnumeric():moments(int(arg))
        else:{'story':story,'cover':cover,'makeup':makeup,'edit':editorial,'walk':walkers,'strips':act_strip}[arg]()
if __name__=='__main__':capture(sys.argv[sys.argv.index('--')+1:])

