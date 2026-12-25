"""Inspect native contact graphs at rest and after evaluated pose changes."""
from pathlib import Path
import sys,os,json,time,collections
sys.path.insert(0,str(Path(__file__).resolve().parent))
from maker import *
from mathutils.bvhtree import BVHTree
import numpy as np
from hands import zone
def inspect(root,evaluated=False):
    ctx.view_layer.update()
    graph=ctx.evaluated_depsgraph_get()
    meshes=[];points=[];tri=[];layers=[];tints=[];finger=[];components=collections.Counter()
    human={}
    parts={}
    for o in root.children:
        if o.type!='MESH':continue
        me=o.evaluated_get(graph).data if evaluated else o.data
        pos=root.matrix_world.inverted_safe()@o.matrix_world
        layer=o['tw_layer']
        off=len(points)
        bm=bmesh.new();bm.from_mesh(me)
        bad=sum(not e.is_manifold or not e.is_contiguous for e in bm.edges)
        flat=sum(t.area<1e-14 for t in me.loop_triangles)
        parts[layer]=dict(triangles=len(me.loop_triangles),vertices=len(me.vertices),chi=len(me.vertices)-len(me.edges)+len(me.polygons),broken=bad,flat=flat)
        bm.free()
        points.extend([pos@v.co for v in me.vertices])
        mats=[m.name.split(' | ')[-1].split('.')[0] for m in me.materials]
        for f in me.loop_triangles:
            tri.append(tuple(off+i for i in f.vertices));layers.append(layer)
            tints.append(mats[f.material_index])
            finger.append(zone(me,f.polygon_index) if layer.endswith(' hand') else '')
    parents=list(range(len(points)))
    def rootof(i):
        while parents[i]!=i:
            parents[i]=parents[parents[i]]
            i=parents[i]
        return i
    def merge(a,b):
        a,b=rootof(a),rootof(b)
        if a!=b:parents[a]=b
    for a,b,c in tri:merge(a,b);merge(b,c)
    sh=[rootof(t[0]) for t in tri]
    shells={s:layers[i] for i,s in enumerate(sh)}
    components=collections.Counter(shells.values())
    grid=BVHTree.FromPolygons(points,tri,all_triangles=True)
    within=collections.Counter();first={}
    cross=collections.Counter()
    fingers=collections.defaultdict(set)
    for i,j in grid.overlap(grid):
        if i>=j:continue
        x,y=sh[i],sh[j]
        a,b=layers[i],layers[j]
        if x!=y:
            merge(x,y)
            if a!=b:
                cross[' / '.join(sorted((a,b)))]+=1
                if b=='Equipment' and finger[i]:fingers[a].add(finger[i])
                if a=='Equipment' and finger[j]:fingers[b].add(finger[j])
        if x==y or a==b and a=='Sleeves':
            if not set(tri[i]).isdisjoint(tri[j]):
                continue
            name=' '.join([a,tints[i],finger[i],finger[j]]).strip()
            within[name]+=1
            if name not in first:first[name]=[round(v,5) for v in points[tri[i][0]]]
    net=collections.defaultdict(list)
    for i,(a,b,c) in enumerate(tri):
        net[rootof(a)].append(i)
    loose=[]
    for _,ids in sorted(net.items(),key=lambda kv:-len(kv[1]))[1:]:
        i=ids[0]
        vs={v for t in ids for v in tri[t]}
        coords=np.array([list(points[v]) for v in vs])
        loose.append([layers[i],tints[i],len(ids),coords.mean(0).round(4).tolist(),np.ptp(coords,axis=0).round(4).tolist()])
    return dict(layers=parts,triangles=len(tri),contact_pairs=dict(cross),folds=dict(within),first_fold=first,loose=loose,connections=len(net),
        groups=dict(components),grip={k:sorted(v) for k,v in fingers.items()})
def main():
    clean()
    args=sys.argv[sys.argv.index('--')+1:]
    ids=[int(i)-1 for i in args] or list(range(100))
    results={};t=time.monotonic()
    rig=bool(os.getenv('RIG'))
    for j in ids:
        p=entries[j]
        try:
            root=person(p,col(p.code),rigged=rig,gear=not os.getenv('BARE'))
            if os.getenv('MOVE'):
                import rigging
                rigging.pose_test(root,os.getenv("MOVE"))
            row=inspect(root,rig)
            results[p.code]=row
            if row['loose'] or row['folds'] or os.getenv('VERBOSE'):
                print('FLAG',p.code,row['folds'],row['loose'][:3],row['grip'],flush=True)
        except Exception as err:
            import traceback
            traceback.print_exc()
            print('FAIL',p.code,str(err),flush=True);results[p.code]={'error':str(err)}
        if (j+1)%10==0 or len(ids)<8:
            print('DONE',j+1,round(time.monotonic()-t,2),flush=True)
            clean()
    out=WORK/'logs'/(os.getenv('REC','contacts')+'.json')
    out.write_text(json.dumps(results,indent=1))
    print('Inspected',len(results),'errors',sum('error' in v for v in results.values()))
if __name__=='__main__':main()
