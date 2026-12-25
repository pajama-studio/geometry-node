set -e
node transitions.cjs deep >build/logs/deep-switch 2>&1
node paints.cjs deep >build/logs/deep-paints 2>&1
clang++ -std=c++17 -O3 exposure.cpp -o build/exposure
python - <<'PY' >build/deep-todo
from report import *
print(*sorted(set(e['id']for e in data('deep') if not e['level'].startswith('Motion'))-set(e['id']for e in data('game'))),sep='\n')
PY
build/exposure build/meshes build/colors build/results build/top <build/deep-todo
UNDERSIDE=1 build/exposure build/meshes build/colors build/results build/depth <build/deep-todo
tail -1 build/logs/deep-switch;tail -1 build/logs/deep-paints
