"""Local release evidence, collected only from final tested files."""
from pathlib import Path
from release import members,body,sha,PACK,inspect,public_string,W,H,K,R
import os,sys,shutil,hashlib,csv,json,gzip,io,re,itertools
from collections import Counter
from statistics import mean
S=Path(__file__).resolve().parent
E=R/'Engineering';E.mkdir(parents=True,exist_ok=True)
def read(p):return json.loads(Path(p).read_text())
def write(p,x):Path(p).write_text(json.dumps(x,indent=1,ensure_ascii=True)+'\n')
def copy(p,dest):
 p,dest=Path(p),Path(dest)
 assert p.is_file(),p
 dest.parent.mkdir(parents=True,exist_ok=True)
 if p.resolve()!=dest.resolve():shutil.copyfile(p,dest)
def sourcedir():
 target=R/'Source';target.mkdir(exist_ok=True)
 for p in sorted(S.iterdir()):
  if p.is_file()and p.suffix in ('.md','.py','.js','.mjs','.cjs','.cpp','.txt','.json','.sh'):
   copy(p,target/p.name)
 for key in ['web','materials']:
  for p in members(S/key):copy(p,target/p.relative_to(S))
 sd=Path(os.environ.get('SD',S/'surface-audit'))
 if not (sd/'find.cpp').is_file():sd=S.parent/'surface-audit'
 fonts=Path(os.environ.get('COVERFONTS',S/'fonts'))
 if not (fonts/'nunito-950.ttf').is_file():fonts=S.parent/'shop-cats/build/temp'
 for k in ('find.cpp','repeat.cpp','inspect-glb.cjs'):copy(sd/k,target/'surface-audit'/k)
 for k in ('nunito-950','nunito-820','jetbrains-mono-750'):copy(fonts/(k+'.ttf'),target/'fonts'/(k+'.ttf'))
 for p in members(target):
  if p.suffix!='.ttf':assert not re.search(b'(/Users/[a-zA-Z0-9._ -]+/|@gmail[.]com|drive[.]google[.]com)',p.read_bytes()),p.name
 (R/'Source.sha256').write_text(body(target))
 print('Private source files',len(list(members(target))))
def compact(streams,source):
 cat=['faces','zero','tiny','bitSame','bitOpposite','repeatedCorner','fullSame','fullOpposite','partialSame','partialOpposite','closeSame','closeOpposite']
 a=streams['rows']
 assert streams['files']==315 and streams['failed']==0 and streams['validated']
 assert len(a)==6651
 ids={r['file']:r['sourceSHA256'] for r in a}
 assert len(ids)==315
 assert all(sha((source/n).read_bytes())==h for n,h in ids.items())
 for row in a:
  assert row['sourceSHA256']==ids[row['file']]and row['validator'][:2]==[0,0]
  assert not any(row[k]for k in cat[1:]if k!='partialOpposite')
  if row['partialOpposite']:assert row['file'].endswith('/05-Old-Railway.glb')
 tracks={}
 for q in a:
  if q['clip']:tracks.setdefault(q['file'],[]).append(q['seconds'])
 assert len(tracks)==33
 assert all(len(sec)==192 and max(abs(i/24-x)for i,x in enumerate(sec))<1e-6 for sec in tracks.values())
 output=io.StringIO();writer=csv.writer(output)
 writer.writerow(['file','sourceSHA256','clipTimeSeconds','flattenedSHA256','validatorInfo']+cat)
 for row in a:writer.writerow([row['file'],row['sourceSHA256'],row['seconds'],row['hash'],row['validator'][2]]+[row[k]for k in cat])
 (E/'GLB-frames.csv.gz').write_bytes(gzip.compress(output.getvalue().encode(),compresslevel=9,mtime=0))
 rest=[q for q in a if q['clip']is None]
 counts={n:sum(q[n]for q in a)for n in cat}
 assert len(rest)==315 and sum(q['partialOpposite']for q in rest)==128
 contacts=[]
 for q in rest:
  if not q['partialOpposite']:continue
  base=W/'unpacked-surfaces'
  mapping=read(base/q['objectFile'])
  pairs=Counter()
  for r in csv.reader((base/(q['id']+'.csv')).open()):
   if not r or not r[0].lstrip('-').isdigit():continue
   pairs[tuple(r[:5])]+=1
  contacts.append(dict(file=q['file'],touches=q['partialOpposite'],objectTable=mapping,sourceSHA256=q['sourceSHA256'],rows=(base/(q['id']+'.csv')).read_text().splitlines()))
 write(E/'Rail-opposing-pairs.json',contacts)
 return dict(files=len(ids),three=streams['three'],clips=len(tracks),samples=len(a),restTriangles=sum(q['faces']for q in rest),restContacts=128,**counts)
def numerical():
 room=Path((W/'unpack.txt').read_text())
 d=read(E/'Delivery.json')
 assert d['sha256']==sha(PACK.read_bytes()) and d['bytesZipped']==PACK.stat().st_size
 assert inspect(room)==inspect(K)
 assert (room/'Files.sha256').read_bytes()==(K/'Files.sha256').read_bytes()
 results={'delivery':d}
 source=read(E/'catalogue.json')
 for part in source['library']:
  for variant in part['levels']:assert sha((room/variant['url']).read_bytes())==variant['sha256']
 for q in source['displayFiles']:assert sha((room/q['file']).read_bytes())==q['sha256']
 profiles=read(W/'profiles.json')
 assert len(profiles['test'])==105
 distance={e['id']:mean(q['far'][0]for q in e['views'])for e in profiles['test']}
 distant=[q['far'][0]for t in profiles['test']for q in t['views']]
 middle=[q['mid'][0]for t in profiles['test']for q in t['views']]
 assert min(distance.values())>.9
 results['masks']=dict(models=len(distance),views=len(distant),nearMid=mean(middle),nearFar=mean(distant),minimumMean=min(distance.values()),minimumView=min(distant))
 copy(W/'profiles.json',E/'Projected-shapes.json')
 native=W/'native-evidence'
 rows=[]
 for label,filename in [('native','blender'),('imported','imports')]:
  q=read(native/(filename+'.json'));parts=q.get('appended',[])+q.get('scenes',[])+q.get('rows',[])
  assert len(parts)==(105 if label=='native'else 315)
  motions=[p['motion']for p in parts if p.get('motion')]
  record=dict(blender=q['version'],rows=len(parts),samples=sum(o['samples']for o in motions),maxMatrixDelta=max(o['maxMatrixDelta']for o in motions),maxVertexDelta=max(o['error']for o in parts),triangles=sum(o['triangles']for o in parts))
  assert record['samples']==(1351 if label=='native'else 8106)
  assert record['maxMatrixDelta']<.00002 and record['maxVertexDelta']<.000012
  results[label]=record
  copy(native/(filename+'.json'),E/('Blender-'+label+'.json'))
 raw=list(csv.DictReader((native/'reloaded.csv').open()));assert len(raw)==420
 sums={k:sum(int(t[k])for t in raw)for k in raw[0]if k!='stream'}
 assert sums['partialOpposite']==176 and not any(v for k,v in sums.items()if k not in ('faces','partialOpposite'))
 assert sums['faces']==results['native']['triangles']+results['imported']['triangles']
 results['reopened']=sums
 copy(native/'reloaded.csv',E/'Blender-surfaces.csv')
 links=read(W/'links/report.json');assert len(links)==300 and not any(t['unchecked']for t in links)
 results['contact']=dict(models=len(links),atoms=sum(s['solids']for s in links),components=sum(s['groups']for s in links))
 copy(W/'links/report.json',E/'Contact-groups.json')
 fits=[read(q)for q in sorted((W/'fit').glob('0?-*-?.json'))]
 assert len(fits)==15 and not any(t['loose']for t in fits)
 results['fit']={'displays':len(fits),'components':sum(len(t['layers'])for t in fits),'loose':0}
 write(E/'Ground-connections.json',fits)
 turns=read(W/'swing/checks.json');assert len(turns)==21
 assert all(t['frames']==193 and t['contacts'] and all(m['frames']==193 and int(m['body'].split('/')[0])==t['part']for m in t['contacts'])for t in turns)
 results['sweeps']=dict(rotors=len(turns),poses=sum(t['frames']for t in turns),contactPairs=sum(len(t['contacts'])for t in turns))
 copy(W/'swing/checks.json',E/'Moving-joins.json')
 checks=['ready-contact','ready-all','ready-shape','ready-placement','ready-sweep']
 for k in checks[:3]:assert not (W/'logs'/k).read_text().strip(),k
 checks.extend('final-stage-'+str(i)for i in range(3))
 (E/'Build-checks.txt').write_text(''.join(k+'\n'+((W/'logs'/k).read_text()or'No flags.\n')+'\n'for k in checks))
 with (E/'Source-parts.csv').open('w',newline='')as t:
  w=csv.writer(t);w.writerow(['part','level','triangles','zero','tiny','fullSame','fullOpposite','partialSame','partialOpposite','closeSame','closeOpposite'])
  for item in source['library']:
   for l,q in enumerate(item['levels']):
    vals=[float(v) for v in (W/'checks'/(item['id']+'-'+str(l)+'.counts')).read_text().strip().split(',')]
    numbers=[int(k)for k in vals[:3]+vals[3::4]]
    assert numbers[0]==q['triangles'] and not any(numbers[1:])
    w.writerow([item['id'],q['detail'],*numbers])
 results['surfaces']=compact(read(W/'unpacked-surfaces/Report.json'),room)
 joins=read(W/'joints.json')
 def mixed(k,t,u):return len([a for a in joins[k]if a[t].startswith('Juniper/')!=a[u].startswith('Juniper/')])
 results['rail']=dict(reference=joins['reference'],pairs=len(joins['seams']),mix=mixed('seams','a','b'),fits=len(joins['fits']),mixFits=mixed('fits','track','vehicle'),maxGap=max(x['discrepancy']for x in joins['seams']),minTread=min(x['margin']for x in joins['fits']),minFlange=min(x['flangeMargin']for x in joins['fits']if x['flangeMargin']is not None))
 assert results['rail']['maxGap']<.000002 and results['rail']['minTread']>0 and results['rail']['minFlange']>0
 copy(W/'joints.json',E/'Track-dimensions.json')
 assembled=read(W/'reassembled.json')
 assert all(sha((room/v['file']).read_bytes())==v['sha256'] for v in assembled['rows'])
 results['assembly']={k:v for k,v in assembled.items()if k!='rows'}
 assert assembled['totals']['placements']==366 and assembled['maxComponentError']<.000001
 copy(W/'reassembled.json',E/'Reassembly.json')
 cursor=read(W/'browser-all.json');browser=read(W/'browser-verify.json')
 assert all(not cursor[k]for k in ['viewerErrors','external'])and not browser['external'] and not browser['errors']
 nums=cursor['downloads']
 assert len(nums)==321 and len({m['file']for m in nums})==321 and all(sha((room/m['file']).read_bytes())==m['sha256']for m in nums)
 results['viewer']=dict(browser=cursor['browser'],glbs=cursor['entries'],downloads=len(nums),bytes=sum(m['bytes']for m in nums),checks=len(browser['tests']),viewports=len(browser['viewports']),guides=len(browser['notes']))
 copy(W/'browser-all.json',E/'Viewer-downloads.json');copy(W/'browser-verify.json',E/'Viewer-layouts.json')
 draw=read(W/'depth.json');regions=read(W/'regions.json')
 assert draw['files']==315 and draw['comparisons']==regions['checks']==786
 assert all(sha((room/r['file']).read_bytes())==r['sha256']for r in draw['results'])
 results['depth']={k:v for k,v in draw.items()if k not in ('results','views')}
 results['depth']['largest']=max((q['max']for q in regions['rows']),default=0)
 copy(W/'depth.json',E/'Depth-order.json');copy(W/'regions.json',E/'Depth-regions.json')
 write(E/'Summary.json',results)
 print('Complete numerical checks',results['contact'],results['surfaces']['samples'])
 return results
def replay():
 import subprocess
 os.environ['LONGWIND_BUILD_DIR']=str(W/'replay')
 subprocess.run(['bash','source-run.sh','models'],cwd=R/'Source',check=True)
 q=W/'replay/output';records=[]
 for p in members(q):
  key=p.relative_to(q)
  assert (H/key).read_bytes()==p.read_bytes(),key
  records.append(dict(file=key.as_posix(),bytes=p.stat().st_size,sha256=sha(p.read_bytes())))
 assert len(records)==319
 write(E/'Rebuilt.json',dict(scope='Rebuilt file by file from independent private production sources. All GLBs and the four indexes matched byte for byte.',rows=records))
def supplement(results):
 reg=read(E/'Rebuilt.json')['rows']
 assert len(reg)==319 and all(r['sha256']==sha((H/r['file']).read_bytes())for r in reg)
 results['replayed']=len(reg)
 mixed=read(W/'mixed.json');mix=mixed['totals']
 assert mix['levelSets']==105 and mix['matchingTracks']==14
 assert mix['restChecks']==14031 and mix['mixedChecks']==9354
 assert mix['movingPairs']==302238 and mix['mixedMovingPairs']==201492
 assert mix['partialOpposite']==384 and mix['mixedPartialOpposite']==256
 assert mix['independentEnvelopePairs']==36
 assert not any(mix[k]for k in ('unreachable','overlappingEnvelopes','varyingLinks','motionHits','same','opposite','partialSame','nearSame','nearOpposite'))
 assert len(mixed['scenes'])==5
 for z in mixed['scenes']:
  for file in z['files']:assert sha((K/file['file']).read_bytes())==file['sha256']
  for a,b,c in z['surfaceContacts']:
   assert a[0][:3]in ('082','083')and b[0][:3]in ('085','087','090')and c[3]>0
 results['mixed']=mix
 copy(W/'mixed.json',E/'Mixed-detail.json')
 rail=read(W/'mixed-rail.json')
 assert len(rail['rows'])==len(rail['files'])==9
 assert all(sha((K/item['path']).read_bytes())==item['sha256']for item in rail['files'])
 assert sha((R/'Visual-review'/rail['filename']).read_bytes())==rail['sha256']
 assert len(set(a['sha256'][0]for a in rail['rows']))==9
 assert rail['changed']==sum(a['above2']for a in rail['rows'])
 results['wheel']={key:rail[key]for key in ('pixels','changed','filename','sha256')}
 results['wheel']['peak']=max(a['peak']for a in rail['rows'])
 copy(W/'mixed-rail.json',E/'Mixed-rail.json')
 review=read(W/'review-check.json')
 assert sha((R/'Review.html').read_bytes())==review['sha256'] and review['angles']==468
 assert review['sheets']==13 and len(review['sizes'])==10 and not review['problems']
 public_string((R/'Review.html').read_text(),'Review.html')
 copy(W/'review-check.json',E/'Review-check.json')
 results['review']=review
 if (W/'narrow.json').exists():
  close=read(W/'narrow.json');islands=read(W/'narrow-regions.json')
  assert close['files']==315 and close['comparisons']==islands['checks']==786
  assert all(sha((K/r['file']).read_bytes())==r['sha256']for r in close['results'])
  copy(W/'narrow.json',E/'Depth-tight.json');copy(W/'narrow-regions.json',E/'Depth-tight-regions.json')
  results['narrow']={k:v for k,v in close.items()if k not in ('results','views')}
  results['narrow']['largest']=max((q['max']for q in islands['rows']),default=0)
 roll=W/'reel-verify.json'
 if roll.is_file():
  reel=read(roll)
  assert sha((H/reel['path']).read_bytes())==reel['sha256']
  assert float(reel['stream']['duration'])==8 and int(reel['stream']['nb_read_frames'])==192
  decode=read(W/'reel-review.json')
  assert decode['clipSha256']==reel['sha256']
  assert decode['frames']==32 and len(decode['fidelity'])==20 and len(decode['zones'])==11
  assert all(z['peak']>200 for z in decode['zones'][:7])
  assert max(t['mae']for t in decode['fidelity'])<6
  results['encoded']={'mae':max(t['mae']for t in decode['fidelity']),'low':min(z['peak']for z in decode['zones'][:7]),'high':max(z['peak']for z in decode['zones'][7:])}
  copy(W/'reel-review.json',E/'Motion-playback.json')
  copy(roll,E/'Motion-preview.json')
  results['movie']={k:v for k,v in reel.items()if k!='frames'}
 images=sorted((H/'Listing/Media').glob('*.jpg'))
 assert [int(p.name[:2])for p in images]==list(range(1,30))
 for p in members(H/'Listing'):
  if p.suffix in ('.md','.html','.txt'):public_string(p.read_text(),p.name)
 if (W/'art-list.json').is_file():
  images_checked=read(W/'art-list.json')
  for file in images_checked:assert file['sha256']==sha((H/'Listing/Media'/file['name']).read_bytes())
  assert len(images_checked)==29
  assert [i['name']for i in images_checked]==[p.name for p in images]
  copy(W/'art-list.json',E/'Gallery.json')
  results['pictures']=dict(files=len(images_checked),pixels=sum(i['width']*i['height']for i in images_checked),bytes=sum(i['bytes']for i in images_checked))
 assert 'pictures'in results and 'narrow'in results
 for p in sorted((R/'Visual-review').glob('*-views.jpg')):assert p.stat().st_size>5000
 assert len(list((R/'Visual-review').glob('*-views.jpg')))==13
 write(E/'Summary.json',results)
 return results
def report(e):
 delivery=e['delivery'];comp=e['viewer'];f=e['surfaces'];at=e['rail']
 p=e['native'];imp=e['imported'];m=e['masks'];depth=e['depth'];a=e['assembly']
 mix=e['mixed'];gallery=e['pictures']
 data=read(E/'catalogue.json')
 rows=['| Stop | Near | Mid | Far |','|---|---:|---:|---:|']
 for i in range(5):
  name=data['library'][20*i]['region']
  rows.append('| '+name+' | '+' | '.join(format(row['triangles'],',')for row in data['displayFiles'][3*i:3*i+3])+' |')
 table='\n'.join(rows)
 clip_note=''
 if 'narrow'in e:
  r=e['narrow']
  clip_note=f"""A second sweep changed only the camera clipping interval to the depth of the object centre plus or minus 0.68 times its bounding-box diagonal. At the same resolution it returned {r['above2']:,} pixels above 2/255, {r['above16']:,} above 16/255 and a maximum eight-connected patch of {r['largest']} pixels. Use a reasonable camera depth range when integrating small props."""
 movie=''
 if 'movie'in e:
  r=e['movie']
  movie=f"""## Motion preview

The silent shop preview pairs four reopened native scenes. The pump, wheel, mill sails, gate, signal, trolley lever and crossing barrier move together. The opposite-bank arch, bell and kiosk were hidden for the waterwheel cutaway. Four series of 193 renders include a closing reference for each view. First versus closing frame RMS colour error was at most {max(k['rmse']for k in r['measurements']):.4f} on a scale of 255. The encoded 1488 × 1144 H.264 file decodes to 192 frames at 24 fps, {r['unique']} unique, 8 s, {r['bytes']:,} bytes. Its SHA-256 is in Motion-preview.json.

A second decode checked all seven motion regions in 32 frames, spaced 0.25 s apart. The smallest peak across the seven regions was {e['encoded']['low']:,} pixels changing by more than 32/255 in one or more channels relative to frame one. The highest peak in the four still controls was {e['encoded']['high']:,} pixels. Over 20 pane-to-source comparisons, the largest mean absolute RGB difference after video compression was {e['encoded']['mae']:.3f} of 255. Motion-playback.json records each measurement.
"""
 return f"""# Longwind · Studio acceptance report

Local edition 1.0.0. Only the customer ZIP belongs in a shop download. These records and the engineering sources are private. No publication or external storage change is part of this handoff.

## File identity

- **{delivery['filename']}** · {delivery['bytesZipped']:,} bytes ({delivery['bytesZipped']/1048576:.2f} MiB). Unpacked size {delivery['bytes']:,} bytes in {delivery['files']:,} files.
- SHA-256 `{delivery['sha256']}`
- The central directory, CRCs, exact extracted bytes, Files.sha256, relative guide references ({delivery['archiveReferences']}), catalogue IDs, units and layout paths passed. The 315 compressed browser data records decompress to the original GLBs. The customer bundle is English. The check covers readable metadata, local strings and unpacked native path references. Arbitrary binary buffers are not treated as text.
- The independent production snapshot reproduced {e['replayed']} files byte for byte. These comprise 315 GLBs, the parts table, route positions, internal English catalogue and studio integration register. Native files and renders are separately tested for content. They are not assumed to be deterministic across machines.

## Actual models

There are 100 distinct catalogue IDs, each with a full, middle and distant geometry file. Every individual design has strictly fewer triangles after each reduction. Together the individual sets contain {delivery['levels'][0]:,}, {delivery['levels'][1]:,} and {delivery['levels'][2]:,} triangles. Each display includes its own terrain. Firwood uses two new trees with folded blades and tapered limbs. One larch is used again in the railway scene. The 122 placements do not change the count of saleable designs. The displays use 531 mesh placements backed by 429 distinct mesh entries across the three levels, excluding the terrain.

{table}

The first five native files contain lit Near boards. The sixth is the collection library. There are seven buildings and an inspection car with removable roofs. Six buildings have a floor, apertures and simple fittings. The windmill and cab have limited interiors. Seven rigid mechanisms are keyed, with no path simulation.

## Fresh import and assembly

- Blender {p['blender']} reopened all six saved files in the extracted copy. All 100 marked collections had custom previews, five catalogue IDs and zero-offset roots. A separate clean file appended all 100 collections. Each display had a working camera and studio lighting. No external library or unpacked file dependency was detected.
- A fresh importer read every GLB and checked world positions in both directions, allowing for vertex splitting. The largest nearest-vertex error was {max(imp['maxVertexDelta'],p['maxVertexDelta'])*1e6:.4f} µm. Face counts were verified separately. Motion checks covered {p['samples']:,} native and {imp['samples']:,} imported mechanism poses including the closing frame. The largest absolute transform-component difference was {max(imp['maxMatrixDelta'],p['maxMatrixDelta']):.3g}.
- Continuous rotations were resampled at 24 Hz for the GLBs to avoid between-key disagreement in software that interpolates quaternion components. The tested importer starts at frame 0. Use 0–191 in the importer and 1–192 in the native scenes.
- A separate reader using just the customer part files and Route-layouts.json matched all {a['totals']['placements']} placement transforms to the 15 displays. Positions, indices, normals, colours, pivots, PBR materials and animation arrays matched in {a['totals']['primitives']} part primitive instances. The largest numerical origin or quaternion component error was {a['maxComponentError']:.3g}. Terrain and board-specific supports stay in each display.

## Geometry and contacts

The final test ran on the files extracted from the ZIP. All 315 files passed the glTF validator with zero errors and zero warnings. Three.js r{f['three']} expanded {f['restTriangles']:,} triangles at rest. The 33 files with clips were also sampled at all 192 non-repeated frame times. Across {f['samples']:,} streams this tested {f['faces']:,} triangle occurrences. The index in GLB-frames.csv.gz contains the file hash, sampled geometry hash, time and result for every stream.

- Zero repeated corners, zero degenerate triangles, zero full duplicates of either winding, zero same-facing coplanar intersections and zero nearly coincident partial pairs within the thresholds. Full-face tolerance 0.002 mm. Nearly parallel faces were screened to 0.2 mm. The normal dot-product threshold was 0.9999995 in absolute value. Partial areas below 10⁻⁹ m² or 0.01% of the smaller triangle were omitted.
- The railway has **128 partial opposite-facing contacts** at rest. These are tread and buffer feet against rail tops. The counts are 48, 40 and 40. Repeated display samples record {f['partialOpposite']:,} such pairs including the rest pose. Preserving separate tread and rail surfaces permits independent reuse. Rail-opposing-pairs.json records the three sets of faces and object names.
- A second surface pass used {e['reopened']['faces']:,} triangles in 420 reopened or imported streams. These included 100 appended collections, five native examples and 315 GLB imports. It found no full, same-facing partial or near-parallel overlaps at the test tolerances. The 176 opposite-facing partial pairs include the same Near rail contacts in both native and imported forms.
- A triangle contact graph at 0.02 mm checked {e['contact']['atoms']:,} construction pieces in the 300 individual variants. Every connected component reached the asset's lowest plane. In all 15 assembled variants, every placement was connected to a site surface directly or through another support. This is a connectivity check. It cannot prove physical stability or flag every intentional insertion.
- The sweep tests used {e['sweeps']['poses']:,} sampled configurations across the three levels. All {e['sweeps']['contactPairs']} retained mechanism contacts were persistent interfaces on the mechanism's own housing, bearing or pin. There were no cross-object strikes in those samples. The wagon moved clear of the farm gate after an earlier swing test. The tests cover authored poses, including the closing pose, in the supplied layouts.

## Mixing detail levels

The second assembly test paired every two distinct placements on each board, counting the board as a placement. It tested all nine Near, Mid and Far assignments per pair. No two representations of the same placement were stacked. The check in Mixed-detail.json is separate from the uniform-level surface count.

- All {mix['levelSets']} sets retained their named hierarchy and local rest transforms. The {mix['matchingNodes']} corresponding nodes and {mix['matchingTracks']} mechanism tracks matched at all three levels, including rotation data and key times. Each mechanism appears both alone and in a scene.
- Of {mix['restChecks']:,} placement pair checks, {mix['mixedChecks']:,} used unequal levels. All {mix['universalLinks']} contact links at 0.02 mm were present under all nine combinations. Every placement had a path to the board through these links. The only coplanar overlaps were opposing vehicle tread and buffer-foot contacts on the straight or trestle. Of {mix['partialOpposite']} such triangle pairs over the nine combinations, {mix['mixedPartialOpposite']} were mixed-level.
- At the exported key times, the moving parts were checked against the rest geometry of every other placement, including the board. That gives {mix['movingPairs']:,} pair and time checks, {mix['mixedMovingPairs']:,} with the other placement at a different level. None touched or produced a coplanar overlap. The {mix['independentEnvelopePairs']} pairs of independently moving mechanisms had disjoint swept boxes across the samples. This permits different start phases at these sampled times. Continuous swept collision detection and arbitrary new placements were outside the test.

[The railway proof](Visual-review/Mixed-rail.jpg) isolates the postal car at the straight and trestle joint. These nine distinct WebGL images use the transforms in Route-layouts.json. Each row changes the car detail and each column changes both track pieces. Reversing opaque draw order and triangle order produced {e['wheel']['changed']:,} pixels above 2/255 out of {e['wheel']['pixels']:,} checked here. The highest channel difference was {e['wheel']['peak']}/255. The broader sweep below covers other models and camera directions.

## View changes

The projection checks use six common viewing directions for each part and display, 160 × 160 masks, the same frame per design and no back-face culling. Mean silhouette overlap by intersection over union was {m['nearMid']:.2%} for Near versus Mid and {m['nearFar']:.2%} for Near versus Far across {m['views']} views. The lowest six-view Near versus Far mean was {m['minimumMean']:.2%}. The weakest single view was {m['minimumView']:.2%}. Needle spacing, leaf tips, the salt heap and bundled stems were revised after the first review.

Draw-order stress tests kept glass composition fixed and reversed both opaque mesh order and indexed triangle order, preserving winding. All 315 versions were checked in two views, with four more angles for the eight roofed designs and five displays. The {depth['comparisons']:,} image pairs cover {depth['pixels']:,} corresponding pixels. {depth['above2']:,} differed above 2/255 in any colour channel, including {depth['above16']:,} above 16/255. The largest eight-connected patch above 2/255 was {depth['largest']} pixels. The test includes fine foliage, trim and touching surfaces. It does not establish identical output at every camera distance, transparency order or GPU precision.

{clip_note}

[Open the offline comparison](Review.html) to inspect each building, vehicle with a removable roof and display from six directions. Use Show marks to locate image changes and Range to switch the measurement interval. Its {e['review']['angles']} image states were checked in offline Chromium. The 10 test widths ran from 320 to 1600 px. Keep this review page beside the evidence and the unpacked Longwind directory.

Visual-review panels show the Near, Mid and Far levels top to bottom. Columns show the street face, reverse, roof, roof removed, side and underside. These are captures of the actual GLBs. The product's native renders and local browser captures are in the separate Listing folder. All {gallery['files']} gallery JPEGs decoded to distinct RGB images totalling {gallery['pixels']:,} pixels and {gallery['bytes']:,} encoded bytes. The cover slots were checked at 1260 × 1000, 1280 × 1280 and 1920 × 1080. Gallery.json contains source and decoded hashes.

## Railway and placement

- The contact line is 0.15 m above bed height. Nominal rail centres are 0.8 m apart. The widths are 0.059 m. The trestle drops 1.469 m. The curve exits 6 m forward, 6 m left and +90° around native Z.
- {at['pairs']} ordered joint pairs included {at['mix']} cross-library joins to Juniper Line. Reference status is {at['reference']}. Maximum measured interface discrepancy was {at['maxGap']*1000:.7f} mm.
- {at['fits']} nominal axle fits included {at['mixFits']} cross-library cases. Minimum tread and available flange margins were {at['minTread']*1000:.2f} mm and {at['minFlange']*1000:.2f} mm at the nominal position. The check measures head profiles and axle chords. Dynamics, wheel rotation, switch logic, body overhang and terrain clearance in arbitrary arrangements are outside it.

## Offline delivery

The unpacked START.html runs locally. In Chromium {comp['browser']}, offline with software WebGL, all {comp['glbs']} selections rendered successfully. All {comp['downloads']} GLB and Blender file copies matched the originals by SHA-256 ({comp['bytes']:,} bytes). The sweeps covered {comp['checks']} interaction checks, {comp['viewports']} viewer widths and {comp['guides']} guide widths, spanning 320–1920 pixels across the two pages. Tests included rapid switching, keyboard orbit, lid state, clip time, search, filters, data fallback and extracted file links. There were no external requests or viewer console errors. Other browsers and game engines have not been certified.

{movie}
## Boundaries

Artwork may be used for personal and commercial finished projects. Redistribution of the source art is prohibited. Viewer software, third-party software and typefaces retain their own terms. No third-party models, external textures, customer accounts, private storage URLs or game project files are present in the buyer archive. The five boards are individual miniatures with different footprints. Engine configuration, automatic distance changes, collision bodies, vehicle travel, characters and gameplay are outside this art package.
"""
def main():
 if len(sys.argv)>1 and sys.argv[1]=='source':
  sourcedir();return
 sourcedir()
 if not (E/'Rebuilt.json').exists()or '--rebuild'in sys.argv:replay()
 results=supplement(numerical())
 if 'movie'not in results and '--progress'not in sys.argv:raise RuntimeError('Motion file missing')
 (R/'Report.md').write_text(report(results))
 (H/'Delivery.sha256').write_text(body(H,'Delivery.sha256'))
 print('Customer archive',PACK.name,sha(PACK.read_bytes()))
 print('Master checksums',len((H/'Delivery.sha256').read_text().splitlines()))
if __name__=='__main__':main()
