# Duets · private build

The standalone edition and the model-free screening edition share the same stage, GLB writer, character metadata and UI controller. The former reads compressed local art from its People directory. The latter compares the rendered strips and can read original local models supplied through a file picker. The animation assembler never calls a server.

## Reproduce the work

Use the directory layout, dependencies and environment from the parent README. Set the working directory to the duets directory in this source snapshot. Keep the original archive immutable. Its extracted contents under TW/Readback are the source of the sparse native actions, measurements and exchange files. D is the parent of this directory. QA, DW, PAIR and MD_OUT point to fresh locations.

    export QA="$TV/Review/Duet-checks" PAIR="$TV/Review/In-Motion" DW="$TW/duets"
    export MD_OUT="$DW/sandbox" MD_WORK="$DW/scratch"
    mkdir -p "$QA" "$PAIR" "$DW/tests" "$DW/logs" "$DW/config" "$DW/scripts" "$MD_OUT" "$MD_WORK" "$TV/Review/Duet-Examples"
    export BLENDER_USER_CONFIG="$DW/config" BLENDER_USER_SCRIPTS="$DW/scripts"
    function run_duet_blender() {
        local step="$1"
        shift
        "$B" -b --factory-startup -t 2 --python-exit-code 1 -P "$step" -- "$@"
    }
    run_duet_blender bounds.py
    python3 build.py
    node verify.cjs
    run_duet_blender check.py
    python3 examples.py
    run_duet_blender native.py
    run_duet_blender native_check.py verify
    run_duet_blender native_check.py pictures
    run_duet_blender sight.py
    python3 build.py
    python3 album.py pictures index people pack
    node album_test.cjs
    DUET_NATIVE="$DW/Unpacked/Town-at-Work-Duets/Duets.blend" run_duet_blender native_check.py verify
    node compare.cjs
    FIRST=1 node compare.cjs

Once the 20 chapter loops and index in the parent README have been built, verify the second interface with these commands.

    node browser_test.cjs
    node fallback.cjs
    export TEST_PAIR="$TW/reel/unpacked/Town-at-Work-Motion-Preview/In-Motion"
    node browser_test.cjs
    node fallback.cjs

## Evidence and limits

- The 100 actors were measured over 96 frames from their actual native meshes. Six yaw samples share three inward angle magnitudes. All 29,700 ordered, distinct-actor layouts at these turns were checked arithmetically at minimum spacing. This is a conservative separation test of the measured ranges. It is not an exhaustive import of every pairing, interpolation and offset.
- Sixty-six files cover all 100 actors. They include the sixteen saved pairings and fifty complementary combinations with both delay signs, minimum and maximum delays, and spacing changes. The writer tests all selected vertex attributes, materials, original key values, skin indices, hierarchy and clip closure. Blender then imports and tests every sampled surface against the native sources, independent of the writer. The offline browser separately downloads the same examples.
- The native file contains sixteen scenes with thirty-two editable rigs. Actor B uses an offset of its source keys with Bezier handles carried intact and a Cycles modifier. Each scene reopens with all meshes, controls, lights and a fixed camera. The camera fit covers all 96 poses. Native_check compares the separate GLBs to the matching Blender scenes over the closing key as well.
- Camera suggestions from sight.py only inform inspection. A projected overlap is different from an actual intersection. The chosen preview angles in native.py preserve the action while clarifying the spoon, key rack, hose, flag, weather gauge and microphones. The stage can return to the front view. A manual review covers both partners in every still and tests each arm's grip in close-up.
- All assembled files use the original non-walk actions. The assembled GLBs have one shared take, two skins and no native control rig. Changing apparel, equipment, contacts or timing beyond the supplied settings needs a fresh check. No game engine or automatic interaction system is assumed.

The private validation source and reports stay separate from the licensed artwork and from the model-free screening ZIP.
