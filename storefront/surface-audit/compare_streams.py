from compare import *
def proof(mode,out):
 orig={(r['source'],r['level']):r for r in data(mode)}
 rows=[]
 for r in data(out):
  if r['level'].startswith('Motion'):continue
  o=orig[r['source'],r['level']]
  if r['id']==o['id']:continue
  a,b=pts(o),pts(r)
  diff=[float(np.abs(f(a,0)-f(b,0)).max()) for f in [np.min,np.max]]
  views=compare(a,b)
  rows.append(dict(file=r['source'],level=r['level'],tag=r['aliases'][0],beforeSHA256=o['sha256'],afterSHA256=r['sha256'],boundsDeltaMetres=diff,coverage768=views,different=sum(u[2] for u in views),largest=max(u[2] for u in views)))
 (W/(mode+'-'+out+'-masks.json')).write_text(json.dumps(rows))
 print('files, views, difference, largest',len(rows),len(rows)*8,sum(x['different']for x in rows),max(x['largest']for x in rows))
 print([(r['tag'],r['level'],r['different']) for r in sorted(rows,key=lambda x:-x['different'])[:8]])
if __name__=='__main__':proof(sys.argv[1],sys.argv[2])
