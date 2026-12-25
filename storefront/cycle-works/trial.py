"""Development check, in isolation only."""
from pathlib import Path
import os,sys,inspect,importlib,traceback
sys.path.insert(0,str(Path(__file__).resolve().parent))
from shells import *
from studio import *
def check(key,make):
    print('CHECK',key,end=' ',flush=True)
    try:
        b=make(Builder());ms=anchored(b,key)
        g=Audit(rawdata(ms),False)
        print('summary',len(g.pts),len(g.fs),g.bounds,flush=True)
        for me in ms.values():bpy.data.meshes.remove(me)
        if g.issues or g.disconnected or g.bounds[0][2]<-.0001 or g.bounds[0][2]>.0001:
            return (key,g.issues,g.disconnected,len(g.groups),g.bounds)
    except Exception as er:
        print('ERROR',key,repr(er))
        traceback.print_exc()
        return (key,[repr(er)],[],0,None)
if __name__=='__main__':
    args=sys.argv[sys.argv.index('--')+1:]
    lib=importlib.import_module(args[0])
    results=[]
    for name,fn in inspect.getmembers(lib,inspect.isfunction):
        if fn.__module__!=lib.__name__ or (len(args)>1 and name not in args[1:]):continue
        p=list(inspect.signature(fn).parameters.values())
        if p and p[0].name=='b' and all(a.default!=inspect.Parameter.empty for a in p[1:]):
            results.append(check(name,fn))
    print('FAIL',flush=True)
    for row in results:
        if row:print(*row[:2],row[2][:4],row[3],row[4][0][2] if row[4] else None,flush=True)

