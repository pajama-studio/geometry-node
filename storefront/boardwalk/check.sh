#!/bin/bash
# Start with the sealed extraction created by archive.py.
set -euo pipefail
base="$W/verify/Boardwalk"
evidence="$R/Checks"
mkdir -p "$evidence" "$W/logs"
python - <<'PY'
from archive import extract,inspect,ART,sha,R
import json
summary=json.loads((R/'Archive.json').read_text())
assert summary['sha256']==sha(ART.read_bytes())
base,files=extract(ART)
assert all(summary[key]==value for key,value in inspect(base,files).items())
print("Fresh ZIP readback matched.")
PY
function blendercheck {
 "$BL" -b -t 8 --factory-startup --disable-autoexec --python-exit-code 1 --python-expr "import sys,os;sys.path.insert(0,os.getcwd());sys.dont_write_bytecode=True" -P "$@"
}
function workbenchcheck {
 node testbench.cjs "$base" "$evidence" >"$W/logs/accepted-ui.txt" 2>&1 &&
 node validate.cjs "$base" "$evidence" >"$W/logs/accepted-format.txt" 2>&1
}
function blenderassets {
 blendercheck roundtrip.py -- "$base" "$evidence" >"$W/logs/accepted-assets.txt" 2>&1 &&
 blendercheck shopcheck.py -- "$base" "$evidence" >"$W/logs/accepted-room.txt" 2>&1
}
workbenchcheck & userflow=$!
blenderassets & static=$!
blendercheck camera_roll.py -- "$base" "$evidence/Matches" compare >"$W/logs/accepted-frames.txt" 2>&1
wait "$userflow"
blendercheck fitcheck.py -- "$base" "$evidence" >"$W/logs/accepted-assembly.txt" 2>&1
blendercheck motionaudit.py -- "$base" "$evidence" "$evidence"/Downloads/*-roll.glb >"$W/logs/accepted-motion.txt" 2>&1
wait "$static"
node all_live.cjs >"$W/logs/accepted-webgl.txt" 2>&1
blendercheck all_motion.py >"$W/logs/accepted-rolls.txt" 2>&1
blendercheck librarycheck.py -- "$base" "$evidence" >"$W/logs/accepted-library.txt" 2>&1
node evidence.cjs
python compare_frames.py >"$W/logs/accepted-compare.txt" 2>&1
node contact.cjs "$evidence/Matched-renders.jpg" 2x830x675 "$evidence"/Matches/{Set,Surf,Shop}-*.png
node contact.cjs "$evidence/All-100-matched.jpg" 2x1420x1110 "$evidence"/Matches/Library-*.png
node contact.cjs "$evidence/Browser-100.jpg" 10x271x172 "$W"/webgl-frames/*.jpg
for k in under grip side; do node contact.cjs "$evidence/$k-100.jpg" 4x720x470 "$W"/strips/"$k"-*.png; done
echo "Extracted buyer assets, scenes, browser exports, joined parts, camera projections and roll clips passed." 

