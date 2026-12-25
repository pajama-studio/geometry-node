"""Inspect shipped archives, not loose working files. No network calls or writes to existing packages."""
from pathlib import Path
from collections import Counter,defaultdict
import os,hashlib,math,re,struct,zipfile,json,sys,csv,io
from urllib.parse import unquote,urlparse
from html.parser import HTMLParser
from posixpath import normpath
import numpy as np
B=Path(os.environ['BASE'])
R=Path(os.environ['R'])
W=Path(os.environ['WORKQC'])
files={
 'RT':B/'Room-to-Talk-8-in-1/Room-to-Talk-v1.0.0.zip',
 'LL':B/'Lakeside-Life-8-in-1/Lakeside-Life-v1.0.0.zip',
 'MD':B/'002-Market-Day/Market-Day-v1.0.0.zip',
 'MX':B/'002-Market-Day-v1.1.0/Market-Day-v1.1.0.zip',
 'QB':B/'Quayside-Block/Launch/Quayside-Block-v2.0.0.zip',
 'Q1':B/'Storefront/Quayside-v1.0.0.zip',
}
def sha(data):return hashlib.sha256(data).hexdigest()
def glb(blob,name):
    magic,ver,size,h,typ=struct.unpack_from('<4s4I',blob)
    assert magic==b'glTF' and ver==2 and size==len(blob) and typ==0x4E4F534A
    f=json.loads(blob[20:20+h])
    assert len(f['buffers'])==1 and 'uri' not in f['buffers'][0]
    size,kind=struct.unpack_from('<II',blob,20+h)
    assert kind==5130562 and size+28+h==len(blob)
    arr=memoryview(blob)[28+h:]
    def get(i):
        a=f['accessors'][i];v=f['bufferViews'][a['bufferView']]
        dt={5121:'u1',5123:'<u2',5125:'<u4',5126:'<f4'}[a['componentType']]
        nv={'VEC3':3,'VEC4':4,'VEC2':2,'SCALAR':1}[a['type']]
        im=v.get('byteOffset',0)+a.get('byteOffset',0)
        nb=np.dtype(dt).itemsize
        return np.ndarray((a['count'],nv),dt,arr,im,(v.get('byteStride',nv*nb),nb))
    ts=Counter()
    stats=[]
    actor=any(' | Left hand' in nd.get('name','') for nd in f['nodes'])
    for m in f['meshes']:
        count=Counter()
        for p in m['primitives']:
            assert p.get('mode',4)==4
            pos=get(p['attributes']['POSITION'])
            assert np.all(np.isfinite(pos))
            if 'NORMAL' in p['attributes']:
                normals=get(p['attributes']['NORMAL'])
                assert np.all(np.isfinite(normals))
                lens=np.linalg.norm(normals,axis=1)
                count['bad_normals']+=int(np.count_nonzero((lens<.999)|(lens>1.001)))
            else:
                count['no_normals']+=len(pos)
            ids=get(p['indices']).reshape(-1,3).astype(np.int64)
            assert ids.max()<len(pos)
            if 'material' in p:assert p['material'] < len(f['materials'])
            count['triangles']+=len(ids)
            count['vertices']+=len(pos)
            x,y,z=pos[ids[:,0]].astype(float),pos[ids[:,1]].astype(float),pos[ids[:,2]].astype(float)
            a=np.linalg.norm(np.cross(y-x,z-x),axis=1)
            count['zero_area']+=int(np.count_nonzero(a<1e-14))
            count['tiny_area']+=int(np.count_nonzero(a<2e-10))
        if count['zero_area'] or count['bad_normals']:stats.append([m.get('name','?'),dict(count)])
        ts.update(count)
    return dict(ts),stats,actor
class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls=[]
    def handle_starttag(self,tag,attrs):
        for key,url in attrs:
            if key in ('src','href','poster') and url and not url.startswith(('#','data:','blob:','javascript:','mailto:','https://','http://')):
                self.urls.append(url)
def scan(key,path,edition):
    print('Checking',key,path.name,flush=True)
    data=path.read_bytes()
    info={'filename':path.name,'bytes':len(data),'sha256':sha(data)}
    dest=W/edition/'actors'/key;dest.mkdir(parents=True,exist_ok=True)
    itemdir=W/edition/'probe'/key
    itemdir.mkdir(parents=True,exist_ok=True)
    counts=Counter()
    actors={};errors=[];cost={};issues={}; refs=0;probes={}
    with zipfile.ZipFile(path) as z:
        names=set(z.namelist()); assert len(names)==len(z.namelist())
        for n in z.namelist():
            assert not n.startswith('/') and '..' not in Path(n).parts
            ext=Path(n).suffix
            counts[ext]+=1
            blob=z.read(n) # validates CRC
            if ext=='.glb':
                metrics,found,human=glb(blob,n)
                cost[n]=metrics
                if found:issues[n]=found
                if (human and '/Parts/' in n and len(Path(n).parts)>3) or Path(n).name in ('Nell-at-the-window.glb','Jules-with-tender.glb','Jules.glb','Nell.glb'):
                    f=dest/Path(n).name
                    f.write_bytes(blob)
                    actors[Path(n).stem]=dict(path=n,sha256=sha(blob),**metrics)
                if '/Parts/' in n or '/Pieces/' in n or '/Houses/' in n or key in ('Q1','QF'):
                    if len(blob)<15500000:
                        target=itemdir/Path(n).name
                        assert target.name not in probes, (key,n,probes.get(target.name))
                        probes[target.name]=dict(path=n,sha256=sha(blob))
                        if not target.is_file() or target.read_bytes()!=blob:target.write_bytes(blob)
                        assert sha(target.read_bytes())==probes[target.name]['sha256']
            if ext=='.html':
                html=Links()
                html.feed(blob.decode())
                for l in html.urls:
                    s=unquote(urlparse(l).path)
                    if not s:continue
                    refs+=1
                    f=normpath(str(Path(n).parent/s))
                    if f not in names and not any(m.startswith(f+'/') for m in names):errors.append((n,l))
            if ext=='.py':compile(blob.decode('utf8'),n,'exec')
            if ext=='.blend':assert blob.startswith((b'BLENDER',b'\x28\xb5\x2f\xfd',b'\x1f\x8b'))
        info.update(files=len(names),suffixes=dict(counts),crc='PASS',linked_files=refs,broken_links=errors,actors=actors,glb=cost,degeneracies=issues)
    assert set(probes)=={x.name for x in itemdir.glob('*.glb')},'Use a fresh probe directory after changing the catalogue'
    assert set(actors)=={x.stem for x in dest.glob('*.glb')},'Use a fresh actor directory after changing the cast'
    info['probes']=probes
    (R/'Reports'/f'{edition}-{key}-archive.json').write_text(json.dumps(info,indent=2))
    print(key,len(names),'actors',len(actors),'bad links',len(errors),'bad meshes',len(issues),'in',len(cost),'GLBs',list(issues)[:2],flush=True)
if __name__=='__main__':
    if len(sys.argv)>1:
        for code in sys.argv[1:]:
            k,f=code.split('=',1);scan(k,Path(f),'after')
    else:
        for k,p in files.items(): scan(k,p,'before')
        main=B/'Quayside-Block/Quayside-Block-v2.0.0.zip'
        with zipfile.ZipFile(main) as z,zipfile.ZipFile(files['QB']) as direct:
            base={n:sha(z.read(n)) for n in z.namelist()}
            release={n:sha(direct.read(n)) for n in direct.namelist()}
            diff=[n for n in base if base[n]!=release.get(n)]
            output=dict(file=main.name,bytes=main.stat().st_size,sha256=sha(main.read_bytes()),crc='PASS',differing=diff,extra_in_direct=sorted(set(release)-set(base)))
            print(output);(R/'Reports/before-QB-licence-diff.json').write_text(json.dumps(output,indent=2))
