"""Snapshot only studio-owned product production sources and licensed font assets."""
from names import *
import shutil,hashlib
base=R/'Source'
def put(a,b):
 b.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(a,b)
def prepare():
 names="""binary.py breeze.py crown.py export_test.py fronds.py gallery.py garden.py leaves.py levels.py make.py mask.py meadow.py names.py native.py orchard.py payload.py photos.py profiles.py return_import.py ridges.py sheets.py silhouette.c silhouette.py studio.py support.py tally.py timber.py travel.py travel_support.py wood.py mesh_scan.py pack.py web.cjs proof.cjs proof-glb.cjs validator-edits.cjs screen.cjs test-editor.cjs media.cjs verify_guide.cjs grove-adapter.mjs field_guide.md roundtrip.sh rebuild.sh""".split()
 for f in names:put(S/f,base/f)
 for g in ['listing','data','web']:
  for p in (S/g).iterdir():
   if p.is_file() and not p.name.startswith('.'):put(p,base/g/p.name)
 for f in ['find.cpp','repeat.cpp']:put(S.parent/'surface-audit'/f,base/'geometry'/f)
 put(S/'rebuild-notes.md',base/'README.md')
 for f in ['pajama.css','bundle.cjs','README.md']:put(S.parent/'pajama-ui'/f,base/'assets/ui'/f)
 for family in ['nunito','jetbrains-mono']:
  rel=Path('node_modules/@fontsource-variable')/family
  for item in [Path('LICENSE'),Path('files')/(family+'-latin-wght-normal.woff2')]:
   put(S.parent/'boardwalk/build/type'/rel/item,base/'assets/type'/rel/item)
  put(S.parent/'boardwalk/build/type'/rel/'LICENSE',base/'assets/display'/(family+'-OFL.txt'))
 for f in ['nunito-820.ttf','nunito-950.ttf','jetbrains-mono-750.ttf']:
  put(S.parent/'shop-cats/build/temp'/f,base/'assets/display'/f)
 d=json.loads((S.parent/'tidemarch/rebuild-package.json').read_text())
 d.update(name='bellwater-grove-private-build',description='Rebuild and verify the miniature grove and offline tree editor')
 write(base/'package.json',d)
 (base/'requirements.txt').write_text('numpy==2.4.6\nscipy==1.17.1\nzstandard==0.19.0\n')
 for p in base.rglob('*'):
  if p.is_file()and p.suffix in ('.md','.txt','.html','.py','.cjs','.mjs','.sh','.json','.css'):
   t=p.read_text()
   assert '/Users/' not in t and 'drive.google.com/file/'not in t
   if p.suffix=='.py':compile(t,p.name,'exec')
 print('Files',sum(v.is_file()for v in base.rglob('*')))
if __name__=='__main__':prepare()
