#!/usr/bin/env bash
# Use an isolated destination. The script never connects to the shops or a game.
set -euo pipefail
cd "$(dirname "$0")"
BL="$(command -v "$BL")"
export BL
if [ -z "$BL" ]; then echo 'Set BL to a Blender 5.0.1 executable.' >&2;exit 1;fi
W="$PWD/build"
H="$W/Production"
export W H
export SHARED="$PWD/assets/ui" FONTS="$PWD/assets/type" COVERFONTS="$PWD/assets/display"
export BLENDER_USER_CONFIG="$W/config" BLENDER_USER_SCRIPTS="$W/scripts"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
export NODE_PATH="$PWD/node_modules"
mkdir -p "$W/logs" "$W/config" "$W/scripts"
function tide_blender() {
 nice -n 10 "$BL" -b --factory-startup --disable-autoexec -t 6 --python-exit-code 1 --python-expr 'import os,sys;sys.dont_write_bytecode=True;sys.path.insert(0,os.getcwd())' -P "$@"
}
function tidemarch_models() {
 python studies.py
 bash export-check.sh
 python integrate.py
 python palettes.py
 for f in test_forms checktravel obstacles verify_layout bearing gears_test motioncheck fixtures;do
  tide_blender "$f.py" -- 1 > "$W/logs/$f-full.log" 2>&1
 done
}
function tidemarch_blender_files() {
 tide_blender portraits.py > "$W/logs/portraits.log" 2>&1
 node contact.cjs
 tide_blender native.py > "$W/logs/native.log" 2>&1
 tide_blender native_studies.py -- save > "$W/logs/studies.log" 2>&1
 tide_blender reopen.py -- native imported > "$W/logs/reopen.log" 2>&1
}
function tidemarch_photography() {
 tide_blender photograph.py -- stills tests motion > "$W/logs/photos.log" 2>&1
 tide_blender native_studies.py -- shoot > "$W/logs/study-shots.log" 2>&1
 tide_blender retakes.py > "$W/logs/retakes.log" 2>&1
 bash encode.sh
 node media.cjs covers single shelf series gait paired studies
}
function tidemarch_delivery() {
 node web.cjs
 python package.py
 source verify-archive.sh
 python document.py
 python seller_preview.py
 node review-listing.cjs
}
case "${1:-all}" in
 geometry) tidemarch_models;;
 native) tidemarch_blender_files;;
 photos) tidemarch_photography;;
 delivery) tidemarch_delivery;;
 all) tidemarch_models;tidemarch_blender_files;tidemarch_photography;tidemarch_delivery;;
 *) echo "Choose geometry, native, photos, delivery or all.";exit 2;;
esac
