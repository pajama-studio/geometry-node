set -e
cp cut.mjs build/stage/
python gridcut.py
node build/stage/cut.mjs build
node collect.cjs planar >build/logs/planar 2>&1
python schedule.py planar|build/find build/meshes build/results >build/logs/planar.scan
node transitions.cjs planar >build/logs/planar-switch 2>&1
node paints.cjs planar >build/logs/planar-paints 2>&1
python - <<'PY' >build/planar-todo
from report import *
print(*sorted(set(e['id']for e in data('planar')if not (W/'top'/(e['id']+'.csv')).exists()and not e['level'].startswith('Motion'))),sep='\n')
PY
build/exposure build/meshes build/colors build/results build/top <build/planar-todo
UNDERSIDE=1 build/exposure build/meshes build/colors build/results build/depth <build/planar-todo
tail -1 build/logs/planar-switch;tail -1 build/logs/planar-paints
