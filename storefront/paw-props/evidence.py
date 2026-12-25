"""Cross-check the archive, original proofs, runtime open and independent rebuild."""
from binding import *
import csv
V=WIP/'Verification'
read=lambda p:json.loads(p.read_text())
unzip=Path((WIP/'local-unpack.txt').read_text().strip())
repro=unzip/'Rebuilt'
dump=lambda p,x:writefile(p,json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def project(p,r,base):
 t=read(p/(r['key']+'.json'))
 assert t['sourceSHA256']==digest(base/r['source'])
 assert t['clip']==r['clip'] and t['frames']==round(24*r['duration'])+1
 assert t['propMax']<1e-6 and t['vertexMax']<1e-6 and t['nodeTransformMax']<2e-6
 assert t['matrixMax']<.0002 and t['positionMaxM']<.0002
 assert t['poses']==24 and t['triangles']==r['triangles']
 auditfile(Path(r['source']),(base/r['source']).read_bytes())
 return t
def names():
 out=read(unzip/'index.json')
 ci=read(ROOT/'index.json')
 csvrows=list(csv.DictReader((unzip/'Guide/Inventory.csv').read_text().splitlines()))
 plan=(ROOT/'PLAN.md').read_text()
 assert len(out)==len(ci)==len(csvrows)==100
 assert all(len({x[k]for x in out})==100 for k in ('titleEn','key','clip','actionEn'))
 assert len({x['title']for x in ci})==100
 for i,(r,x,line)in enumerate(zip(out,ci,csvrows),1):
  assert r['id']==x['id']==i and f'{i:03d}'==line['ID'] and x['ready']
  assert r['title']==r['titleEn']==x['titleEn']==line['Title'] and x['title']in plan
  assert r['action']==r['actionEn']==x['actionEn']==line['Action'] and x['action']in plan
  for a,b in zip(('file','lite','source','interface','preview','reverse'),('GLB','Lite','Blender','Rig JSON','Front','Back')):
   assert r[a]==x[a]==line[b]
  assert int(line['Rope spans'])==r['ropeSpans']==x['ropeSpans']
 assert all(sum(r['series']==j for r in out)==10 for j in range(1,11))
 assert sum(r['ropeSpans']for r in out)==35
 return out
def original(r,proof,rig,shapes):
 k=r['key'];assert proof['key']==k==rig['root']
 assert proof['hashes']['file']==r['sha256']
 assert proof['hashes']['lite']==r['liteSha256']
 for label in FIELDS:
  assert digest(unzip/r[label])==digest(ROOT/r[label])==proof['hashes'][label]
 assert digest(unzip/r['reverse'])==digest(ROOT/r['reverse'])
 for label in ('file','lite','interface'):
  assert digest(unzip/r[label])==digest(repro/r[label]),(k,label)
 assert rig['clip']==r['clip']and rig['duration']==r['duration']
 assert rig['id']==r['id'] and rig['title']==r['titleEn'] and rig['action']==r['actionEn']
 assert rig['units']=='metres'and rig['up']=='+Y'and rig['front']=='+Z'
 assert rig['nodes'][k]['parent']==None and rig['nodes'][k]['rootSpace']==[0,0,0]
 assert rig['bindings']and all(t['node']!=k for t in rig['bindings'])
 assert proof['reimport']['dimensions']==[896,896]
 return dict(id=r['id'],key=k,clip=r['clip'],seconds=r['duration'],controls=list(rig['controls']),nodes=len(rig['nodes']),lineSpans=r['ropeSpans'],levels=[],rebuilt=['GLB','Lite','Rig'],files=proof['hashes']|{'reverse':digest(unzip/r['reverse'])})
def level(i,label,r,proof,shapes):
 k=r['key'];sha=proof['hashes'][label]
 load=read(W/'post'/(k+'-runtime.json'));assert str(load['loader'])=='185'
 v=load['variants'][i];assert v['sha256']==sha
 assert v==read(W/'layout'/(k+'-runtime.json'))['variants'][i]
 assert not(v['errors']or v['warnings'])and v['stationaryRoot']and v['changed']and v['tracks']>0
 assert v['loopError']<1e-6 and v['maxDiff']<1e-8 and v['maxLineError']<1e-6 and abs(v['minimumY'])<1e-6
 assert v['frames']==1+round(24*r['duration'])
 restored=proof['reimport'][label];assert restored['poseCount']==6
 assert restored['sha256']==sha and restored['maxTransformDifference']<.0001
 assert restored['triangles']==v['triangles']
 streams=read(W/'keys'/(sha+'.json'))
 assert len(streams)==v['frames']+1 and streams[0]['seconds']is None
 for j,s in enumerate(streams):
  assert s['sourceSHA256']==sha and s['faces']==v['triangles']
  if j:assert abs((j-1)/24-s['seconds'])<1e-6 and s['clip']==r['clip']
  for field in ('zero','repeatedCorner','bitSame','bitOpposite','fullSame','fullOpposite','partialSame','partialOpposite','closeSame','closeOpposite'):
   assert s[field]==0,(k,s['seconds'],field,s[field])
 deep=read(W/'deep'/(k+'-'+label+'.json'))
 assert deep['sha256']==sha and deep['issues']==[]and deep['poses']>=107
 assert deep['triangles']==v['triangles']
 sh=shapes[r['id']-1];assert sh['id']==r['id']
 return dict(glb=v,shape=sh[label],reimport=restored,depthChecks=len(streams),distinctPositions=len({s['hash']for s in streams}),areaAndDepthFailures=0,shellPoses=deep['poses'],solids=deep['solids'],shellIssues=deep['issues'],envelope=deep['envelope'])
def gather():
 archive=read(WIP/'Archive.json')
 assert archive['sha256']==digest(WIP/PACK)
 assert digest(unzip/'SHA256SUMS.txt')==digest(DATA/'SHA256SUMS.txt')
 for line in (unzip/'SHA256SUMS.txt').read_text().splitlines():
  sha,p=line.split('  ',1);assert digest(unzip/p)==sha==digest(DATA/p)
  if p!='index.json':assert digest(ROOT/p)==sha
 models=names();shapes=read(W/'shapes.json')
 for t in ('file','lite'):assert len({r[t]['sha256']for r in shapes})==100
 rows=[];print('Checked received inventory',len(models),flush=True)
 for r in models:
  k=r['key'];rig=read(unzip/r['interface']);proof=read(W/'checks'/(k+'.json'))
  q=original(r,proof,rig,shapes)
  for i,tag in enumerate(['file','lite']):q['levels'].append(level(i,tag,r,proof,shapes))
  rows.append(q)
  if r['id']%20==0:print('Verified models',r['id'],flush=True)
 for r,q in zip(models,rows):
  a=project(W/'package-native',r,unzip);b=project(W/'fresh-native',r,repro)
  assert a['controls']==q['controls']
  for name in ['controls','bindings','poses','triangles','packed','frames','matrices','clip']:assert a[name]==b[name]
  q['native']=a;q['rebuiltNative']=b
 lib=read(W/'package-shelf.json');newlib=read(W/'rebuilt-shelf.json')
 for catalog,p in [(lib,unzip),(newlib,repro)]:
  assert catalog['sha256']==digest(p/'Library/Paw-Island.blend')
  assert len(catalog['assets'])==100 and catalog['catalogs']==10
  assert catalog['minimumSeparationM']>.749
  auditfile(Path('Library/Paw-Island.blend'),(p/'Library/Paw-Island.blend').read_bytes())
  for model,part in zip(models,catalog['assets']):
   assert (part['id'],part['key'],part['triangles'])==(model['id'],model['key'],model['triangles'])
 assert [a['embeddedPreview']for a in lib['assets']]==[a['embeddedPreview']for a in newlib['assets']]
 assert digest(unzip/'Library/blender_assets.cats.txt')==digest(repro/'Library/blender_assets.cats.txt')
 for variant in ('post-paper','handoff-paper'):
  u=read(W/variant/'checks.json')
  assert not u['errors'] and not u['onlineRequests'] and u['inspect']==100 and len(u['checked'])==12
  assert 'original bytes match'in u['download']
  dump(V/('Browser-'+variant+'.json'),u)
 s=read(ROOT.parent/'ScratchTree.json');r0=read(unzip/models[0]['interface'])
 assert s['nodes']==r0['nodes']
 parent=read(W/'tree-runtime.json')
 for a in s['files']:
  assert digest(ROOT.parent/a['file'])==a['sha256']
 assert all(t['nodes']==22 and t['poses']==79 and t['landingRays']==5925 and t['faceRays']==5135 for t in parent)
 dump(V/'Static-ScratchTree.json',dict(files=s['files'],tests=parent))
 dump(V/'Checks.json',rows)
 dump(V/'Library.json',lib)
 dump(V/'Rebuilt-library.json',newlib)
 dump(V/'Archive.json',archive)
 copy(unzip/'SHA256SUMS.txt',V/'Archive-files.sha256')
 for p in (W/'post-paper').glob('*.png'):copy(p,V/'Catalogue'/p.name)
 allruns=[lv for q in rows for lv in q['levels']]
 n=[r['native']for r in rows];gl=[q['glb']for q in allruns]
 summary=dict(items=len(rows),clips=len({q['clip']for q in rows}),tracks=sum(q['levels'][0]['glb']['tracks']for q in rows),seconds=sum(q['seconds']for q in rows),
 controls=sum(len(q['controls'])for q in rows),lineSpans=sum(q['lineSpans']for q in rows),lineModels=sum(bool(q['lineSpans'])for q in rows),
 triangles=[sum(q['levels'][j]['glb']['triangles']for q in rows)for j in [0,1]],
 samples=sum(q['frames']for q in gl),surfaceChecks=sum(q['depthChecks']for q in allruns),shellPoses=sum(q['shellPoses']for q in allruns),shellProblems=0,depthProblems=0,
 loader='Three.js r185',validator='Khronos glTF Validator 2.0.0-dev.3.10',errors=sum(q['errors']for q in gl),warnings=sum(q['warnings']for q in gl),
 maximumGroundDeltaM=max(abs(q['minimumY'])for q in gl),maximumLoopDelta=max(q['loopError']for q in gl),maximumLodDelta=max(q['maxDiff']for q in gl),
 maximumSocketDeltaM=max(q['maxLineError']for q in gl),reimportPoses=sum(q['reimport']['poseCount']for q in allruns),
 nativeTestPoses=sum(t['poses']for t in n),nativeFrames=sum(t['frames']for t in n),nativeMatrices=sum(t['matrices']for t in n),
 nativePeakM=max(t['positionMaxM']for t in n),nativeVertexDelta=max(t['vertexMax']for t in n),nativeMatrixDelta=max(t['matrixMax']for t in n),nativeControllerDelta=max(t['propMax']for t in n),
 assetCollections=len(lib['assets']),libraryPoses=sum(x['poses']for x in lib['assets']),freshExactGLB=200,freshExactRig=100,archive=archive)
 dump(V/'Summary.json',summary)
 print('PASS',summary['samples'],summary['surfaceChecks'],summary['nativeFrames'],summary['triangles'],flush=True)
 return summary
if __name__=='__main__':gather()
