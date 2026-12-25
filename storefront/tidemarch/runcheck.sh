#!/bin/bash
set -e
function run_tidemech_check {
 nice -n 10 "$BL" -b --factory-startup --disable-autoexec -t 6 --python-exit-code 1 --python-expr 'import os,sys;sys.dont_write_bytecode=True;sys.path.insert(0,os.getcwd())' -P "$@"
}
run_tidemech_check test_forms.py > build/logs/check-current.log 2>&1; cat build/logs/check-current.log
run_tidemech_check obstacles.py > build/logs/overlap.log 2>&1; grep -E 'LOOSE|Missing|Unit_0(4|5|6|7|8|9)' build/logs/overlap.log | grep -v -E 'Unit_019|Unit_094.*Unit_091'
