set -e
python exact_sources.py prepare
node collect.cjs static
cp orchid.mjs build/stage/
node build/stage/orchid.mjs
node collect.cjs extras
python schedule.py static extras|build/find build/meshes build/results >build/logs/other-scan
python report.py static extras
node check-static.cjs
