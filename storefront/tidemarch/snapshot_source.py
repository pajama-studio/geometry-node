from form import *
import shutil
dest=R/'Source'
def put(a,b):
 b.parent.mkdir(exist_ok=True,parents=True);shutil.copyfile(a,b)
def capture():
 files='''form.py beacons.py drydock.py walker.py engine.py village.py displays.py waterfront.py signs.py quay.py townlife.py city.py travel.py studio.py assemble.py native.py native_studies.py studies.py portraits.py photograph.py retakes.py media.cjs encode.sh palettes.py export_glb.py delivery.py integrate.py integration.md export-check.sh quality.cjs glb-test.cjs motion-edge.cjs contact.cjs sheet.cjs test_forms.py checktravel.py obstacles.py bearing.py motioncheck.py fixtures.py gears_test.py verify_layout.py reopen.py review.py web.cjs permutations.cjs render-ui.cjs test-ui.cjs package.py verify-archive.sh document.py seller_preview.py review-listing.cjs regenerate.sh'''.split()
 for f in files:put(D/f,dest/f)
 for d in ['web','release']:
  for f in (D/d).iterdir():
   if f.is_file() and f.name!='Receipt.md':put(f,dest/d/f.name)
 put(D/'rebuild-notes.md',dest/'README.md');put(D/'rebuild-package.json',dest/'package.json')
 for f in ['pajama.css','bundle.cjs','README.md']:put(D.parent/'pajama-ui'/f,dest/'assets/ui'/f)
 for family in ['nunito','jetbrains-mono']:
  rel=Path('node_modules/@fontsource-variable')/family
  for item in [Path('LICENSE'),Path('files')/(family+'-latin-wght-normal.woff2')]:
   put(D.parent/'boardwalk/build/type'/rel/item,dest/'assets/type'/rel/item)
  put(D.parent/'boardwalk/build/type'/rel/'LICENSE',dest/'assets/display'/(family+'-OFL.txt'))
 for f in ['nunito-820.ttf','nunito-950.ttf','jetbrains-mono-750.ttf']:
  put(D.parent/'shop-cats/build/temp'/f,dest/'assets/display'/f)
 for f in dest.rglob('*'):
  if not f.is_file():continue
  if f.suffix in ['.md','.txt','.mjs','.cjs','.js','.py','.sh','.html','.css']:
   s=f.read_text()
   assert '/Users/' not in s and 'drive.google.com/file/' not in s
 for a in dest.glob('*.py'):compile(a.read_text(),a.name,'exec')
 print('Private source',len([p for p in dest.rglob('*') if p.is_file()]))
if __name__=='__main__':capture()
