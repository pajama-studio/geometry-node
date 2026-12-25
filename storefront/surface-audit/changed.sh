set -e
python changed.py begin
(
export W="$W/refresh"
for part in live-trees live-motion;do nice -n 16 node collect.cjs "$part" >"$W/$part.log" 2>&1;tail -1 "$W/$part.log";done
for config in current candidate field;do nice -n 16 node transitions.cjs "$config">"$W/$config.log" 2>&1;tail -1 "$W/$config.log";done
)
python changed.py finish
