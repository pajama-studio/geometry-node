"""Evaluate the delivered animation frame by frame, including the interpolated poses."""
from pathlib import Path
import sys,os,collections,time,json,hashlib
sys.path.insert(0,str(Path(__file__).resolve().parent))
from timeline import *
from mathutils.bvhtree import BVHTree
from hands import zone
from rig_check import checkroot
from itertools import combinations
from inspect_model import inspect
from dress_rehearsal import failures

def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def joined(a,b):
    return bool(np.all(a[1]>=b[0]) and np.all(b[1]>=a[0]))
def box(vs):
    return vs.min(axis=0),vs.max(axis=0)
def bounds(items):
    return np.min([x[0] for x in items],axis=0),np.max([x[1]for x in items],axis=0)
class Net:
    def __init__(self,mesh,label):
        me=mesh
        self.tri=[tuple(t.vertices)for t in me.loop_triangles]
        self.vsize=len(me.vertices)
        self.face=[t.polygon_index for t in me.loop_triangles]
        self.label=label;self.index=[]
        parent=list(range(self.vsize))
        def root(i):
            while parent[i]!=i:
                parent[i]=parent[parent[i]]
                i=parent[i]
            return i
        for a,b,c in self.tri:
            i,j,k=root(a),root(b),root(c);parent[i]=k;parent[j]=k
        self.grp=[root(t[0])for t in self.tri]
        self.pieces=len(set(self.grp))
        self.zones=[zone(me,i) for i in self.face]if label.endswith(' hand')else None
        self.n=[set(t) for t in self.tri]
        self.active=label in ('Left hand','Right hand','Neck','Coat','Sleeves','Shoes','Trousers')
    def tree(self,V):
        return BVHTree.FromPolygons(V,self.tri,all_triangles=True)
    def folded(self,tree):
        g=self.grp;N=self.n;tt=self.tri
        mode=self.label=='Sleeves'
        return sum(i<j and (mode or g[i]==g[j]) and N[i].isdisjoint(tt[j]) for i,j in tree.overlap(tree))
class Actor:
    def __init__(self,r):
        self.r=r;self.n=r['tw_number']
        self.p=entries[self.n-1]
        self.card=cards[self.n]
        self.net={o['tw_layer']:Net(o.data,o['tw_layer'])for o in r.children}
        self.initial=None;self.peak=None
        self.trouble=collections.defaultdict(list)
        self.ratings=collections.defaultdict(float)
        self.mins={'plants':10000}
        self.sig={}
        self.grip=collections.defaultdict(lambda:100)
        self.faces={}
        self.rig=checkroot(r,False)
        assert r.animation_data.action['tw_number']==self.n
        self.rest=None
        self.full=0
        self.hands=['Left hand','Right hand'] if not self.p.hand else ['Left hand' if self.p.hand==1 else 'Right hand']
        self.metrics=[]
        self.mats={}
        for ob in r.children:
            if ob['tw_layer']=='Shoes':
                toe=np.array([list(v.co) for v in ob.data.vertices])
                self.bottom={s:np.flatnonzero((toe[:,2]<.00011)&(toe[:,0]*s>0))for s in (-1,1)}
    def fail(self,issue):
        self.trouble[issue].append(int(ctx.scene.frame_current))
    def measure(self,key,v,threshold=None):
        if self.ratings[key]<v:self.ratings[key]=float(v)
        if threshold is not None and v>threshold:self.fail(key)
    def frame(self,f,do_mesh=True):
        r=self.r
        m=monitor(r,self.p,False)
        for n,v in m['ik'].items():self.measure(('wrist' if n.startswith('Hand') else 'ankle')+'_target_mm',v*r.scale[0],.15)
        v=snapshot(r);self.v=v
        self.bx={k:box(t) for k,t in v.items()}
        self.bbox=bounds(list(self.bx.values()))
        self.trees={}
        if self.initial is None:self.initial=v
        mag=np.linalg.norm(v['Face'].mean(0)-self.initial['Face'].mean(0))
        self.measure('head_travel_mm',mag*1000)
        mag=np.linalg.norm(v['Equipment'].mean(0)-self.initial['Equipment'].mean(0))
        self.measure('load_travel_mm',mag*1000)
        self.measure('ground_delta_mm',abs(self.bx['Shoes'][0][2])*1000,.15)
        for s,idxs in self.bottom.items():
            if getattr(self,'is_walk',False):continue
            if s==self.card.step[0]:continue
            dist=np.linalg.norm(v['Shoes'][idxs]-self.initial['Shoes'][idxs],axis=1)
            self.measure('planted_slip_mm',np.max(dist)*1000,.15)
        if f==97 and not self.stage:
            drift=max(np.max(np.linalg.norm(v[k]-self.initial[k],axis=1))for k in v)
            self.measure('loop_delta_mm',drift*1000,.008)
        # A rigid carry should transform the tool and the loaded fingers together.
        eq=r.pose.bones['Equipment']
        trans=(r.matrix_world@eq.matrix).inverted()
        for label in self.hands:
            pts=v[label]
            hand=r.pose.bones['Hand'+('.L' if label.startswith('Left') else '.R')]
            rel=np.array(trans@r.matrix_world@hand.matrix)
            if label not in self.mats:self.mats[label]=rel
            self.measure('palm_vs_load_mm',np.linalg.norm(rel[:3,3]-self.mats[label][:3,3])*r.scale[0]*1000,.08)
        if not do_mesh:return
        self.full+=1
        for label,m in self.net.items():
            if m.active:
                total=m.folded(self.tree(label))
                if total:self.fail(label+' folds')
        # Separate solid parts may interlock at a seam. Check joined skins,
        # the carrier's grip and contacts beyond those seams separately.
        for k in ['Left hand','Right hand']:
            for label in ['Coat','Trousers','Neck','Face','Hair and hat','Shoes']:
                if self.overlap(k,label):self.fail(k+' / '+label)
            hits=self.overlap(k,'Equipment')
            if k not in self.hands:
                if hits:self.fail('free palm vs load')
            else:
                contact=set(self.net[k].zones[i] for i,j in hits)
                self.grip[k]=min(self.grip[k],len(contact))
                if len(contact)<2:self.fail('load support '+k)
            if not self.overlap(k,'Sleeves'):self.fail('cuff gap '+k)
        for other in ['Coat','Trousers','Neck','Face','Hair and hat','Shoes','Sleeves']:
            if self.overlap('Equipment',other):self.fail('Equipment / '+other)
        for other in ['Face','Trousers','Hair and hat','Neck']:
            if self.overlap('Sleeves',other):self.fail('Sleeves / '+other)
        if self.overlap('Left hand','Right hand'):self.fail('palms crossing')
        if self.overlap('Face','Coat'):self.fail('chin on collar')
        for a,b in [('Coat','Neck'),('Neck','Face'),('Shoes','Trousers'),('Sleeves','Coat'),('Hair and hat','Face'),('Coat','Trousers')]:
            if not self.overlap(a,b):self.fail(a+' to '+b+' gap')
    def tree(self,k):
        if k not in self.trees:self.trees[k]=self.net[k].tree(self.v[k])
        return self.trees[k]
    def overlap(self,k,l):
        if not joined(self.bx[k],self.bx[l]):return []
        return self.tree(k).overlap(self.tree(l))
    def result(self):
        return dict(frames=self.full,job=self.p.role,id=self.n,action=self.r.animation_data.action.name,
            rig=self.rig,mm={k:round(v,6) for k,v in self.ratings.items()},minimum_support_zones=dict(self.grip),flags=dict(self.trouble))

def gather(n):
    s=ctx.scene
    path=KIT/('Duck-Crossing.blend'if n==0 else 'Motions/'+team(n)+'.blend')
    if n:
        roots=read_clip(n)
    else:
        bpy.ops.wm.open_mainfile(filepath=str(path))
        roots=sorted([r for r in ctx.scene.objects if r.type=='ARMATURE'],key=lambda x:x.name)
    assert not bpy.data.libraries and not list(bpy.utils.blend_paths(absolute=True,packed=False,local=True))
    s=ctx.scene
    assert s.frame_start==1 and s.frame_end==(96 if n else 192) and s.render.fps==24
    s.frame_set(1)
    names=os.getenv('PICK','').split()
    stats=[Actor(r)for r in roots if not names or str(r['tw_number']) in names]
    for item in stats:item.stage=not n
    frames=range(1,98 if n else 193,int(os.getenv('GAP','1')))
    saved=[]
    started=time.monotonic()
    first=set()
    for i,f in enumerate(frames):
        s.frame_set(f)
        for a in stats:a.frame(f)
        for a,b in combinations(stats,2):
            if not joined(a.bbox,b.bbox):continue
            hit=False
            for k,ba in a.bx.items():
                for l,bb in b.bx.items():
                    if joined(ba,bb) and a.tree(k).overlap(b.tree(l)):
                        hit=True;break
                if hit:break
            if hit:a.fail('touches '+b.p.code)
        for a in stats:
            for name in a.trouble:
                if (a.n,name) not in first:
                    first.add((a.n,name)); print('ISSUE',f,a.n,name,flush=True)
        if i%12==0:print('Tested',n,f,len(stats),'time',round(time.monotonic()-started,2),flush=True)
    results={a.r.name:a.result()for a in stats}
    out=CHECK/'Playback' if not os.getenv('RUN') else WORK/'logs'/os.getenv('RUN')
    out.mkdir(parents=True,exist_ok=True)
    (out/(path.stem+'.json')).write_text(json.dumps(dict(filename=str(path.relative_to(KIT)),sha256=sha(path),
         frames=len(frames),duration_seconds=s.frame_end/24,count=len(stats),actors=results),indent=1))
    print('Completed',path.stem,len(frames),len(roots),len(first),'flags',flush=True)
if __name__=='__main__':
    for group in list(map(int,sys.argv[sys.argv.index('--')+1:]))or range(11):gather(group)

