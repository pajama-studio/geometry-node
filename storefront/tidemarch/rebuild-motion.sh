set -e
bash export-check.sh > build/logs/exports.log 2>&1
tide_blender portraits.py -- 29 >build/logs/new29.log 2>&1
tide_blender native.py >build/logs/native.log 2>&1
for f in test_forms checktravel obstacles verify_layout bearing gears_test motioncheck; do echo "$f"; tide_blender "$f.py" -- 1 > "build/logs/$f-full.log" 2>&1 || { tail -16 "build/logs/$f-full.log"; exit 1; }; done
tide_blender reopen.py -- native imported > build/logs/reopen.log 2>&1 || { tail -12 build/logs/reopen.log;exit 1; }
