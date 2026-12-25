"""Foley and tune change with the second character. The solo mixes pan to their respective side for the replay."""
import os,sys,copy,hashlib,wave,json
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
os.environ['ARENA']=str(Path(os.environ['SW'])/'extracted/Town-at-Work-Studio')
import sounds
work=Path(os.environ['SW'])/'conduct'
scene=copy.deepcopy(sounds.points['scenes'][0])
sounds.dest=work
source=Path(os.environ['ARENA'])/'In-Motion/Sound/Scene-01.wav'
def read(p):
    with wave.open(str(p),'rb')as a:
        assert a.getparams()[:4]==(2,2,48000,192000)
        return np.frombuffer(a.readframes(192000),dtype='<i2').reshape(-1,2).astype(np.float64)
first=read(source);ana=scene['actors'][1]
def earlier(f):return (f-1-32)%96+1
ana['cue']=earlier(ana['cue'])
for s in ana['steps']:
    for k in ('lift','peak','land'):s[k]=earlier(s[k])
for k in ('tool','head'):
    ana[k]['peak_speed_frame']=earlier(ana[k]['peak_speed_frame'])
    ana[k]['peaks']=sorted(earlier(t)for t in ana[k]['peaks'])
assert ana['cue']==35 and ana['steps'][0]['land']==72
log=sounds.record(1,scene)
assert log['markers']==[56,35]and log['footfalls']==[72,79]
alt=read(work/'Scene-01.wav')
a,b=first.mean(axis=1),alt.mean(axis=1)
replay=np.stack((a*.84+b*.16,b*.84+a*.16),axis=1)
mix=np.rint(np.concatenate([first,alt,replay]))
assert mix.shape==(576000,2)and abs(mix).max()<30000
assert not mix[[0,191999,192000,383999,384000,-1]].any()
with wave.open(str(work/'Who-leads.wav'),'wb')as f:
    f.setparams((2,2,48000,0,'NONE','none'));f.writeframes(mix.astype('<i2').tobytes())
log.update(reference=sounds.sha(source),master=sounds.sha(work/'Who-leads.wav'),stage='Luc then Ana, Ana then Luc, side by side')
(work/'Music.json').write_text(json.dumps(log,indent=1))
print('AUDIO',mix.shape,abs(mix).max(),log['master'])

