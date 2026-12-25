"""Write an internal field manifest only after reading checks on final bytes."""
from binary import *
import hashlib,shutil,sys
audit=Path(os.environ.get('SURFACE',S/'../surface-audit/build'))
sys.path.insert(0,str(audit.parent))
from report import data
import report
report.W=audit
def get(path):return json.loads(path.read_text())
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def certify():
 ack=get(I/'manifest.json')
 assert len(ack)==100
 for i,p in enumerate(ack):
  assert p['id']==code(i+1) and p['variety']==i and p['name']==ATLAS[i]['name']
  assert p['file']=='Trees/'+code(i+1)+'.glb'and digest(I/p['file'])==p['sha256']
  assert p['triangles']['Near']>p['triangles']['Mid']>p['triangles']['Far']>0
  assert p['h']==ATLAS[i]['h'] and p['d']==ATLAS[i]['d']
 exact={r.split(',')[0]:list(map(int,r.split(',')[1:]))for r in(audit/'grove-exact.csv').read_text().splitlines()}
 assert all(not sum(e[1:])for e in exact.values())
 scans={}
 for mode,amount in [('grove',300),('field',900),('field-motion',1800),('native-trees',109),('pool',1)]:
  rows=list(data(mode));assert len(rows)==amount
  for r in rows:
   assert 'tot'in r and not r['zero']and r['tot'][:,0].sum()==0 and exact[r['id']][0]==r['faces']
   if mode.startswith('field'):assert digest(H/r['source'])==r['sha256']
   if mode=='grove':assert digest(K/'GLB'/r['level']/Path(r['source']).name)==r['sha256']
   if mode=='pool':assert digest(K/r['source'])==r['sha256']
  scans[mode]=dict(streams=len(rows),triangles=sum(r['faces'] for r in rows),complete=0,partial=0,near=0,zeroArea=0)
 stats={}
 for level in ['Near','Mid','Far']:
  c=[r['triangles'][level]for r in ack]
  stats[level]=dict(min=min(c),mean=sum(c)/100,max=max(c))
 tests=get(audit/'switches-field.json')
 assert tests['placements']==200 and tests['frames']==27000 and all(r['maxObjectsPerPlacement']==1 and r['geometries']==3 for r in tests['tested'])
 for tag in ['grove','field']:
  a=np.loadtxt(audit/('cross-'+tag+'.stats'),delimiter=',')
  assert a.shape==(127494,29) and not a[:,5::4].sum(),(a.shape,a[:,5::4].sum(0))
  write(R/'Tests'/('placement-'+tag+'.json'),dict(cases=len(a),pairs=a[:,5::4].sum(0).tolist()))
 verdict=get(W/'reopened/from-master.json')
 assert len(verdict['files'])==401 and not sum(i['errors']+i['warnings'] for i in verdict['files'])
 for row in verdict['files']:
  assert row['sha256']==digest((I if row['type']=='field'else K)/row['file'])
 shape={}
 for group in ('game','library'):
  o=get(W/('masks-'+group+'.json'));shape[group]={}
  for n,level in enumerate(['Far','Mid','Near'] if group=='game' else ['Far','Mid']):
   shape[group][level]={k:round(float(np.mean([r[n][k]for v in o.values() for r in v])),5)for k in ('outline','pixels')}
 details=sum(sum(bool(m and m[-1]=='inset')for m in get(track(k))['marks'])for k in range(1,101))
 result=dict(version='1.0.0',catalogueEntries=100,independentFiles=300,fieldFiles=100,fieldBytes=sum(r['bytes']for r in ack),perFieldModelTriangles=stats,fieldManifestSHA256=digest(I/'manifest.json'),adapterSHA256=digest(I/'grove-adapter.mjs'),integratedLeafVeins=details,retainedSupportDirections=66,meanMaskIoUAgainstLibraryNear=shape,maskMethod='Four 176px views. Pixels is raw coverage IoU. Outline uses 5px maximum and fills holes.',gameLoaderTest=dict(three='0.185.1',placements=200,steps=27000,maxSimultaneousLevelsAtOnePlacement=1),structureVsEachTreeSet=127494,additionalAtRestPairs=0,surfaceSummary=scans,placementTest='At rest. Tree motion uses 3 non-collapsed phases per level per variant. This does not prove every wind time.',notes='The game uses a different index budget than the library. Native breeze, browser motion and game wind can differ.')
 write(I/'Verified.json',result)
 print('Signoff',scans['field'],scans['field-motion'],stats,details)
 shutil.copyfile(S/'field_guide.md',I/'README.md')
 (I/'SHA256SUMS').write_text(''.join(digest(f)+'  '+f.relative_to(I).as_posix()+'\n'for f in sorted(I.rglob('*'))if f.is_file()and not f.name.startswith('.')and f.name!='SHA256SUMS'))
if __name__=='__main__':certify()
