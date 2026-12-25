from compare import *
orig={r['source']:r for r in data('assets')}
rows=[]
for n in data('static'):
 o=orig[n['aliases'][0]];a,b=pts(o),pts(n)
 bounds=[np.abs(fn(a,0)-fn(b,0)).max().item()for fn in (np.min,np.max)]
 masks=compare(a,b)
 row=dict(before=o['source'],after=n['source'],beforeSHA256=o['sha256'],afterSHA256=n['sha256'],removed=o['faces']-n['faces'],beforePairs=int(o['tot'][0,0]),afterPairs=int(n['tot'][0,0]),boundsDeltaMetres=bounds,coverage768=masks)
 rows.append(row)
 print(Path(n['source']).name,'masks',sum(x[-1]for x in masks),'remaining',row['afterPairs'],'bounds',bounds,flush=True)
(W/'legacy-masks.json').write_text(json.dumps(rows,indent=1)+'\n')
