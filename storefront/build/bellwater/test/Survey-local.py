import os,sys
sys.path.insert(0,os.environ['T'])
from coincident import *
from shells import Audit
for code in (*SURFACES,*HOUSES):
 clean()
 r=batch([rec(code)])[0]
 g=Audit(surfaces(r,local=True))
 s=survey(surfaces(r,local=True))
 rows=[(x['pair'],x['freely_visible_mm2'],x['position']) for x in s if x['freely_visible_mm2']]
 print('TEST',code,len(g.groups),g.issues,len(rows),rows[:2],flush=True)
