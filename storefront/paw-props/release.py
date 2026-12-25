"""Finish the local handoff after successful checks on a fresh unpack. No network."""
from evidence import *
def finish():
 s=read(V/'Summary.json');a=s['archive'];checks=read(V/'Checks.json')
 assert digest(WIP/PACK)==a['sha256'] and len(checks)==100 and len(read(ROOT/'index.json'))==100
 assert not any((s['errors'],s['warnings'],s['depthProblems'],s['shellProblems']))
 controls=read(W/'overrides.json')
 assert len(controls)==100
 for job,k in zip(controls,checks):
  assert k['id']==job['id']and k['key']==job['key']
  for row,ref in zip(job['levels'],k['levels']):
   assert row['sha256']==ref['glb']['sha256'] and row['frames']==ref['glb']['frames']
   assert row['worst']<.00001 and row['pos']<1e-6 and row['restored']==row['still']==0
 controllevels=[b for q in controls for b in q['levels']]
 dump(V/'Playback-and-controls.json',controls)
 lines=[]
 for q in checks:
  if q['lineSpans']==0:continue
  u=read(W/'between'/(q['key']+'-runtime.json'))['variants']
  assert all(v['sha256']==r['glb']['sha256']and v['maxLineError']<.000001 and abs(v['minimumY'])<1.e-6 for v,r in zip(u,q['levels']))
  lines.append(dict(id=q['id'],key=q['key'],spans=q['lineSpans'],samplesPerSecond=120,levels=u))
 assert len(lines)==11 and sum(x['spans']for x in lines)==35
 dump(V/'Line-follow.json',lines)
 s.update(manualPositionDeltaM=max(b['pos']for b in controllevels),clonedResetDelta=max(b['restored']for b in controllevels),manualExtremeTests=sum(b['extremePoses']for b in controllevels),maxLineSubframeDeltaM=max(y['maxLineError']for q in lines for y in q['levels']),lineSubframes=sum(y['frames']for q in lines for y in q['levels']))
 dump(V/'Summary.json',s)
 copy(W/'post-paper/checks.json',V/'Offline-archive.json')
 native=s['triangles'];tone=round(100-100*native[1]/native[0],1)
 current=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
 report=f"""# Paw Island · Acceptance record

Checked locally on {current}. Review build 1.0.0. [Open the catalogue](../START.html) or [read the workflow](../GUIDE.html).

## Delivered files

[{PACK}](../{PACK}) contains {a['files']} entries in a single Paw-Island folder. Its {a['bytes']:,} bytes expand to {a['expandedBytes']:,} bytes. The transfer digest is \`{a['sha256']}\`.

The archive passed the ZIP CRC check and an independent extraction. SHA-256 was verified for all {a['hashes']} listed payloads and the included manifest was read back unchanged. The compressed Blender files were expanded for a local-path check. The portable catalogue, file metadata and rebuild scripts use English. The local handoff also preserves the bilingual index. The integrated static tree and its live controls remain one directory above this set.

## Playback and geometry

| Check | Measured result |
| --- | --- |
| Inventory | 100 intact assemblies in 10 groups of 10. Each has its own action, fixed installation root and moving geometry. |
| Data | 100 GLBs and 100 reduced alternatives. {s['tracks']} motion tracks across 100 clips, {s['seconds']:.3f} seconds in total. |
| Mesh cost | {native[0]:,} full and {native[1]:,} Lite triangles across the collection, a {tone}% reduction. |
| Shape screen | 100 distinct rest-pose vertex signatures per level after discarding colour, ordering, translation and per-axis scale. All 100 use separate rig identities and action descriptions. |
| {s['validator']} | All 200 opened files passed with 0 errors and 0 warnings. Buffer and texture data are embedded. |
| Three.js r185 | GLTFLoader decoded all 200 assets and AnimationMixer played {s['samples']:,} sampled frames including clip endpoints. Every installation root stayed fixed. Maximum loop matrix drift was {s['maximumLoopDelta']:.3g}. Both levels matched throughout. |
| Controller test | 146 sliders. Compared independently applied Rig fields to all clip frames on a separate instance. Maximum position difference was {s['manualPositionDeltaM']*1000:.6f} mm. Checked {s['manualExtremeTests']} extreme input combinations. A third instance remained untouched. Stopping the mixer restored every rest transform. |
| Floor | The lowest vertex remained at ground level on all samples of the two exported levels. |
| Surface test | The unposed model and every baked sample at 24 fps gave {s['surfaceChecks']:,} checks. No zero-area faces, repeated corners, full or partial planar doubles, or flagged parallel overlaps within 0.2 mm remained. |
| Shell test | {s['shellPoses']:,} sampled assemblies across both detail levels. No invalid closed shells, collapsed solids or self-intersections within a solid were flagged by the workshop tests. |
| Rope endpoints | 35 replaceable spans on 11 models. {s['lineSubframes']:,} poses across both detail levels at 120 samples per second. Maximum difference from the matching host sockets was {s['maxLineSubframeDeltaM']*1000:.6f} mm. |
| Blender GLB import | Re-imported both levels of all 100 models, six sample times per file, {s['reimportPoses']:,} pose checks in total. The detailed inputs and reduced alternatives carry matching control names. |
| Native files | Reopened 100 individual projects in Blender 5.0.1, with auto-execution off. {s['nativeTestPoses']:,} manual poses, {s['nativeFrames']:,} action frames and {s['nativeMatrices']:,} matrices checked. Maximum sampled world-position deviation was {s['nativePeakM']*1000:.4f} mm. |
| Blender library | 100 distinct embedded previews across ten catalogues. Appended all 100 collections into separate empty files. Checked matching meshes, packed textures, stored actions, drivers, and {s['libraryPoses']:,} poses. Resting overview boxes have at least 0.75 m between them. |
| Fresh reconstruction | Rebuilt from the extracted scripts. All 200 GLBs and 100 Rig documents reproduced byte for byte. Reopened every regenerated Blender project and repeated the 100 individual collection imports from the rebuilt library. Blender files are compared by structure and playback. |
| Offline pages | Opened both the extracted and handoff guides in offline Chromium. Per copy, 12 page views at 320–1480 px, all 100 detail cards and 200 photos. Tested search, filtering, keyboard navigation, direct links and an exact-byte download. Zero script errors and zero web requests. |
| First-game interface | Original ScratchTree files match their recorded hashes. Both original levels checked across 79 positions each, with 5,925 landing rays and 5,135 scratch-face rays per level. All 22 named transforms match the animated 001. |

## Reading the results

The GLB files contain kinematic part animations. Position and control samples are comparisons at the stated times. Adjacent components meet and overlap at fasteners, guides, pivots and seats. The tests do not certify general collision clearance, manifold unions, arbitrary combinations of manual controls or continuously simulated rope behaviour. The motion envelopes are a placement guide. Add gameplay margins. The local package excludes playable characters, game logic, external animation players, realtime rope simulation and colliders. Other engines and mobile performance remain untested.

The shape screen uses unique points rounded to one part in 100,000 of the axis length. It complements visual and mechanical review. The higher triangle count includes real fittings and woven surfaces. The two detail levels are alternatives for each item.

## Supporting records

- [Summary](Summary.json), [per-model checks](Checks.json) and [archive manifest](Archive-files.sha256)
- [Control and reset tests](Playback-and-controls.json), [rope travel](Line-follow.json) and [static tree](Static-ScratchTree.json)
- [Library tests](Library.json) and [rebuilt library tests](Rebuilt-library.json)
- [Browser tests](Browser-post-paper.json), [handoff tests](Browser-handoff-paper.json), [desktop](Catalogue/Catalogue.png) and [phone](Catalogue/Phone.png)

The art and generator are local review materials. Commercial terms have not been selected. Font notices apply to the fonts alone. The production, dependencies and limits are described in [SOURCES.txt](../SOURCES.txt).
"""
 writefile(V/'Report.md',report)
 anchorlist=read(unzip/'Guide/Lines.json')['items']
 anchorlist.insert(0,dict(id=1,key='ScratchTree',spans=read(unzip/'Guide/Lift-lines.json')['ropes']))
 brief=(ROOT/'ROPE-SOCKETS.md').read_text().split('## Final inventory')[0].strip()
 brief=brief.replace('Find \x60ropes\x60 in each relevant Rig document.', 'Find \x60ropes\x60 in ten Rig documents. For 001 see [the separate lift map](Guide/Lift-lines.json).').replace('Only named records in \x60ropes\x60 are separately replaceable using this convention.','The final list below covers only independently replaceable runs.')
 body=brief+"""

## Final inventory

The [standard map](Guide/Lines.json) contains 33 spans. The [lift map](Guide/Lift-lines.json) adds two. For the lift, each line origin is also its own upper socket. Hide the geometry without discarding that motion node. Keep the crown arc on the fixed head. Each end is listed below in the same +Y-up convention.

| ID | Line node | From | To | Load | Mode | Chord at rest |
| --- | --- | --- | --- | --- | --- | --- |
"""
 for rec in anchorlist:
  for t in rec['spans']:
   body+=f"| {rec['id']:03d} | {t['node']} | {t['fromNode']} | {t['toNode']} | {t['loadNode']} | {t['mode']} | {t['restLength']:.5f} m |\n"
 body+='\n[120 Hz playback results](Verification/Line-follow.json) · [guide](GUIDE.html#lines)\n'
 save(ROOT/'ROPE-SOCKETS.md',body)
 ready=f"""# Paw Island · 100 animated cat props

Open [START.html](START.html) in a local browser. Search by number, mechanism or theme. Each card links to both GLB levels, its Blender source and the local transform map. [The guide](GUIDE.html) explains motion, controls and setup. [Print sheets](CONTACT.html) and [the inventory](Guide/Inventory.csv) give a compact view.

- [Complete archive]({PACK}) contains the illustrated English field guide, all 100 props and their sources. Extract the whole folder first.
- [Bilingual index](index.json) and [shot list](PLAN.md) preserve the integration IDs and Chinese titles. All 100 rows are ready.
- [Blender library](Library/Paw-Island.blend) contains the same 100 projects as reusable collections. Keep the adjacent catalogues file with it. Use File → Append → Collection in a new project for individual controls.
- [Animated lift](GLB/001-ScratchTree.glb) has a demonstration clip. The original [static game lift](../ScratchTree.glb) and [its interface](../ScratchTree.md) stay outside this collection.
- [Rope inventory](ROPE-SOCKETS.md) gives 35 independent runs. [Travel bounds](Guide/Travel.json) give space estimates at rest and in motion. The application supplies realtime physics, colliders and interaction logic.
- [Source and dependency notes](SOURCES.txt), [generator instructions](Generator/README.md) and [verification](Verification/Report.md) cover every file type.

This directory is for local review. Pricing and sales or redistribution terms remain open.
"""
 save(ROOT/'README.md',ready)
 file=WIP/PACK
 if (ROOT/PACK).exists():assert digest(ROOT/PACK)==a['sha256']
 copy(file,ROOT/PACK)
 save(ROOT/(PACK+'.sha256'),a['sha256']+'  '+PACK+'\n')
 for f in V.rglob('*'):
  if f.is_file():copy(f,ROOT/'Verification'/f.relative_to(V))
 assert digest(ROOT/PACK)==a['sha256'] and len(list(ROOT.glob('*.zip')))==1
 print('HANDOFF',ROOT/PACK,a['bytes'],a['sha256'])
 print('VERIFIED',len(checks),'items',s['surfaceChecks'],'samples',s['lineSubframes'],'line poses',s['manualExtremeTests'],'limits')
if __name__=='__main__':finish()
