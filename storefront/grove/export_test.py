"""Verify the actual files saved from a browser with the network off."""
from binary import *
from zipfile import ZipFile
import math,hashlib,sys
root=W/('editor-'+('extracted' if os.getenv('EXTRACT')else 'pilot'))
tests=json.load(open(root/'results.json'))
target=root/'models';target.mkdir(exist_ok=True)
verified=[];totals=0
for f in tests['files']:
 p=root/f
 if f.endswith('.zip'):
  with ZipFile(p)as z:
   assert not z.testzip() and len(z.namelist())==5
   assert z.read('ART-LICENCE.txt')==(K/'ART-LICENCE.txt').read_bytes()
   info=json.loads(z.read('Planting.json'));k=int(info['id'])
   assert title(k)[4:]==info['title']
   h=info['heightPercent']/100;d=info['widthPercent']/100
   assert all(.5<=x<=1.5 for x in (d,h))
   assert np.isclose(spec(k)['h']*h,info['heightMetres'])and np.isclose(spec(k)['d']*d,info['widthMetres'])
   for l in range(3):
    paths=[n for n in z.namelist()if n.endswith(kinds(l)+'.glb')];assert len(paths)==1
    leaf=paths[0];assert '/'not in leaf and leaf.startswith(code(k)+'-')
    path=target/leaf;path.write_bytes(z.read(leaf))
    a,doc=decode(path);b,_=decode(destination(k,l))
    meta=doc['nodes'][0]['extras']
    assert meta['id']==code(k) and meta['level']==kinds(l)and meta['finish']==info['finish']
    assert np.array_equal(a['INDICES'],b['INDICES'])
    assert np.array_equal(a['_FLEX'],b['_FLEX'])
    assert np.allclose(a['POSITION'],b['POSITION']*[d,h,d],rtol=0,atol=8e-7)
    assert np.allclose(a['_BUD'],b['_BUD']*[d,h,d,1],rtol=0,atol=8e-7)
    assert np.allclose(np.linalg.norm(a['NORMAL'],axis=1),1.,atol=1.e-6)
    N=b['NORMAL']/[d,h,d];N/=np.linalg.norm(N,axis=1)[:,None]
    assert np.allclose(N,a['NORMAL'],atol=2.e-7)
    diff=np.any(a['COLOR_0']!=b['COLOR_0'],axis=1)
    rec=json.loads(track(k).read_text())
    tag=np.repeat([q[0]in ['Leaf','Leaflet','Pinna','Needle','Fan leaf','Midrib']for q in rec['pieces']],[q[3]for q in rec['pieces']])
    if l<2:tag=tag[np.unique(np.fromfile(W/'index'/(code(k)+'-'+str(l)+'.idx'),dtype='u2'))]
    if info['finish']=='Original':assert not diff.any()
    else:assert not diff[~tag].any() and diff[tag].mean()>.95
    totals+=len(a['INDICES'])
    verified.append([code(k),kinds(l),h,d,info['finish'],len(a['INDICES']),hashlib.sha256(path.read_bytes()).hexdigest()])
 else:
  assert p.read_bytes()==(target/f).read_bytes()
print('Saved',len(tests['files']),'downloads.',len(verified),'checked GLBs.',totals,'triangles.')
write(root/'inspected.json',dict(files=tests['files'],leafFiles=verified,triangles=totals))
