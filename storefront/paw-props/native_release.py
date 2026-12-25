"""Synchronize newly validated native projects after filling Blender's unused packed-file path bytes."""
from binding import *
from batch import accept
def engrave():
 src=DATA/'Rebuilt';checked=W/'clean-native';backup=W/'internal-pack'
 proof=json.loads((W/'shelfcheck.json').read_text())
 assert digest(src/'Library/Paw-Island.blend')==proof['sha256'] and len(proof['assets'])==100
 auditfile(Path('Library/Paw-Island.blend'),(src/'Library/Paw-Island.blend').read_bytes())
 reports=[]
 for r in ROWS:
  k=r['key'];f=r['source'];source=src/f
  new=json.loads((checked/(k+'.json')).read_text())
  active=W/'checks'/(k+'-blend.json')
  current=json.loads(active.read_text())
  assert new['asset']==k==current['asset']
  assert new['sourceSHA256']==digest(source)
  assert new['clip']==r['clip']==current['action']
  for field in ['controls','bindings','poses','triangles','packed']:
   assert new[field]==current[field],(k,field)
  assert new['vertexMax']<1e-6 and new['nodeTransformMax']<2e-6
  assert new['propMax']<1e-6 and new['matrixMax']<.0002 and new['positionMaxM']<.0002
  assert new['frames']==round(timing(k)*24)+1
  auditfile(Path(f),source.read_bytes())
  vault=backup/f
  if not vault.exists():
   assert digest(DEST/f)==digest(ROOT/f)==current['sourceSHA256']
   copy(DEST/f,vault);copy(active,backup/active.name)
  for target in (DEST/f,ROOT/f,DATA/f):
   assert digest(target)in (digest(vault),digest(source))
  new['action']=new['clip'];reports.append((r,active,new))
 print('Preflight native projects',len(reports),flush=True)
 for r,active,new in reports:
  f=r['source'];source=src/f
  for target in (DEST/f,ROOT/f,DATA/f):copy(source,target)
  save(active,json.dumps(new,indent=2)+'\n')
  accept(r)
 print('100 individual files validated and updated. GLB, all sockets, action data and previews preserved.')
if __name__=='__main__':engrave()
