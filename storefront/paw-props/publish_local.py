"""Build a closed, local package only. No account access, no posting."""
from queue100 import *
from controls import *
from catalog import KITS
from exporter import Export,document
import shutil
def args_subset(argv):
 pick=set()
 for s in argv:
  if s=='all':pick.update(range(1,101))
  if '-' in s and s[0].isdigit():
   a,b=map(int,s.split('-'));pick.update(range(a,b+1))
  elif s.isdigit():pick.add(int(s))
  else:
   for r in ROWS:
    if r['key']==s:pick.add(r['id'])
 return [r for r in ROWS if r['id']in pick]
def timing(key):
 return TIMES.get(key,dict(ScratchTree=6.,SlidePad=2.8,Hammock=3.6,SpringBoard=3.5,RopePost=4.,BoxTunnel=3.4,FishLatch=4.,YarnBall=3.).get(key,4.))
def digest(path):
 return hashlib.sha256(path.read_bytes()).hexdigest()
def create(row):
 key=row['key'];factory=KITS[key];seconds=timing(key)
 controls,bindings=defs(key)
 for mode in ('file','lite'):
  b=factory(mode=='lite').center()
  check=document(b)
  if mode=='file':
   doc=check;doc['files']=[]
   doc.update(id=row['id'],group=row['group'],title=row['titleEn'],action=row['actionEn'],clip=row['clip'],duration=round(seconds*24)/24,controls=controls,bindings=bindings,
   instructions='Load one LOD at a time. Each field is local to its parent. Stop the clip for manual control. Apply gain times the control as an offset to the stored translation, unit scale or zero rotation. An interval remaps its endpoints to 0 and 1 with clamping. Distances are metres. Rotation units are radians.')
   if hasattr(b,'ropes'):
    doc['ropes']=b.ropes
    doc['ropeNotes']='Optional physics hooks. Use the world positions of fromNode and toNode. Hide only the named rope mesh when replacing it. loadNode identifies the supported assembly. localStart and localEnd describe the animated geometry in the rope node space. The supplied clip is kinematic.'
  else:
   assert check['nodes']==doc['nodes'] and getattr(b,'ropes',[])==doc.get('ropes',[])
  clip=motion_clip(b,seconds)
  assert clip[0][0]==row['clip']
  info=Export(b).write(DEST/row[mode],clip);doc['files'].append(info)
  print(row['id'],key,mode,info['triangles'],info['bytes'],flush=True)
  assert not any(k==b.root for k in clip[0][2][0]),'Installation root must remain fixed'
  assert len(b.layers)>1
 save(DEST/row['interface'],json.dumps(doc,indent=2)+'\n')
def deliver(row):
 proof=json.loads((W/'checks'/(row['key']+'.json')).read_text())
 assert proof['ready']
 for name in ('file','lite','interface','source','preview'):
  fn=row[name];src=DEST/fn;dst=ROOT/fn
  assert src.is_file() and src.stat().st_size>200
  assert digest(src)==proof['hashes'][name],fn
  dst.parent.mkdir(parents=True,exist_ok=True)
  if dst.exists() and digest(dst)==digest(src):continue
  if dst.exists():raise ValueError('Keep delivered revision '+fn)
  tmp=dst.with_name('.'+dst.name+'-partial')
  shutil.copyfile(src,tmp);assert digest(tmp)==digest(src);tmp.replace(dst)
if __name__=='__main__':
 for row in args_subset(sys.argv[2:]):
  if sys.argv[1]=='build':create(row)
  if sys.argv[1]=='release':deliver(row)
 if sys.argv[1]=='release':index()
