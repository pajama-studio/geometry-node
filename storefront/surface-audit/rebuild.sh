set -e
for mode in candidate deep; do
  if [ "$mode" = deep ]; then export OPAQUE=1; else export OPAQUE=0; fi
  python stage.py >"build/logs/stage-$mode" 2>&1
  tail -1 "build/logs/stage-$mode"
  node collect.cjs "$mode" >"build/logs/$mode" 2>&1
  tail -1 "build/logs/$mode"
  python schedule.py "$mode"|build/find build/meshes build/results >"build/logs/$mode.scan"
done
python - <<'PY'
from report import *
for tag in ['game','candidate','deep']:
 rows=[r for r in data(tag)if not r['level'].startswith('Motion')]
 print(tag,len(rows),sum(a['faces'] for a in rows),sum(a['zero']for a in rows),sum(a['tot']for a in rows)[:,0].tolist())
 if tag=='deep':print([(r['source'],r['level'],r['tot'][1,0])for r in rows if r['tot'][1,0]][:10])
PY
