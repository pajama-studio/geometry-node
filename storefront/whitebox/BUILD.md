# First Play · production source

This directory is for rebuilding the product. Keep it outside the paid ZIP. No other product or pre-existing human mesh is needed. Every shipped mesh, animation, plate and in-game picture is made here.

## Build a separate copy

Use a local desktop with Blender 5.0.1, Godot 4.7.1, Python 3.11 with NumPy, Pillow and zstandard, Node 22, Assimp, jpegtran, ffmpeg with libx264 and ffprobe. The Blender process runs in the background. In-game captures require a graphics session. Keep the Blender executable path as one argument.

    python3 rebuild.py /path/to/new-empty-directory --blender /path/to/blender

The default rebuild runs without external motion. Add --preview on macOS with the matching official Godot export templates installed to make a separate ad hoc preview application. The application is local, unnotarized and excluded from the ZIP. To repeat optional external interoperability checks, pass --external with a local directory of authorized matching walk.fbx, run.fbx, jump.fbx and idle.fbx source clips. Those source files are never a build dependency or part of the release. The optional test expects the same joint structure and sampling lengths as the recorded inputs. Omit the argument for the self-contained rebuild.

Use --resume only on an interrupted scratch build with an unmodified source tree. A successful run leaves Output and Work inside the chosen destination. Work contains disposable renders, Blender state, independent imports and log files. Never distribute Work. Blender native IDs, FBX creation metadata, rendering and Godot resource IDs may vary between builds. Compare parsed geometry, rigs, full trials and the manifest for that build.

## Sources

- common.py, blocks.py, icons.py, layouts.py and export_levels.py create the modular pieces, previews and physical layouts.
- pilots.py, body_loops.py, motion.py and export_runners.py build the continuous figures, bind skeletons, motion and flat support records.
- game and assemble.py create the Godot scenes, colliders, test controller and interface.
- first_play_transfer.py is the optional Blender add-on. TakeCheck.gd and TakeCheck.tscn are the optional Godot motion viewer for an independent project.
- profile.gd creates the shared humanoid table. map_check.py and interoperability.py apply the map to copies and test imported animation.
- views.py, gallery.py, plates.py, movie.gd and encode.py render the product and encode the continuous route and trailer. clean_media.py removes image metadata while checking decoded pixel identity.
- guide.py and web create the offline handbook. store contains the seller draft. package.py validates internal references, compressed native files, a SHA-256 manifest and the extracted archive.
- verify.py, verify_modules.py, inspect_rig.py, validate_rig.py, sole_audit.py, glb_audit.py, cast.py and test_transfer.py assess the extracted models. practice.gd and replay.gd exercise gameplay. edit_test.py rebuilds the published recipe. test_guide.js tests the shipped offline filters and CSV interpretation. report.py combines the results.
- The release includes separate evidence of a real macOS keyboard test and browser downloads. Those manual observations are only present for the copy that was tested.

The production scripts are internal. Full licence files for the buyer's art, controller, guide, motion viewer and Blender add-on are copied into the generated product. No email, external publishing or upload operation is implemented by this build.
