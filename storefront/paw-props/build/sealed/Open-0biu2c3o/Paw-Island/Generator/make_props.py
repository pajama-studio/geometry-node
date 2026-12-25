"""Rebuild one or more Paw Island GLBs and their motion maps in a new folder."""
import re,sys,os,json
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.dont_write_bytecode=True
sys.path.insert(0,str(HERE))
from catalog import KITS
from controls import *
from exporter import Export,document
DEST=HERE.parent/'Rebuilt'
ROWS=json.loads((HERE.parent/'index.json').read_text(encoding='utf-8'))
def save(path,text):
 path.parent.mkdir(exist_ok=True,parents=True)
 path.write_text(text,encoding='utf-8',newline='\n')
def selection(argv,formats):
 if not argv or '--help' in argv or '-h' in argv:
  print('Choose a number, a range, a root name or all. Add --replace to refresh files inside Rebuilt.')
  print('Examples\\n  python make_props.py 001 065-067 KiteWinch\\n  python make_props.py all'.replace('\\n','\n'))
  raise SystemExit(0)
 ids=set()
 for s in argv:
  if s=='--replace':continue
  if s=='all':ids.update(range(1,101))
  elif re.fullmatch(r'\d+(-\d+)?',s):
   lo=int(s.split('-')[0]);hi=int(s.split('-')[-1])
   if not 1<=lo<=hi<=100:raise SystemExit('Expected a range within 001–100.')
   ids.update(range(lo,hi+1))
  else:
   result=[r['id']for r in ROWS if r['key'].casefold()==s.casefold()]
   if not result:raise SystemExit('Unknown model '+s)
   ids.update(result)
 selected=[r for r in ROWS if r['id']in ids]
 if not selected:raise SystemExit('Please choose one or more models.')
 for row in selected:
  if not (row['key']in KITS and re.fullmatch('[A-Za-z0-9]+',row['key'])):raise ValueError(row['key'])
  stem=f"{row['id']:03d}-{row['key']}"
  for k in formats:
   expected={'file':'GLB/'+stem+'.glb','lite':'Lite/'+stem+'.glb','interface':'Rig/'+stem+'.json','source':'Blender/'+stem+'.blend'}[k]
   if row[k]!=expected:raise ValueError('Unexpected index path.')
   target=DEST/expected
   if target.is_symlink() or target.parent.is_symlink() or DEST.is_symlink():
    raise SystemExit('Choose an ordinary folder for the rebuilt files.')
   if target.exists()and '--replace'not in argv:raise SystemExit('Already built '+expected+'. Add --replace to refresh it.')
 return selected
def timing(key):
 return TIMES.get(key,dict(ScratchTree=6.,SlidePad=2.8,Hammock=3.6,SpringBoard=3.5,RopePost=4.,BoxTunnel=3.4,FishLatch=4.,YarnBall=3.).get(key,4.))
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

if __name__=='__main__':
 for row in selection(sys.argv[1:],('file','lite','interface')):create(row)
 print('Wrote GLB, Lite and Rig files to',DEST)
