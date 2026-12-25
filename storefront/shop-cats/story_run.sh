#!/usr/bin/env bash
# Private rendering workflow. Uses a fresh scratch tree, never a retail release directory.
set -euo pipefail
base=$(CDPATH='' cd "$(dirname "$0")" && pwd -P)
cd "$base/Code"
: "${BL:?Set BL to the Blender executable}"
: "${DEST:?Set DEST to a new absolute work folder}"
case "$DEST" in /*) ;; *) echo "Use an absolute scratch folder" >&2; exit 1;; esac
if [ -e "$DEST" ]; then echo "Choose a fresh DEST to preserve completed renders" >&2; exit 1; fi
mode=${1:-test}
case "$mode" in test|stage|photos|all|rebuild) ;; *) echo "Use test, stage, photos, all or rebuild" >&2; exit 1;; esac
export W="$DEST/build" K="$base/Inputs" OUT="$DEST/Run" SG="$DEST/Gallery" ST="$DEST/build/stories"
export V="$OUT/Checks" M="$OUT/Listing" F="$OUT/Sample"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
export BLENDER_USER_CONFIG="$W/config" BLENDER_USER_SCRIPTS="$W/scripts"
mkdir -p "$ST/casts" "$W/temp" "$BLENDER_USER_CONFIG" "$BLENDER_USER_SCRIPTS" "$SG/Media" "$F" "$V" "$M"
cp "$base"/Inputs/Fonts/*.ttf "$W/temp/"
render_cat_stage(){
  "$BL" -b --factory-startup --disable-autoexec -t 8 --python-exit-code 1 --python-expr 'import sys,os;sys.path.insert(0,os.getcwd());sys.dont_write_bytecode=True' -P "$@"
}
if [ "$mode" = stage ] || [ "$mode" = rebuild ];then
 render_cat_stage stories.py -- save all
else
 cp "$base"/Scenes/*.blend "$ST/casts/"
fi
render_cat_stage story_landing.py
if [ "$mode" = test ];then
 render_cat_stage stories.py -- load+still Breakfast Ding
 echo "Camera test at $ST/drafts/Breakfast-Ding.png"
 exit 0
fi
render_cat_stage stories_check.py -- full
if [ "$mode" = stage ];then exit 0;fi
render_cat_stage stories.py -- load+final Breakfast Breakfast Wake-up Ding
render_cat_stage stories.py -- load+final Sunbeam Sunbeam Mouse
render_cat_stage stories.py -- load+final Window Window Two-visitors
render_cat_stage stories.py -- load+final Parcel Hello Noses
render_cat_stage stories.py -- load+final Play Play Rewrite Swat
render_cat_stage stories.py -- load+final Reading Bedtime Bookmark
render_cat_stage stories.py -- load+final Laundry Together One-paw
render_cat_stage story_pickups.py -- final
node story_exports.cjs check
node story_design.cjs
if [ "$mode" = photos ];then exit 0;fi
render_cat_stage stories.py -- load+reel+large Breakfast
render_cat_stage stories.py -- load+reel Sunbeam,Window,Parcel,Play,Reading,Laundry
render_cat_stage story_macros.py -- final
node story_loops.cjs all
node story_detail.cjs
node story_film.cjs
node story_gallery.cjs
python3 story_preview.py
echo "Presentation in $SG and $ST/preview.zip"

