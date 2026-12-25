set -eu
export EXTRACT="$W/unpacked/Grove"
test -f "$EXTRACT/Tree-list.csv"
cmp "$EXTRACT/Files.sha256" "$H/Grove/Files.sha256"
function check_blender() {
  nice -n 14 "$BL" -b --factory-startup --disable-autoexec -t 2 --python-exit-code 1 --python-expr 'import os,sys;sys.dont_write_bytecode=True;sys.path.insert(0,os.getcwd())' -P "$@"
}
check_blender gallery.py -- archive >"$W/logs/reopened-archive" 2>&1
check_blender return_import.py >"$W/logs/reimport-archive" 2>&1
nice -n 14 node proof-glb.cjs >"$W/logs/proof-archive" 2>&1
echo 'Verified native scene, Blender import, validator and browser import.'
nice -n 14 node test-editor.cjs full >"$W/logs/edited-archive" 2>&1
nice -n 14 python export_test.py >"$W/logs/inspect-downloads" 2>&1
check_blender return_import.py -- edited >"$W/logs/reimport-downloads" 2>&1
echo 'Verified real downloads from the extracted editor.'
