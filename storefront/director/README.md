# Town at Work · Studio

Use this private directory after the parent README. The released archive, standalone Duets and One More Turn stay immutable. Studio adds one new native gallery of 34 pairings, a timing-code importer, a Studio directory, original films and mixes, and new interpolation handles for the numbered walk actions. The cast still comprises 100 people.

## Prepare a clean environment

    cd "$D/director"
    unset UNPACKED SOURCE DUET_NATIVE TEST_PAIR TRIAL PLAYER DIRECTOR_LIBRARY PICK PIN STORY_SHEET FIT_FEET
    export QA="$TV/Review/Duet-checks" DW="$TW/duets" PAIR="$TV/Review/In-Motion"
    export SW="$TW/director" SR="$TV/Studio"
    export ARENA="$SR/Town-at-Work-Studio" SQA="$SR/Verification"
    export BLENDER_USER_CONFIG="$SW/config" BLENDER_USER_SCRIPTS="$SW/scripts"
    export MD_WORK="$SW" MD_OUT="$SW/output"
    mkdir -p "$SW/config" "$SW/scripts" "$SW/test" "$SW/output" "$SW/logs" "$SW/previews" "$SW/two" "$SQA" "$ARENA/Director"
    function studio_blender() {
        local script="$1"
        shift
        "$B" -b --factory-startup -t 2 --python-exit-code 1 -P "$script" -- "$@"
    }
    function reference_blender() {
        MD_OUT="$TW/Readback" MD_WORK="$TW" studio_blender "$@"
    }
    function gallery_blender() {
        PAIR="$SW/stories/interface" DW="$SW/stories" QA="$SQA/Stories" STORY_SHEET=1 DUET_NATIVE="$SW/stories/tests/Rehearsals.blend" studio_blender "$@"
    }
    function test_installation() {
        local profile
        profile=$(mktemp -d "$SW/test/profile-XXXXXX")
        mkdir "$profile/scripts" "$profile/config"
        BLENDER_USER_CONFIG="$profile/config" BLENDER_USER_SCRIPTS="$profile/scripts" studio_blender install_test.py install
    }

## Plan the full company

    python3 story_list.py
    PAIR="$SW/stories/interface" DW="$SW/stories" QA="$SQA/Stories" ONLY_PRESETS=1 node ../duets/verify.cjs
    python3 compile_director.py
    test_installation
    python3 prepare.py base posters index film
    studio_blender match.py verify
    studio_blender camera_check.py verify
    studio_blender reel_camera.py verify
    studio_blender contacts.py verify
    studio_blender story_camera.py choose

The first sixteen duets match the existing album. The remaining 68 cast members each have a partner in scenes 17–50. Run the camera test on every scene after a change to staging. The cast film already contains the revised blocking. The earlier view comparison in Verification records the production review and requires the old frame cache if it is ever regenerated.

## Rebuild the second set of native scenes

    gallery_blender ../duets/native.py build
    gallery_blender camera_check.py verify
    gallery_blender ../duets/native_check.py verify
    gallery_blender contacts.py verify
    gallery_blender ../duets/native_check.py pictures

Inspect all 34 new images and logs. The contact test covers the whole four-second cycle at 48 Hz. A clear centre ray alone is insufficient. Review expression, body overlaps, object visibility, gesture and the two cue poses. Revisit the choreography if the cues are hard to read. Angle choices live in Stories/Yaw.json. Delete or archive only the stale scratch results for the changed scenes before a revision.

## Check feet and retime handles

    reference_blender half_steps.py all report
    reference_blender precision.py plan fit
    reference_blender foot_check.py all report
    reference_blender full_steps.py verify
    FIT_FEET=1 reference_blender half_steps.py all report
    node steps_chart.cjs
    python3 prepare.py precision
    DIRECTOR_LIBRARY="$ARENA/Town-at-Work" test_installation

The original half-step check is a negative control. Its only expected flags are the original walk interpolation effects. The corrected batch must have no issues. The original 32-frame walk, heights, stride metadata, hand shapes and all integer keys stay intact. Only the two feet have new curve handles. Compare each original and updated action over the full interval with endpoints at 192 Hz. Validate the evaluated meshes separately at the unchanged 24 Hz keys. The GLBs carry the original 24 Hz samples and can follow different paths on sub-frames.

## Integrate the gallery and native files

    python3 story_stage.py all
    python3 direct_check.py
    studio_blender readback.py verify
    studio_blender exchange_soles.py verify
    node story_test.cjs
    node blocking.cjs
    python3 proof_index.py
    node proof_test.cjs

The stage reads local compressed copies of the hashed original models. Every one of the 50 exports must match its corresponding separate GLB byte for byte. Test search by name, job and cast number, the two scene ranges and recovery without WebGL. The gallery builder accepts only the two verified native files and production frames from the matching camera sessions.

## Render and listen

    studio_blender score_points.py measure
    "$QPY" sounds.py
    node two_cards.cjs
    studio_blender take_two.py all
    "$QPY" two_film.py ready join
    python3 prepare.py film index page sheet
    python3 pack.py pilot
    node studio_test.cjs

The 16 scenes with music use the timings in the first native file. The next 34 are silent interactive examples. An action mark can precede a landing by many frames. The original mix uses 48 kHz stereo, with 2,000 samples per frame per channel. Inspect both individual clips and the chaptered film. Feel the rhythm at full speed and verify timing marks at half or quarter speed. Do not reuse a render record across different native file hashes.

## Seal one archive and read it back

    python3 pack.py zip
    export TRIAL="$SW/extracted/Town-at-Work-Studio"
    PLAYER="$TRIAL/Director" DIRECTOR_LIBRARY="$TRIAL/Town-at-Work" test_installation
    node story_test.cjs
    node studio_test.cjs
    python3 direct_check.py
    studio_blender readback.py verify
    reference_blender full_steps.py verify
    studio_blender exchange_soles.py verify
    "$QPY" media_check.py
    python3 pack.py check
    (cd "$SR" && shasum -a 256 -c Town-at-Work-Studio.zip.sha256)
    (cd "$TRIAL" && shasum -a 256 -c SHA256SUMS.txt)
    unset TRIAL
    python3 nested.py players
    python3 nested.py recipes
    python3 preserve.py
    python3 report.py

The final passes exercise the four nested interfaces in fresh Chromium profiles. They also test 100 remixed native people, 107 programmatic GLB assemblies and eight actual browser remixes. Temporary aliases inside disposable test directories point to the extracted files. No links are placed inside the archive. A-beat-apart.html is a separate private review of four poses from each of the 50 pairings. Its pictures are embedded and its stage links target the sibling buyer folder.

The readback checks the inner and outer manifests, decoded frames and PCM mixes, local references and English text. A checksum change to an older input fails the build. An existing Studio ZIP with different contents is never replaced by pack.py. Each new version belongs in a fresh output tree.

The original material is included only in the buyer folder. This private source handles that material under the separate rights described by the studio. Never include verification folders, working caches, backup links or storefront receipts in a buyer export.

