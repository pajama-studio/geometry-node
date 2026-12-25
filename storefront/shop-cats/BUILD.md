# Shop Cats 1.0.0 · production master

This private folder regenerates the models, painted atlases, fitted actions, scene files, editor editions, documentation, shop plates, motion previews and local QA reports. It has no publication or sign-in step. Preserve both sibling folders. Run in the extracted shop-cats folder. Keep this archive separate from either download.

## Runtime

The reference machine used Blender 5.0.1 with its bundled Python, NumPy and default FBX and glTF importers, macOS, a POSIX shell, Python 3.11 with NumPy, Pillow, zstandard, fonttools and Brotli, Node 22.22.2, FFmpeg with libx264, ffprobe and Assimp 6.0 CLI. A clean folder needs several GB of free disk. A full serial rebuild includes 491 rendered frames, population-wide animation tests and more than 1,200 selector renders. Allow several hours. All dependencies below are build dependencies only.

Set BL to your Blender executable. Use an isolated Python environment. If using python instead of python3 also set PY. Supply the dependency directory with LIB, or install the following into a new dependencies folder next to this file.

```sh
export BL=/absolute/path/to/Blender
export LIB="$PWD/dependencies"
python3 -m pip install "numpy>=1.26" "Pillow>=10" zstandard fonttools brotli
npm install --prefix "$LIB/webdev" three@0.180.0 @napi-rs/canvas@0.1.100 esbuild@0.27.3 sharp@0.34.5 gltf-validator@2.0.0-dev.3.10
npm install --prefix "$LIB/type" @fontsource-variable/nunito@5.3.1 @fontsource-variable/jetbrains-mono@5.3.1
DEST="$PWD/first-pip" bash rebuild.sh smoke
DEST="$PWD/entire-edition" bash rebuild.sh all
```

Use a new absolute destination each time. The smoke test needs just Blender and the Python standard library. It builds Pip in three formats, reopens the results, verifies 17 poses, regenerates the editor maps and renders the calibrated mug still. The full path runs the production stages in order. Version 1.0.0 was produced by running those stages in batches, with parallel frame and actor ranges. The convenience script has been independently run in smoke mode. The complete serial path is provided for recovery.

## Inputs and ordering

- cats.py defines the cast. shapes.py through atelier.py build individual surfaces and paint 1024-pixel atlases. The five files under inputs/cache keep the approved UV layout and triangle mapping. They avoid variation from running xatlas again. unwrap.py retains the original UV construction method. Changing the underlying topology will require a new mapping.
- rig.py, acting.py, book.py and filing.py bind the original 46-bone skeleton, author the 12 actions and export each character. roundtrip.py also derives the character-specific mug paths. Run it before the masks, scenes and selector renders.
- props are built from shopmodel.py, fittings.py, catroom.py, teatime.py, display.py and records.py. shelf.py packages the separate models, images and native library. stage.py and scenes.py block the five miniature sets. pictures.py renders their actual timelines. reel.cjs and pipfilm.sh encode the previews.
- studio/ holds the editor and shape logic. web.cjs builds online, free and full editions with a shared palette and embedded type. Only build/pip-site/dist is public material. inputs/hosting.json binds that directory to the existing static project. Never deploy the parent folder. No hosting credential is included.
- inputs/observed contains genuine exports captured during interaction testing. inputs/screens contains the released UI images. These are the reproducible visual inputs for samples.py, compare.py, plates.cjs and pair.cjs. Recapture them if changing the editor. The engraved cat mark in studio/mark.svg is original.
- guide.py builds the illustrated HTML and all four CSV tables for each edition. seal.py writes normalized single ZIPs with manifests, re-extracts them, verifies every file and prepares the demo download. Perform private QA before a new release. backup.py only creates local volumes and upload manifests.
- release.py is the archival record builder. The original production run also had a clean smoke workspace, a pre-fix stress snapshot and thumbnail diff records. Retain the supplied Evidence archive for those one-time comparisons. They are outside both products. Use the issued ZIP and its digest when restoring the exact release. Blender's native serialization and floating point weight rounding may vary across rebuilds.

The public sampler includes just Pip and the mug. Keep the URLs in links.json in sync with each new release. The production code, inputs and receipts are private. The artwork and editor terms in each download apply to that edition.
