#!/usr/bin/env bash
# Studio source replay. Each stage operates strictly under the selected output root.
set -euo pipefail
cd "$(dirname "$0")"
export S="$PWD" PYTHONDONTWRITEBYTECODE=1
export PASS="${LONGWIND_BUILD_DIR:-$S/build/rebuild}"
mkdir -p "$PASS";PASS="$(cd "$PASS" && pwd)"
export W="$PASS/work" H="$PASS/output" K="$PASS/output/Longwind" R="$PASS/output/Verification" M="$PASS/output/Listing/Media"
export BL="${BLENDER_BIN:-${BL:-blender}}"
export SD="${SURFACE_DIR:-$S/surface-audit}"
if [[ ! -e "$SD/find.cpp" ]];then SD="$S/../surface-audit";fi
export LW_FIND="$W/find"
export COVERFONTS="${COVERFONTS:-$S/fonts}"
if [[ ! -d "$COVERFONTS" ]];then COVERFONTS="$S/../shop-cats/build/temp";fi
export BLENDER_USER_CONFIG="$W/config" BLENDER_USER_SCRIPTS="$W/scripts" LONGWIND_CPU=1
export NODE_PATH="$S/node_modules${NODE_PATH:+:$NODE_PATH}"
mkdir -p "$W/"{logs,preview,plates,photos,frames} "$M" "$H/Integration" "$R/Engineering"
function studio_file() {
 nice -n 16 "$BL" -b --factory-startup --disable-autoexec -t 4 --python-exit-code 1 --python-expr 'import os,sys;sys.dont_write_bytecode=True;sys.path.insert(0,os.getcwd())' -P "$@"
}
function stage_longwind(){
 case "$1" in
  models)
   nice -n 16 python publish_local.py
   ;;
  native)
   studio_file workshop.py -- portraits 1-100
   studio_file library.py
   studio_file workshop.py -- save 1-5
   ;;
  photos)
   studio_file photos.py -- full 1-5
   studio_file photos.py -- details 1-5
   studio_file photos.py -- retakes Paddles Pump Beam Trestle Spout Farm
   ;;
  viewer)
   nice -n 17 node package-view.cjs web
   nice -n 17 node package-view.cjs data
   nice -n 17 node browser.cjs pictures
   nice -n 17 node package-view.cjs notes
   ;;
  pack)
   nice -n 17 python release.py
   ;;
  structure)
   c++ -std=c++17 -O3 "$SD/find.cpp" -o "$LW_FIND"
   nice -n 18 python contact.py >"$W/logs/ready-contact"
   nice -n 18 python qa.py 1-100 --quiet --groups 012345 >"$W/logs/ready-all"
   nice -n 18 python shape.py >"$W/logs/ready-shape"
   nice -n 18 python motion.py >"$W/logs/ready-sweep"
   bash placement.sh >"$W/logs/ready-placement"
   ;;
  verify)
   export UNPACK="$(cat "$W/unpack.txt")"
   bash native-check.sh
   nice -n 19 node "$SD/inspect-glb.cjs" "$UNPACK/GLB" --frames 192 --strict --out "$W/unpacked-surfaces"
   nice -n 18 node joints.cjs
   nice -n 18 node profiles.cjs
   nice -n 18 python reassemble.py
   OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 nice -n 19 python mixed.py
   nice -n 19 node rail-study.cjs
   nice -n 18 node browser.cjs verify
   nice -n 18 node browser.cjs all
   nice -n 18 node depth.cjs
   nice -n 18 node order-review.cjs final
   DEPTH_CASE=tight nice -n 18 node depth.cjs
   DEPTH_CASE=tight nice -n 18 node order-review.cjs final
   nice -n 19 node review.cjs
   ;;
  gallery)
   export UNPACK="$(cat "$W/unpack.txt")"
   nice -n 18 node depth.cjs poster
   nice -n 18 node media.cjs
   nice -n 18 node art-check.cjs
   cp materials/Listing-EN.md materials/Seller-notes.md "$H/Listing/"
   cp materials/Integration.md "$H/Integration/README.md"
   ;;
  motion)
   studio_file motion_reel.py -- full
   nice -n 18 node reel.cjs
   nice -n 19 node reel-review.cjs
   ;;
  finish)
   python handoff.py
   ;;
  all)
   for sub in models native photos viewer pack structure verify gallery motion finish;do
    printf '\nLongwind  |  %s\n' "$sub"
    stage_longwind "$sub"
   done
   ;;
  *)echo "Use models, native, photos, viewer, pack, structure, verify, gallery, motion, finish or all." >&2;exit 2;;
 esac
}
stage_longwind "${1:-models}"
