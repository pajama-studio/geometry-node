# Bellwater Post · 铃湾百景

This folder holds local art production files. The game uses 100 numbered WebPs and the four-field index only. The complete edition sits under the studio outputs directory, in Mini-World-Bellwater-Post. All existing scenes are opened without embedded scripts and are never saved. Use a new, empty output directory for a rebuild.

## Inputs

Use Blender 5.0.1, Python 3, Node 22, sharp, @napi-rs/canvas and Playwright Chromium. The production host has Georgia Bold and DIN Alternate Bold in the Supplemental folder and Hiragino Sans GB in the system font folder. The overview uses the existing Nunito and JetBrains Mono instances prepared under storefront/shop-cats/build/temp. The offline album uses the local open webfonts in storefront/boardwalk/build/type, with both font notices from the studio palette helper. No network access is needed.

Set BASE to the studio outputs library that holds the existing projects. Set BL to the Blender binary, POST to the intended output folder, and NODE_PATH to the installed dependencies. Run these commands from this directory.

~~~sh
export SF="$(cd .. && pwd)" BW="$PWD/build" LIB="$(cd ../boardwalk && pwd)/build"
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export BLENDER_USER_CONFIG="$BW/config" BLENDER_USER_SCRIPTS="$BW/scripts"
mkdir -p "$BW"/{config,scripts,inspect,proofs,shots,stage} "$POST"
function bellwater_blender_cpu {
    nice -n 12 "$BL" -b --factory-startup --disable-autoexec -t 4 --python-exit-code 1 \
        --python-expr 'import os,sys;sys.dont_write_bytecode=True;sys.path.insert(0,os.getcwd())' -P "$@"
}
bellwater_blender_cpu inventory.py -- H:Beacon-Hill
python3 assemble.py baseline
bellwater_blender_cpu support.py
bellwater_blender_cpu shoot.py -- proof 1-100
~~~

Inspect the angles first. Change plans.py if needed. Authored compositions use the built-in camera where named, or a view direction and the picture width at the target in metres. The island uses the local origins of the saved houses. Frame 1 is day and frame 2 is blue hour. Fix a staging issue in the shot recipe, then rerun that shot and its checks. The temporary inventory is disposable and should be refreshed if a source version changes. The bulk render must be sequential.

~~~sh
bellwater_blender_cpu shoot.py -- final 1-100
node print.cjs final 1-100
python3 assemble.py seal
node overview.cjs
node album.cjs
python3 game_zip.py
node audit.cjs
node album-test.cjs
python3 release_checks.py
~~~

The mask uses independent area coverage. The numbered print and clean PNG share the same picture. For an edit to a shot, rebuild its WebP and then all metadata, contact sheets and archive checks. The packing pass enforces source and frame identity. The audit reopens the extracted ZIP, checks every die cut, compares the pictures to the clean files, rejects synthetic bad inputs and checks all 4,950 image pairs. The browser check is local and offline. See the delivery's Verification/CHECKS.md for precise coverage and limitations.

The studio folder contains licensed production inputs and references to local paths. Only Delivery/Bellwater-Post-100.zip goes to the game team as game data. No source scene is bundled into the index or game ZIP.

