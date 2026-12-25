#!/bin/sh
# Compile a local macOS test build. Only an ad-hoc signature is used.
set -eu
: "${O:?}" "${W:?}" "${K:?}"
dst="$O/Play"
project="$W/Mac"
here=$(pwd)
mkdir -p "$dst" "$project"
cp -R "$K/Godot/" "$project/"
cp local.cfg "$project/export_presets.cfg"
cp desktop_probe.gd "$project/desktop_probe.gd"
python3 - "$project/Play.tscn" <<'PY'
from pathlib import Path
import sys
p=Path(sys.argv[1])
s=p.read_text().replace('[sub_resource type="Environment"', '[ext_resource type="Script" path="res://desktop_probe.gd" id="5_probe"]\n\n[sub_resource type="Environment"',1)
p.write_text(s+'\n[node name="LocalCheck" type="Node" parent="."]\nscript = ExtResource("5_probe")\n')
PY
godot --headless --path "$project" --import
godot --headless --path "$project" --script "$here/engine_credits.gd"
cp "$project/ENGINE-LICENCES.txt" "$dst/ENGINE-LICENCES.txt"
cp Desktop-README.txt "$dst/README.txt"
godot --headless --path "$project" --export-release "macOS" "$dst/First Play.app"
codesign --verify --strict --verbose=2 "$dst/First Play.app"
exe=$(find "$dst/First Play.app/Contents/MacOS" -type f | head -1)
file "$exe"
"$exe" --headless --audio-driver Dummy --fixed-fps 60 --quit-after 1900 -- --check-course > "$W/desktop.log" 2>&1
cat "$W/desktop.log"
grep -q CHECK_PASS "$W/desktop.log"

