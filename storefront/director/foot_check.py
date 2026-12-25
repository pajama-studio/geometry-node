"""Measure the actual, evaluated soles and flat support at 8x the nominal 24 Hz frame rate."""
from pathlib import Path
import os,json,bpy,sys,hashlib,time
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent))
from precision import actors,travel,entries,ctx,qa,target,WALKS,sha
from exchange import snapshot
proof=json.loads((qa/'Foot-controls.json').read_text())
out=qa/'Soles';out.mkdir(exist_ok=True)
trial=os.environ.get('TRIAL')
source=Path(trial)/'Town-at-Work/Walk-Cycles.blend' if trial else target
assert sha(source)==proof['output']and sha(WALKS)==proof['input']
class Sole:
    def __init__(self,r):
        self.arm=r
        self.n=r['tw_number'];p=entries[self.n-1]
        self.name=r.name
        self.stride=travel(p)
        self.object=next(o for o in r.children if o['tw_layer']=='Shoes')
        rest=np.array([tuple(v.co)for v in self.object.data.vertices])
        self.ids={s:np.flatnonzero((rest[:,0]*s>0)&(rest[:,2]<.00011))for s in (-1,1)}
        self.initial={};self.record={};self.raw=[]
        assert min(map(len,self.ids.values()))>6
    def worst(self,tag,value,f):
        if tag not in self.record or abs(value)>abs(self.record[tag]['mm']):
            self.record[tag]=dict(mm=float(value),frame=f)
    def sample(self,f,graph):
        obj=self.object.evaluated_get(graph)
        raw=np.empty(len(obj.data.vertices)*3,dtype='f')
        obj.data.vertices.foreach_get('co',raw)
        tr=np.array(obj.matrix_world)
        v=(raw.reshape(-1,3)@tr[:3,:3].T+tr[:3,3])*1000
        z=v[:,2].min()
        self.worst('ground',z,f)
        self.raw.append(float(z))
        if f==1:self.return_point=v.copy()
        if f==33:self.worst('seam',np.linalg.norm(self.return_point-v,axis=1).max(),f)
        for s,index in self.ids.items():
            t=f-1+(16 if s==-1 else 0)
            phase=t%32
            if not 3<=phase<=13:continue
            pts=v[index].copy()
            pts[:,1]-=self.stride*1000*(f-1)/32
            key=(s,int(t//32))
            if key not in self.initial:self.initial[key]=pts
            gap=float(np.linalg.norm(self.initial[key]-pts,axis=1).max())
            self.worst('slip',gap,f)
            self.worst('flat',np.max(np.abs(pts[:,2])),f)
    def result(self):return dict(actor=self.name,n=self.n,stride_m=self.stride,worst=self.record,ground_profile_mm=self.raw)
def run(n,original=False):
    begin=time.monotonic()
    cast=actors(n,WALKS if original else source)
    items=[Sole(a)for a in cast]
    s=ctx.scene
    for k in range(257):
        s.frame_set(1+k//8,subframe=(k%8)/8)
        graph=ctx.evaluated_depsgraph_get()
        for shoe in items:shoe.sample(1+k/8,graph)
    report=[item.result()for item in items]
    peaks={v:max((abs(a['worst'][v]['mm']),a['n'],a['worst'][v]['frame'])for a in report)for v in ('ground','seam','slip','flat')}
    name=('before'if original else 'after')+'-%02d.json'%n
    data=dict(group=n,source=sha(WALKS if original else source),samples=sum(len(row['ground_profile_mm'])for row in report),actors=report,peaks=peaks)
    (out/name).write_text(json.dumps(data,indent=1))
    print('MEASURED',name,data['samples'],peaks,round(time.monotonic()-begin,1),flush=True)
def report():
    all_data={}
    for mode,key in [('before','input'),('after','output')]:
        paths=[out/(mode+'-%02d.json'%i)for i in range(1,11)]
        groups=[json.loads(p.read_text())for p in paths]
        assert all(g['source']==proof[key] for g in groups)
        rows=[r for g in groups for r in g['actors']]
        assert [r['n']for r in rows]==list(range(1,101))
        total=sum(g['samples']for g in groups)
        idx={v:max((abs(a['worst'][v]['mm']),a['n'],a['worst'][v]['frame'])for a in rows)for v in ('ground','seam','slip','flat')}
        all_data[mode]=dict(source=proof[key],samples=total,files={p.name:sha(p)for p in paths},worst=idx)
        assert total==25700
        print(mode,idx,flush=True)
    after=all_data['after']['worst']
    assert after['ground'][0]<.15 and after['flat'][0]<.15 and after['slip'][0]<.16 and after['seam'][0]<.01
    (qa/'Soles.json').write_text(json.dumps(dict(people=100,blender=bpy.app.version_string,fps=24,intervals_per_frame=8,rate_hz=192,
         limits_mm=dict(ground=.15,flat=.15,slip=.16,seam=.01),results=all_data,passed=True),indent=1))
if __name__=='__main__':
    for val in sys.argv[sys.argv.index('--')+1:]:
        if val=='report':report()
        else:
            for n in range(1,11)if val=='all'else [int(val)]:
                run(n,False)
                if not os.getenv('AFTER_ONLY'):run(n,True)

