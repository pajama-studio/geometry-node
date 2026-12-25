"""Move only our own local new files into the gameplay handoff. Keep its bilingual catalogue and the static interface."""
from bookbind import *
EXTRA=('Guide','Generator','Reverse','START.html','CONTACT.html','GUIDE.html','README.txt','SOURCES.txt','Library')
def files(base,allowed):
 for p in sorted(base.rglob('*')):
  rel=p.relative_to(base)
  if rel.parts[0]not in allowed or '__pycache__' in rel.parts or any(h.startswith('.')for h in rel.parts)or not p.is_file():continue
  assert not p.is_symlink() and p.suffix not in ['.blend1','.pyc']
  yield rel
def copy(a,b):
 if b.is_file()and digest(a)==digest(b):return
 b.parent.mkdir(exist_ok=True,parents=True);partial=b.with_name('.'+b.name+'.work')
 shutil.copy2(a,partial);assert digest(a)==digest(partial);partial.replace(b)
def extras():
 present=json.loads((ROOT/'index.json').read_text())
 item=json.loads((DATA/'index.json').read_text())
 assert len(present)==len(item)==100
 for r,k in zip(present,item):
  assert r['id']==k['id']and r['ready'] and k['sha256']==r['sha256']
  for key in ('reverse','liteSha256','triangles','liteTriangles','ropeSpans'):r[key]=k[key]
  if 'lineMap'in k:r['lineMap']=k['lineMap']
 for rel in files(DATA,EXTRA):copy(DATA/rel,ROOT/rel)
 for photo in (W/'paper').glob('Sheet-*.jpg'):copy(photo,ROOT/'Sheets'/photo.name)
 save(ROOT/'index.json',json.dumps(present,indent=2,ensure_ascii=False)+'\n')
 print('Supplementary files',len(list(files(ROOT,EXTRA))),'in',ROOT)
if __name__=='__main__':extras()
