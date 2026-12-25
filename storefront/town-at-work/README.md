# Town at Work · private production source

Buyers receive only the self-contained Town-at-Work folder. No other pack or texture library is required.

## Environment

Blender 5.0.1, Python 3.14, Node 26 with sharp and Playwright, an installed Chromium executable, Assimp 6.0, FFmpeg with libx264 and macOS fonts including Iowan Old Style and Avenir Next were used for the release. Use fresh sibling folders for work and output outside the source. The build uses its own Blender preferences.

    python3 rebuild.py --out /scratch/town/output --work /scratch/town/work --blender /path/to/Blender --browser /path/to/Chromium --threads 5

Check --plan, --begin and --through for individual stages. Keep the same scratch folder across steps. Static GLB export precedes the animation bake. Never run the static stage on a released folder. The original bind files are cached under work/static/Characters in a new build.

## How to inspect

The cast and motion cues are defined in directory.py, beats.py and rhythm.py. Native actions use editable controls. Interchange actions are sampled on the joint hierarchy. Production sheets use reopened model files. stills.py freezes the selected frames, rig_photos.py projects joint and control coordinates and media.cjs adds captions. UI pictures come from the actual offline app.

See the Verification folder for evaluated-mesh tests, file hashes and extracted-file readback. Export surface discrepancies measure distance to the nearest source vertex of the same layer in millimetres. Review hands, fabric, tools and movement separately. Intentional contacts between solid surfaces are common.

Blender IDs, compression, browser versions, fonts and rendered pixels may vary across machines. Recompute checksums for any new release. No script signs in, publishes or changes a live product.

