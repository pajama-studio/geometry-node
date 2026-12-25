set -e
for k in "$@";do
  bcase="$WORKQC/logs/probe-$k"
  "$B" -b --factory-startup -t 4 --python-exit-code 1 -P repair/probe.py -- "$k" >"$bcase" 2>&1 || { tail -20 "$bcase";continue; }
  echo "$k"
  grep '^CHECK' "$bcase" |grep -v "cross': 0" |head -7 || true
  PHOTO=0 "$B" -b --factory-startup -t 4 --python-exit-code 1 -P repair/people.py -- trial "$k" >"$WORKQC/logs/$k-test" 2>&1 || { tail -10 "$WORKQC/logs/$k-test";continue; }
  grep '^trial' "$WORKQC/logs/$k-test" | grep -v '{} 1$' | head -20 || true
done
