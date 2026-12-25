# Rebuilding Market Day 1.0.2

This source folder is for production and verification. Buyers only need the single Market-Day-v1.0.0.zip. The code rebuilds the models from local geometry descriptions. It does not require an earlier edition of Market Day or any external 3D library.

## Requirements

The reference run used Blender 5.0.1 with Cycles, its included glTF importer and exporter, Python 3.14.7 and Node.js 22.22.2. The two Node dependencies are sharp 0.34.5 and playwright 1.62.1 with Chromium 151.0.7922.34. Use Python 3.14 or later for the standard zstd reader that checks the contents of compressed .blend files. Make the Node packages available through Node’s normal module search path or NODE_PATH. Use MD_CHROMIUM if the local Chromium executable is outside the Playwright browser cache. Install the dependencies locally before a rebuild. The build itself makes no requests to a sales channel or cloud storage.

Run the source checkout or a copied Source directory. Choose fresh, dedicated delivery and scratch paths outside the source. Use a Blender executable path appropriate to the host.

```sh
python3 rebuild.py \
  --out "$HOME/Market-Day-rebuild" \
  --work "$HOME/Market-Day-scratch" \
  --blender /Applications/Blender5.app/Contents/MacOS/Blender
```

To rerun the optional 001 compatibility check, add the argument `--quayside /path/to/Quayside-Block`. The supplied path must contain the separately owned `Scenes/Block-A.blend`. The check reads that file, opens it without running embedded scripts, and writes only to the dedicated work or verification folders. Its source hash is verified after the test. The buyer files and all ordinary market renders are built independently of that option.

The default renderer tries Metal where present and otherwise uses CPU. Set MD_CPU=1 to request CPU renders. Six CPU threads are requested by default. Adjust with `--threads`. Use a separate scratch folder so Blender can use disposable configuration and add-on directories. Never point scratch at a working Blender profile. The runner writes each stage log to the logs folder there. For a partial retry, use `--begin` and optionally `--end` on the same build and scratch folders. Start at icons after a change to geometry or materials.

## Stage order

1. **icons, build** render collection thumbnails, create the scenes, write placements and export the scene and standalone GLBs.
2. **verify, install, generator** reopen native assets, import all binary models, install and disable the delivered add-on in the disposable profile, and exercise its interface and parameters.
3. **rooms, hands** measure the shop thresholds, glass sight lines, prop clearances, hand topology and grip contacts. Render the grip studies from reloaded files. The selection diagram temporarily colours a duplicate of the cook’s hand.
4. **join, append** run only when the separate Quayside source is supplied.
5. **photos, media** produce Cycles frames, image plates, listing media and offline guide illustrations. Strip PNG text metadata without recompressing the rendered pixels. The marketing shots use the actual model geometry. No source paintings, stock images or texture downloads are used.
6. **archive, guide** assemble the English reference and ZIP, verify the extracted copy, then exercise it offline in Chromium.
7. **unpack, selection, finish** reopen the scenes and reimport every GLB from a fresh extraction, test vertex groups in Edit Mode, compare the reimported grip vertices and generate verification summaries and hashes.

The original media and compressed Blender files can vary in bytes with renderer, Blender, font, host, archive and colour-management versions. Rebuilding is designed to reproduce geometry, placement, coverage and visual content. Compare the new run’s checks against its own manifests. Source and seller documents never go in the buyer archive.

## File roles

- market_day.py contains the local mesh helpers and the separately licensed stand-builder add-on.
- architecture.py, fittings.py, cast.py and hands.py define the buildings, props, clothing, faces, hand cages and named selections.
- district.py defines the modules, placements, shared meshes and optional east-neighbour shortcut.
- studio.py, icons.py, photos.py and media.cjs set cameras, light the scenes, generate thumbnails and assemble illustrations.
- checks.py, grips.py, test_rooms.py, test_hands.py, test_install.py, test_generator.py, join.py, test_east.py and verify.py perform the model checks.
- build.py, guide.py, START.template.html, pack.py, test_guide.cjs, finish.py and rebuild.py produce and inspect the final files.
- The art and software terms, product page, seller notes and dated channel check are separate source documents. The channel check records the original observation. A rebuild does not check live accounts or change its date.
