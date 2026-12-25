from pack import *
def read(n):return json.loads((V/(n+'.json')).read_text())
assert len(read('Native'))==43 and not any(a['issues'] for a in read('Native').values())
assert len(read('Shared-streets'))==8 and len(read('Manual-GLB-streets')['tests'])==16
assert len(read('Reopened'))==53 and len(read('Boardwalk'))==2
assert len(read('Install')['pass_tests'])==5 and len(read('Assimp')['unpacked'])==48
assert sha(O/'Juniper-Line-v1.0.0.zip')==read('Package')['sha256']
assert len(read('Gallery'))==24
for p in files(H):
    if p.parent==H and p.name!='probe.py' and p.suffix in ['.py','.css','.js','.html','.txt']:shutil.copy2(p,V/'Source'/p.name)
write(V/'Readme.md','''# Juniper Line | private production record

## Acceptance from the extracted buyer archive
The archive CRC, 135 content digests and all 140 guide references passed. English text and glTF metadata were checked. Local desktop and 390 px guide renders were inspected. Reset, Circle and Wide returned 73.70, 37.70 and 104.55 m. Train preset comparison toggles switched. Searching Juniper Halt returned one GLB, Clear restored 43. Review contains native and GLB views with matched framing. GLB colour is flatter by design. No UV, collision, engine, printability or physical simulation tests are implied.

Blender 5.0.1 opened five sources and compared triangle counts, materials by layer, origin and extent with 48 GLBs, including 43 individual parts. Assimp 6 imported all 48. All 43 collection previews were present. The two block timelines were compared at every integer frame, including the wrap keys, covering rotation, placement, telescoping couplers, axle turns and vehicle bounds against fixed non-track props. The road tests are distinct from train playback. Eight shared-street native scenes were saved and reopened. Sixteen GLB combinations were joined and checked. The road strip has 178 connected cells. A 137 mm kerb is intentional. The static east collection is separate from the animated scene. The Night Ferry skateboard from 010 was placed on the baggage shelf without scaling and both scenes were reopened. None of the other products is distributed here.

Native.json covers surfaces. The crossing uses separated inset boards supported on a straight. Layouts.json is a list of all non-ground contact candidates, including seat, deck supports, drawbar pins and crossing infill. The list is not an error report. Verified in stills and reverse views. Both staff are posed meshes. No motion capture or character rigs are claimed.

The add-on was installed from the extracted single file in isolated preferences. Four moving train presets, a static mail build, both radii and shortest and longest loop settings were exercised. It was disabled afterwards. Installer tests were isolated from the seller's real preferences.

## Rebuild in a new working copy
Use Blender 5.0.1 with factory startup. Set O to a fresh output directory, W to a temporary studio directory. Create Juniper-Line/{Scenes,GLB,Plans,Guide/Parts,Add-on} under O, and test under W. Run build.py in Blender, then unify.py in Python to consolidate the glTF clip. Render photos.py and motion.py from the saved masters. Copy icons to Guide/Parts, make 900 px Guide JPEGs from the press PNGs, and encode the frame sequence at 12 fps to Listing/Preview/Juniper-Line.mp4. Run pack.py and audit.py. Set BW_TEST_KIT to the extraction path recorded in W/current-extraction.txt. Validate with validate.py, proof.py, join.py and manual_join.py in Blender and assimp_check.py in Python. Run addon_check.py with temporary BLENDER_USER_CONFIG and BLENDER_USER_SCRIPTS directories under W. Run contact.py with FULL=1 and inspect layout.py contact candidates. Use previous sealed west packs only for integration tests. Review new pictures before each release. Do not reissue a rebuilt archive under the existing immutable version.

## Records
The first three hero views and selected detail and motion views suppress foreground furniture. Interior views hide roof groups. Comparison images 22–24 are generated at identical settings except for the carriage choice. No stock content is composited into the pictures. The listing archive carries full media and both English store pages. The buyer ZIP and the editable master archive are separately stored under 02. Commerce and seller-only records are stored under 04.''')
archive(O/'011-Production-and-QA.zip',[(p,p.relative_to(O)) for p in files(V)]+[(p,'Studies/'+p.name) for p in files(W/'pics') if p.name in ['houses.png','inside.png','crew.png','crew-back.png','train.png']])
archive(O/'011-Listing-and-renders.zip',[(p,p.relative_to(O)) for p in files(L)]+[(p,'Original-renders/'+p.name) for p in files(W/'press')])
for p in O.glob('*.zip'):
    with zipfile.ZipFile(p) as z:assert z.testzip() is None
    print(p.name,p.stat().st_size)
