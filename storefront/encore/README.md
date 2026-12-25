# One More Turn · production notes

This folder is private. It holds the scripted model, keyed performances, camera directions, sound design, renders, browser guide and checks behind the local study. Its sibling directory contains the exact 72-file source snapshot of Town at Work 1.0.0 used to build the people. No external models, texture service or audio samples are needed.

## Setup

Use Blender 5.0.1, Python with NumPy and Pillow, Node with Playwright, a Chromium build with H.264 and AAC, FFmpeg and ffprobe with libx264. Blender's Python includes its own NumPy. The Metal path can fall back to CPU. The film files will take time to render. Use a fresh empty scratch directory for each new version. Save any test images outside the delivery folder.

Run from the directory containing this README. Set B to the Blender executable, QPY to the Python interpreter with NumPy and Pillow, RUN to a new absolute scratch path, and MD_CHROMIUM to the browser executable.

    export EDIR="$RUN/Encore" EWORK="$RUN/Work" MD_OUT="$RUN/Scratch" MD_WORK="$RUN/Work"
    export BLENDER_USER_CONFIG="$EWORK/config" BLENDER_USER_SCRIPTS="$EWORK/scripts"
    export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
    mkdir -p "$EDIR/One-More-Turn/GLB/Cast-and-Set" "$EDIR/Verification" "$EWORK/config" "$EWORK/scripts" "$EWORK/log" "$EWORK/proof" "$EWORK/shots" "$MD_OUT"
    function run_encore_blender() {
        local step="$1"
        shift
        "$B" -b --factory-startup -t 2 --python-exit-code 1 -P "$step" -- "$@"
    }

## Build and verify

    run_encore_blender play.py make
    run_encore_blender check.py actors
    run_encore_blender contact.py paw
    run_encore_blender portable.py bake
    "$QPY" bundle.py models
    UNPACKED="$EWORK/model-check" run_encore_blender verify_glb.py verify
    "$QPY" foley.py
    run_encore_blender film.py both
    "$QPY" master.py cut wide
    "$QPY" bundle.py pack
    node viewcheck.cjs
    export UNPACKED="$EWORK/unpacked/One-More-Turn"
    export SOURCE="$UNPACKED/One-More-Turn.blend"
    run_encore_blender verify_glb.py verify
    run_encore_blender contact.py paw
    run_encore_blender check.py actors
    (cd "$EDIR" && shasum -a 256 -c One-More-Turn-v1.0.0.zip.sha256)

Use the functions in a shell that passes the environment into child processes. Keep the original Blender file hash through the render sequence. Film frames keep the camera, frame number and source digest. Re-running the film step reuses exposures only when the source and settings agree. Render completion is followed by frame decoding, image differences, time and channel checks and waveform comparison. A rebuild can change binary metadata and sampling noise, so verify its own results afresh.

## Art direction and scope

A model paddle boat, a kitten and two people meet on a landing. Each paw strike accelerates the wheel before friction slows it. The second touch lands on a different blade. The timing of a lifted boot and a glance is offset from those contacts. Scene 01 is the fixed full frame. Scene 02 cuts between five linked cameras. Both scenes share the cast.

Review the held tray, hose, two paw contacts, boot, shared glance, pennant clearance and return to frame 1. Frames 1 through 216 are shown at 24 fps. Key 217 closes the loop. The human rigs are editable in Blender. The cat rig is authored for its seated performance. Importing the exchange files supplies sampled deform animation. Ground tests, grip checks, surface comparisons and camera bounds are tied to this take. They cannot predict every edit.

