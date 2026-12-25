set -eu
nice -n 15 python qa.py "$1" --groups 012345 > "$W/logs/$2-report" 2>&1 || { tail -9 "$W/logs/$2-report"; exit 1; }
awk '/^[0-9]+-[1-2] /{p=0}/^[0-9]+-0 /{p=1}p' "$W/logs/$2-report"|grep -v ' 0/0/0/0/0/0$'|head -25
grep -E '^[0-9]+-[1-2] ' "$W/logs/$2-report" |grep -v ' 0/0/0/0/0/0$' |head -8
nice -n 16 python - "$1" <<'PY'
from parts import *
for n in seq(sys.argv[1:]):
 m=[round(piece(n,k).bounds()[0][2],6)for k in range(3)]
 if any(abs(i)>.00001 for i in m):print(n,m)
PY
