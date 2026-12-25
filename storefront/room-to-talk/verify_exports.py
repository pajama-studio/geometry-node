"""Independent re-import from the offline scene engine. Exercise remixed room boundaries."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from verify import *
from audit import check
def validate():
    folder=WORK/'Exports'
    data=json.loads((folder/'Samples.json').read_text())
    reports={}
    for k,v in data['samples'].items():
        target=folder/(k+'.glb')
        with (folder/(k+'.csv')).open(newline='') as fp:
            lines=list(csv.reader(fp))[1:]
        plan=[rec(q[1],float(q[2]),float(q[3]),float(q[5]),float(q[4])) for q in lines]
        assert hashlib.sha256(target.read_bytes()).hexdigest()==v['hash']
        clean()
        assert bpy.ops.import_scene.gltf(filepath=str(target),merge_vertices=False,import_shading='NORMALS')=={'FINISHED'}
        ctx.view_layer.update()
        roots,err=indexed(plan)
        metrics=Measured(roots)
        s=v['stats']
        assert metrics.count==s['triangles'] and metrics.unique==s['unique']
        assert len(metrics.cache)==s['meshes'] and len(roots)==s['placed'] and not metrics.invalid
        assert not any(o.library for o in ctx.scene.objects)
        info=dict(positions=len(roots),max_transform_delta=round(err,8),triangles=metrics.count,stored=metrics.unique,bounds=metrics.extents())
        if k.endswith('-remix') or k=='First-Visit-closed':
            hits=[]
            for i in range(len(roots)):
                lo,hi=metrics.boxes[i]
                common=np.minimum(hi,metrics.high[:i])-np.maximum(lo,metrics.low[:i])
                for j in np.where(np.all(common>.00003,axis=1))[0]:
                    # STL-style glTF imports split vertices on flat edges. Use a narrow
                    # world-bounds pass, then rerun on the original welded components.
                    hits.append((i,int(j)))
            info.update(bounds_candidates=len(hits))
            del roots,metrics
            contacts=check(k,plan)
            info['intersections']=contacts['overlap_pairs']
        reports[k]=info
        print('Reopened export',k,info['positions'],info['triangles'],flush=True)
    dump(reports,'Studio-reimport')
    assert all(not x.get('intersections') for x in reports.values()),[(k,x['intersections']) for k,x in reports.items() if x.get('intersections')]
if __name__=='__main__':validate()

