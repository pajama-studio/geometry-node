"""Match named subassemblies against adjacent parts in native model space."""
from pathlib import Path
import os,sys
from collections import Counter,defaultdict
from types import SimpleNamespace
from mathutils import Matrix
sys.path.insert(0,str(Path(__file__).resolve().parent))
from structure import *
f=Path(__file__).with_name('people.py').read_text()
exec(f[f.index('def treecount'):f.index('def read(')])
os.environ['NEAR']='1'
clean()
target=names or json.loads((R/'Reports'/f'before-{selector}-parts-gaps.json').read_text()).keys()
data={}
for key in target:
    obj=Builder()
    if selector in ('RT','LL'):
        obj.layer=PARTS[key].kind
        PARTS[key].make(obj)
    else:
        obj.layer=PARTS[key][2]
        PARTS[key][1](obj)
    nodes=[SimpleNamespace(name=layer,data=me,type='MESH',matrix_world=Matrix.Identity(4)) for layer,me in obj.pack(key).items()]
    d=treecount(nodes)
    if d['contact_groups']>1:
        print(key,d['contact_groups'],[(i.get('distance_mm','?'),i['names'][0].split()[-1])for i in d['isolates'][:4]],flush=True)
    data[key]=d
    for o in nodes:bpy.data.meshes.remove(o.data)
if not names:(R/'Reports'/f'trial-{selector}-gaps.json').write_text(json.dumps(data,indent=1))
print('TESTED',len(target),'items')
