#!/bin/bash
# Run from a standalone copy of the source folder. Existing builds stay untouched.
set -euo pipefail
cd "$(dirname "$0")"
export D="$PWD"
target="$PWD/fresh-$(date +%Y%m%d-%H%M%S)"
if [ "$#" -gt 0 ]; then target="$1";fi
mkdir "$target"
target="$(cd "$target";pwd)"
export W="$target/work" OUT="$target/release"
export K="$OUT/Beacon-Atlas" M="$OUT/Listing/Media" R="$OUT/Verification"
export BLENDER_USER_CONFIG="$W/config" BLENDER_USER_SCRIPTS="$W/scripts"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
mkdir -p "$W/logs" "$W/reopened" "$K" "$R" "$M"
if [ -z "${BL:-}" ];then BL=blender;fi
if [ -z "${PYTHON:-}" ];then PYTHON=python;fi
function beacon_blender {
 "$BL" -b -t 8 --factory-startup --disable-autoexec --python-exit-code 1 \
 --python-expr "import sys,os;sys.path.insert(0,os.getcwd());sys.dont_write_bytecode=True" -P "$@"
}
function beacon_step {
 local name="$1"
 shift
 printf '\n%s  %s\n' "$(date '+%H.%M.%S')" "$name"
 "$@" > "$W/logs/$name" 2>&1 || { tail -n 27 "$W/logs/$name"; return 1; }
 tail -n 3 "$W/logs/$name"
}
for part in plan fitting neighbours terrain ecology streets groundcheck;do
 beacon_step "$part" "$PYTHON" "$part.py"
done
if [ "${LAYOUT_ONLY:-0}" = 1 ];then echo "Layout at $W";exit 0;fi
for part in support roadsupport survey harbourshots;do
 beacon_step "$part" beacon_blender "$part.py" --
done
for part in catalog harbour island;do
 beacon_step "$part" beacon_blender ship.py -- "$part"
done
beacon_step geometry "$PYTHON" gltf.py
beacon_step viewer "$PYTHON" atlas.py
beacon_step publicity beacon_blender hero.py --
for part in media chart boards;do
 beacon_step "$part" node "$part.cjs"
done
beacon_step guide "$PYTHON" manual.py
beacon_step zip "$PYTHON" package.py
archived="$W/verify/Beacon-Atlas"
beacon_step gltf-check "$PYTHON" gltf.py "$archived"
beacon_step topology "$PYTHON" topography.py "$archived"
beacon_step reopen beacon_blender accept.py -- "$archived" pictures reverse
beacon_step independent "$PYTHON" independent.py "$archived"
beacon_step browser node test-view.cjs "$archived"
beacon_step preview node tour.cjs
beacon_step comparison "$PYTHON" comparison.py
beacon_step finish "$PYTHON" delivery.py
echo "Output is in $OUT"

