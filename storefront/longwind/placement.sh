set -eu
for level in 2 1 0; do
 LW_L=$level nice -n 18 python fit.py > "$W/logs/final-fit-$level"
 LW_L=$level nice -n 18 python inspect-stage.py > "$W/logs/final-stage-$level"
 echo "$level"
 grep -E '^[1-5] [0-9]+ t |^[01245] [0-9]+ 0\.' "$W/logs/final-stage-$level"|grep -v ' 0/0/0/0/0/0$'|cut -c1-110
done
