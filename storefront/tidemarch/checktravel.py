from travel import *
from test_forms import audit
for i,b in models().items():
 q=small(b)
 if q==b:continue
 v=audit(q)
 if len(v['clusters'])>1 or v['issues']:print('Issue',i,len(v['clusters']),str(v['clusters'][1:3])[:210],str(v['issues'])[:120])
