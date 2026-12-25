"""Paired proof for a previously flush transom. The deliberately broken copy is never saved as a model."""
from pathlib import Path
import os,sys,json
sys.path.insert(0,str(Path(__file__).resolve().parent))
from proof_views import *
from coincident import survey
def profile(boat):
    obj=layer(boat,'Rescue dinghy')
    mats=[m.name.split(' | ')[-1].split('.')[0] for m in obj.data.materials]
    rim=set();cap=set()
    mesh=obj.data
    for f in mesh.polygons:
        tag=mats[f.material_index]
        if tag not in ('Cut','Float') or f.normal.x>-.998 or f.center.x>-.996:continue
        (rim if tag=='Float' else cap).update(f.vertices)
    assert rim and cap
    xedge=np.array([mesh.vertices[i].co.x for i in rim])
    xtimber=np.array([mesh.vertices[i].co.x for i in cap])
    assert xedge.std()<2.e-6 and xtimber.std()<2.e-6
    step=(xtimber.mean()-xedge.mean())*1000
    print('Transom return',step,len(rim),len(cap),flush=True)
    assert 8.995<step<9.005
    return obj,float(xedge.mean()),cap,float(step)
def run():
    result={}
    for glb in [False,True]:
        roots=with_studio('Modules',glb)
        truck=next(r for r in roots if r['bw_code']==LAUNCH)
        for r in roots:
            for item in r.children:item.hide_render=r!=truck
        tag='GLB' if glb else 'Blend'
        obj,x,cap,step=profile(truck)
        target=truck.location+Vector((Fit(TRUCKS[LAUNCH]).mid-1.02,0,2.062))
        cam=[target,(-5.4,-1.61,.73),1.334,828,648]
        group=result[tag]=dict(file=sha(path_for('Modules',glb)),inset_mm=round(step,6),proofs={})
        proof('Stern-'+tag+'-Shipped',cam,group['proofs'],15)
        if glb:continue
        # Force the transom and the annular hull rim onto the same plane in a disposable mesh.
        obj.data=obj.data.copy()
        for index in cap:obj.data.vertices[index].co.x=x
        obj.data.update()
        ctx.view_layer.update()
        clashes=survey([('Stern',obj.data,Matrix.Identity(4))])
        overlap=sum(row['freely_visible_mm2'] for row in clashes if any('Float' in n for n in row['pair']) and any('Cut' in n for n in row['pair']))
        assert overlap>30000,overlap
        group['intentional_fault_detected_mm2']=overlap
        proof('Stern-Control-Flush',cam,group['proofs'],15)
        assert sha(path_for('Modules',glb))==group['file']
    save_json('Transom.json',result)
if __name__=='__main__':run()
