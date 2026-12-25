"""Affordance checks with no dependency on source dimensions or names in fingerprints."""
import sys,hashlib
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from inspect_shells import groups_of
from checks import *

def show():
    output={}
    clean()
    seen={}
    for i,code in enumerate(PARTS):
        o=create([rec(code)],lighting=False)[0]
        m=Measured([o])
        assert not m.invalid,(code,m.invalid)
        lo,hi=m.boxes[0]
        if code not in (*BOOTH,*SURFACES):
            assert abs(lo[2])<.005,(code,lo)
        pts=np.concatenate([p for p,_ in m.parts[0]])
        snap=np.unique(np.round((pts-lo)*1e5).astype('<i4'),axis=0)
        stamp=hashlib.sha256(snap.tobytes()).hexdigest()
        assert stamp not in seen,(code,seen.get(stamp))
        seen[stamp]=code
        r=groups_of(o)
        extras=r['groups'][1:]
        if extras:print('Review',code,len(extras),[(g['materials'][:2],g['centre']) for g in extras[:3]],flush=True)
        output[code]=dict(triangles=m.count,vertices=len(pts),normalized_vertex_digest=stamp,
                 lo=lo.round(6).tolist(),hi=hi.round(6).tolist(),group=CATEGORIES[PARTS[code][0]],
                 shells=r['shells'],networks=len(r['groups']),secondary=extras)
        if (i+1)%16==0:print(i+1,'of',len(PARTS),flush=True)
    assert {k:v['networks'] for k,v in output.items() if v['networks']>1}=={'Scale':4,'Apple-press':2}
    (CHECK/'Distinct-parts.json').write_text(json.dumps(output,indent=2))
    print('Distinct geometry signatures:',len(seen),flush=True)
if __name__=='__main__':show()
