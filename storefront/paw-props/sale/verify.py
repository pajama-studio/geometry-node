"""Independently verify the commercial extraction against native and web-loader reports."""
from pathlib import Path
import sys,os,datetime
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from sale.buyer import *
def verify():
 d=load(v/'Commercial-edition.json')
 assert d['name']==commercial.name and d['bytes']==commercial.stat().st_size==76805238
 assert d['sha256']==digest(commercial)=='ba6d4a41de61fec1b7ab5cd50542567a6ba86bb5ab085ee2f0b715eaa703546d'
 base=Path((work/'unpack.txt').read_text().strip())
 with zipfile.ZipFile(commercial)as z:
  assert z.testzip()is None and len(z.namelist())==756
  for f in z.namelist():
   p=Path(f);assert p.parts[0]=='Paw-Island' and '..'not in p.parts
   assert z.read(f)==(base.parent/f).read_bytes()==(out/f).read_bytes()
 lib=load(work/'library.json'); assert lib['sha256']==digest(base/'Library/Paw-Island.blend') and lib['catalogs']==10 and lib['minimumSeparationM']>.5
 raw=load(work/'commercial-glb.json');controls=load(work/'controls.json')
 reference=load(ROOT/'Verification/Checks.json')
 cat=load(work/'catalogue/checks.json');assert cat['inspect']==100 and not cat['errors'] and not cat['onlineRequests']
 proof=[];rows=load(base/'index.json')
 assert all(len(X)==100 for X in (rows,controls,raw,lib['assets'],reference))
 assert all(len({r[k]for r in rows})==100 for k in ('clip','title','key','action'))
 for i,(r,entry,ctl,imp,prior)in enumerate(zip(rows,lib['assets'],controls,raw,reference),1):
  k=r['key'];native=load(work/'blender'/(k+'.json'))
  assert k==entry['key']==ctl['key']==imp['key']==prior['key']==native['asset']
  assert r['id']==i==entry['id']==ctl['id']==imp['id']==prior['id']
  assert native['sourceSHA256']==digest(base/r['source'])and native['clip']==r['clip']
  assert native['frames']==round(24*r['duration'])+1 and native['poses']==24
  assert native['matrixMax']<.0002 and native['positionMaxM']<.0002 and native['propMax']<1e-6 and native['vertexMax']<1e-6
  assert native['controls']and entry['poses']==10 and entry['maxDeviation']<.00021
  for tag,h in prior['files'].items():assert h==digest(base/r[tag])==digest(ROOT/r[tag])
  check=load(work/'runtime'/(k+'-runtime.json')); assert check['loader']=='185'
  assert len(check['variants'])==2 and len(ctl['levels'])==2
  for j,tag in enumerate(['file','lite']):
   x=check['variants'][j];y=ctl['levels'][j];z=imp[tag]
   assert x['sha256']==y['sha256']==z['sha256']==prior['files'][tag]==r[['sha256','liteSha256'][j]]
   assert x['triangles']==z['triangles']==r[['triangles','liteTriangles'][j]]
   assert x['stationaryRoot'] and len(x['changed'])>0 and x['tracks']>0 and not x['warnings'] and not x['errors']
   assert x['loopError']<1e-6 and x['maxDiff']<1e-8 and x['maxLineError']<1e-6 and abs(x['minimumY'])<1e-6
   assert x['frames']==native['frames']==y['frames'] and y['worst']<1e-5 and y['pos']<1e-5 and not y['restored'] and not y['still']
   assert z['poseCount']==6 and z['maxTransformDifference']<.0001
   assert x==prior['levels'][j]['glb'],(k,'playback changed')
  proof.append(dict(id=i,key=k,title=r['title'],native=native,assetBrowser=entry,gltf=check['variants'],blenderImport=imp,controls=ctl['levels'],priorGeometryAndPlaybackMatch=True))
 hist=load(ROOT/'Verification/Summary.json')
 checks=dict(version=d['version'],sha256=d['sha256'],buyerZIP=d['name'],checkedUTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),models=len(rows),actions=len(set(r['clip'] for r in rows)),individuallyReopened=len(proof),libraryCollections=len(lib['assets']),librarySHA256=lib['sha256'],libraryCatalogues=lib['catalogs'],libraryPoses=sum(r['poses']for r in lib['assets']),nativeFrames=sum(x['native']['frames'] for x in proof),sliders=sum(len(x['native']['controls']) for x in proof),maxNativeErrorM=max(x['native']['positionMaxM']for x in proof),GLBs=2*len(proof),GLBImportPoses=sum(x['blenderImport'][k]['poseCount'] for x in proof for k in ['file','lite']),independentPlaybackPoses=sum(y['frames']for x in proof for y in x['gltf']),maxLoopError=max(y['loopError'] for x in proof for y in x['gltf']),tracks=sum(x['gltf'][0]['tracks'] for x in proof),triangles=[sum(x['gltf'][j]['triangles']for x in proof) for j in [0,1]],lineModels=sum(1 for r in rows if r['ropeSpans']),lineSpans=sum(r['ropeSpans']for r in rows),validatorErrors=0,validatorWarnings=0,browserCards=cat['inspect'],pageWidthChecks=len(cat['checked']),externalRequests=0,controlsCompared=2*len(proof),priorUnchangedSurfaceChecks=hist['surfaceChecks'],fromOriginal='Checks on identical model bytes carried forward for surface contact and 120 Hz line alignment. Native files, playback and imports independently rerun here.')
 assert checks['independentPlaybackPoses']==hist['samples']and checks['sliders']==146 and checks['GLBImportPoses']==1200
 dump(v/'Buyer-QA.json',checks);dump(v/'Native-and-loader-by-ID.json',proof)
 copy(work/'catalogue/checks.json',v/'Browser.json');copy(box/'SHA256SUMS.txt',v/'Buyer-files.sha256')
 print(checks)
if __name__=='__main__':verify()
