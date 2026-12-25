"""Enrich the original native file index with measured clip and mesh data."""
import os,sys,hashlib,json,csv,struct,math,re,shutil,subprocess
from pathlib import Path
from beats import cards
from rhythm import peak
from directory import entries
ROOT=Path(os.getenv('MD_OUT','.'))
KIT=ROOT/'Town-at-Work'
KITDIR=Path(__file__).resolve().parent
CHECK=ROOT/'Verification'
WORK=Path(os.getenv('MD_WORK','.'))
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def parse(b):
    magic,v,size,n,typ=struct.unpack_from('<4s3I4s',b)
    assert (magic,v,size,typ)==(b'glTF',2,len(b),b'JSON')
    return json.loads(b[20:20+n])
def faces(d):return sum(d['accessors'][p['indices']]['count']//3 for m in d['meshes'] for p in m['primitives'])
def write(path,obj):path.write_text(json.dumps(obj,ensure_ascii=False,indent=1)+'\n',encoding='utf-8')
def catalogue():
    src=KIT/'Catalogue.json'
    data=json.loads(src.read_text())
    assert len(data['roles'])==100
    for o,p in zip(data['roles'],entries):
        n=p.id+1;cue=cards[n]
        assert o['code']==p.code
        file=KIT/o['model']
        d=parse(file.read_bytes());mot,walk=d['animations']
        assert mot['extras']['moment']==cue.note and mot['name'].endswith(cue.title)
        stride=({'A':.824,'B':.778,'C':.864,'D':.806}[p.fit]+.036*math.sin(p.id*1.78))*p.height
        assert abs(walk['extras']['strideMeters']-stride)<1e-7
        o.update(moment=cue.title,note=cue.note,frame=peak(cue),clip=mot['name'],walk=walk['name'],stride_m=walk['extras']['strideMeters'],
            motion_file=o['filename'].replace('Teams/','Motions/'),triangles=faces(d),prop_triangles=faces(parse((KIT/o['prop']).read_bytes())),
            sha256=digest(file))
        assert all((KIT/o[k]).is_file()for k in ('motion_file','model','prop','filename'))
    data.update(fps=24,moment_frames=96,walk_frames=32,joints=57,blender_controls=11,
        frames='1-based. The duplicate closing key is excluded from each loop.',
        axes='Travel per walk cycle in metres. Advance along local -Y in Blender or +Z in glTF.',
        sockets='head and socket are row-major local 4x4 Blender transforms before actor scale.')
    write(src,data)
    with (KIT/'Catalogue.csv').open('w',encoding='utf-8-sig',newline='')as s:
        fields='number person job team kit grip hand uniform hair swatch moment note frame clip walk stride_m triangles prop_triangles filename motion_file model prop icon'.split()
        writer=csv.DictWriter(s,fields,extrasaction='ignore')
        writer.writeheader();writer.writerows(data['roles'])
    builder=KIT/'Builder';builder.mkdir(exist_ok=True)
    pigments={}
    for o in data['roles']:
        for m in parse((KIT/o['model']).read_bytes())['materials']:
            key=m['extras']['tw_key']
            m['name']='TW | '+key
            assert pigments.setdefault(key,m)==m
    data['pigments']=pigments
    payload=json.dumps(data,ensure_ascii=False,separators=(',',':'))
    (builder/'catalogue.js').write_text('// Town at Work catalogue data. See ART-LICENCE.txt.\nwindow.TownIndex='+payload+';\n')
    import base64,gzip
    demo={}
    for n in (1,6,11,21,28,73,96,100):
        raw=(KIT/data['roles'][n-1]['model']).read_bytes()
        demo[n]=base64.b64encode(gzip.compress(raw,compresslevel=6,mtime=0)).decode('ascii')
    (builder/'samples.js').write_text('// Compressed sample model data. Art licence applies.\nwindow.TownSamples='+json.dumps(demo,separators=(',',':'))+';\n')
    for name in ('cast.js','motion.js','viewport.js','studio.css','controls.js','index.html'):
        if (KITDIR/name).is_file():shutil.copy2(KITDIR/name,builder)
    shutil.copy2(KITDIR/'GPL-3.0-or-later.txt',builder)
    shutil.copy2(KITDIR/'ART-LICENCE.txt',KIT)
    print('Indexed',len(data['roles']),'roles and both clips.')
    return data
def probe(binary,path,rig):
    raw=path.read_bytes()
    d=parse(raw)
    node_count=len(d['nodes'])+int(len(d['scenes'][0]['nodes'])>1)
    primitives=sum(len(x['primitives'])for x in d['meshes'])
    res=subprocess.run([binary,'info',str(path),'-r','-s'],env={**os.environ,'LC_ALL':'C'},check=True,capture_output=True,timeout=60,text=True)
    def field(k):return re.search('^'+re.escape(k)+r':\s+([^\n]+)',res.stdout,re.MULTILINE)[1].strip()
    assert field('Primitive Types')=='triangles'
    assert int(field('Faces'))==faces(d) and int(field('Meshes'))==primitives and int(field('Nodes'))==node_count,path.name
    assert int(field('Animations'))==len(d.get('animations',[]))==(2 if rig else 0)
    assert int(field('Bones'))==(57*primitives if rig else 0)
    assert all(int(field(k))==0 for k in ('Cameras','Lights','Textures (embed.)'))
    return dict(faces=faces(d),meshes=primitives,nodes=node_count,animations=int(field('Animations')),sha256=hashlib.sha256(raw).hexdigest())
def import_all():
    binary=shutil.which('assimp')
    ver=re.search(r'Version\s+([\d.]+)',subprocess.check_output([binary,'version'],text=True))[1]
    samples={}
    for k in ('Characters','Equipment'):
        for path in sorted((KIT/k).glob('*.glb')):
            samples[str(path.relative_to(KIT))]=probe(binary,path,k=='Characters')
    assert len(samples)==200
    print('Independent raw imports',ver,len(samples))
    write(CHECK/'Independent-import.json',dict(assimp=ver,files=samples))
if __name__=='__main__':
    catalogue()
    if 'test' in sys.argv:import_all()

