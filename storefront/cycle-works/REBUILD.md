# Wheelhouse · production source

This directory is private production material. Keep it out of the buyer download. Nothing in this process connects to a store, creates accounts or authorizes a release.

## Fresh build

Use a fresh destination outside this source directory. The production snapshot used Blender 5.0.1 with its normal glTF extension, desktop Chrome 159, Python 3.14.7 for archive validation, Python 3.11.5 with NumPy 2.4.6 for a separate GLB audit, Node 26.7, Sharp 0.34.5, Playwright 1.62.1 and FFmpeg 9.0.2 with libx264. FFprobe is also required for the movie. If the assimp command is present, release.py performs an additional independent raw GLB import. The release check used Assimp 6.0. Blender supplies its own NumPy. No model, texture, font file or remote image download is required. The layouts use available system fonts. The store plates use Georgia, Helvetica and Menlo with library fallbacks.

With those programs available locally, run these commands from this source directory. Replace the example executable and output paths. B and CW_CHROME must point to executables. Set NODE_PATH if the JavaScript packages are installed outside the current module search path. The separate Python executable Y can be the same 3.14 environment if it provides NumPy.

```sh
export B="/path/to/Blender"
export CW_CHROME="/path/to/Chrome"
export Y="/path/to/python-with-numpy"
export NODE_PATH="/path/to/node_modules"
python3.14 rebuild.py "/path/to/new-build"
```

The command refuses an existing output directory. It writes logs, temporary models, test profiles, raw PNGs and extracted files under Work. The complete product appears under Product. The film uses Metal when it is available. Pass --cpu to use CPU rendering, or --threads 4 to choose a render thread limit. The tests use an isolated Blender user configuration and a disposable local browser profile.

- **--through geometry** renders fresh collection icons, builds the six scenes, individual exports and studio presets, makes the interactive plan data and page markup, then checks the geometry. This is a preflight. The guide pictures and ZIP are deliberately absent at this step.
- **--through buyer** also captures the studio, renders the 117 primary views, makes the guide images, packs the ZIP, extracts it and rechecks the installed tools and files.
- **--through stills** adds matched native and GLB pairs, supplementary detail frames, gallery images, review page, listing, verification reports and the source snapshot.
- **--through all** also renders and encodes the optional 20-second seller movie. This is the default.

To repeat the cross-product tests, set Q to the previous Quayside Block buyer directory containing Scenes/Block-A.blend and GLB/Block-A.glb, and A to the Market Day buyer directory containing Scenes/Hall-Square.blend and GLB/Hall-Square.glb. The GLB checks also read Block-B and Open-Street. These files are optional, read-only test fixtures. Without both directories the shared street test is skipped and the report states that limitation. They are never included in this package.

## Production map

- wheelhouse.py is the complete optional add-on. It builds the bike rather than loading a mesh library. The GPL text ships with it. The independent interface code and art have their own terms.
- hands.py, tailoring.py and actors.py define the two posed characters, hand topology and contacts. goods.py, typecase.py, houses.py, ground.py, outside.py and district.py define the remaining pieces and placements. studio.py makes the render setup. build.py produces the native and portable assets. icons.py renders the collection previews.
- web_data.py reads the original 19 carrier templates created under Work/web, deduplicates GLB chunks and assembles the entirely local Cycle Studio HTML, shaders and UI. map_pick.py uses scene rays to make the plan hit maps. guide.py generates the offline documentation and catalogue.
- photos.py and inspection.py use the saved scenes and the optional generator. media.cjs assembles the size variants and contact sheets. tour.py moves an inspection camera. tour_browser.cjs captures the page controls and an actual download. tour_movie.cjs assembles and decodes the silent film.
- pack.py creates one ZIP, checks CRC and SHA-256, and compares loose and extracted trees. Running it with the verify argument makes no new archive. Test programs use WH_TEST_KIT to select the extracted folder. All of this is sequenced in rebuild.py.
- verify.py, measure.py, contacts.py, town_lab.py, shells.py, test_cast.py, form_review.py, fittings.py, mechanics.py, compare.py, glb_audit.py, join.py, manual_join.py and the test programs examine the actual outputs. Some checks intentionally use broken samples. Keep assertions enabled.
- listing.py builds English sales copy and a local review site with no transaction code. report.py derives data from the test results. release.py separates customer files, store material and the private source copy. A live seller check is a dated record, outside the reproducible asset build.

## Reproducibility

Re-running Blender may change container bytes, preview pixels, camera noise and formatting across software versions. New media and checksums belong with the new build. Never overwrite an archived product to force a hash match. For the original verification, a second build used --through geometry --cpu --threads 3 in a separate directory. replay_check.py independently compared its output with the first extraction. To repeat that optional comparison, provide the primary build environment to Blender and pass the second build root as the final argument.

```sh
export O="/path/to/first-build/Product"
export W="/path/to/first-build/Work"
export WH_TEST_KIT="$W/unpacked/Wheelhouse"
export BLENDER_USER_SCRIPTS="$W/scripts"
export BLENDER_USER_CONFIG="$W/config"
"$B" -b --factory-startup --python-exit-code 1 -P replay_check.py -- "/path/to/second-build"
```

Do not use the sealed delivery as the target of a rebuild. The source hash list identifies the selected files in this snapshot. The buyer licence and mandatory marketplace disclosure are separate matters.
