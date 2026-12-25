# Rebuilding Market Day 1.1.2

This source folder is for production and verification. Buyers only need the single Market-Day-v1.1.0.zip. The code rebuilds the models from local geometry descriptions. It does not require an earlier edition of Market Day or any external 3D library.

## Requirements

The reference run used Blender 5.0.1 with Cycles, its included glTF importer and exporter, Python 3.14.7 and Node.js 26.7.0. The two Node dependencies are sharp 0.34.5 and playwright 1.62.1 with Chromium 153.0.8010.12. Use Python 3.14 or later for the standard zstd reader that checks the contents of compressed .blend files. Make the Node packages available through Node’s normal module search path or NODE_PATH. Use MD_CHROMIUM if the local Chromium executable is outside the Playwright browser cache. Install the dependencies locally before a rebuild. The build itself makes no requests to a sales channel or cloud storage.

Run the source checkout or a copied Source directory. Choose fresh, dedicated delivery and scratch paths outside the source. Use a Blender executable path appropriate to the host.

```sh
python3 rebuild.py \
  --out "$HOME/Market-Day-rebuild" \
  --work "$HOME/Market-Day-scratch" \
  --blender /Applications/Blender5.app/Contents/MacOS/Blender
```

To rerun the optional 001 compatibility check, add the argument `--quayside /path/to/Quayside-Block`. The supplied path must contain the separately owned `Scenes/Block-A.blend`. The check reads that file, opens it without running embedded scripts, and writes only to the dedicated work or verification folders. Its source hash is verified after the test. The buyer files and all ordinary market renders are built independently of that option.

The default renderer tries Metal where present and otherwise uses CPU. Set MD_CPU=1 to request CPU renders. Six CPU threads are requested by default. Adjust with `--threads`. Use a separate scratch folder so Blender can use disposable configuration and add-on directories. Never point scratch at a working Blender profile. The runner writes each stage log to the logs folder there. For a partial retry, use `--begin` and optionally `--end` on the same build and scratch folders. Start at icons after a change to geometry or materials.

## Build sequence

1. `icons` renders a thumbnail for each registered part. `build` compiles the 12 Blender scenes, local collection assets, matching scene GLBs, 256 loose parts and placement CSVs.
2. `audit` hashes normalized vertex positions and computes contact networks. `verify` loads every native and interchange file and inspects its hierarchy and geometry.
3. `install`, `generator`, `builder` and `planner` exercise the delivered add-on in isolated Blender sessions. These cover 120 stand settings, 72 kiosk configurations, 512 pairs of oriented edges, four town codes and all 256 single-part search results.
4. `rooms` and `hands` inspect openings and grip geometry. The latter produces 17 real close-ups including one colour study. If Quayside is supplied, `join` and `append` check each district against an unmodified Block A.
5. `photos` renders 104 views. `media` creates 40 separate sales images, guide plates and thumbnails using the actual geometry and records their sizes.
6. `archive` generates the HTML, measured parts CSV, inventory and checksums, scans portable files and creates a clean extraction. `guide` checks the extracted offline guide at five browser configurations. `unpack` reopens every extracted scene and GLB. `selection` checks hand selections and the GLB vertex sets.
7. `finish` compares both sets of results and records a SHA-256 manifest, the local source tree and an English verification report.

A clean rebuild targets the same model, appearance and placement specifications. Renderer scheduling, GPU type, data-block identifiers and native compression may differ, so each release has its own hashes. The archived source is sufficient for a fresh build with the dependencies above. Keep these production files out of the customer download.

An occupied work folder requires the marker created by the runner on its first invocation. The existing customer edition in its own separate folder is never a build target. The rebuild process does not install anything in the user's regular Blender profile.
