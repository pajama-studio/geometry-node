"""Independent import of the complete edition and the real browser exports through Assimp."""
from pathlib import Path
from collections import Counter
import os,subprocess,shutil,re,json,struct,hashlib,time
root=Path(os.environ.get('TRIAL',os.environ['ARENA']))
qa=Path(os.environ['SQA'])
setups=Path(os.environ['DW'])/'Album-downloads'
checks=json.loads((Path(os.environ['QA'])/'Exports.json').read_text())
expected=json.loads((qa/'Extended.json').read_text())
exe=shutil.which('assimp')
ver=re.search(r'Version\s+([\d.]+)',subprocess.check_output([exe,'version'],text=True))[1]
def inspect(path,key):
    raw=path.read_bytes()
    sha=hashlib.sha256(raw).hexdigest()
    assert sha==key,path
    magic,version,n,j,tag=struct.unpack_from('<4s3I4s',raw)
    assert (magic,version,n,tag)==(b'glTF',2,len(raw),b'JSON')
    d=json.loads(raw[20:20+j])
    assert len(d['scenes'])==len(d['buffers'])==1 and 'uri' not in d['buffers'][0]
    assert not d.get('images') and not d.get('textures')
    nodes=len(d['nodes'])+int(len(d['scenes'][0]['nodes'])!=1)
    meshes=sum(len(x['primitives'])for x in d['meshes'])
    faces=sum(d['accessors'][p['indices']]['count']//3 for m in d['meshes']for p in m['primitives'])
    jointsets=[len(s['joints']) for s in d.get('skins',[])]
    bones=sum(len(d['meshes'][node['mesh']]['primitives'])*jointsets[node['skin']]for node in d['nodes']if 'mesh'in node and 'skin'in node)
    animations=len(d.get('animations',[]))
    if path.name.startswith('Duet-'):assert (jointsets,animations,nodes)==([57,57],1,137)
    if path.name=='One-More-Turn.glb':assert (sorted(jointsets),animations,nodes)==([25,57,57],1,183)
    if path.parent.name=='Characters':assert (jointsets,animations)==([57],2)
    if path.parent.name=='Equipment':assert (jointsets,animations)==([],0)
    body=subprocess.run([exe,'info',str(path),'-r','-s'],check=True,env={**os.environ,'LC_ALL':'C'},capture_output=True,text=True,timeout=70).stdout
    def field(k):return re.search('^'+re.escape(k)+r':\s+([^\n]+)',body,re.MULTILINE)[1].strip()
    assert field('Primitive Types')=='triangles'
    expected={'Faces':faces,'Meshes':meshes,'Nodes':nodes,'Bones':bones,'Animations':animations,'Cameras':0,'Lights':0,'Textures (embed.)':0}
    actual={k:int(field(k))for k in expected}
    assert actual==expected,(path.name,actual,expected)
    return dict(sha256=sha,faces=faces,meshes=meshes,nodes=nodes,joints=jointsets,animations=animations)
summary={'engine':'Assimp','version':ver,'extracted':'TRIAL'in os.environ,'files':{},'downloads':{}}
start=time.monotonic()
for i,f in enumerate(sorted(root.rglob('*.glb')),1):
    key=str(f.relative_to(root))
    summary['files'][key]=inspect(f,expected[key])
    if i%50==0:print('READ',i,round(time.monotonic()-start,2),flush=True)
for c in checks['cases']:
    n=c['name']
    test=summary['downloads'][n]=inspect(setups/n,c['sha256'])
    if 'Duets/'+n in summary['files']:assert summary['files']['Duets/'+n]==test
assert len(summary['files'])==256 and len(summary['downloads'])==66
summary['distinct_digests']=len({u['sha256']for section in ('files','downloads')for u in summary[section].values()})
summary['by_folder']=dict(Counter(v.split('/')[0]for v in summary['files']))
summary['animations']=sum(q['animations']for q in summary['files'].values())
assert summary['animations']==255
print('CHECKED',summary['engine'],summary['version'],len(summary['files']),len(summary['downloads']),summary['distinct_digests'],summary['animations'])
(qa/('Independent-extracted.json' if 'TRIAL'in os.environ else 'Independent.json')).write_text(json.dumps(summary,indent=1))
