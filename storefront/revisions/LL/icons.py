"""Individual renderings, also used as native Blender asset previews."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from lots import *
def product_photo(code):
    clean()
    roots=create([rec(code)])
    r=PARTS[code]
    pts=bounds_of(roots)
    w,d,h=np.ptp(pts,axis=0)
    upper=.65
    if code in SURF:upper=1.66
    elif h<.3*max(w,d):upper=1.96
    elif h<.55*max(w,d):upper=.965
    elif r.kind=='People':upper=.33
    elif r.kind=='Building':upper=.55
    eye=(.512,-1.216,upper)
    if code in ('Leat-Wheel','Post-Bicycle','Tailor-Tricycle','Upright-Piano','Curtained-Fitting-Room','Touring-Car','Orchard-Lorry','Scenic-Omnibus','Ice-Cream-Trike','Postal-Van'):eye=(-.761,-1.231,.592)
    if code=='Skylight':eye=(.344,-1.36,1.277)
    target,delta,span=framing(pts,eye,1,1.155)
    studio(target,delta,span,float(pts[:,2].min()-.0007),paper='WarmPaper',w=480,h=480)
    # Orthographic parallel rays still use the near limit for small items.
    ctx.scene.camera.data.clip_start=min(span*.019,.011)
    render(code,16 if r.kind in ('Building','People') else 11,WORK/'icons')
if __name__=='__main__':
    (WORK/'icons').mkdir(exist_ok=True)
    selected=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
    for i,(name,row) in enumerate(PARTS.items()):
        if selected and name not in selected and row.set not in selected:continue
        if os.environ.get('MD_FORCE')!='1' and (WORK/'icons'/(name+'.png')).is_file():continue
        product_photo(name)
        print('Icon',i+1,'of',len(PARTS),name,flush=True)
