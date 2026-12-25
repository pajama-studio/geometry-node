# Bellwater production source · 1.0.0

Private production reference for Pajama Miniatures. Only the separately sealed buyer ZIP is a download product.

## Rebuild on a separate path

This folder contains the procedural geometry, pose definitions, materials, packaging templates, camera setup and local tests. There are no external images to fetch and no checkout, upload or account operations. The new kit is built from this folder alone. The optional compatibility checks read five older local release folders.

Use a fresh, disposable output directory and a separate working directory. The script refuses to start a new build in a nonempty folder. Never use the archived release as the rebuild destination.

1. Use Python 3.14 with compression.zstd. The tested environment used 3.14.7. Install NumPy in this environment or point environment variable Y at a Python executable with NumPy. The raw GLB checks used NumPy 2.4.6.
2. Set B to the Blender 5.0.1 executable. Blender supplies its own Python, bmesh, mathutils and NumPy. The release used the macOS Metal backend. Set BW_CPU=1 for CPU rendering. It will take longer.
3. Use Node.js with sharp 0.34.5 and Playwright 1.62.1 resolvable by require. The build used Node 26.7.0. Set NODE for a different executable, NODE_PATH for an existing modules folder and CW_CHROME for your desktop Chrome executable if needed. The browser checks open only this kit’s local files with disposable profiles.
4. Put assimp, ffmpeg, ffprobe and unzip on PATH. The additional macOS extraction test also uses ditto. Verification used Assimp 6.0 and FFmpeg 9.0.2 with libx264.
5. Run the command below from this source folder for a standalone build. Choose a different name on a subsequent run.

```sh
python3 rebuild.py "$HOME/Bellwater-Rebuild" --skip-joins
```

To repeat the cross-release tests too, omit --skip-joins and set the following five environment variables to the relevant extracted buyer root. Each root must contain Scenes and GLB subfolders. The older releases remain read-only. Generated combined scenes live in the disposable work folder, never in the customer archive.

| Variable | Reference |
|---|---|
| F | Wheelhouse 1.0.0 |
| Q | Original Quayside Block |
| QF | Quayside Block 2.0.2 correction |
| A | Original 47-module Market Day |
| AF | Market Day 1.0.2 correction |

## Stages

With no phase argument the runner executes the full chain. To run a shorter step or resume a stopped rebuild, use the same destination, the same --work folder and --phase followed by one stage name. Start with models. The marker inside the work folder prevents accidentally resuming against a different output path.

| Stage | What it writes |
|---|---|
| models | Module portraits, six saved scenes, six scene GLBs, 68 independent GLBs, the 18 source vehicle assemblies, the garage data and the visible-pixel map |
| guide | Offline catalogue and guide, actual browser downloads, the assembly exercise, 76 product frames and buyer illustrations |
| archive | Single ZIP, CRC, SHA-256 and fresh extraction |
| verify | Native and import probes, oriented faces, co-facing plane probes, material and contact comparison, UI and export exercises, clean add-on installation, independent import, relocation and real download tests in an accented folder name |
| joins | East append, manual GLB offsets, common-road probes and reference renders |
| photographs | Full saved-scene renders, matched lens inspections, joints, eaves, kerbs, support details, visual review boards and store images using the editor capture from the extracted ZIP |
| preview | Optional 22-second store video from moving Blender cameras, refits and six actual screen states |
| report | Archive recheck, copies of these build sources, summary and verification manifest |

Optional --skip-preview bypasses only the store movie. The seller notes describe the archived release. Update them if intentionally preparing a smaller edition. The backup and commercial release process is outside this runner. Historic seller observations are not recreated.

## Independent model replica

The original release includes Reconstruction.json in its private Verification folder. To repeat this extra check on a fresh build, set O to the new output and W to its working directory. Both must be absolute paths. Run the following from the source folder only after building the kit.

```sh
python3 replica.py
python3 rebuild.py "$O" --work "$W" --phase report --skip-joins
```

The check creates a temporary copy of the production source, copies the 68 collection portraits, rebuilds six editable scenes, 74 GLBs and the Fleet Studio payload, then compares the results. It uses no old meshes. The GLBs, fitting page, add-on files and placement tables must match byte for byte on the tested machine. Blender scene files are compared by placements, bounds, part and mesh counts, and triangle counts. Do not run these commands against the preserved release.

## Regression cases

The PNG cover may contain a Blender file path in its text records even when the visible image is clean. The media builder removes text, capture and date records, checks the decoded pixels, and retains the original colour and image chunks. The sealing check compares the original PNG after the same exclusions, then scans all public media for local paths. Never upload the raw working render.

- A flush stern panel and hull rim left a visible dark band even though both shells were closed. Keep the wooden stern recessed. Run transom.py on the extracted catalogue, inspect the two shipped views and the intentionally broken control. The disposable test mesh must trigger the overlap check.
- Run coincident.py on each new release. Check projected intersections between co-facing surfaces independently from volumetric overlap. A bearing plane facing the opposite way is a different case. Hidden construction joints are recorded. The 18 m normal ray from one point per clipped overlap is a screen, not a guarantee at every angle.
- For corner posts, build one square return at each corner and terminate trim against it. Repeated wall builders can leave a second exposed chamfer. Check the roof cap, fascia, grain and gutter junction as separate parts at both street and roof angles.
- Recompute the vehicle envelope when a strip or footplate changes. Six millimetres at the bumper can invalidate the displayed length. Do not relax the projection tolerance. Keep the Fleet and Modules centres, fit guide, exported GLBs and standalone builder synchronized.
- For an orthographic close-up, move the camera far enough from the subject that the near plane cannot enter the model. Locate the ends of a ramp from the full run of adjacent slope tiles, and compare both ends with the same view in the imported scene.
- Inspect every support with the adjacent environment visible. Check the centre and both sides of the hull, individual digits in each grip, and the shoe or trolley footprint. Use a continuous garment around a bent joint even when a sleeve or cuff hides it.

## Editing and rebuilding

- bellwater.py is the single-file GPL add-on and the vehicle geometry source. It builds the same mesh layers used in the Blender scenes and the offline exporter. web_data.py packs mesh buffers into Fleet-Studio.html. Viewer, guide and shader code are separate from the artwork.
- houses.py, windows.py, goods.py, ground.py, actors.py, hands.py and tailoring.py construct the original station. district.py defines the 68-part inventory, anchors and scene layouts. studio.py controls lighting and setup. All generator geometry uses metres.
- Update recipes, fixtures, camera targets, tutorial text, expected counts and regression checks together. Never edit archive bytes manually. Rebuild a complete new set after geometry or pose changes. Keep filenames, links, gate dimensions, front axle direction and east-join hints synchronized.
- The native tests use explicit factory startup, disabled script execution and isolated user settings. The add-on installation test writes only inside the work folder. Do not run its install hook against the default user profile.
- Camera proofs identify the exact scene hashes. Geometry and materials are tested from an extracted archive. File contents may differ on a rebuild because Blender stores session identifiers and GPU renderers vary. Compare the new build to its own manifests and tests. Preserve the historic sealed release separately.
- The final production review includes visual inspection of all boards. A numerical pass does not certify appearance, target-engine behavior or a dynamic collision model.
