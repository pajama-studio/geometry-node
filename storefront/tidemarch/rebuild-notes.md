# Tidemarch 1.0.0 private production sources

Regenerate in a fresh directory. The customer download contains finished meshes and animations, the offline worktable, its data, guides and licences. Keep the files here separate from that delivery.

## Environment

Use Bash, Python 3.11 with NumPy (production used 2.4.6), Blender 5.0.1, Node 22 with the versions recorded in package.json, ffmpeg with libx264 and GIF support, ffprobe and the zstd CLI. Run npm install locally and install Playwright Chromium if needed. No npm dependencies are included. The two web fonts and three display weights are present for offline reuse, with their licence notices. The CSS source in assets/ui contains the palette snapshot.

Set BL to the absolute path of the Blender executable. Run the following from the root of this source snapshot after installing the dependencies.

```sh
bash regenerate.sh geometry
bash regenerate.sh native
bash regenerate.sh photos
bash regenerate.sh delivery
```

Alternatively run bash regenerate.sh all. One CPU photo job runs at a time. The native step makes the 100 isolated thumbnails. The photos step renders from the saved files, including three study scenes and four retakes. The delivery step extracts its own ZIP, opens the Blend files in factory startup, imports the GLBs, exercises the worktable and saves comparison images. Allow local browser execution and WebGL for the UI checks. No marketplace, gaming project, account or cloud access is required during the build.

Results appear under build/Production. The stages use intermediate data from the preceding stages. Keep the same build folder between steps. Rebuild in a new copy to preserve an earlier release. Cameras, fonts, browser rasterization and Blender metadata can differ by computer. Generated GLBs and placement data can be compared directly by SHA-256 with the production copies. Blender saves and pixel output are compared by reopened object state, posed geometry and inspection, not guaranteed byte equality.

## Source map

- form.py through townlife.py create original solids and material assignments. The helper functions include the studio's existing miniature geometry conventions.
- city.py stores the village dressing, the wharf layout and asset inventory. walker.py defines the rigid kinematics and gear phases. travel.py defines the lighter meshes.
- delivery.py, studies.py and export_glb.py generate self-contained glTF 2.0 files. integrate.py makes the separate quick-start handoff. Original development previews are excluded.
- native.py and native_studies.py build editable scenes and local collection assets in Blender. assemble.py and studio.py hold scene assembly, paint, lighting and cameras.
- web/ and web.cjs build the offline worktable. mesh.mjs filters the supplied scene graph and copies only the surviving binary views. It is specific to this GLB writer.
- test_forms.py, motioncheck.py, bearing.py, gears_test.py and fixtures.py test solids, moving contacts and clearances. A few scripts print details for manual review. Inspect mechanisms and photo sheets in addition to checking command exits.
- package.py, reopen.py, review.py, permutations.cjs, motion-edge.cjs, glb-test.cjs and test-ui.cjs check the release. document.py assembles reports and seller materials. No listing submission, upload or deployment logic is included.
