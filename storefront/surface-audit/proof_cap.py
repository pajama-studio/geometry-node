"""Reimported geometry coverage compared at street side, both elevations, rear, roof and underside."""
from compare import *
import hashlib
p=W/'precision'
runs=json.loads((p/'Report.json').read_bytes())
evidence=[]
old={x['source']:x for x in data('assets')}
for x in json.loads((QA/'Candidates/Quayside-precision/Changes.json').read_bytes()):
 t=next(k for k in runs['rows'] if k['sourceSHA256']==x['newHash'])
 assert t['zero']==t['fullSame']==0 and not any(t['validator'][:2])
 b=np.fromfile(p/(t['id']+'.flat'),dtype='<f4').reshape(-1,10)[:,:9].reshape(-1,3)
 a=pts(old[x['original']])
 assert len(a)==len(b)+72
 bounds=float(max(np.abs(a.min(0)-b.min(0)).max(),np.abs(a.max(0)-b.max(0)).max()))
 assert bounds<.000001
 v=compare(a,b,N=768)
 print(x['file'],sum(g[-1] for g in v),bounds,t['fullOpposite'],flush=True)
 res=dict(**x,newZero=t['zero'],afterTriangles=t['faces'],signedOpposite=t['fullOpposite'],maxBoundsChange=bounds,views=v,deltaPixels=sum(g[-1] for g in v),validator=t['validator'])
 assert t['fullOpposite']==int(old[x['original']]['tot'][1,0])
 evidence.append(res)
(QA/'Evidence/Breakdown/Quayside-precision.json').write_text(json.dumps(evidence,indent=1)+'\n')
