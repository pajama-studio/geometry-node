"""Consolidate all rigid components into one interoperable glTF animation."""
from pathlib import Path
import os,struct,json,hashlib
d=Path(os.environ['O'])
for name,seconds in [('Birdsong',8),('Carol-Square',8),('Lantern-Lane',8)]:
    p=d/'Frostwick'/'GLB'/(name+'.glb')
    b=p.read_bytes()
    n=struct.unpack_from('<I',b,12)[0]
    doc=json.loads(b[20:20+n])
    if len(doc['animations'])==1:continue
    assert len(doc['animations'])==7
    clip=dict(name=name,channels=[],samplers=[])
    seen=set()
    for part in doc['animations']:
        for ch in part['channels']:
            item=(ch['target']['node'],ch['target']['path'])
            assert item not in seen
            seen.add(item)
            ch['sampler']+=len(clip['samplers'])
            clip['channels'].append(ch)
        for sampler in part['samplers']:
            a=doc['accessors'][sampler['input']]
            assert a['min']==[0] and a['max']==[seconds]
            t=doc['accessors'][sampler['output']]
            assert a['count']==t['count']
            clip['samplers'].append(sampler)
    assert len(seen)==13
    doc['animations']=[clip]
    payload=json.dumps(doc,ensure_ascii=False,separators=(',',':')).encode()
    payload+=b' '*(-len(payload)%4)
    size=len(b)-n+len(payload)
    blob=b[:8]+struct.pack('<II',size,len(payload))+b'JSON'+payload+b[20+n:]
    assert size==len(blob)
    p.write_bytes(blob)
    stats=d/'Verification'/'Build.json'
    data=json.loads(stats.read_text())
    data[name].update(seconds=seconds,glb_bytes=size,channels=len(seen))
    stats.write_text(json.dumps(data,indent=2))
    print(name,len(seen),seconds,size)

