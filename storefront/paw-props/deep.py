"""A second pass for high resolution geometric travel in the authored rigs."""
from audit import check_case
from publish_local import *
def deep(args):
 for r in args_subset(args):
  for index,tag in enumerate(['file','lite']):
   dest=W/'deep'/(r['key']+'-'+tag+'.json')
   result=check_case(r['key'],index,True)
   result['sha256']=digest(DEST/r[tag])
   save(dest,json.dumps(result,indent=2))
   if result['issues']:print('FAILED',r['id'],tag,flush=True)
if __name__=='__main__':deep(sys.argv[1:])
