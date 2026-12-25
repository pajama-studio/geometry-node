set -e
export SURFACE="$PWD/../surface-audit/build"
for n in 'records' 'index' 'audit' 'game-pieces' 'field-audit'; do cp -R "$W/stitch/$n/" "$W/$n/";done
cp -R "$W/stitch/new/Grove/GLB/" "$K/GLB/"
cp grove-adapter.mjs "$H/Integration/"
python travel.py all >"$W/logs/travel-final" 2>&1
python sheets.py >"$W/logs/sheets-final"
python payload.py
node web.cjs fast
bash art-run.sh
