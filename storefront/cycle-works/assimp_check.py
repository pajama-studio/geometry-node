"""Independent raw glTF import check. This does not certify a target game engine."""
import shutil,sys,os,re,hashlib,subprocess,json,struct
from pathlib import Path
from collections import Counter
O=Path(os.environ['O']);V=O/'Verification'
W=Path(os.environ['W']);K=Path(os.environ['WH_TEST_KIT'])
tool=shutil.which('assimp')
def info(path,name):
    b=path.read_bytes()
    j=json.loads(b[20:20+struct.unpack_from('<I',b,12)[0]])
    primitives=[p for m in j['meshes'] for p in m['primitives']]
    triangles=sum(j['accessors'][p['indices']]['count']//3 for p in primitives)
    vertices=sum(j['accessors'][p['attributes']['POSITION']]['count'] for p in primitives)
    text=subprocess.check_output([tool,'info',str(path),'-r','-s'],text=True,stderr=subprocess.STDOUT)
    def value(n):return int(re.search(r'^'+n+r':\s+(\d+)',text,re.M)[1])
    assert value('Faces')==triangles and value('Vertices')==vertices and value('Meshes')==len(primitives),name
    assert value('Animations')==value('Cameras')==value('Lights')==0
    return dict(name=name,sha256=hashlib.sha256(b).hexdigest(),triangles=triangles,vertices=vertices,primitives=len(primitives))
if __name__=='__main__':
    assert tool
    version=re.search(r'Version (\S+)',subprocess.check_output([tool,'version'],text=True))[1]
    rows=[info(p,p.relative_to(K).as_posix()) for p in sorted((K/'GLB').rglob('*.glb'))]
    samples=[info(p,p.name) for p in sorted((W/'downloads').glob('*.glb'))]
    assert len(rows)==86 and len(samples)==21
    tour=W/'screen-tour'/'Covered-Deckhand.glb'
    if tour.exists():samples.append(info(tour,tour.name))
    (V/'Assimp.json').write_text(json.dumps(dict(version=version,unpacked=rows,downloads=samples),indent=1)+'\n')
    print('Assimp',version,'raw import totals agree for',len(rows),'GLBs plus',len(samples),'downloads.')

