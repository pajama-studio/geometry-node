# Longwind production master

An independent local art build for **Longwind · The Fourth Harbour Post Road**. The five groups contain 20 models apiece. This source folder belongs in private production storage. Distribute only the ZIP created by the pack step.

## Layout

- `catalogue.py` supplies stable English display names, internal Chinese aliases and the route registry.
- `form.py`, `fittings.py` and `field.py` construct geometry, rigid pivots and folded foliage.
- `houses.py`, `forest.py`, `brine.py`, `glen.py`, `harvest.py`, `rail.py` and `parts.py` define the 100 independent designs.
- `layout.py` and `verge.py` make five board assemblies and the placement index.
- `glb.py` and `publish_local.py` write ordinary glTF 2.0 binary files to disk. Neither calls a remote service.
- `studio.py`, `workshop.py`, `library.py`, `photos.py` and `motion_reel.py` build, reopen and photograph native scenes.
- `web/` has the browser source, English manual, palette, local fonts and notices. The machine-readable version register is separate from the public guide.
- `materials/` contains seller copy and the internal scene handoff. The type used on covers comes from the bundled local font files. Licence notices are under web/FONT-LICENCES.txt.
- `surface-audit/` provides the C++17 surface inspector and the glTF driver. The other checks compare actual placement transforms, materials, mesh signatures, geometry, attachment, clip poses, geometry levels, the local viewer and final archive contents.

## Environment

The build used Blender 5.0.1, Python 3.11, NumPy, zstandard, Node 22, Chromium with WebGL 2, FFmpeg and FFprobe with libx264, and a C++17 compiler. Dependencies are listed in requirements.txt and package.json. Use an isolated working directory with these installed. The local viewer requires no retained runtime dependencies apart from the reader's browser.

Run with Bash. Set BLENDER_BIN to the executable. Use LONGWIND_BUILD_DIR for a spare output location. Optional JUNIPER points to the prior Juniper-Line/GLB/Parts folder. The recorded release check used the original files. If the other collection is absent the isolated replay compares against the captured dimensions and SHA-256 records in reference-geometry.json. These records contain no Juniper geometry.

```sh
export BLENDER_BIN=/Applications/Blender5.app/Contents/MacOS/Blender
export LONGWIND_BUILD_DIR="$PWD/build/rebuild"
bash source-run.sh models
```

The first stage is enough to produce all 315 GLBs, the parts index, placements and integration manifest in the new output folder. For a complete build run `bash source-run.sh all` in a fresh location. The command does not publish, modify an engine, configure an account or change an existing storefront.

## Stage order

1. **models** writes geometry and metadata.
2. **native** renders 100 asset previews, makes a marked library and saves the five editable displays.
3. **photos** renders native boards and detail views. Three foreground props are hidden for the close waterwheel study.
4. **viewer** builds the offline catalogue, embeds a separate lossless copy of each GLB, captures the real controls and completes the illustrated guide.
5. **pack** validates all paths, sizes, licences and placement records, writes checksums and expands the finished ZIP for a second complete comparison. It records the source of subsequent validation in work/unpack.txt.
6. **structure** checks component contact graphs, supported placements, face orientation, surface overlaps and 193 poses per moving assembly.
7. **verify** starts from the extracted ZIP. It reopens, appends and imports in Blender, scans all 192 non-repeated animation times in every GLB clip, checks Juniper joints, reassembles scene signatures independently and exercises the viewer in Chromium. The depth check draws opaque mesh and triangle indices forwards and backwards, retaining the order of translucent glass. It runs at two clip intervals. The mixed-level check reads all assembly pairs in the extracted GLBs, compares all nine detail assignments for support and contact and sweeps the keyed moving parts against their neighbours. A locked-camera inspection pairs the three versions of the postal inspection car with the three versions of the straight and bridge. The review page combines the actual image pairs with their measured pixel coordinates. Its private files sit in Verification, outside the ZIP.
8. **gallery** makes covers, sheets, full views and a same-camera geometry comparison. A second pass decodes all media, checks the slots and image metadata and records the SHA-256 of each JPEG and decoded RGB buffer.
9. **motion** reopens four native examples and renders 193 frames from each with one CPU renderer. The closing pose is measured before encoding 192 pictures. The encoded output is sampled again in seven moving windows and four still windows, with five source frame comparisons in every pane. Use a new work directory after changing a scene. Complete PNGs are reused to resume interrupted renders.
10. **finish** collects private evidence, a self-contained source snapshot, exact file checksums and the engineering report.

Run individual stages by passing one name to source-run.sh. When a geometry or buyer-facing file changes, rebuild dependent assets and repeat the pack and verification steps. The output folder stays separate from the private source. Stock Blender contains the Python API used by the native steps. No add-on or hidden startup file is needed.

## Reproduction

The hard test for geometry is the SHA-256 of each GLB backed by the independent source and placement checks. Saves of a native file and photographic encodes can carry machine-specific differences. Validate contents, displayed geometry and links in addition to any binary comparison. Keep the earlier per-design silhouette study as a historical comparison when present. It is outside the current build inputs.

## Scope of evidence

The masks, depth-order exercise and fit tests are defined in Verification/Report.md. Opposing tread contacts should stay on separable rail parts. Report visible regional changes separately from nearly parallel planes, full duplicates and intended mechanical joins. The engineering script does not attempt collision-free physics or automatic LOD switching. This production master includes no project source code from the game.
