set -euo pipefail
python replay.py game candidate assets gallery sign static live-trees live-motion grove field field-motion native-trees pool ancillary extras mainland inland >build/check-ids
nice -n 18 build/repeat build/meshes <build/check-ids >build/exact-final.working
test "$(wc -l <build/check-ids)" = "$(wc -l <build/exact-final.working)"
mv build/exact-final.working build/exact-final.csv
wc -l build/exact-final.csv
