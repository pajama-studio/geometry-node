set -e
p="$H/Tidemarch/GLB"
python delivery.py
node quality.cjs "$p"/*.glb "$p"/Parts/*.glb
for f in Tidemarch Tidemarch-Travel Walker
do
 node glb-test.cjs "$p/$f.glb" > "build/$f-three.json"
done
for f in Tidemarch Tidemarch-Travel Walker
do
 node motion-edge.cjs "$p/$f.glb" > "build/$f-stance.json"
done
