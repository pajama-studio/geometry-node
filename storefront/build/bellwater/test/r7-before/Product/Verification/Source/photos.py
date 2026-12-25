"""Original saved scenes and add-on configurations, rendered through the release cameras."""
from pathlib import Path
import sys,os,time
sys.path.insert(0,str(Path(__file__).resolve().parent))
from proof_views import *
R=WORK/'renders'
R.mkdir(exist_ok=True)
TEST='pilot' in sys.argv
if TEST:
    R=WORK/'pilots'
    R.mkdir(exist_ok=True)
def begin(key):
    global roots,src,swatches
    src=path_for(key)
    roots=native(key)
    swatches=None
    return roots
def selection(*codes,open_roof=False,lights=True):
    kept=[]
    for o in roots:
        k=o['bw_code']
        if not codes or k in codes:kept.append(o)
        for c in o.children:
            c.hide_render=bool((codes and k not in codes) or (open_roof and c.get('bw_layer','').startswith('Roof · ')) or (c.type=='LIGHT' and not lights))
    return kept
def shoot(key,lens,samples=32):
    if active and key not in active:return
    cam=camera(*lens)
    ctx.view_layer.update()
    s=ctx.scene
    if TEST:
        f=818/max(s.render.resolution_x,s.render.resolution_y)
        s.render.resolution_x=round(f*s.render.resolution_x)
        s.render.resolution_y=round(f*s.render.resolution_y)
    render(key,8 if TEST else samples,R)
    row={'source':src.name,'source_sha256':sha(src),'camera_script_sha256':sha(Path(__file__)),
        'target':list(lens[0]),'delta':list(lens[1]),'span':float(lens[2]),'pixels':[s.render.resolution_x,s.render.resolution_y],
        'output_sha256':sha(R/(key+'.png')),'samples':s.cycles.samples,'hidden_meshes':sum(o.hide_render for o in s.objects if o.type=='MESH')}
    if swatches:row['addon_config']=swatches
    results[key]=row
    output.write_text(json.dumps(results,indent=1,ensure_ascii=True))
def sets():
    w=begin('Roll-Call')
    # Show the people and the two tools without the packed spares behind them.
    for r in w:
        if r['bw_code'] in ('Line-pack','Air-set'):
            for c in r.children:c.hide_render=True
    shoot('Cover',[(10.523,2.763,1.437),(3.047,-11,3.931),7.55,1260,1000],54)
    shoot('CoverSquare',[(10.468,2.771,2.05),(3.694,-11,3.33),7.566,1480,1480],46)
    shoot('CoverWide',[(10.626,2.809,1.493),(4.453,-11,3.36),9.769,2208,1242],44)
    shoot('Shift',[(12.228,2.897,.855),(.48,-7,2.044),3.986,1740,1220],48)
    selection()
    shoot('ShiftHigh',[(12.217,2.759,.84),(.305,-7,2.66),3.827,1780,1272],42)
    shoot('Porch',[(11.298,4.191,2.699),(3.487,-12.44,4.41),15.942,1600,1270],32)
    shoot('EngineHouse',[(9.695,7.821,4.959),(-8,-24,9),24.8,1990,1490],38)
    shoot('AtTheTower',[(9.65,8.66,5.344),(7.91,-24,10.99),25.19,1990,1490],34)
    shoot('RearCourt',[(15.72,16.159,2.439),(-3.43,12.49,7.42),14.9,1710,1260])
    shoot('Portable',[(17.144,3.034,.721),(-2.7,-6.25,4.488),5.206,1496,1090])
    shoot('RoadDetail',[(8.649,-.739,1.231),(2.92,-7.99,4.183),11.016,1600,1100],34)
    for k in BLOCKS:
        if k!=BLOCKS[0]:w=begin(k)
        d=(14,-40,32) if k==BLOCKS[0] else (-41,-18,39)
        shoot('Block-'+k,frame(w,d,2120,1600,1.066),30)
        shoot('Map-'+k,[(13.5,13.5,.365),(0,0,82),47.392,1770,1770],24)
        if k==BLOCKS[1]:
            shoot('Roadway',[(32.19,5.077,1.11),(7.91,10.67,6.72),8.46,1690,1226])
            shoot('SideGate',[(8.956,14.966,2.16),(-16,3,7.115),16.386,1750,1250],30)
            selection(open_roof=True,lights=False)
            shoot('Through',[(13.5,14.903,1.711),(-5.99,-4.02,19.581),20.97,1970,1430])
    w=begin('First-Out')
    shoot('First-Out',frame(w,(3,-11,5.16),1950,1530,1.08),32)
    selection(open_roof=True,lights=False)
    shoot('Inside-First-Out',frame(w,(-2.414,-6.75,11.936),1950,1460,1.074),34)
def action():
    q=begin('Last-Turn')
    u=Vector((.13,.115,0))
    shoot('Last-Turn',frame(q,(1.04,-7,2.831),1560,1200,1.095),40)
    shoot('Action',frame(q[1:],(.488,-6,1.689),1920,1310,1.166),50)
    for code,focus,d,span in [('Crank',CRANK,(.722,-1.75,.632),.574),('Pause',(.127,-.18,1.315),(.53,-1.99,.883),.594),
                             ('Nozzle',GRAB,(-.711,-1.12,.584),.592),('Palm',FEED,(.412,-1,.467),.588),
                             ('Both',(.62,-.569,.815),(.412,-2,.804),1.479),
                             ('Strap',(.799,-.73,.374),(.475,-1.073,.226),1.265),
                             ('Seat',(.676,-.283,.648),(3.066,-3.279,.967),2.036)]:
        shoot('Detail-'+code,[u+Vector(focus),d,span,1140,908],42)
def objects():
    global swatches
    w=begin('Modules')
    shoot('Gallery',frame(w,(.241,-22,56),2300,1580,1.061),22)
    bpy.data.objects['Paper floor'].location.z=-.00024
    for name in HOUSES:
        items=selection(name)
        shoot(name+'-Front',frame(items,(-.535,-1,.348),1320,1090),24)
        shoot(name+'-Rear',frame(items,(.684,1,.285),1320,1090),24)
        shoot(name+'-Roof',frame(items,(.052,-.126,1),1320,1090),22)
        selection(name,open_roof=True,lights=False)
        shoot(name+'-Open',frame(items,(.11,-.502,1.06),1320,1090),26)
    for name,pt,d,span in [('Lake-Bay',(14.194,29.314,1.09),(3.085,-1.144,.973),3.703),('Watch-Tower',(22.583,27.71,1.439),(-1.45,-5.51,7.796),5.223),
              ('Mess-House',(41.777,27.68,.895),(1.53,-4.977,7.849),6.066),
              ('Dry-Store',(29.991,26.36,1.175),(-.757,-3.901,1.338),5.093),
              ('Engine-Hall',(5.553,26.806,1.055),(-2.572,-.875,.77),3.526)]:
        selection(name,open_roof=True,lights=True)
        shoot(name+'-Inside',[pt,d,span,1620,1160],38)
    w=begin('Fleet')
    shoot('Fleet',frame(w,(2.56,-12,9.859),2160,1270,1.075),30)
    for root in w:
        key=root['bw_code']
        v=selection(key)
        shoot(key+'-Near',frame(v,(.901,-1.31,.55),1250,895,1.119),24)
        shoot(key+'-Far',frame(v,(-1.046,1.186,.659),1250,895,1.119),24)
    selection(PUMPER)
    pump=next(q for q in w if q['bw_code']==PUMPER)
    for key,pt,d,span in [('Dials',(-1.849,-.988,1.701),(.643,-2.011,.454),1.773),
               ('Cab',(.153,-.821,1.602),(1.71,-1.53,.668),2.643),
               ('Rear',(-3.728,-.054,2.064),(-2.3,-1.464,1.663),2.938),
               ('Step',(-.724,-.916,.812),(.741,-2.197,.729),1.527)]:
        shoot('Pump-'+key,[pump.matrix_world@Vector(pt),d,span,1530,1120],39)
    # A single orthographic camera and a fixed world-space front axle, even for short bodies.
    q=pump.location
    focus=(q.x-1.66,q.y,1.505)
    for key,options in [('Watch',Spec.preset('WATCH')),
            ('Short',replace(Spec.preset('WATCH'),base='SHORT',paint='CANARY',bullbar=False,beacon=False)),
            ('Long',replace(Spec.preset('WATCH'),base='LONG',paint='FIR',bullbar=True,beacon=True)),
            ('Bare',Spec.preset('QUAY'))]:
        replace_vehicle(pump,options)
        ctx.view_layer.update()
        swatches=asdict(options)
        shoot('Match-'+key,[focus,(4.176,-12.372,3.996),7.171,1340,904],32)
if __name__=='__main__':
    args=sys.argv[sys.argv.index('--')+1:]
    output=R/'Proof.json'
    results=json.loads(output.read_text()) if output.exists() else {}
    functions=dict(sets=sets,action=action,objects=objects)
    active=set(args)-set(functions)-{'pilot'}
    for k,fn in functions.items():
        if k in args or not set(args).intersection(functions):fn()
