"""Build private QA and per-shop marketing records from the sealed archive."""
from form import *
import shutil,re,struct,subprocess,html
from collections import Counter
from package import sha
from urllib.parse import quote
Q=W/'archive-qa'
def read(path):return json.loads(Path(path).read_text())
def copy(src,dst):
 dst.parent.mkdir(exist_ok=True,parents=True)
 shutil.copyfile(src,dst)
def snapshot():
 archive=read(W/'archive-report.json');assert archive['sha256']==sha(H/archive['name'])
 src=read(W/'supports.json')
 assert len(src)==100 and all(not x['issues'] and len(x['clusters'])==1 for x in src)
 assert 'Issue' not in (W/'logs/checktravel-full.log').read_text()
 mechanism=read(W/'mechanism-hits.json')
 assert not any(mechanism.values())
 ax=read(W/'bearings.json'); assert min(v[0] for d in ax.values() for v in d.values())>0
 fit=read(W/'fixtures.json')
 native=read(Q/'native.json');models=read(Q/'imported.json');assert len(native)==6 and len(models)==108
 validator=read(Q/'gltf-report.json');assert len(validator)==108 and not any(x['warnings']+x['errors'] for x in validator)
 lookup={v['name']:v for v in models}
 assert lookup['Tidemarch.glb']['triangles']==lookup['Tidemarch-Parked.glb']['triangles']==161056 and lookup['Tidemarch-Travel.glb']['triangles']==103116
 ui=read(Q/'ui-tests/tests.json');assert ui['fallback'] and not ui['requests'] and not ui['errors'] and len(ui['exports'])==17
 for row in ui['exports']:assert sha(Q/'ui-tests'/row['filename'])==row['sha256']
 variants=read(Q/'permutations.json');assert variants['validated']==variants['unique']==80 and variants['archiveMatches']==108 and len(variants['studies'])==30
 foot={n:read(Q/(n+'-stance.json')) for n in ['Tidemarch','Tidemarch-Travel','Walker']}
 for n,result in foot.items():
  assert result['Tread']['plantedRimTotalDisplacement']<.0001
  if n!='Walker':assert result['Tread']['minSupportingFeet']>=3 and result['Watch']['minSupportingFeet']==6
 assert len(list((Q/'renders').glob('*.png')))==14
 report=R/'Tests'
 for folder in ['Reimport','Browser','Geometry','Motion','Archive']:(report/folder).mkdir(exist_ok=True,parents=True)
 for f in Q.glob('*.json'):
  section='Motion' if f.stem.endswith(('-stance','-three')) else ('Browser' if f.stem=='permutations' else 'Archive')
  copy(f,report/section/f.name)
 for f in [W/'archive-report.json',W/'gltf.json',W/'studies.json',W/'slots.json']:copy(f,report/'Archive'/f.name)
 for f in [W/'mechanism-hits.json',W/'bearings.json',W/'fixtures.json',W/'supports.json',W/'interfaces.json']:copy(f,report/'Geometry'/f.name)
 for f in (W/'logs').glob('*-full.log'):copy(f,report/'Geometry'/f.name)
 for f in list((Q/'renders').glob('*.png'))+[Q/'reimport-contact.png',W/'portraits.png']:copy(f,report/'Reimport'/f.name)
 for f in ['front','port','back','below']:copy(W/'photos'/(f+'.png'),report/'Reimport'/('Native-'+f+'.png'))
 for f in list((Q/'ui-tests').glob('*.png'))+[Q/'ui-tests/tests.json']+list((W/'screens').glob('*.png')):copy(f,report/'Browser'/f.name)
 for n in ['19-Tread.mp4.json','20-Tread-loop.gif.json']:copy(W/n,report/'Motion'/n)
 for m in ['Itch-EN.md','Gumroad-EN.md','Listing-EN.md','Seller-notes.md']:
  p=D/'release'/m;copy(p,H/'Listing'/m)
 for m in ['Design.md','Channels.md']:copy(D/'release'/m,R/m)
 summaries=[]
 for p in sorted(M.iterdir()):
  if not p.is_file() or p.name.startswith('.'):continue
  r=json.loads(subprocess.check_output(['ffprobe','-loglevel','error','-show_entries','stream=width,height,codec_name,duration,nb_frames','-of','json',str(p)]))
  stream=r['streams'][0]
  if p.name.startswith('01-'):assert [stream['width'],stream['height']]==[1260,1000]
  if p.name.startswith('02-'):assert [stream['width'],stream['height']]==[1920,1080]
  if p.name.startswith('03-'):assert [stream['width'],stream['height']]==[1200,1200]
  if p.suffix in ['.gif','.mp4']:assert float(stream['duration'])==4. and int(stream['nb_frames'])==(48 if p.suffix=='.gif' else 96)
  summaries.append({'name':p.name,'bytes':p.stat().st_size,'sha256':sha(p),**stream})
 assert len(summaries)==22 and len({d['sha256'] for d in summaries})==22
 (R/'Media.json').write_text(json.dumps(summaries,indent=1)+'\n')
 for key in ['Tidemarch','Tidemarch-Travel','Walker']:
  assert sha(K/'GLB'/(key+'.glb'))==sha(H/'Integration'/(key+'.glb'))
 v=archive['bytes']/1048576
 text=f"""# Tidemarch 1.0.0 · Release checks

**{archive['name']}** · {archive['bytes']:,} bytes · {v:.2f} MiB

SHA-256 `{archive['sha256']}`

## Download

- All {archive['files']} ZIP members passed CRC. Files.sha256 covers the other {archive['membersWithSHA256']} members. Member content and paths match the loose delivery. One root directory, no store materials or game sources.
- {archive['links']} HTML references resolved, including section links and icon definitions. One hundred independently numbered tiles point to original models. The English buyer text scan and local path scan passed. The latter includes {archive['bytesInflatedBlends']:,} bytes of decompressed Blender content. No external GLB buffer or texture URI.
- Six native files opened in Blender 5.0.1 from a fresh extraction. One hundred collection assets have catalogue metadata, previews and checked offsets. Three study scenes have their own cameras, a fitted first frame and a separate diagram frame.
- All 108 GLBs imported from the extraction and passed glTF validation with zero errors or warnings. The 100 individual model bounds and triangle counts matched the catalogue. The eight scene files consist of three cities, one leg, one wharf and three studies. See [reimported images](Tests/Reimport/reimport-contact.png) and [all part portraits](Tests/Reimport/portraits.png).
- 100 distinct part numbers and names in ten groups. The full town contains 127 fixed deck placements plus a mechanical hierarchy, using 88 different designs in all. The independent wharf uses 32 designs at 67 positions. Together they use all 100.

## Motion and joins

- The six-leg master and lightweight edition share their 89 named mechanical transforms. Travel has an additional batched waterfront. The full GLB has 161,056 triangles and 419 visible primitives. Travel has 103,116 and 55. These are loader counts without extra lighting passes. Actual frame rate is unmeasured.
- Three.js r180 sampled Tread and Watch 385 times per city clip. Tread always had at least three supporting shoes. Watch held six. Each Tread loop has 96 intervals at 24 fps. End-to-start shoe displacement was zero. Advancing the outer object 6.4 m per loop on a level surface gave a worst sampled planted rim displacement of {max(o['Tread']['plantedRimTotalDisplacement'] for o in foot.values())*1000:.5f} mm. Lowest vertical excursion across all samples was {min(o['Tread']['minY'] for o in foot.values())*1000:.5f} mm. These include interpolated values, not just keys. Reports are in Tests/Motion.
- Blender reopened both city poses, the animated single leg and the imported GLBs, comparing rigid transforms at 97 keys per clip including the closing position. Independent casts projected at least six extremal sole vertices per foot to a plane at zero, yielding 4,656 rays for each six-foot clip. The separated diagram uses its own transforms. Runtime motion is in place and rigid. No engine routing, collision, IK or terrain simulation was tested or delivered.
- All {sum(s['solids'] for s in src):,} source solids passed closed-edge, winding, volume and self-crossing checks. Each part formed one connected contact or containment group. The two deliberate negative controls catch a reversed face and an unsupported solid.
- Two model budgets were sampled at all 97 gait keys against neighbouring moving parts and selected fixed interfaces. The test excludes deliberate bearing, receiver, spindle and insertion pairs. The complementary bearing test checks nine attached pair types on all six legs. No unintended intersections were detected in these sampled tests. Mating surfaces intentionally intersect in places. These are visual models, not a physics or fabrication certificate.
- The eight wheels with running clearance are intentionally separate from their shafts. The radial clearances exceed 9 mm and the smallest retaining lip exceeds 11 mm at represented scale. At 2.88 m between the gear axes, 361 profile samples over one tooth pitch found a minimum tooth gap of about 14.94 mm. The legs have actual clearance bores on the moving sleeves.
- The fitted short pier passed 45 walking-surface rays over eight rises and two deck modules. Three edge interfaces at three orientations had nominal zero gap at the 3 m module boundaries. Intentional plank grooves remain. See Tests/Geometry/fixtures.json.

## Worktable and presentation

- Browser tests used Chromium {ui['chromium']} offline. Each of the 108 bundled worktable binaries decompressed to the SHA-256 of its original GLB. The 80 city combinations loaded through Three.js and passed glTF validation with both motion clips. A further 30 combinations of study, separation and colour passed graph and position tests.
- The browser saved 17 files. Direct originals, altered scenes, undo and restored defaults matched their expected hashes. Tests covered search plus category, no results, playback, endpoint scrubbing, speed, rapid scene changes, opening a study from the guide and a WebGL-disabled fallback. All 15 section and viewport checks at 320, 390, 780, 1024 and 1440 px passed without horizontal overflow. The small screens are browser emulations, not hardware tests. The program made no off-device requests.
- Listing contains 20 stills and two renditions of the same four-second walk. The H.264 version is 960 × 720 at 24 fps. The GIF uses 48 frames. The rendered street includes a glazed model-boat window, clock repair, bakery, lamp cases, a sailmaker and a tea shop. Glazing, shadows and studio lighting differ between Blender and the simplified GLBs.

## Scope

Independent checks establish file integrity, motion, selected contacts and the supplied layouts. They do not certify every possible user arrangement, game engine, commercial outcome or store approval. No public sale is implied by this report.
"""
 (R/'Report.md').write_text(text)
 (R/'Release.sha256').write_text(archive['sha256']+'  '+archive['name']+'\n')
 for p in report.rglob('*'):
  if p.is_file() and p.suffix in ['.log','.md','.txt','.json']:
   a=p.read_text();assert '/Users/' not in a and 'drive.google.com' not in a,p
 print('Recorded',len(models),'GLBs,',len(native),'blends and',len(summaries),'media files.')
if __name__=='__main__':snapshot()
