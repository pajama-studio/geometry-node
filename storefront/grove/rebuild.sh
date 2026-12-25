#!/bin/bash
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export H="${H:-$PWD/rebuilt}" W="${W:-$PWD/build}"
export BL="${BL:-blender}" S="$PWD" SHARED="$PWD/assets/ui" FONTS="$PWD/assets/type" COVERFONTS="$PWD/assets/display"
export K="$H/Grove" R="$H/Verification" M="$H/Listing/Media" SURFACE="$W/mesh-tests"
export BLENDER_USER_CONFIG="$W/config" BLENDER_USER_SCRIPTS="$W/scripts"
export NODE_PATH="$PWD/node_modules:${NODE_PATH:-}" VIPS_CONCURRENCY=2
mkdir -p "$W/logs" "$W/screen" "$K" "$M" "$R/Tests" "$H/Integration" "$SURFACE/meshes" "$SURFACE/results"
test ! -f "$H/Bellwater-Grove-v1.0.0.zip" || { echo 'Choose a fresh output folder with H.'; exit 1; }
function grove_blender() {
 nice -n 12 "$BL" -b --factory-startup --disable-autoexec -t "${THREADS:-4}" --python-exit-code 1 --python-expr 'import os,sys;sys.dont_write_bytecode=True;sys.path.insert(0,os.getcwd())' -P "$@"
}
if [ "${1:-}" = "sample" ]; then
 python make.py 1 13 24 34 46 52 61 77 83 100
 python travel.py 1 13 24 34 46 52 61 77 83 100
 echo 'Regenerated ten trees and all of their game and standalone outputs.'
 exit 0
fi
python make.py all >"$W/logs/trees"
python travel.py all >"$W/logs/field"
cp grove-adapter.mjs field_guide.md "$H/Integration/"
mv "$H/Integration/field_guide.md" "$H/Integration/README.md"
python payload.py
cc -O3 -shared -fPIC silhouette.c -o "$W/mask.so"
python mask.py game >"$W/logs/shape"
python sheets.py
grove_blender support.py -- all >"$W/logs/stems"
grove_blender travel_support.py -- all >"$W/logs/field-stems"
DIR=portraits PX=540 SAMPLES=10 CLEAR=1 grove_blender studio.py -- all >"$W/logs/portraits"
node proof.cjs "$W/portraits" "$H/Integration/Contact-sheet.jpg" 10 150
grove_blender native.py >"$W/logs/native"
grove_blender gallery.py -- test probe export >"$W/logs/native-check"
grove_blender photos.py -- group garden studies compare library >"$W/logs/pictures"
node web.cjs
node test-editor.cjs
node media.cjs
node proof-glb.cjs
python pack.py
EXTRACT="$W/unpacked/Grove" node verify_guide.cjs
bash roundtrip.sh
node validator-edits.cjs
c++ -std=c++17 -O3 geometry/find.cpp -o "$SURFACE/find"
c++ -std=c++17 -O3 geometry/repeat.cpp -o "$SURFACE/repeat"
python mesh_scan.py
if [ "${MOVIE:-}" = 1 ]; then
 grove_blender photos.py -- video >"$W/logs/movie"
 ffmpeg -hide_banner -loglevel error -y -framerate 24 -i "$W/frames/Pool-%04d.png" -an -c:v libx264 -pix_fmt yuv420p -movflags +faststart -crf 17 -threads 4 "$M/12-By-the-pool.mp4"
fi
