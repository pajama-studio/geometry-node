"""Pack the original vehicle library and its isolated, local-only viewer."""
from pathlib import Path
import sys,os,struct,base64,json,hashlib
root=Path(__file__).resolve().parent
stage=Path(os.environ['W'])/'web'
kit=Path(os.environ['O'])/'Bellwater'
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
    files=[(key+'-'+axle,stage/(key+'-'+axle+'.glb')) for key in source['models'] for axle in source['spacings']]
    files.append(('Garage',kit/'GLB'/'Parts'/'Buildings'/'Lake-Bay.glb'))
    for preset,file in files:
        doc,bin=parse(file)
        assert set(doc.get('extensionsUsed',[]))<={'KHR_materials_clearcoat','KHR_materials_emissive_strength'} and len(doc['scenes'])==1
        assert not any('matrix' in node or 'scale' in node or 'rotation' in node for node in doc['nodes'])
        assert all(a['componentType'] in (5123,5126) and not a.get('sparse') for a in doc['accessors'])
        children=doc['nodes'][doc['scenes'][0]['nodes'][0]]['children']
        assert len(children)==len(doc['nodes'])-1
        if preset!='Garage':
            assert {'Brush guard','Warning lights'}.issubset({doc['nodes'][i]['extras']['bw_layer'] for i in children})
        assert all(not x.get('byteStride') for x in doc['bufferViews'])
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
    path=kit/'Fleet-Studio.html'
    path.write_text(out,encoding='utf-8')
    print(path.name,len(blocks),len(table),path.stat().st_size)
if __name__=='__main__':build_data()

