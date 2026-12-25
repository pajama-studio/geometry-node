set -e
python plan.py
cp reinstate.mjs build/stage/
node build/stage/reinstate.mjs
node collect.cjs restore >build/logs/restore 2>&1
python schedule.py restore|build/find build/meshes build/results >build/logs/restore.scan
node transitions.cjs restore >build/logs/restore-switch 2>&1
node paints.cjs restore >build/logs/restore-paints 2>&1
python - <<'PY' >build/restore-todo
from report import *
print(*sorted(set(e['id']for e in data('restore')if not (W/'top'/(e['id']+'.csv')).exists()and not e['level'].startswith('Motion'))),sep='\n')
PY
build/exposure build/meshes build/colors build/results build/top <build/restore-todo
UNDERSIDE=1 build/exposure build/meshes build/colors build/results build/depth <build/restore-todo
tail -1 build/logs/restore-switch;tail -1 build/logs/restore-paints
