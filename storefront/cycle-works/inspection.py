"""Release close-ups of the blue-side brake, chain, hitch and actual view through glass."""
from pathlib import Path
import sys,hashlib
sys.path.insert(0,str(Path(__file__).resolve().parent))
from photos import *
trial=os.environ.get('INSPECT_TRIAL')=='1'
target=WORK/('inspection-tiny' if trial else 'inspection')
target.mkdir(exist_ok=True)
log={}
def capture(key,focus,delta,span,w=1260,h=930,mm=None,nee=19):
    camera(focus,delta,span,w,h,mm)
    outw,outh=(w,h) if not trial else (round(.29*w),round(.29*h))
    render(key,nee if not trial else 4,target,outw,outh)
    digest=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
    path=Path(bpy.data.filepath)
    log[key]=dict(source=path.name,source_sha256=digest(path),script_sha256=digest(__file__),
        output_sha256=digest(target/(key+'.png')),size=[outw,outh],focus=list(focus),delta=list(delta),ortho_width=span,lens_mm=mm)
def main():
    r=load_native('Hire-Row',SOURCE)
    visible(r,lambda o,c:o['wh_code'] not in ('Shade-tree',WORKS,'Route-post') and not 269<=o['wh_id']<=275)
    capture('Parking',(17.989,8.646,1.242),(-14.882,-5.962,6.668),11.697,1610,1182)
    r=load_native('Fleet',SOURCE)
    visible(r,lambda o,c:o['wh_id'] in (1,7,8))
    capture('Side-hitch',(-.906,-1.727,.345),(.159,1.081,.606),.971)
    capture('Trailer-cat',(-1.799,-1.831,.361),(-.647,1.164,1.416),1.51)
    visible(r,lambda o,c:o['wh_id']==4)
    capture('Drive',(2.943,-.073,.298),(.156,-1.454,.176),.98)
    capture('Brake',(2.693,.058,.362),(-.643,1.875,.41),.394)
    capture('Linkage',(4.023,.169,.351),(.319,1.64,.265),1.106)
    r=load_native('Open-Bay',SOURCE)
    visible(r,lambda o,c:o['wh_code'] in (WORKS,SQUARE))
    capture('Corner-glass',(7.341,3.474,1.451),(.676,-2.795,.4),2.224,1440,1064,43)
    capture('Doorway',(3.661,6.412,1.431),(.778,-5.910,.372),3.,1504,1112,39,31)
    capture('Roof-joint',(8.353,5.922,4.353),(2.453,-1.577,2.038),2.465)
    capture('Shop-floor',(1.327,6.346,1.316),(3.552,-.661,.539),3.,1504,1112,39,35)
    r=load_native('Modules',SOURCE)
    for k,t,d,f in [
           (LAB,(2.938,3.872,1.393),(.051,-3.332,.276),26),
           (CLUB,(4.003,2.873,1.111),(-1.786,-1.209,.496),25),
           (HIRE,(2.327,3.642,1.118),(.663,-2.967,.531),34)]:
        ob=next(o for o in r if o['wh_code']==k)
        visible(r,lambda o,c:o==ob)
        capture(k+'-Inside',Vector(t)+ob.location,d,3,1332,988,f,36)
    if not trial:(CHECK/'Detail-provenance.json').write_text(json.dumps(log,indent=1)+'\n')
if __name__=='__main__':main()

