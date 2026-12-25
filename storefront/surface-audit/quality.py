from priority import *
def stats(mode):
 rows=[r for r in data(mode)if not r['level'].startswith('Motion')]
 a=[screen(r)for r in rows if (W/'top'/(r['id']+'.csv')).is_file() and (W/"top"/(r["id"]+".csv")).stat().st_size>100]
 print(mode,len(a),'tris',sum(e['faces']for e in rows),'failed',sum(not('tot'in e)for e in rows),'degenerate',sum(e.get('zero',0) for e in rows))
 print('coplanar',np.array([e['tot'][:,0]for e in rows if 'tot'in e]).sum(0).astype(int).tolist())
 print('pixels',np.array([q[2:]for q in a]).sum(0).tolist())
 for l in ['Near','Far','Shared','Native']:
  m=[q for q in a if q[1]==l]
  print(l,sum(x[3]for x in m),sorted([(x[3],x[0])for x in m],reverse=True)[:5])
if __name__=='__main__':
 for n in sys.argv[1:]:stats(n)
