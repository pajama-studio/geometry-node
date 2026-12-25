from check import *
args=sys.argv[sys.argv.index('--')+1:]
folder=W/'towers';folder.mkdir(exist_ok=True)
for d in catalog():
 if args and d.code not in args:continue
 b=make(d);test(b,'',(4 if d.id not in (40,62,68,76,78,100,69) else -4,-8,3.42),530,630,10,folder)
