"""Check paired hands, equipment, heads and support at half-frame intervals.
The nearest vertex to a surface is a measured witness, not a mathematical
minimum over edge pairs. Triangle intersections are checked independently.
"""
import sys,os,time,json,hashlib,bpy
from pathlib import Path
import numpy as np
from mathutils.bvhtree import BVHTree
sys.path.insert(0,str(Path(os.environ['D'])/'town-at-work'))
from exchange import snapshot
from hands import zone
root=Path(os.environ['ARENA'])
sheet=os.getenv('STORY_SHEET')=='1'
src=Path(os.environ['DUET_NATIVE'])if sheet else root/'Duets/Duets.blend'
qa=Path(os.environ['QA'] if sheet else os.environ['SQA'])
base=Path(os.environ['QA'])
meta=json.loads((base/'Native.json').read_text())
cases=json.loads((base/'Exports.json').read_text())['cases'][16:50]if sheet else json.loads((base/'Exports.json').read_text())['cases'][:16]
assert len(cases)==len(meta['scenes'])==(34 if sheet else 16)
roles=json.loads((root/'Town-at-Work/Catalogue.json').read_text())['roles']
digest=hashlib.sha256(src.read_bytes()).hexdigest()
assert digest==meta['sha256']
bpy.ops.wm.open_mainfile(filepath=str(src),load_ui=False,use_scripts=False)
ctx=bpy.context
class Inspect:
    def __init__(self,arm,label):
        self.arm=arm
        self.name=label['code']
        self.hand=label['hand']
        self.tri={}
        self.zone={}
        for ob in arm.children:
            name=ob['tw_layer']
            self.tri[name]=[tuple(t.vertices) for t in ob.data.loop_triangles]
            if name.endswith(' hand'):
                self.zone[name]=[zone(ob.data,t.polygon_index)for t in ob.data.loop_triangles]
        self.record={'actor':self.name,'hands':self.hand,'contact_minimum':{},'hits':{},'minimum_vertex_surface_mm':{},'samples':0,'maximum_floor_error_mm':0.}
        assert self.hand in ('Both','Left','Right')
    def tree(self,name):
        if name not in self.trees:
            self.trees[name]=BVHTree.FromPolygons(self.pts[name],self.tri[name],all_triangles=True)
        return self.trees[name]
    def meet(self,a,b):
        l,r=self.bounds[a],self.bounds[b]
        if np.any(l[1]<r[0]) or np.any(r[1]<l[0]):return []
        return self.tree(a).overlap(self.tree(b))
    def invalid(self,tag):
        self.record['hits'].setdefault(tag,[]).append(self.frame)
    def witness(self,a,b):
        key=a+' / '+b
        values=self.record['minimum_vertex_surface_mm']
        mm=values.get(key,{'value':100000.0})['value']
        for x,y in ((a,b),(b,a)):
            pts=self.pts[x]
            mn,mx=self.bounds[y]
            distance=np.maximum(np.maximum(mn-pts,pts-mx),0.)
            d=np.einsum('ij,ij->i',distance,distance)
            indices=np.nonzero(d<(mm*.001)**2)[0]
            if len(indices)==0:continue
            t=self.tree(y)
            for i in indices[np.argsort(d[indices])]:
                if d[i]>=(mm*.001)**2:break
                ret=t.find_nearest(pts[i],mm*.001)
                if ret[3]is not None and mm>ret[3]*1000.:
                    mm=ret[3]*1000.
                    values[key]=dict(value=float(mm),frame=self.frame,vertex_on=x,index=int(i))
    def sample(self,f):
        self.frame=f
        self.pts=snapshot(self.arm)
        self.trees={}
        self.bounds={k:(v.min(axis=0),v.max(axis=0))for k,v in self.pts.items()}
        self.record['samples']+=1
        self.record['maximum_floor_error_mm']=max(self.record['maximum_floor_error_mm'],abs(float(self.bounds['Shoes'][0][2]))*1000.)
        hands=('Left hand','Right hand')
        for hand in hands:
            grip=self.meet(hand,'Equipment')
            if self.hand in ('Both',hand.split(' ')[0]):
                zones=set(self.zone[hand][i]for i,j in grip)
                self.record['contact_minimum'][hand]=min(len(zones),self.record['contact_minimum'].get(hand,20))
                if len(zones)<2:self.invalid(hand+' support')
            elif grip:self.invalid(hand+' not carrying')
            if not self.meet(hand,'Sleeves'):self.invalid(hand+' cuff')
        if self.meet(*hands):self.invalid('palm crossing')
        for k in (*hands,'Equipment'):
            for other in ('Face','Hair and hat','Coat','Trousers','Neck','Shoes'):
                if self.meet(k,other):self.invalid(k+' / '+other)
            if k=='Equipment' and self.meet(k,'Sleeves'):self.invalid('Equipment / Sleeves')
            self.witness(k,'Face')
        return min(x[0][0]for x in self.bounds.values()),max(x[1][0]for x in self.bounds.values())
start=time.monotonic()
result=[]
for i,(row,setup) in enumerate(zip(cases,meta['scenes']),1):
    s=ctx.window.scene=bpy.data.scenes[setup['scene']]
    ctx.view_layer.update()
    rigs=[]
    for key in ('left','right'):
        r=roles[row[key]-1]
        rigs.append(Inspect(s.objects[r['code']],r))
    lo=100000
    for t in range(192):
        s.frame_set(1+t//2,subframe=.5*(t%2))
        a,b=[r.sample(1+t*.5) for r in rigs]
        lo=min(lo,float(b[0]-a[1])*1000.)
    rec=dict(scene=s.name,minimum_gap_mm=lo,actors=[r.record for r in rigs])
    result.append(rec)
    print('CHECK',i,s.name,round(lo,3),[list(r.record['hits']) for r in rigs],round(time.monotonic()-start,1),flush=True)
    if os.environ.get('CONTACT_PILOT'):break
errors=sum(len(v)for row in result for actor in row['actors']for v in actor['hits'].values())
data={'blender':bpy.app.version_string,'archive_source':digest,'fps':24,'samples_per_second':48,'scenes':result,
      'actor_samples':sum(a['samples']for s in result for a in s['actors']),
      'closest_side_gap_mm':min(v['minimum_gap_mm']for v in result),
      'minimum_support_zones':min(d for s in result for a in s['actors'] for d in a['contact_minimum'].values()),
      'max_floor_error_mm':max(a['maximum_floor_error_mm']for s in result for a in s['actors']),
      'flags':errors}
name='Contacts.json' if len(result)==len(cases) else 'Contacts-preview.json'
(qa/name).write_text(json.dumps(data,indent=1))
print('SAMPLES',data['actor_samples'],'GAP',data['closest_side_gap_mm'],'MAX FLOOR ERROR',data['max_floor_error_mm'],'FLAGS',errors,flush=True)
assert data['closest_side_gap_mm']>118.0 and data['minimum_support_zones']>=2 and data['max_floor_error_mm']<.15 and errors==0
