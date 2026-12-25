"""Assemble the English portable kit separately from the bilingual handoff.
Build only from the checked individual files. No access to accounts or services.
"""
import os,sys,shutil,re,json,hashlib,subprocess,html,zipfile,io,datetime,collections
from publish_local import *
DATA=W/'press'/'Paw-Island'
PACK='Paw-Island-100-Animated-Cat-Props-v1.0.0.zip'
FIELDS=('file','lite','interface','source','preview')
def writefile(path,text):
 path.parent.mkdir(parents=True,exist_ok=True)
 path.write_text(text,newline='\n',encoding='utf-8')
def normal(txt):return txt.strip()+'\n'
def generator():
 parent=DATA/'Generator'
 def gen(name,text):writefile(parent/name,normal(text))
 libs=['bench','joinery','finish','exporter','tree','wharf','rest','controls','catalog','parts','nature','textiles','rigging','native']+['series%02d'%i for i in range(1,11)]
 for name in libs:
  fn=name+'.py'
  body=(BASE/fn).read_text().split("if __name__=='__main__':")[0]
  if name=='exporter':body=body.split('def writekit(')[0]
  if name=='wharf':body=body.replace('from exporter import writekit\n','')
  if name=='catalog':body='\n'.join(x for x in body.splitlines()if not x.startswith('LAYOUT'))
  if name=='joinery':
   body=body[:body.index("BASE=Path")] + body[body.index("P.update("):]
   body=body[:body.index("  if os.environ.get('TRACE')")]+body[body.index("  assert self.layer in self.nodes"):]
  if name=='native':
   body=body.replace('def save(name,owner):','def store_native(name,owner,dest):').replace(" dest=HOME/'Source'/(name+'.blend');dest.parent.mkdir"," dest.parent.mkdir")
  if name=='bench':body=body.replace(' Adapted from the shared Longwind solids and transport frames.','')
  if name=='series10':
   body=body.replace("    # Fixed knots at the four bridle terminals, independent of any replacement rope.","    # Upper and lower knots on the main spar.")
  gen(fn,body)
 # The CLI is built from the same path and duration logic as the workshop.
 wrapper=(BASE/'publish_local.py').read_text()
 middle=wrapper[wrapper.index('def timing'):wrapper.index('def deliver')]
 middle=middle[:middle.index('def digest')]+middle[middle.index('def create'):]
 gen('make_props.py',(BASE/'templates/make_props.py.in').read_text().replace('# BUILD',middle))
 native=(BASE/'produce.py').read_text()
 fn=native[native.index('def make_source'):native.index(' save(key,owner)')]
 fn=fn.replace('def make_source(r):','def make_source(r,library=False):').replace(" key=r['key'];studio(key);b=KITS[key]().center();owner=assemble(b)"," key=r['key']\n if not library:studio(key)\n b=KITS[key]().center();owner=assemble(b,library=library)")
 gen('make_blend.py',(BASE/'templates/make_blend.py.in').read_text().replace('# BUILD',fn+" if library:return owner,action\n store_native(key,owner,DEST/r['source'])\n"))
 gen('make_library.py',(BASE/'templates/make_library.py.in').read_text())
 gen('requirements.txt','numpy==2.4.6')
 gen('README.md',(BASE/'templates/Rebuild.md').read_text())
def rows():
 rows=[];original=json.loads((ROOT/'index.json').read_text())
 assert len(original)==100 and all(q['ready'] for q in original)
 for i,r in enumerate(original):
  assert r['id']==1+i
  q={k:v for k,v in r.items()if k not in ['title','action','ready']}
  q['title']=r['titleEn'];q['action']=r['actionEn']
  q['reverse']='Reverse/'+Path(r['preview']).name
  key=r['key']
  rig=json.loads((DEST/r['interface']).read_text())
  proof=json.loads((W/'checks'/(key+'.json')).read_text())
  assert proof['ready'] and q['sha256']==rig['files'][0]['sha256']==proof['hashes']['file']
  for a in FIELDS:
   path=Path(r[a])
   assert digest(DEST/path)==proof['hashes'][a]==digest(ROOT/path)
  q.update(liteSha256=rig['files'][1]['sha256'],triangles=rig['files'][0]['triangles'],liteTriangles=rig['files'][1]['triangles'],ropeSpans=len(rig.get('ropes',[])))
  rows.append((q,rig,proof))
 return rows
def collect(database):
 DATA.mkdir(parents=True,exist_ok=True)
 clean=[];rope=[];catalogue=[];coordinates=[]
 for r,rig,proof in database:
  clean.append(r)
  for k in FIELDS+('reverse',):
   name=r[k]
   path=DEST/name if k!='reverse' else W/'back'/Path(name).name
   (DATA/name).parent.mkdir(exist_ok=True,parents=True)
   if not (DATA/name).exists()or digest(DATA/name)!=digest(path):shutil.copy2(path,DATA/name)
  runtime=proof['runtime']['variants'][0]
  animated=runtime['changed']
  asm=rig.get('ropes',[])
  if asm:
   rope.append(dict(id=r['id'],key=r['key'],interface=r['interface'],spans=asm))
  box=rig['bounds']
  size=[round(b-a,4)for a,b in zip(*box)]
  anchors=[dict(key=k,parent=a['parent'],use=a['use'],location=a['rootSpace'])for k,a in rig['nodes'].items() if a['parent'] and k not in [b['node']for b in rig['bindings']]]
  movables=list(dict.fromkeys(b['node']for b in rig['bindings']))
  compact=dict(r,controls=rig['controls'],targets=movables,anchors=anchors,lines=asm,dimensions=size,meshCount=rig['files'][0]['meshes'],bounds=box,bytes=[d['bytes']for d in rig['files']])
  catalogue.append(compact)
  coordinates.append(dict(id=r['id'],key=r['key'],root=rig['root'],clip=rig['clip'],dimensions=size,restBounds=box,controlNodes=movables,anchors=anchors))
 writefile(DATA/'index.json',json.dumps(clean,indent=2)+'\n')
 writefile(DATA/'Guide/Lines.json',json.dumps(dict(unit='m',up='+Y',front='+Z',spans=sum(len(r['spans'])for r in rope),items=rope),indent=2)+'\n')
 writefile(DATA/'Guide/Anchors.json',json.dumps(dict(unit='m',up='+Y',front='+Z',note='Root-space rest positions of fixed parts and named points without their own tracks. Points may follow a moving parent. Use the Rig file for local transforms.',items=coordinates),indent=2)+'\n')
 return catalogue
def portable():
 entries=rows();catalogue=collect(entries);generator()
 (W/'compact.json').write_text(json.dumps(catalogue,ensure_ascii=False))
 print('Portable sources and models',len(entries),len(list((DATA/'Generator').glob('*.py'))))
 return catalogue
if __name__=='__main__':portable()
