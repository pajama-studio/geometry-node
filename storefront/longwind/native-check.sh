#!/usr/bin/env bash
set -euo pipefail
: "${W:?set W}" "${K:?set K}" "${SD:?set SD}" "${BL:?set BL}"
export UNPACK="${UNPACK:-$(cat "$W/unpack.txt")}" NATIVE_EVIDENCE=native-evidence
test -f "$UNPACK/Blender/Longwind-Library.blend"
nice -n 18 "$BL" -b --factory-startup --disable-autoexec -t 2 --python-exit-code 1 --python-expr 'import os,sys;sys.dont_write_bytecode=True;sys.path.insert(0,os.getcwd())' -P check_native.py -- both >"$W/logs/import-final" 2>&1 || { tail -12 "$W/logs/import-final" |cut -c1-149;exit 1; }
tail -4 "$W/logs/import-final"|cut -c1-118
cd "$W/native-evidence"
: "${LW_FIND:=$SD/build/find}"
if ! test -x "$LW_FIND";then
 mkdir -p "$(dirname "$LW_FIND")";c++ -std=c++17 -O3 "$SD/find.cpp" -o "$LW_FIND"
fi
for m in *.flat;do echo "${m%.flat}";done |nice -n 18 "$LW_FIND" "$PWD" "$PWD" >report
python - <<'PY'
from pathlib import Path
import json,csv
items=[]
for p in sorted(Path('.').glob('*.counts')):
 a=list(map(float,p.read_text().strip().split(',')))
 t=[int(i)for i in a[:3]+a[3::4]]
 items.append([p.stem]+t)
assert len(items)==420,len(items)
with open('reloaded.csv','w',newline='')as f:
 c=csv.writer(f);c.writerow(['stream','faces','zero','tiny','fullSame','fullOpposite','partialSame','partialOpposite','closeSame','closeOpposite']);c.writerows(items)
print('Checked',len(items),'native and imported surfaces',list(map(sum,zip(*(x[1:] for x in items)))))
for x in items:
 if any(x[2:7]+x[8:]):print('Review',x)
PY
