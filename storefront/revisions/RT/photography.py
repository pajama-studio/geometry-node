"""Product photography uses registered meshes exclusively. No hero-only textures or props."""
from pathlib import Path
import sys,os
sys.path.insert(0,str(Path(__file__).resolve().parent))
from editions import *
OUT=WORK/('contact' if os.environ.get('PROOF') else 'shoot')
OUT.mkdir(exist_ok=True)
# centre, width in metres, bearing, elevation, screenshot aspect
FRAMES={
 'Listening':('Individual',(-.057,.062,1.018),4.238,9,17.7,1.563),
 'Conversation':('Individual',(-.012,.031,.919),4.411,16,20.1,1.776),
 'Palm':('Individual',(-.954,.186,1.129),1.499,39,18,1.33),
 'Hand':('Individual',(-.866,.144,.923),.797,31,29,1.48),
 'Foyer':('Welcome',(-.297,.577,1.067),4.874,31,17,1.585),
 'Together':('Couples',(.054,.139,.904),4.282,-4,29,1.624),
 'Village':('Family',(-.09,-.147,.939),4.419,11,31,1.563),
 'Blocks':('Play',(-.27,-.381,.941),4.683,14,24,1.64),
 'Brush':('Art',(.019,1.05,.994),4.707,-14,15,1.584),
 'Palette':('Art',(-.48,-.981,.813),1.554,-4,53,1.478),
 'Speaker':('Group',(0,.17,.927),4.334,18,31,1.624),
 'Signal':('Remote',(-.122,-.356,1.182),3.188,61,22.3,1.502),
 'GardenEntry':('Garden-Practice',(-6.62,-13.765,1.724),8.923,-19,21,1.578),
 'Entrance':('Willow-House',(-12.243,-1.689,1.695),10.906,-107,17,1.628),
 'Gallery':('Willow-House',(-7.249,1.41,1.13),7.815,36,21,1.55),
}
def exposure(key):
    clean()
    if key in FRAMES:
        scene,target,span,az,elev,aspect=FRAMES[key]
        rows=plans(scene)
        if key=='Gallery':rows=[r for r in rows if r.y>-.4 and PARTS[r.code].kind!='Roof']
        if key=='Signal':rows=[r for r in rows if r.code not in ['Work-Divider','Remote-Bag']]
        if key in ['Conversation','Listening','Foyer','Together','Village','Speaker','Brush']:
            rows+= [rec('Linden',-1.115,4.692),rec('Pink-Cherry',1.861,4.417)]
        roots=create(rows)
        w=2560 if key in ('Listening','Conversation') else 2080
        if os.getenv('PROOF'):w=846
        h=round(w/aspect)
        delta=Vector((sin(radians(az)), -cos(radians(az)),math.tan(radians(elev)))).normalized()*max(8,span*1.57)
        studio(target,delta,span,-.221,'Paper',w,h,lightsize=9.376 if span<6 else span*1.37)
    else:
        scene=key.split('@')[0]
        rows=plans(scene)
        mode=key.split('@')[-1]
        if mode=='Top' or mode=='Inside':rows=[r for r in rows if PARTS[r.code].kind!='Roof']
        if mode=='Top':rows=[r for r in rows if r.code!='Sun-Louvres']
        if mode=='End':
            rows=[r for r in rows if r.code not in ['Arch-Trellis','Garden-Gate']]
        if mode in ['Case','Skin','Front','Away','Lift','Parts','Empty','Shell','Open']:
            rows=complete(THEMES.index(scene),True,mode not in ['Open','Empty'],False)
            if mode=='Case':rows+=outside(THEMES.index(scene))
            if mode in ['Lift','Parts']:rows=[r._replace(z=WALLH+1.60) if PARTS[r.code].kind=='Roof' else r for r in rows]
            if mode=='Parts':
                rows=[r._replace(y=-1.63) if PARTS[r.code].kind=='Front' else r._replace(x=1.721) if r.code==EAST else r for r in rows]
            if mode in ['Skin','Shell','Empty']:rows=[r for r in rows if PARTS[r.code].kind in ('Roof','Front','Wing','Shell')]
        if mode=='NoPeople':rows=[r for r in rows if PARTS[r.code].kind!='People']
        roots=create(rows)
        w,h=1776,1410
        eye=(.77,-1.358,1.011)
        if scene in [MASTER,ALTERNATE]:w,h=2240,1740;eye=(.849,-1.32,1.19)
        if scene==MASTER:eye=(-.819,-1.242,1.187);h=1512
        if mode=='Inside':
            eye=(-.294,-1.058,2.143) if scene==MASTER else (.761,-1.303,2.643)
        if mode=='Top':
            eye=(0,0,1)
            w,h=(2240,1410) if scene==MASTER else (1838,2182)
        if scene==FOCUS:eye=(.544,-1.498,1.024);w,h=2176,1344
        if mode in ['Case','Away']:eye=(-.795,1.348,.761)
        if mode in ['Parts','Lift','Open','Front','Skin','Shell','Empty','Cut']:
            eye=(1.012,-1.318,1.405)
            w,h=1662,1548
        if scene in ('Remote',):eye=(.491,-1.513,1.134)
        if scene=='Individual' and mode not in ('Case','Away'):eye=(.629,-1.573,1.122)
        if os.getenv('PROOF'):h=round(840*h/w);w=840
        back='Parchment' if scene in ('Individual','Remote','Group','Welcome',FOCUS) else 'Paper'
        target,delta,span=framing(bounds_of(roots),eye,w/h,1.082)
        if mode in ['Lift','Front','Open','Skin','Empty','Cut']:
            target=(0,0,1.873);span=10.819
        studio(target,delta,span,-.221,back,w,h)
    if mode_name(key)=='Lift':
        bpy.data.objects['Early sun'].data.energy=2.15
    render(key,7 if os.getenv('PROOF') else int(os.getenv('SAMPLES','18')),OUT)
def mode_name(key):return key.split('@')[-1]
if __name__=='__main__':
    keys=sys.argv[sys.argv.index('--')+1:]
    for key in keys:
        if os.getenv('SKIP')=='1' and (OUT/(key+'.png')).exists():continue
        exposure(key)
