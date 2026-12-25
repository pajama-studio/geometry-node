"""Check that the two harbour edits can be regenerated without changing other placements."""
from report import *
import hashlib,difflib
base=Path(os.environ['MW'])
out=QA/'Candidates'/'Harbour';out.mkdir(parents=True,exist_ok=True)
s=(base/'tools/quay.py').read_text()
fix=s.replace('("garden/Arch-Trellis", -25.4, -2.6),','("garden/Arch-Trellis", -25.45, -3.0, 0.84, 90),').replace('box(0, -5.6, -0.73, 84, 29.18, 0.80, "977768")','box(0, -5.6, -0.73, 83.96, 29.18, 0.80, "977768")')
assert len([1 for a,b in zip(s.splitlines(),fix.splitlines())if a!=b])==2
def derive(code):
 d={};exec(compile(code,'quay.py','exec'),d,d)
 props=[];blocks=[]
 def place(key,x,z,scale=1,turn=0,h=0):props.append([key,x,z,scale,turn,h])
 d['build'](place,lambda *a:blocks.append(list(a)))
 return props,blocks
P,B=derive(s);u,v=derive(fix)
current=json.load(open(base/'web/quay.json'))
items=[]
for src,data,tag in [(P,u,'props'),(B,v,'blocks')]:
 for a,b in zip(src,data):
  if a==b:continue
  key=current[tag].index(a);assert current[tag].count(a)==1
  items.extend([dict(op='test',path=f'/{tag}/{key}',value=a),dict(op='replace',path=f'/{tag}/{key}',value=b)])
  print(tag,key,a,b)
assert len(items)==4
(out/'Quay-source.patch').write_text(''.join(difflib.unified_diff(s.splitlines(True),fix.splitlines(True),'a/tools/quay.py','b/tools/quay.py')))
(out/'Quay-data.patch.json').write_text(json.dumps(items,indent=2)+'\n')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
info={p:sha(base/p) for p in ['web/quay.json','tools/quay.py','web/public/art/prop3.mw','web/library.json','web/scenery.js','web/trees.js','web/wind.js']}
info['afterSHA256']={'art/prop3.mw':sha(out/'art/prop3.mw'),'tools/quay.py':hashlib.sha256(fix.encode()).hexdigest()}
(out/'Expected-inputs.json').write_text(json.dumps(info,indent=1)+'\n')
