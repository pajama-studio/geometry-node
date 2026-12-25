# Lakeside Life production files · 1.0.0

This folder is a private production snapshot. The buyer archive is built exclusively from the Lakeside-Life directory. Its editable models, illustrated guide, individual GLBs and optional local software do not require this source tree.

## Local build

Use a new working folder and an empty output folder. Use the exact desktop Blender 5.0.1 executable for the closest match. The build was exercised with Python 3.14.7, Node.js 26.7.0, sharp 0.34.5, Playwright 1.62.1, desktop Chromium 153 and FFmpeg with libx264, palettegen and paletteuse. Provide the Node dependencies through a local installation or NODE_PATH. No marketplace, backup, payment or account action is implemented in these scripts.

```sh
python3 rebuild.py --work /path/to/empty-scratch --out /path/to/empty-release \
  --blender /path/to/blender --browser /path/to/chromium
```

Use `--show-stages` with the same arguments to inspect the order. Use `--begin` and `--end` to resume in a matching unsealed work folder. Each stage writes a log in the scratch folder. The output is sealed with Manifest.sha256. A separate build needs separate folders. Allow at least 8 GB of free scratch space and time for Cycles. Metal is requested where available. Use `--cpu` to force CPU rendering. The browser tests need a functioning WebGL 2 context. Use a Blender build with the bundled glTF importer and exporter enabled.

If the Assimp command-line tool is on PATH, test_assimp.py also imports all supplied GLBs and the trial exports with a different reader. The recorded build used Assimp 6.0 in raw mode. Without Assimp the automatic secondary import check is omitted.

The two optional arguments `--quayside` and `--market` point to folders containing Quayside-Block/Scenes/Block-A.blend and Market-Day/Scenes/Hall-Square.blend. Supply the original files if repeating the shared-road tests. Their contents are never included in this product. Without them those cross-product checks are marked as skipped on a new build.

## Editing and checks

- Registrations and pivots are in registry.py. core.py builds the meshes and materials. The location, resident, wardrobe, furnishing, landscaping and transport files contain the model definitions. The hand surfaces in hands.py are diagnostic-tested by grips.py and castinspect.py.
- district.py, layout.py, harbour.py and promenade.py describe the streets, site recipes and linked lighting. Small scenes and the two towns are generated independently. The main control numbers and the 3 m grid are documented in START.html.
- build.py saves the models, asset previews, CSVs and per-file build data. kit.py inserts the layout code and current recipes into the optional panel. atlas.py reads the finished GLB and derives the local browser catalogue and checksum. Rerun those steps after changing a model.
- guide.py combines guide.template.html, guide.css, guide.js and the measured library. guide.template.html and Listing-EN.md also contain editorial text. Review both when changing quantities, placement codes or scope.
- press.py, stories.py and coastshots.py photograph the real models. separate.py imports actual static exports from the browser tool. images.cjs prepares the guide illustrations. media.cjs sets the public image typography. showcase.cjs records real browser views for the silent movie and looping demonstration. tour.cjs combines the saved captures and stills into a silent portrait tour. The early Studies folder in the original private release is a development record and is not an input to the build.
- pack.py checks the buyer file map, local links, inventory, metadata, checksums and archive. The unpack stages run against a clean extraction. portable.cjs additionally uses ditto on macOS or the unzip utility when available and tests map mode without WebGL in a path with special characters. verify.py opens the Blender files, imports every GLB and tries appending all asset collections. inventory.py separately compares coordinates from the supplied GLBs, including street design overlap with the two optional reference collections. test_install.py installs and removes the optional panel in an isolated profile. test_builder.py, test_ui.cjs, test_scene.cjs, test_exports.py and test_guide.cjs exercise the tools and documentation. test_neighbours.py verifies optional joins. finish.py reads the reports and seals the delivery.

Use a dedicated Blender profile for tests. The runner sets BLENDER_USER_CONFIG and BLENDER_USER_SCRIPTS to new subfolders of the work directory. Never run the install test against a personal Blender profile.

## Reproducibility

No downloaded textures, fonts or model files are needed for the geometry. The store typography uses system fonts with fallbacks. Cycles, platform fonts, compression, browser version, render noise, temporary Blender IDs and file timestamps can change the resulting bytes. Verify a rebuilt release against its own hashes and geometric tests. Preserve the original ZIP and its checksum for restoration.

The separate software licence covers the shipped optional add-on, browser builder and guide controls. These internal production files and operational records are outside the customer ZIP.
