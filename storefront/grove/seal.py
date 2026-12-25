"""Collect the final on-disk evidence. This step never changes the buyer archive."""
from pack import *
import shutil,datetime
def read(p):return json.loads(p.read_bytes())
def dump(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
C=V/'Pictures';C.mkdir(parents=True,exist_ok=True)
for f in ['screen/phone.png','screen/editor.png','screen/comparison.png','guide-archive/top-1440.png','guide-archive/top-390.png']:
 shutil.copyfile(W/f,C/Path(f).name)
for f in ['reopened/archive-check.json','reopened/from-archive.json','reopened/blender-imports-archive.json','reopened/blender-imports-editor.json','reopened/editor-validator.json','editor-extracted/results.json','editor-extracted/inspected.json','guide-archive/checks.json','masks-game.json','masks-library.json','web.json']:
 assert b'/Users/' not in (W/f).read_bytes()
 shutil.copyfile(W/f,D/Path(f).name)
assert (W/'reopened/native-check.json').read_bytes()==(D/'archive-check.json').read_bytes()
assert (W/'reopened/from-master.json').read_bytes()==(D/'from-archive.json').read_bytes()
assert read(W/'editor-pilot/inspected.json')==read(D/'inspected.json')
p=read(D/'Package.json')
assert (H/name).stat().st_size==p['archiveBytes']==324714825
assert p['sha256']==hash_file(H/name)=='d11a034299d7b649cd2c7a2e3382433ca828deb752a1947d0a57387ce937336a'
assert len(read(D/'Recovery.json'))==40 and all(x['recovered']==x['shipped'] for x in read(D/'Recovery.json'))
n=read(D/'archive-check.json')
assert len(n['library'])==100 and all(v[3]==[256,256]for v in n['library']) and len(n['animation'])==12
loop=max(v['loopError'] for v in n['animation'].values())
assert loop<1e-6 and min(v['movement'] for v in n['animation'].values())>0
f=read(D/'from-archive.json')
assert f['models']==401 and f['validation']==0 and all(x['errors']==x['warnings']==0 for x in f['files'])
assert len(read(D/'editor-validator.json'))==306 and all(x['errors']==x['warnings']==0 for x in read(D/'editor-validator.json'))
ai=read(D/'blender-imports-archive.json');ei=read(D/'blender-imports-editor.json')
assert ai['amount']==301 and ei['amount']==306 and ai['totalTriangles']==4378693 and ei['totalTriangles']==4140159
e=read(D/'results.json');g=read(D/'checks.json')
assert len(e['trees'])==100 and len(e['sizes'])==10 and len(e['files'])==105 and not e['offline'] and not e['issues']
assert len(g['views'])==7 and not g['fail'] and not g['network']
web=read(D/'web.json')
assert [sum(v[k]for v in web)for k in ['blades','petals','fruit']]==[152978,25403,483]
for k in ['audit','field-audit']:
 checks={i.stem:read(i) for i in sorted((W/k).glob('*.json'))}
 assert len(checks)==300 and all(not x[key]for x in checks.values() for key in ['unjoined','gaps','self','fruitFruit','fruitWood','fruitLeaf'])
 dump(D/(k+'.json'),checks)
A=H.parent/'Surface-Audit-2026-12-21'/'Evidence'; z=read(A/'Results.json')
keep={k:z['totals'][k]for k in ['grove','field','field-motion','native-trees','pool']}
for v in keep.values():
 assert all(v[k]==0 for k in ['full_same','full_opposite','partial_same','partial_opposite','close_same','close_opposite','zero_area','bit_identical_same','bit_identical_opposite'])
ct={k:z['contacts'][k] for k in ['study','game-ready','replacement']}
assert all(v['streams']==127548 and not any(v['pairs']) for v in ct.values())
dump(D/'Surface-scan.json',dict(snapshot=z['snapshot'],levels=keep,placementTests=ct))
with (A/'Breakdown'/'All-tests.csv').open() as i,(D/'Tree-surfaces.csv').open('w')as o:
 src=csv.DictReader(i);out=csv.DictWriter(o,fieldnames=src.fieldnames);out.writeheader();out.writerows(r for r in src if r['dataset']in keep)
assert '/Users/' not in (D/'Tree-surfaces.csv').read_text()
(V/'Report.md').write_text(f"""# Bellwater Grove | 014 · 1.0.0

**US$1** for the complete collection. One paid ZIP on each authorized storefront. This document records local release tests, before publication.

## Reproducible delivery

- `{name}` contains {p['allFiles']} files and occupies {p['archiveBytes']:,} bytes. Its SHA-256 is `{p['sha256']}`.
- The final archive was extracted and compared with staging. All 525 payload checksums matched. Files.sha256 is the remaining file. The guide has ten local illustrations. All 70 links were checked. English interface and buyer documentation, clean local paths, no remote resources.
- The private Source directory includes an independent build with original mesh procedures, render settings, offline tools, licences, font assets and tests. A ten-species restore, one from each family, reproduced 40 out of 40 GLBs byte for byte. See Tests/Recovery.json. The entire native file was reopened, not regenerated for the digest test.
- The production source, checks, store media and independent game adapter are excluded from the public ZIP. Storefront downloads must use the single intact ZIP. Numbered storage parts are private.

## What was reopened

Blender {ai['blender']} reopened the extracted native file with 100 marked trees and embedded 256 px previews. Twelve linked trees moved in the garden. All keep their bases planted. Frame 193 matches frame 1 within {loop:.3g} m under the test. The playback range is 1–192 at 24 frames per second. The native inspection matched the pre-archive scene test.

The 300 separate trees occupy 232,016,240 bytes. Near, Mid and Far contain {p['trianglesPerTier'][0]:,}, {p['trianglesPerTier'][1]:,} and {p['trianglesPerTier'][2]:,} triangles across the library. Adding the 331,448-triangle still garden makes 301 buyer GLBs and {ai['totalTriangles']:,} triangles. Every file was imported again in Blender. The maximum recorded colour difference was {ai['maxColourDelta']:.6f}. Three.js r{f['three']} and Khronos glTF Validator {f['validator']} also checked the 100 separate integration files for 401 files in total, with zero warnings or errors. Tests/from-archive.json matches the master validation exactly.

## Editor and guide

Chromium {g['browser']} exercised all 100 catalogue entries at desktop and mobile layout sizes offline. The editor had ten viewport checks. The field guide had seven. Screenshots are in Pictures. No script faults or network requests were observed in these runs. We inspected 105 real browser downloads, including complete sets and single-file changes. They yielded 306 GLBs with {ei['totalTriangles']:,} triangles. These all passed format validation and Blender re-import. Pilot and extracted editor inspection logs match. See Tests/results.json, inspected.json, checks.json, editor-validator.json and blender-imports-editor.json.

## Geometry

The full-detail recipe contains 152,978 individually shaped blade elements, 25,403 petals and 483 fruit. The count combines blades, needles or leaflets appropriate to each family. 16,423 leaf ridges are part of the surfaces. Attachment, self-fold and specified fruit contact tests passed for all 300 library and 300 field recipes. Neighbouring leaves can touch.

Both an independent bitwise face pass and projected triangle tests ran on the extracted geometry equivalents. {sum(v['entries']for v in keep.values()):,} streams include 300 shop trees, the garden, 109 native views or motion samples, 900 field tests and 1,800 additional wind samples. No complete duplicates, partial coplanar pairs, close parallel overlaps or zero-area triangles were detected in those passes. The tests separate opposite normals, ignore shared edges and use 0.002 mm and 0.2 mm plane bands. See Tests/Tree-surfaces.csv and Surface-scan.json. Placement checks were repeated on the updated layout snapshot with 127,548 comparisons per case. No added coplanar pairs were detected. Earlier 127,494-comparison checks remain for comparison.

Across four 176 px views, mean Mid and Far silhouette overlap with Near was 98.87% and 97.06% using the five-pixel envelope. Raw foreground overlap was 93.89% and 85.64%. These are silhouette comparisons, not leaf-for-leaf or performance guarantees.

## Scope

GLBs contain static, two-sided vertex-coloured surfaces and optional movement attributes. No baked character rig, level controller, collisions, engine project, atlas or game-specific shader is included. Imported lighting and colour depend on the receiving renderer. Use exactly one LOD at once. Geometry tests cannot rule out every transverse intersection, every pose or every rasterization issue. The separate adapter was checked locally. No live game or older product was modified.
""")
(V/'Design.md').write_text("""# Bellwater Grove | Art and release notes

The goal is a tree that reads at the far end of a street and still rewards a close view from a bench. A branch carries the composition. Forks taper into distinct, folded leaf surfaces. Space between stems lets sky and neighbouring buildings remain visible. Rounded petals sit on twigs. Inner conifer sprays and arching palm leaflets extend the silhouette inward and outward. Fruit attaches to short stems. Individual leaves can overlap at angles. No filled crown substitutes for the foliage.

The ten families follow stable IDs 001–100. The Near, Mid and Far versions retain the same ground anchor and 66 directional supports. Lower tiers simplify individual shapes, keep important perimeter points and preserve wind anchors. A named garden scene shows twelve linked specimens around a pool. The quiet book and bench set the scale. The library keeps the high-detail trees individually editable.

The design uses warm paper and dark ink for the guide, purple for an active selection and lime with ink for the primary action. Foliage and garden colours stay independent of the interface. The local tool adjusts height and crown width independently. Changing the leaf finish preserves fruit and bark. The comparison view holds the camera across tiers. Buyers can export one level or all three without an account.

Only buyer files are for sale. The gallery uses camera renders of the finished models and real interface captures. The general art licence, MIT editor terms and font notices travel separately inside the archive. Production assistance is disclosed in store text and applicable seller controls. Release price is US$1 for the whole collection.
""")
print('OK',[(k,v['entries'])for k,v in keep.items()],loop)
