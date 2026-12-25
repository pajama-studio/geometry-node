"""Derive the offline catalogue from the final GLB itself."""
from pathlib import Path
import json,hashlib,struct,sys,os,shutil,base64,gzip
ROOT=Path(__file__).resolve().parent
PARENT=Path(os.environ.get('MD_OUT',str(ROOT/'Output')))
CHECK=PARENT/'Verification'
KIT=PARENT/'Room-to-Talk'
WORK=Path(os.environ.get('MD_WORK',str(ROOT.parent/'build'/'room-to-talk')))
MEDIA=PARENT/'Listing'/'Media'
GUIDE=KIT/'Guide'
ADDON=KIT/'Add-on'
BUILDER=KIT/'Builder'
def read(name):return json.loads((CHECK/(name+'.json')).read_text())
def save(name,d):return (CHECK/(name+'.json')).write_text(json.dumps(d,ensure_ascii=True,indent=2)+'\n')
def hashfile(path):
    h=hashlib.sha256()
    with path.open('rb') as fp:
        for piece in iter(lambda:fp.read(1024*1024),b''):h.update(piece)
    return h.hexdigest()
def atlas():
    BUILDER.mkdir(exist_ok=True,parents=True)
    data=read('Recipes')
    book=read('Build')
    catalog=KIT/'Library'/'Catalogue.glb'
    with catalog.open('rb') as fp:
        magic,ver,length,chunk,kind=struct.unpack('<IIIII',fp.read(20))
        doc=json.loads(fp.read(chunk))
    assert length==catalog.stat().st_size and len(doc['meshes'])==book['Catalogue']['stored_meshes']
    data['catalogueMeshes']=len(doc['meshes'])
    data.update(catalogueBytes=length,catalogueSHA=hashfile(catalog))
    data['layers']={}
    for ob in doc['nodes']:
        key=ob.get('extras',{}).get('rt_code')
        if key:
            layers={}
            for child in ob['children']:
                n=doc['nodes'][child]
                total=sum(doc['accessors'][p['indices']]['count'] for p in doc['meshes'][n['mesh']]['primitives'])
                assert total%3==0
                layers[n['extras']['rt_layer']]=total//3
            assert sum(layers.values())==book['library'][key]['triangles']
            data['layers'][key]=layers
    data['items']={k:{p:v[p] for p in ('extent','minimum','maximum','triangles','site','anchor','path','bytes','theme','group','description','category')} for k,v in book['library'].items()}
    data['maps']={book['short'][k]:k for k in book['sets']}
    data['files']={k:dict(label=book['labels'][k],path=book['path'][k],
        objects=book[k]['parts'],count=len(book[k]['placements']),bounds=book[k]['world_bounds_m'],
        drawn=book[k]['placed_triangles'],stored=book[k]['stored_triangles'],
        native_bytes=book[k]['blend_bytes'],glb_bytes=book[k]['glb_bytes']) for k in book['keys']}
    (BUILDER/'atlas.js').write_text('// SPDX-License-Identifier: GPL-3.0-or-later\n'
        'globalThis.RT_DATA = '+json.dumps(data,ensure_ascii=True,separators=(',',':'))+';\n')
    for name in ('scene.js','viewer.js','studio.js','layout.css','index.html'):
        if (ROOT/name).exists():shutil.copyfile(ROOT/name,BUILDER/name)
    models=BUILDER/'Models'
    models.mkdir(exist_ok=True)
    payload=base64.b64encode(gzip.compress(catalog.read_bytes(),compresslevel=7,mtime=0)).decode('ascii')
    (models/'library.js').write_text('// Art asset data only. See ../../ART-LICENCE.txt.\n'+'globalThis.RT_BINARY='+json.dumps(payload)+';\n')
    shutil.copyfile(ROOT/'GPL-3.0-or-later.txt',BUILDER/'GPL-3.0-or-later.txt')
    print('Offline scene dictionary',len(data['items']),len(data['layers']),len(data['sets']))
if __name__=='__main__':atlas()
