"""Pack the original bike library and its isolated, local-only viewer."""
from pathlib import Path
import sys,os,struct,base64,json,hashlib
root=Path(__file__).resolve().parent
stage=Path(os.environ['W'])/'web'
kit=Path(os.environ['O'])/'Wheelhouse'
def parse(f):
    raw=f.read_bytes()
    typ,v,size,n,tag=struct.unpack_from('<4sIII4s',raw,0)
    assert typ==b'glTF' and v==2 and size==len(raw) and tag==b'JSON'
    value=json.loads(raw[20:20+n])
    rest=raw[28+n:]
    assert len(value['buffers'])==1 and len(rest)==value['buffers'][0]['byteLength']
    return value,rest
def build_data():
    source=json.loads((stage/'Setup.json').read_text())
    table={}
    blocks={}
    blobs=[]
    for key,model in source['models'].items():
        for acc in model['loads']:
            preset=key+'-'+acc
            doc,bin=parse(stage/(preset+'.glb'))
            assert 'extensionsUsed' not in doc and len(doc['scenes'])==1
            assert not any('matrix' in node or 'scale' in node or 'rotation' in node for node in doc['nodes'])
            assert all(a['componentType'] in (5123,5126) and not a.get('sparse') for a in doc['accessors'])
            children=doc['nodes'][doc['scenes'][0]['nodes'][0]]['children']
            assert len(children)==len(doc['nodes'])-1
            assert {'Bell','Front guard','Rear guard','Centre stand'}.issubset({doc['nodes'][i]['extras']['wh_layer'] for i in children})
            for view in doc['bufferViews']:
                i=view.pop('byteOffset',0)
                part=bin[i:i+view['byteLength']]
                code=hashlib.sha256(part).digest()
                if code not in blocks:
                    blocks[code]=len(blobs)
                    blobs.append(base64.b64encode(part).decode('ascii'))
                view['block']=blocks[code]
            table[preset]=doc
    source.update(presets=table,blocks=blobs)
    js=(root/'viewer.js').read_text()
    for name in ('model.vert','model.frag','sun.vert','sun.frag'):
        js=js.replace('__'+name.replace('.','_').upper()+'__',json.dumps((root/name).read_text()))
    out=(root/'builder.html').read_text().replace('/*__VIEWER__*/',js)
    content=json.dumps(source,ensure_ascii=True,separators=(',',':')).replace('<','\\u003c')
    out=out.replace('__LIBRARY__',content)
    path=kit/'Cycle-Studio.html'
    path.write_text(out,encoding='utf-8')
    print(path.name,len(blocks),len(table),path.stat().st_size)
if __name__=='__main__':build_data()

