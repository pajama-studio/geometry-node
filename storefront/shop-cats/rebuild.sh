#!/bin/bash
# Build in a new sibling directory. Never update a shipment, a shop or an online site.
set -euo pipefail
cd "$(dirname "$0")"
export C="$PWD"
mode="${1:-smoke}"
case "$mode" in smoke|all) ;; *) echo 'Usage: bash rebuild.sh [smoke|all]'; exit 2;; esac
: "${BL:=blender}"
: "${PY:=python3}"
: "${LIB:=$C/dependencies}"
: "${DEST:=$C/rebuild-$mode}"
case "$DEST" in /*) ;; *) echo 'Use an absolute, unused output path';exit 2;; esac
if test -e "$DEST"; then echo 'Choose a new DEST directory';exit 2;fi
test -r "$C/inputs/cache/layout.npz"
export BL LIB W="$DEST/build" OUT="$DEST/output" ROW="$DEST/records"
export K="$OUT/Shop-Cats" F="$OUT/Free-Pip" M="$OUT/Listing/Media" V="$OUT/Verification"
export NODE_PATH="$LIB/webdev/node_modules:$LIB/validate/node_modules:${NODE_PATH:-}"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
export BLENDER_USER_CONFIG="$W/config" BLENDER_USER_SCRIPTS="$W/scripts"
mkdir -p "$W"/{config,scripts,logs,study,recover,frames,temp,posters,portraits,art,props,moves,cup,cache,proof,edit,pip-site/.openai} "$K" "$F" "$M" "$V" "$ROW"
cp -R inputs/cache inputs/observed inputs/screens "$W/"
cp inputs/hosting.json "$W/pip-site/.openai/hosting.json"
catblender() {
  "$BL" -b --factory-startup --disable-autoexec -t "${THREADS:-8}" --python-exit-code 1 --python-expr 'import sys,os;sys.path.insert(0,os.getcwd());sys.dont_write_bytecode=True' -P "$@"
}
if test "$mode" = smoke; then
  catblender filing.py -- range 1 1
  catblender roundtrip.py -- 1
  catblender masks.py -- 1
  catblender strips.py -- 1 1 mug
  "$PY" -c 'from cats import *
r=json.loads((W/"check/open-001.json").read_text())
assert all(r[k]["actions"]==12 and r[k]["joints"]==46 and r[k]["maxDriftMM"]<0.03 for k in ("blend","glb","fbx"))
assert (W/"strips/001/0.png").is_file() and (W/"edit/001/details.json").is_file()
print("Pip smoke check passed",r)'
  exit
fi
# Sequence is deliberately serial so the same rig can be rebuilt on a small host.
ids=$(seq 1 100)
catblender filing.py -- range 1 100
catblender audit.py -- $ids
catblender roundtrip.py -- $ids
catblender masks.py -- $ids
catblender portraits.py -- 1 100
catblender strips.py -- 1 100
catblender moves.py -- moves review compare
catblender shelf.py -- all
catblender scenes.py -- save
catblender spotcheck.py -- fine
catblender limits.py -- $ids
catblender pictures.py -- high+frames
catblender company.py -- final 5 6
catblender samples.py -- browser scenes
catblender compare.py
node web.cjs online free full
"$PY" typefaces.py
node plates.cjs
node pair.cjs
"$PY" guide.py
"$PY" seal.py free full
"$PY" listing.py
(
  export K="$W/unpacked/Shop-Cats"
  node quality.cjs
  catblender extremeimports.py -- $ids
  "$PY" transfercheck.py
  catblender shipcheck.py -- extras
  catblender shipcheck.py -- $ids
  catblender facialjoins.py -- $ids
)
sh pipfilm.sh
node reel.cjs video
"$PY" backup.py early
echo 'Rebuilt both editions, trial, proof sheets, sales material and recovery volumes locally.'
