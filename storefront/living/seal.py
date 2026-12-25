"""Build a private source companion only after a clean independent extraction."""
from pack import *
from datetime import datetime,timezone
from collections import Counter
import subprocess
standard='bench.py joinery.py finish.py exporter.py art.py prep.py remesh.py geometry.py native.py photo.py photoprep.py anatomy.py manual.py pack.py seal.py spots.py motion.sh studio.html studio.js studio.css arrange.cjs bundle.cjs sheet.cjs jacket.cjs ui-test.cjs guide-test.cjs merge.cjs find.cpp joints.cpp support.cpp WORK.md studio-photo.py footprints.py ties.py platforms.py leaflet.py tray.cjs rounding.py'.split()
per={1:'houses.py residents.py mascots.py home.py pantry.py workshop.py printroom.py playroom.py garden.py port.py reading.py shops.py stars.py showcase.py',2:'rain.py mascots.py notes2.py layouts2.cjs camera2.py jacket2.cjs',3:'tide.py shore.py pincers.py kelp.py tenants.py shells.py ribbons.py inkwell.py rays.py reeffish.py shoals.py polyps.py notes3.py layouts3.cjs stage3.py camera3.py jacket3.cjs tray-check.cjs baycheck.py lookahead.py rounded-proof.py profile-proof.cjs final-forms.cjs'}
per[4]='proofstamp.py contour4.cjs enamel.py crockery.py diner.py bowls.py grill.py steam.py sweets.py supper.py diner_check.py notes4.py layouts4.cjs stage4.py camera4.py jacket4.cjs tray-check.cjs baycheck.py station.cjs station4.cjs'
per[5]='proofstamp.py enamel.py pier.py marquee.py skyline.py arcade.py waterway.py skills.py promenade.py notes5.py layouts5.cjs stage5.py camera5.py jacket5.cjs tray-check.cjs baycheck.py station.cjs station5.cjs ride-inspection.cjs moving-links.py'
per[6]='repack.py proofstamp.py enamel.py insects.py hexapod.py cuticle.py gossamer.py elytra.py parade.py mooncloth.py pollen.py nectar.py trail.py darters.py brook.py springs.py mimics.py leaves.py notes6.py layouts6.cjs stage6.py camera6.py jacket6.cjs tray-check.cjs baycheck.py station.cjs station6.cjs hinges.py ladytest.py posture.py rigimport.py perches.py canon.py'
per[7]='proofstamp.py enamel.py canal.py waterways.py canalside.py crossings.py afloat.py riverboats.py quayhouses.py towpath.py residents.py mascots.py moving-links.py engage.py camera7.py notes7.py jacket7.cjs stage7.py layouts7.cjs channel.cjs studio7.html studio7.js canalcheck.cjs'
per[8]='proofstamp.py enamel.py works.py factory.py clockdrive.py carriage.py finishers.py grading.py shift.py stage8.py layouts8.cjs conveyor.cjs camera8.py notes8.py jacket8.cjs studio8.html studio8.js payload.py linecheck.cjs engage.py'
per[9]='proofstamp.py enamel.py mending.py repair.py keepsakes.py skillet.py toolroom.py yard.py toybox.py stationer.py sea_chest.py needles.py chamber.py pavement.py notes9.py layouts9.cjs stage9.py camera9.py jacket9.cjs studio9.css fitting9.cjs checkparts9.cjs baycheck.py mechanic9.cjs studio9.html studio9.js pose9.cjs states9.cjs closing.py trays.py'
per[10]='proofstamp.py enamel.py wind.py sailcloth.py cuticle.py headland.py signals.py clothes.py chimes.py paperstand.py camera10.py layouts10.cjs stage10.py baycheck.py gustcheck.py windlimits.py silkcheck.py windrow.cjs wind-shell.cjs wind-test.cjs wind-room.py stampwind.py gust-reel.cjs rebuild-wind.py studio10.js studio10.css studio10.html jacket10.cjs notes10.py'
def source(n,src):
 dest=src/'Source'
 for name in standard+per.get(n,'').split()+[f'caption{n}.md']:
  if name=='geometry.py':continue
  f=Path(name);assert f.is_file(),f
  dst=dest/'living'/f;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(f,dst)
 for name in ('find.cpp','repeat.cpp','inspect-glb.cjs'):
  f=Path('../surface-audit')/name
  d=dest/'surface-audit'/name
  d.parent.mkdir(parents=True,exist_ok=True)
  shutil.copyfile(f,d)
 shutil.copytree('templates',dest/'living'/'templates',dirs_exist_ok=True)
 info=subprocess.check_output(['node','-e',"""let fs=require('fs'),path=require('path'),list={};for(let p of ['three','esbuild','sharp','playwright','gltf-validator','@napi-rs/canvas']){
 let dir=path.dirname(require.resolve(p));while(!fs.existsSync(path.join(dir,'package.json')))dir=path.dirname(dir);list[p]=JSON.parse(fs.readFileSync(path.join(dir,'package.json'),'utf8')).version}console.log(JSON.stringify(list))"""],text=True)
 dump(dest/'Environment.json',dict(node=subprocess.check_output(['node','--version'],text=True).strip(),modules=json.loads(info),python=sys.version.split()[0],numpy=np.__version__,zstandard=zstd.__version__,blender='5.0.1',other=['C++17','ffmpeg','Playwright Chromium']))
 text(dest,'README.md',read(Path(f'templates/run{n}.md')))
def reports(n,job,v):
 m=load(v/'Index.json');b=load(v/'QA.json');files=load(v/'Delivery.json')
 z=v.parent/b['name'];assert z.stat().st_size==b['bytes'] and sha(z)==b['sha256']
 for k,x in files.items():assert sha(v.parent/k)==x['sha256']
 surfdir=Path('build/tests/final'+str(n));r=load(surfdir/'Report.json')
 assert r['files']==b['glbs'] and r['failed']==0 and r['validated']
 h={x['file']:x['sourceSHA256'] for x in r['rows']}
 assert set(h)=={k for k in files if k.endswith('.glb')}
 assert all(files[k]['sha256']==val for k,val in h.items())
 surf={k:sum(x[k]for x in r['rows'])for k in ['zero','tiny','bitSame','bitOpposite','repeatedCorner','fullSame','fullOpposite','partialSame','closeSame','partialOpposite','closeOpposite']}
 assert not any(surf[k] for k in ['zero','bitSame','bitOpposite','repeatedCorner','fullSame','fullOpposite','partialSame','closeSame']),surf
 assert not any(sum((x['validator']or [0,0])[:2])for x in r['rows'])
 dump(v/'Final-surfaces.json',r)
 g=load(v/'Guide.json');assert not g['errors']and all(not t['empty']and not t['bad']and t['w']==t['actual']for t in g['widths'])
 nat=load(v/'Native.json');test=load(v/'Reopen.json')
 assert test['sha256']==nat['sha256']==sha(job/nat['file'])and len(test['tests'])==b['items'] and not test['missingFiles']
 interface=load(v/'UI-full.json');assert interface['checked']and interface['liveOpened']==b['embedded'] and not interface['problems']and not interface['outbound']
 for page in (v.parent/'Listing').glob('*.md'):inspect_text(page)
 source(n,v)
 if n==10:
  from stampwind import gate
  gate(v)
 for name in ['ART-LICENCE.txt','SOFTWARE-LICENCE.txt','Guide/THIRD-PARTY.txt','Guide/FONT-LICENCES.txt']:
  text(v,'Terms/'+Path(name).name,read(job/name))
 proof=v/'Screens';proof.mkdir(exist_ok=True)
 for f in Path(f'build/shots/UI{n}').glob('*.png'):shutil.copyfile(f,proof/f.name)
 report=f"""# {m['name']} · 1.0.0 · independent release check

This is an internal record for one digital product. The store receives only the direct ZIP and selected media.

- Buyer ZIP {z.name} · {b['bytes']:,} bytes · SHA-256 {b['sha256']}.
- Extracted {b['files']} files. Compared each to the master by content. Verified English index and UI, relative file links ({b['links']}), privacy scans and self-contained model buffers. The decompressed viewer resources match the individual models.
- {b['items']} distinct catalogue entries, {b['embedded']} individual GLBs including separate levels where applicable. {b['examples']} assembled GLB examples and {b['stills']} independent still poses. Each of the {b['animated']} animated files contains nontrivial node animation and finite keys. Maximum clip endpoint difference was {b['maxEndGap']:.3g} after accounting for equivalent quaternion signs.
- glTF Validator and Three.js r{r['three']}. {r['files']} extracted GLBs and {r['streams']} scene samples, including animated poses. Zero validation errors or warnings, zero degenerate triangles, exact duplicates, complete overlaps and same-facing coplanar or near-coplanar patches at the tested tolerances.
- {b['geometry']['poses']} source solid checks for closed winding, zero area, non-adjacent self-intersection and connectivity. The contact graph tests separate closed parts. Interlocking joinery, inward-facing mating patches and decorative overlaps remain. This is not a boolean union or collision certification.
- Reopened the extracted packed native file in Blender {test['version']}. {test['scenes']} scenes, {test['objects']} objects, {test['actions']} actions. Tested {len(test['tests'])} root hierarchies. No missing dependencies.
- Offline Chromium {interface['browser']} opened all {interface['liveOpened']} individual model entries. No script errors or HTTP requests. See UI-full.json for test exports and layout records. The illustrated guide has {g['widths'][0]['pictures']} images. All decode at each of the four tested widths.

{read(Path(f'caption{n}.md'))}

Only the listed software versions and preview workflow were tested. No claim is made about unrelated game importers or automated game behaviour.
"""
 text(v,'Release-check.md',report)
 dump(v/'Statistics.json',dict(glbStreams=r['streams'],surfaces=surf,guideImages=g['widths'][0]['pictures'],clipCount=len(load(v/'Animation.json')),browser=interface['browser'],liveOpened=interface['liveOpened'],timestamp=datetime.now(timezone.utc).isoformat()))
 return b
def seal(n):
 out,job=paths(n);v=out/'Verification';backup=out.parent/'Backups';backup.mkdir(exist_ok=True)
 b=reports(n,job,v)
 companion=backup/(out.name+'-Private-v1.0.0.zip')
 docs=[]
 for directory in [v,out/'Listing']:
  docs.extend(f for f in directory.rglob('*')if f.is_file()and not any(piece.startswith('.')or piece in ['__pycache__','node_modules'] for piece in f.relative_to(out).parts))
 with zipfile.ZipFile(companion,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
  for f in sorted(docs):z.write(f,f.relative_to(out))
 with zipfile.ZipFile(companion,'r')as z:assert z.testzip() is None and len(z.namelist())==len(docs)
 part=dict(file=companion.name,size=companion.stat().st_size,sha256=sha(companion),entries=len(docs))
 dump(backup/(out.name+'-Transfer.json'),dict(direct=b,companion=part))
 print(part)
if __name__=='__main__':seal(int(sys.argv[1]))

