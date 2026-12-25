import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from goods import *
from trial import inspect
from inspect import signature,isfunction
args=sys.argv[sys.argv.index('--')+1:]
for k,f in list(globals().items()):
    if not (isfunction(f) and f.__module__=='goods' and [*signature(f).parameters]==['b']):continue
    if args and k not in args:continue
    clean()
    try:
        mesh=f(Builder())
        inspect(mesh,k,True)
    except Exception as exc:print('ERROR',k,exc,flush=True)
