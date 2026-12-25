#!/bin/bash
# Internal production only. Start in a clean scratch directory with local dependencies.
set -euo pipefail
cd "$(dirname "$0")"
export D="$PWD"
export W="${BW_SCRATCH:-$D/build/rebuild}"
export OUT="$W/Output"
export K="$OUT/Boardwalk" R="$OUT/Verification" M="$OUT/Listing/Media"
export BL="${BL:-/Applications/Blender5.app/Contents/MacOS/Blender}"
export BW_CHROME="${BW_CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
export BLENDER_USER_CONFIG="$W/config" BLENDER_USER_SCRIPTS="$W/scripts"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
export NODE_PATH="$W/dependencies/node_modules${NODE_PATH:+:$NODE_PATH}"
unset BW_DRAFT
[[ "$W" = /* && "$W" != / && ! -e "$OUT" && ! -e "$W/verify" ]] || {
 echo "Choose an absolute BW_SCRATCH with no previous Output or verify folder." >&2; exit 2
}
[[ -x "$BL" && -x "$BW_CHROME" ]] || { echo "Set BL and BW_CHROME to executable paths." >&2; exit 2; }
for req in python node ffmpeg ffprobe; do command -v "$req" > /dev/null; done
node -e "for (let k of ['esbuild','playwright','sharp'])require(k)"
python -c 'from PIL import Image; import numpy, zstandard'
for req in webdev/node_modules/three type/node_modules/@fontsource-variable/{nunito,jetbrains-mono} validate/node_modules/gltf-validator; do
 [[ -d "$W/$req" ]] || { echo "Missing $req. Read BUILD.md." >&2; exit 2; }
done
mkdir -p "$W/logs" "$W/config" "$W/scripts" "$M" "$R" "$K"
function blenderbuild {
 "$BL" -b -t 8 --factory-startup --disable-autoexec --python-exit-code 1 --python-expr "import sys,os;sys.path.insert(0,os.getcwd());sys.dont_write_bytecode=True" -P "$@"
}
python makeprints.py
node ink.cjs
blenderbuild export.py -- files
python indexing.py
blenderbuild photos.py -- 1 100 under grip side alpha
node thumbs.cjs
blenderbuild export.py -- catalog roll
blenderbuild boardshop.py
blenderbuild camera_roll.py -- "$K" "$W/campaign" room truck terrain mix deck roll edge
node bundle.cjs
node testbench.cjs "$K" "$W/trial"
node media.cjs
python guide.py
node testbench.cjs "$K" "$W/trial"
node media.cjs --plates
python guide.py
python archive.py
bash check.sh
blenderbuild reject.py
node arttest.cjs
blenderbuild reel.py -- "$W/verify/Boardwalk" turn parts roll
node reel_edit.cjs
cp Listing-EN.md Seller-notes.md Market-notes.md "$OUT/Listing/"
python snapshot.py
python finish.py
printf 'Verified output in %s\n' "$OUT"
