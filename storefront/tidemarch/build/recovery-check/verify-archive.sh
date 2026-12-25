# Source after the exported glTF files and shots have been checked.
set -eu
export AUDIT_ROOT="$W/unpacked/Tidemarch"
export AUDIT_OUT="$W/archive-qa"
mkdir -p "$AUDIT_OUT"
REPORT="$AUDIT_OUT/gltf-report.json" node quality.cjs "$AUDIT_ROOT/GLB"/*.glb "$AUDIT_ROOT/GLB"/Parts/*.glb > "$W/logs/release-validator.log" 2>&1
for f in Tidemarch Tidemarch-Travel Walker; do
 node glb-test.cjs "$AUDIT_ROOT/GLB/$f.glb" > "$AUDIT_OUT/$f-three.json"
 node motion-edge.cjs "$AUDIT_ROOT/GLB/$f.glb" > "$AUDIT_OUT/$f-stance.json"
 cmp "$AUDIT_OUT/$f-three.json" "$W/$f-three.json"
 cmp "$AUDIT_OUT/$f-stance.json" "$W/$f-stance.json"
done
echo 'Passed glTF and motion tests'
tide_blender reopen.py -- native imported >"$W/logs/release-blender.log" 2>&1
echo 'Passed Blender reopens and imports'
node permutations.cjs > "$W/logs/release-permutations.log" 2>&1
node test-ui.cjs --release >"$W/logs/release-web.log" 2>&1
node render-ui.cjs >"$W/logs/release-size.log" 2>&1
echo 'Passed editor, exports and responsive checks'
tide_blender review.py >"$W/logs/release-views.log" 2>&1
echo 'Completed release GLB views'
node sheet.cjs "$AUDIT_OUT/renders" "$AUDIT_OUT/reimport-contact.png" 368 3 Tidemarch-1 Tidemarch-Travel-1 Tidemarch-Parked-1 Tidemarch-2 Tidemarch-Travel-2 Great-Light-1 Low-Water-Wharf-1 Low-Water-Wharf-2 Low-Water-Wharf-3 Walker-1 Walker-2 Walker-3 Tide-Drive-1 Short-Pier-1
cp "$AUDIT_OUT/ui-tests/worktable.png" "$H/Listing/Media/15-Offline-worktable.png"
